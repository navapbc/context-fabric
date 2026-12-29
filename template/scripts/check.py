#!/usr/bin/env python3
"""Check a Context Fabric catalog, view, or both, before you commit.

Run from anywhere:

    python3 scripts/check.py                    # this checkout
    python3 scripts/check.py --catalog ../org-systems   # a view whose catalog is a sibling

Settings live in scripts/check.toml next to this file. The check reads files and
never changes them. It needs Python 3.11 or newer and nothing else.

Exit codes: 0 clean, 1 problems found, 2 could not run (bad settings, missing
catalog, old Python).
"""
import argparse
import os
import re
import sys

if sys.version_info < (3, 11):
    sys.stderr.write("check.py needs Python 3.11 or newer (it reads check.toml with tomllib)\n")
    sys.exit(2)

import tomllib  # noqa: E402  (after the version gate on purpose)

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_ROOT = os.path.dirname(HERE)

STATUS_WORD = re.compile(r"(^|-)(candidate|draft|wip|new|old|temp|deprecated)(-|$)")
ANCHOR_HEADING = re.compile(r"^## ([a-z0-9][a-z0-9-]*)\s*$")
ANY_HEADING = re.compile(r"^#{1,6} ")
LINK_HOST = re.compile(r"https?://([^/\s)>`'\",;:]+)")
UNIT_ROW = re.compile(r"^\|\s*\[[^\]]+\]\(([^)]+)/README\.md\)")
SECRETS = [
    (re.compile(r"op://"), "secret-manager reference; keep it in your own environment file, never here"),
    (re.compile(r"(?i)\b(bearer|token|password|secret|apikey|api_key)\s*[:=]\s*['\"]?[A-Za-z0-9+/=_-]{20,}"), "possible secret value"),
    (re.compile(r"\b(ghp|gho|ghs|github_pat)_[A-Za-z0-9_]{20,}"), "GitHub token"),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "AWS access key"),
    (re.compile(r"\bxox[abpr]-[A-Za-z0-9-]{10,}"), "Slack token"),
    (re.compile(r"(/Users/|/home/|[A-Za-z]:\\Users\\)(?![<$])[^\s)`'\"]+"), "personal path; keep paths in your own settings"),
]
NAMED_PERSON = re.compile(
    r"(?:[Cc]onfirmed by|[Rr]eviewed by|[Aa]ssigned to|[Rr]equested by|[Mm]aintained by|[Oo]wned by|[Aa]sk|[Cc]ontact)"
    r"\s+[A-Z][a-z]+ [A-Z][a-z]+\b"
)
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv"}


def load_settings(root):
    path = os.path.join(root, "scripts", "check.toml")
    if not os.path.isfile(path):
        raise SystemExit(_env_error("no scripts/check.toml in %s" % root))
    with open(path, "rb") as f:
        try:
            raw = tomllib.load(f)
        except tomllib.TOMLDecodeError as e:
            raise SystemExit(_env_error("scripts/check.toml: %s" % e))
    settings = {
        "prefix": raw.get("prefix", ""),
        "systems_dir": raw.get("systems_dir", "systems"),
        "units_dir": raw.get("units_dir", "units"),
        "shared_dir": raw.get("shared_dir", "shared"),
        "readme_words": raw.get("readme_words", 400),
        "catalog": raw.get("catalog", ""),
        "doc_hosts": set(raw.get("doc_hosts", [])),
        "ignore": set(raw.get("ignore", [])),
    }
    if not re.fullmatch(r"[a-z0-9]+", settings["prefix"] or ""):
        raise SystemExit(_env_error("scripts/check.toml: prefix must be lowercase letters and digits"))
    if not isinstance(settings["readme_words"], int) or settings["readme_words"] < 1:
        raise SystemExit(_env_error("scripts/check.toml: readme_words must be a positive whole number"))
    return settings


def _env_error(message):
    sys.stderr.write("check: %s\n" % message)
    return 2


def markdown_files(root, ignore):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for name in sorted(filenames):
            if not name.endswith(".md"):
                continue
            path = os.path.join(dirpath, name)
            if os.path.relpath(path, root).replace(os.sep, "/") in ignore:
                continue
            yield path


def read_lines(path):
    with open(path, encoding="utf-8") as f:
        return f.read().splitlines()


def system_files(folder):
    if not os.path.isdir(folder):
        return []
    return sorted(n for n in os.listdir(folder) if n.endswith(".md") and n != "README.md")


def anchors(lines):
    """Each `## id` block: id, its first line number, and its body lines."""
    found = []
    current = None
    for n, line in enumerate(lines, 1):
        m = ANCHOR_HEADING.match(line)
        if m:
            current = {"id": m.group(1), "line": n, "body": []}
            found.append(current)
        elif ANY_HEADING.match(line):
            current = None
        elif current is not None:
            current["body"].append(line)
    for a in found:
        while a["body"] and not a["body"][-1].strip():
            a["body"].pop()
    return found


