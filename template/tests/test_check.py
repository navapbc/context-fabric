"""Tests for scripts/check.py. Run: python3 -m unittest discover -s tests"""
import contextlib
import io
import os
import shutil
import sys
import tempfile
import textwrap
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "scripts"))
import check  # noqa: E402

SETTINGS = """\
prefix = "acme"
doc_hosts = ["docs.vendor.invalid"]
"""
WIKI = """\
# How to connect to the wiki

## Web
- Base URL: https://wiki.acme.invalid/
- Auth: single sign-on
- Request access: ask the service desk.
"""
TRACKER = """\
# How to connect to the tracker

## Web
- Base URL: https://tracker.acme.invalid/
- Auth: single sign-on
- Other hosts: api.tracker.acme.invalid
"""
AGENTS = """\
# Working with this view

| Unit | Also called |
|---|---|
| [alpha](units/alpha/README.md) | A |
| [beta](units/beta/README.md) | B |
"""
SHARED_ANCHOR = """\
## team-space
- URL: https://wiki.acme.invalid/spaces/team
- Purpose: Shared team space.
- Shared by: alpha, beta
"""


def write(root, rel, text):
    path = os.path.join(root, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(textwrap.dedent(text))


def checkout(root, catalog=True, view=True):
    write(root, "scripts/check.toml", SETTINGS)
    if catalog:
        write(root, "systems/acme-wiki.md", WIKI)
        write(root, "systems/acme-tracker.md", TRACKER)
    if view:
        write(root, "AGENTS.md", AGENTS)
        for unit in ("alpha", "beta"):
            write(root, "units/%s/README.md" % unit, "# %s\n\nWhat it is.\n" % unit)
            write(root, "units/%s/acme-wiki.md" % unit, "# %s wiki links\n\n%s" % (unit, SHARED_ANCHOR))
        write(root, "shared/acme-tracker.md", """\
            # Tracker links for every unit

            ## board
            - URL: https://tracker.acme.invalid/board/1
            - Purpose: The team board.
            """)


class CheckTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="cf check ")
        self.root = os.path.join(self.tmp, "acme-context")
        checkout(self.root)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def run_check(self, root=None, catalog=None):
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            problems, code = check.check(root or self.root, catalog)
        return problems, code, err.getvalue()

    def assertProblem(self, fragment, root=None, catalog=None):
        problems, code, _ = self.run_check(root, catalog)
        self.assertEqual(code, 1, problems)
        self.assertTrue(any(fragment in p for p in problems), problems)

    def test_clean_checkout_passes(self):
        problems, code, _ = self.run_check()
        self.assertEqual((problems, code), ([], 0))

    def test_main_prints_ok_and_exits_zero(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(check.main(["--root", self.root]), 0)
        self.assertIn("check: ok", out.getvalue())

    def test_never_writes(self):
        before = {p: os.path.getmtime(p) for p in self._files()}
        self.run_check()
        self.assertEqual(before, {p: os.path.getmtime(p) for p in self._files()})

    def _files(self):
        for d, _, names in os.walk(self.root):
            for n in names:
                yield os.path.join(d, n)

    # System pages
    def test_page_name_with_status_word(self):
        write(self.root, "systems/acme-wiki-new.md", WIKI)
        self.assertProblem("no status word")

    def test_page_name_with_wrong_prefix(self):
        write(self.root, "systems/other-wiki.md", WIKI)
        self.assertProblem("name the page acme-<system>")

    def test_page_without_base_url(self):
        write(self.root, "systems/acme-chat.md", "# Chat\n\n## Web\n- Auth: single sign-on\n")
        self.assertProblem("Base URL")

    def test_interface_without_auth(self):
        write(self.root, "systems/acme-chat.md", "# Chat\n\n## Web\n- Base URL: https://chat.acme.invalid/\n")
        self.assertProblem("needs a '- Auth:' line")

    def test_page_links_unknown_host(self):
        write(self.root, "systems/acme-chat.md",
              "# Chat\n\n## Web\n- Base URL: https://chat.acme.invalid/\n- Auth: sso\n- Help: https://elsewhere.invalid/x\n")
        self.assertProblem("unknown host elsewhere.invalid")

    def test_page_may_link_doc_host(self):
        write(self.root, "systems/acme-chat.md",
              "# Chat\n\n## Web\n- Base URL: https://chat.acme.invalid/\n- Auth: sso\n- Help: https://docs.vendor.invalid/x\n")
        self.assertEqual(self.run_check()[1], 0)

    # Anchors
    def test_anchor_without_purpose(self):
        write(self.root, "shared/acme-tracker.md", "# T\n\n## board\n- URL: https://tracker.acme.invalid/b\n")
        self.assertProblem("anchor board needs")

    def test_anchor_with_last_checked(self):
        write(self.root, "shared/acme-tracker.md",
              "# T\n\n## board\n- URL: https://tracker.acme.invalid/b\n- Purpose: x\n- Last checked: 2026-01-01\n")
        self.assertProblem("drop the Last checked line")

    def test_duplicate_anchor_id(self):
        write(self.root, "shared/acme-tracker.md",
              "# T\n\n## board\n- URL: https://tracker.acme.invalid/b\n- Purpose: x\n\n"
              "## board\n- URL: https://tracker.acme.invalid/c\n- Purpose: y\n")
        self.assertProblem("appears twice")

    def test_anchor_other_hosts_allowed(self):
        write(self.root, "shared/acme-tracker.md",
              "# T\n\n## api\n- URL: https://api.tracker.acme.invalid/v1\n- Purpose: x\n")
        self.assertEqual(self.run_check()[1], 0)

    def test_anchor_to_doc_host_refused(self):
        write(self.root, "shared/acme-tracker.md",
              "# T\n\n## help\n- URL: https://docs.vendor.invalid/a\n- Purpose: x\n")
        self.assertProblem("is a documentation host")

    def test_anchor_to_unknown_host_refused(self):
        write(self.root, "shared/acme-tracker.md",
              "# T\n\n## x\n- URL: https://drive.personal.invalid/a\n- Purpose: x\n")
        self.assertProblem("drive.personal.invalid is unknown")

    def test_shared_folder_rejects_shared_by(self):
        write(self.root, "shared/acme-tracker.md",
              "# T\n\n## board\n- URL: https://tracker.acme.invalid/b\n- Purpose: x\n- Shared by: alpha\n")
        self.assertProblem("apply to every unit")

    # Views over the catalog
    def test_view_file_without_catalog_page(self):
        write(self.root, "units/alpha/acme-dashboards.md", "# D\n")
        self.assertProblem("no catalog page acme-dashboards.md")

    def test_unit_without_readme(self):
        os.remove(os.path.join(self.root, "units/alpha/README.md"))
        self.assertProblem("needs a README.md")

    def test_long_unit_readme(self):
        write(self.root, "units/alpha/README.md", "# alpha\n\n" + "word " * 401)
        self.assertProblem("403 words")

    def test_view_without_any_catalog(self):
        shutil.rmtree(os.path.join(self.root, "systems"))
        self.assertProblem("has views but no catalog")

    # Shared anchors
    def test_shared_copies_drift(self):
        write(self.root, "units/beta/acme-wiki.md", "# b\n\n" + SHARED_ANCHOR.replace("Shared team", "Team"))
        self.assertProblem("must be the same in units/")

    def test_shared_copy_missing(self):
        write(self.root, "units/beta/acme-wiki.md", "# b\n")
        self.assertProblem("must be the same in units/beta/acme-wiki.md")

    def test_shared_by_omits_own_unit(self):
        text = SHARED_ANCHOR.replace("alpha, beta", "beta")
        write(self.root, "units/alpha/acme-wiki.md", "# a\n\n" + text)
        self.assertProblem("does not list alpha")

    def test_shared_by_unknown_unit(self):
        text = SHARED_ANCHOR.replace("alpha, beta", "alpha, beta, gamma")
        for unit in ("alpha", "beta"):
            write(self.root, "units/%s/acme-wiki.md" % unit, "# u\n\n" + text)
        self.assertProblem("unknown unit gamma")

    # AGENTS.md
    def test_unit_missing_from_table(self):
        write(self.root, "units/gamma/README.md", "# gamma\n")
        self.assertProblem("unit gamma must have both")

    def test_table_row_without_folder(self):
        shutil.rmtree(os.path.join(self.root, "units/beta"))
        write(self.root, "units/alpha/acme-wiki.md", "# a\n")
        self.assertProblem("unit beta must have both")

    # Privacy
    def test_secret_reference(self):
        write(self.root, "units/alpha/README.md", "# a\n\nUse op" + "://vault/item/field.\n")
        self.assertProblem("secret-manager reference")

    def test_personal_path(self):
        write(self.root, "units/alpha/README.md", "# a\n\nSee /Us" + "ers/someone/notes.\n")
        self.assertProblem("personal path")

    def test_placeholder_path_allowed(self):
        write(self.root, "units/alpha/README.md", "# a\n\nKeep it at /Us" + "ers/<you>/x.\n")
        self.assertEqual(self.run_check()[1], 0)

    def test_token(self):
        write(self.root, "units/alpha/README.md", "# a\n\ntoken = " + "A" * 24 + "\n")
        self.assertProblem("possible secret value")

    def test_named_person(self):
        write(self.root, "units/alpha/README.md", "# a\n\nAsk Pat Example for access.\n")
        self.assertProblem("names a person")

    def test_ignore_setting(self):
        write(self.root, "notes.md", "Ask Pat Example.\n")
        with open(os.path.join(self.root, "scripts/check.toml"), "a") as f:
            f.write('ignore = ["notes.md"]\n')
        self.assertEqual(self.run_check()[1], 0)

    # Cross-checkout
    def _split(self):
        catalog = os.path.join(self.tmp, "acme-systems")
        view = os.path.join(self.tmp, "acme-views")
        checkout(catalog, catalog=True, view=False)
        checkout(view, catalog=False, view=True)
        return catalog, view

    def test_sibling_catalog_found_by_setting(self):
        _, view = self._split()
        with open(os.path.join(view, "scripts/check.toml"), "a") as f:
            f.write('catalog = "acme-systems"\n')
        problems, code, _ = self.run_check(view)
        self.assertEqual((problems, code), ([], 0))

    def test_sibling_catalog_by_flag(self):
        catalog, view = self._split()
        problems, code, _ = self.run_check(view, catalog)
        self.assertEqual((problems, code), ([], 0))

    def test_cross_checkout_rules_apply(self):
        catalog, view = self._split()
        write(view, "units/alpha/acme-dashboards.md", "# D\n")
        self.assertProblem("no catalog page acme-dashboards.md", view, catalog)

    def test_catalog_absent_is_not_a_pass(self):
        _, view = self._split()
        with open(os.path.join(view, "scripts/check.toml"), "a") as f:
            f.write('catalog = "missing-systems"\n')
        problems, code, err = self.run_check(view)
        self.assertIsNone(problems)
        self.assertEqual(code, 2)
        self.assertIn("Not checked: catalog pages for view files, anchor hosts", err)

    # Settings
    def test_bad_prefix_setting(self):
        write(self.root, "scripts/check.toml", 'prefix = "Acme Co"\n')
        with self.assertRaises(SystemExit) as raised, contextlib.redirect_stderr(io.StringIO()):
            check.check(self.root)
        self.assertEqual(raised.exception.code, 2)

    def test_missing_settings(self):
        os.remove(os.path.join(self.root, "scripts/check.toml"))
        with self.assertRaises(SystemExit) as raised, contextlib.redirect_stderr(io.StringIO()):
            check.check(self.root)
        self.assertEqual(raised.exception.code, 2)


class StandardLibraryOnlyTest(unittest.TestCase):
    def test_imports_are_standard_library(self):
        with open(check.__file__, encoding="utf-8") as f:
            source = f.read()
        imported = set()
        for line in source.splitlines():
            parts = line.split()
            if parts[:1] == ["import"]:
                imported.add(parts[1].split(".")[0])
            elif parts[:1] == ["from"]:
                imported.add(parts[1].split(".")[0])
        self.assertTrue(imported <= set(sys.stdlib_module_names), imported - set(sys.stdlib_module_names))


if __name__ == "__main__":
    unittest.main()
