"""Repository checks for Context Fabric. Standard library only.

Run from the repository root:

    python3 -m unittest discover -s tests
    python3 -m unittest discover -s template/tests

CI runs both, plus gitleaks and `openspec validate --all --strict`.
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHECK = ROOT / "template" / "scripts" / "check.py"
SKILLS = ["start-here", "describe-systems", "build-view", "personal-setup", "handle-corrections", "keep-current"]
REAL_NAMES = ROOT / "tests" / "local" / "real-names.txt"
# The one public credit the maintainer authorized; exempt only as the first
# exact match within the README header.
CREDIT = "Maintained by Jose Oyola-Sepulveda."

# Patterns that must never appear in published prose.
LEAKS_EVERYWHERE = [
    r"@navapbc\.com",
    r"GoogleDrive-[A-Za-z0-9._%+-]+@",
    r"gh[pousr]_[A-Za-z0-9]{16,}",
    r"AKIA[0-9A-Z]{16}",
    r"xox[baprs]-[A-Za-z0-9-]{10,}",
]
# Fine in prose about the framework, a leak inside invented content.
LEAKS_IN_FICTION = [r"\.gov\b", r"navapbc", r"\bnava\b", r"\bcms\b", r"Employee/", r"1password\.com"]
PLACEHOLDER_SEGMENTS = {"", "...", "…", "name", "x", "user", "you", "vault", "Example-Vault"}


def run_check(root):
    return subprocess.run(
        [sys.executable, str(CHECK), "--root", str(root)],
        capture_output=True, text=True, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
    )


def git_files(*pathspecs):
    out = subprocess.run(
        ["git", "ls-files", "-co", "--exclude-standard", "--", *pathspecs],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout
    return sorted({ROOT / p for p in out.splitlines() if (ROOT / p).is_file()})


def published_prose():
    return git_files("*.md", "docs/*", "llms.txt", "openspec/*.yaml")


def fiction_files():
    return [p for p in git_files("example", "template") if p.suffix not in {".pyc"}]


def hosts_in(paths):
    found = set()
    for p in paths:
        for m in re.finditer(r"https?://([A-Za-z0-9._~%-]+)", p.read_text(errors="replace")):
            found.add(m.group(1))
    return found


def slug(heading):
    s = heading.strip().lower()
    s = re.sub(r"[^a-z0-9 _-]", "", s)
    return s.replace(" ", "-")


def anchors(path):
    return {slug(m.group(1)) for m in re.finditer(r"^#+ +(.+)$", path.read_text(), re.M)}


def broken_links(path, inside=None):
    broken = []
    for target in re.findall(r"\]\(([^)\s]*)\)", path.read_text()):
        if re.match(r"(https?|mailto):", target) or not target:
            continue
        file, _, fragment = target.partition("#")
        dest = (path.parent / file).resolve() if file else path
        if not dest.exists() or (inside and not dest.is_relative_to(inside)):
            broken.append(target)
        elif fragment and dest.is_file() and fragment not in anchors(dest):
            broken.append(target)
    return broken


class CatalogCheck(unittest.TestCase):
    def test_template_and_examples_pass(self):
        for root in ["template", "example/harbor-systems", "example/harbor-views"]:
            with self.subTest(root=root):
                r = run_check(ROOT / root)
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_example_shows_many_systems_and_units(self):
        pages = list((ROOT / "example/harbor-systems/systems").glob("harbor-*.md"))
        self.assertGreaterEqual(len(pages), 20)
        units = [d for d in (ROOT / "example/harbor-views/units").iterdir() if d.is_dir()]
        self.assertGreaterEqual(len(units), 3)
        shared = [p for p in (ROOT / "example/harbor-views/units").rglob("*.md") if "- Shared by:" in p.read_text()]
        self.assertTrue(shared, "the example shares no anchor between units")

    def test_check_catches_drift_and_missing_catalog(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            for name in ["harbor-systems", "harbor-views"]:
                shutil.copytree(ROOT / "example" / name, tmp / name)
            page = tmp / "harbor-views/units/product/harbor-wiki.md"
            page.write_text(page.read_text().replace("How Harbor Line runs a delivery", "How we run a delivery"))
            r = run_check(tmp / "harbor-views")
            self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
            self.assertIn("must be the same in units/engineering/harbor-wiki.md", r.stdout + r.stderr)
            shutil.rmtree(tmp / "harbor-systems")
            self.assertEqual(run_check(tmp / "harbor-views").returncode, 2)


class Skills(unittest.TestCase):
    def test_exactly_the_six_skills(self):
        found = sorted(d.name for d in (ROOT / ".agents/skills").iterdir()
                       if d.is_dir() and not d.name.startswith("openspec-"))
        self.assertEqual(found, sorted(SKILLS))

    def test_each_skill_is_well_formed(self):
        for name in SKILLS:
            with self.subTest(skill=name):
                skill = ROOT / ".agents/skills" / name / "SKILL.md"
                text = skill.read_text()
                front = re.match(r"---\n(.*?)\n---\n", text, re.S)
                self.assertIsNotNone(front, "no frontmatter")
                self.assertRegex(front.group(1), rf"(?m)^name: {re.escape(name)}$")
                self.assertRegex(front.group(1), r"(?m)^description: \S")
                self.assertLess(text.count("\n"), 500)
                mirror = ROOT / ".claude/skills" / name
                self.assertTrue(mirror.is_symlink(), "no .claude/skills mirror")
                self.assertEqual(mirror.resolve(), skill.parent.resolve())
                for md in skill.parent.rglob("*.md"):
                    self.assertNotIn("openspec", md.read_text().lower(), md)
                    self.assertEqual(broken_links(md, inside=ROOT / ".agents/skills"), [], md)

    def test_start_here_names_every_skill(self):
        text = (ROOT / "START-HERE.md").read_text()
        for name in SKILLS:
            self.assertIn(f".agents/skills/{name}/SKILL.md", text)


class Docs(unittest.TestCase):
    def test_local_links_resolve(self):
        guides = [p for p in git_files("*.md", "llms.txt")
                  if not p.is_relative_to(ROOT / "openspec") and not p.is_relative_to(ROOT / ".agents")]
        self.assertGreater(len(guides), 10)
        for guide in guides:
            with self.subTest(guide=str(guide.relative_to(ROOT))):
                self.assertEqual(broken_links(guide), [])

    def test_docs_folder_is_flat(self):
        nested = [str(p.relative_to(ROOT)) for p in git_files("docs") if p.parent != ROOT / "docs"]
        self.assertEqual(nested, [])

    def test_claude_md_imports_agents_md(self):
        claude = ROOT / "CLAUDE.md"
        self.assertFalse(claude.is_symlink())
        self.assertIn("@AGENTS.md", claude.read_text().splitlines())

    def test_every_capability_change_records_rejected_alternatives(self):
        proposals = [p for p in (ROOT / "openspec/changes").rglob("proposal.md") if (p.parent / "specs").is_dir()]
        self.assertTrue(proposals)
        for p in proposals:
            body = re.search(r"(?ims)^#{1,3} +rejected alternatives *\n(.*?)(?=^#{1,3} |\Z)", p.read_text())
            with self.subTest(change=p.parent.name):
                self.assertTrue(body and body.group(1).strip(), "no Rejected alternatives section")


class PublicSafety(unittest.TestCase):
    def test_example_hosts_are_reserved(self):
        hosts = hosts_in(git_files("example"))
        self.assertTrue(hosts)
        self.assertEqual({h for h in hosts if not h.endswith(".invalid")}, set())
        doc_hosts = set(tomllib.loads((ROOT / "template/scripts/check.toml").read_text())["doc_hosts"])
        self.assertEqual({h for h in hosts_in(git_files("template"))
                          if not h.endswith(".invalid") and h not in doc_hosts and h != "..."}, set())

    def test_fiction_carries_no_real_identity(self):
        files = fiction_files()
        for pat in LEAKS_IN_FICTION + LEAKS_EVERYWHERE:
            hits = [str(p.relative_to(ROOT)) for p in files if re.search(pat, p.read_text(errors="replace"), re.I)]
            self.assertEqual(hits, [], pat)

    def test_prose_carries_no_path_secret_or_email(self):
        leaks = []
        for p in published_prose():
            text = p.read_text(errors="replace")
            rel = p.relative_to(ROOT)
            if "\0" in text:
                leaks.append(f"{rel}: not text")
            for pat in LEAKS_EVERYWHERE:
                if re.search(pat, text, re.I):
                    leaks.append(f"{rel}: {pat}")
            for prefix in ["/Users/", "/home/", "/Volumes/", "op://"]:
                for m in re.finditer(re.escape(prefix) + r"([^/\]\s`\"')|,]*)", text):
                    seg = m.group(1)
                    if seg not in PLACEHOLDER_SEGMENTS and not seg.startswith(("<", "[^")):
                        leaks.append(f"{rel}: {prefix}{seg}")
            if re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text):
                leaks.append(f"{rel}: email address")
        self.assertEqual(leaks, [])

    def test_prose_names_no_real_person(self):
        if not REAL_NAMES.is_file():
            self.skipTest("tests/local/real-names.txt is absent; .github/CONTRIBUTING.md says how to create it")
        names = [n.strip().lower() for n in REAL_NAMES.read_text().splitlines()
                 if n.strip() and not n.startswith("#")]
        hits = []
        for p in published_prose() + fiction_files():
            lines = p.read_text(errors="replace").splitlines()
            if p == ROOT / "README.md" and CREDIT in lines[:24]:
                lines[lines.index(CREDIT)] = ""
            text = "\n".join(lines).lower()
            hits += [f"{p.relative_to(ROOT)}: entry {i + 1}" for i, n in enumerate(names) if n in text]
        self.assertEqual(hits, [])

    def test_planning_documents_stay_private(self):
        for d in ["docs/plans", "docs/research"]:
            tracked = subprocess.run(["git", "ls-files", "--", d], cwd=ROOT, capture_output=True, text=True).stdout
            self.assertEqual(tracked, "", f"{d} is tracked")


if __name__ == "__main__":
    unittest.main()