def field(body, name):
    prefix = "- %s:" % name
    for line in body:
        if line.startswith(prefix):
            return line[len(prefix):].strip()
    return None


class Catalog:
    """System pages and the hosts they admit."""

    def __init__(self, root, settings):
        self.root = root
        self.dir = os.path.join(root, settings["systems_dir"])
        self.pages = {os.path.splitext(n)[0] for n in system_files(self.dir)}
        self.hosts = set()
        for page in self.pages:
            for line in read_lines(os.path.join(self.dir, page + ".md")):
                for key in ("- Base URL:", "- Other hosts:"):
                    if line.startswith(key):
                        value = line[len(key):]
                        self.hosts.update(LINK_HOST.findall(value))
                        if key == "- Other hosts:":
                            self.hosts.update(h.strip() for h in value.split(",") if h.strip() and "://" not in h)


def check(root, catalog_path=None):
    root = os.path.abspath(root)
    settings = load_settings(root)
    problems = []

    def problem(path, line, message):
        problems.append("%s:%d: %s" % (os.path.relpath(path, root), line, message))

    prefix = settings["prefix"]
    name_re = re.compile(r"^%s-[a-z0-9]+(-[a-z0-9]+)*$" % re.escape(prefix))
    units_dir = os.path.join(root, settings["units_dir"])
    shared_dir = os.path.join(root, settings["shared_dir"])
    has_units = os.path.isdir(units_dir) or os.path.isdir(shared_dir)

    # Which catalog: this checkout's systems/ folder, or a sibling checkout.
    catalogs = []
    local = Catalog(root, settings)
    if local.pages:
        catalogs.append(local)
    if settings["catalog"] or catalog_path:
        path = catalog_path or os.path.join(os.path.dirname(root), settings["catalog"])
        if not os.path.isdir(os.path.join(path, settings["systems_dir"])):
            sys.stderr.write(
                "check: catalog %s not found. Pass --catalog <path>. Not checked: catalog pages for view files, "
                "anchor hosts.\n" % (catalog_path or settings["catalog"]))
            return None, 2
        catalogs.append(Catalog(path, load_settings(path) if os.path.isfile(
            os.path.join(path, "scripts", "check.toml")) else settings))
    pages = set().union(*(c.pages for c in catalogs)) if catalogs else set()
    catalog_hosts = set().union(*(c.hosts for c in catalogs)) if catalogs else set()
    allowed_hosts = catalog_hosts | settings["doc_hosts"]
    if has_units and not catalogs:
        problem(root, 1, "this checkout has views but no catalog: add %s/ pages or set catalog in scripts/check.toml"
                % settings["systems_dir"])

    # 1. System pages.
    for name in system_files(local.dir):
        path = os.path.join(local.dir, name)
        page = os.path.splitext(name)[0]
        lines = read_lines(path)
        if not name_re.match(page) or STATUS_WORD.search(page[len(prefix) + 1:]):
            problem(path, 1, "name the page %s-<system>, lowercase, with no status word such as new or draft" % prefix)
        if not any(line.startswith("- Base URL:") for line in lines):
            problem(path, 1, "a system page needs at least one '- Base URL: https://...' line")
        sections = [(n, line) for n, line in enumerate(lines, 1) if line.startswith("## ")]
        for i, (n, heading) in enumerate(sections):
            end = sections[i + 1][0] if i + 1 < len(sections) else len(lines) + 1
            body = lines[n:end - 1]
            if any(b.startswith("- Base URL:") for b in body) and not any(b.startswith("- Auth:") for b in body):
                problem(path, n, "interface '%s' needs a '- Auth:' line naming its sign-in method" % heading[3:])
        for n, line in enumerate(lines, 1):
            for host in LINK_HOST.findall(line):
                if host not in allowed_hosts:
                    problem(path, n, "link to unknown host %s; add it to a page's Base URL or Other hosts line, "
                                     "or to doc_hosts in scripts/check.toml" % host)

    # 2. Unit and shared files.
    unit_names = sorted(d for d in os.listdir(units_dir)
                        if os.path.isdir(os.path.join(units_dir, d))) if os.path.isdir(units_dir) else []
    blocks = {}  # (unit, file) -> {anchor id: (path, line, body)}
    folders = [(u, os.path.join(units_dir, u)) for u in unit_names]
    if os.path.isdir(shared_dir):
        folders.append((None, shared_dir))
    for unit, folder in folders:
        readme = os.path.join(folder, "README.md")
        if unit is not None:
            if not os.path.isfile(readme):
                problem(folder, 1, "unit %s needs a README.md" % unit)
            else:
                words = len(" ".join(read_lines(readme)).split())
                if words > settings["readme_words"]:
                    problem(readme, 1, "%d words; keep a unit README to %d by moving detail to its system files"
                            % (words, settings["readme_words"]))
                for n, line in enumerate(read_lines(readme), 1):
                    for host in LINK_HOST.findall(line):
                        if host not in allowed_hosts:
                            problem(readme, n, "link to unknown host %s" % host)
        for name in system_files(folder):
            path = os.path.join(folder, name)
            page = os.path.splitext(name)[0]
            lines = read_lines(path)
            if not name_re.match(page):
                problem(path, 1, "name the file after a catalog page: %s-<system>.md" % prefix)
            elif catalogs and page not in pages:
                problem(path, 1, "no catalog page %s.md for this file's system" % page)
            seen = {}
            for a in anchors(lines):
                if a["id"] in seen:
                    problem(path, a["line"], "anchor id %s appears twice in this file" % a["id"])
                seen[a["id"]] = a
                url = field(a["body"], "URL")
                if not url or not url.startswith("https://") or field(a["body"], "Purpose") is None:
                    problem(path, a["line"], "anchor %s needs a '- URL: https://...' line and a '- Purpose: ...' line"
                            % a["id"])
                if field(a["body"], "Last checked") is not None:
                    problem(path, a["line"], "drop the Last checked line; version control records when it changed")
                if unit is None and field(a["body"], "Shared by") is not None:
                    problem(path, a["line"], "anchors in %s/ apply to every unit; drop the Shared by line"
                            % settings["shared_dir"])
            blocks[(unit, name)] = {k: (path, v["line"], v["body"]) for k, v in seen.items()}
            for n, line in enumerate(lines, 1):
                for host in LINK_HOST.findall(line):
                    if host not in catalog_hosts:
                        kind = "a documentation host" if host in settings["doc_hosts"] else "unknown"
                        problem(path, n, "anchors may link only to hosts a catalog page names; %s is %s"
                                % (host, kind))

    # 3. Shared anchors are complete and identical.
    for (unit, name), found in sorted(blocks.items(), key=lambda kv: (kv[0][0] or "", kv[0][1])):
        if unit is None:
            continue
        for anchor_id, (path, line, body) in sorted(found.items()):
            shared = field(body, "Shared by")
            if shared is None:
                continue
            listed = [s.strip() for s in shared.split(",") if s.strip()]
            if unit not in listed:
                problem(path, line, "anchor %s is shared but does not list %s" % (anchor_id, unit))
            for other in listed:
                if other == unit:
                    continue
                if other not in unit_names:
                    problem(path, line, "anchor %s lists unknown unit %s" % (anchor_id, other))
                    continue
                twin = blocks.get((other, name), {}).get(anchor_id)
                if twin is None or twin[2] != body:
                    problem(path, line, "anchor %s must be the same in %s/%s/%s"
                            % (anchor_id, settings["units_dir"], other, name))

    # 4. The units table in AGENTS.md matches the unit folders.
    agents = os.path.join(root, "AGENTS.md")
    if unit_names and os.path.isfile(agents):
        rows = set()
        for line in read_lines(agents):
            m = UNIT_ROW.match(line)
            if m and m.group(1).startswith(settings["units_dir"] + "/"):
                rows.add(m.group(1)[len(settings["units_dir"]) + 1:])
        for name in sorted(set(unit_names) ^ rows):
            problem(agents, 1, "unit %s must have both a folder and a row in the units table" % name)
    elif unit_names:
        problem(root, 1, "a view needs an AGENTS.md with a units table")

    # 5. Nothing secret, personal or named, anywhere in the checkout's Markdown.
    for path in markdown_files(root, settings["ignore"]):
        for n, line in enumerate(read_lines(path), 1):
            for pattern, label in SECRETS:
                if pattern.search(line):
                    problem(path, n, label)
            if NAMED_PERSON.search(line):
                problem(path, n, "names a person; write the role instead")

    return problems, (1 if problems else 0)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check a Context Fabric catalog or view. Changes nothing.")
    parser.add_argument("--root", default=DEFAULT_ROOT, help="checkout to check (default: the one holding this script)")
    parser.add_argument("--catalog", help="path to a sibling catalog checkout, when this view's catalog lives elsewhere")
    args = parser.parse_args(argv)
    problems, code = check(args.root, args.catalog)
    if problems is None:
        return code
    for p in problems:
        print(p)
    if problems:
        print("\n%d problem(s). Fix them, or ask for help in your pull request." % len(problems))
    else:
        print("check: ok")
    return code


if __name__ == "__main__":
    sys.exit(main())
