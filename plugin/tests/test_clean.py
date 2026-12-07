"""Cleanliness tests for the product.

- No employer-specific or personal facts in plugin/, docs/MANUAL.md, docs/TRUST-SHEET.md.
- Template placeholders use only the allowed names.
- Every template placeholder is explained in plugin/skills/setup/SKILL.md (if it exists).

Run from the product root:
    python3 -m unittest discover -s plugin/tests
"""
import os
import re
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
PLUGIN_ROOT = os.path.dirname(HERE)
PRODUCT_ROOT = os.path.dirname(PLUGIN_ROOT)
THIS_FILE = os.path.abspath(__file__)

# Words are stored in pieces so this file does not trip its own scan.
BLOCKLIST = [
    "re" + "biz", "sar" + "wath", "az" + "iz", "bis" + "mi", "key" + "stone",
    "erp" + "hub", "oxi" + "liry", "yellow" + "lite", "cleve" + "land",
    "base" + "camp", "fat" + "hom",
]

ALLOWED_PLACEHOLDERS = {
    "OWNER_NAME", "FORM_OF_ADDRESS", "ROLE", "TIMEZONE", "DAY_START",
    "MAIL_ACCOUNT", "CALENDAR_ACCOUNT", "FILES_ACCOUNT", "TASK_TOOL",
    "STYLE_NOTES", "BRIEF_TIME", "CLOSE_TIME", "REVIEW_DAY", "COMPANY_CONTACT",
    "TOP_PRIORITIES", "WORKSPACE_PATH", "SETUP_DATE", "SUPPORT_CONTACT",
    "PEOPLE_ROWS", "VOICE_NOTES", "TIME_WASTERS", "NEVER_WITHOUT_ME",
    "KEY_PEOPLE_COUNT",
}

PLACEHOLDER_RE = re.compile(r"\{\{\s*([^{}\s]+)\s*\}\}")
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+\-]+@([A-Za-z0-9\-]+(?:\.[A-Za-z0-9\-]+)*\.[A-Za-z]{2,})")
SKIP_DIRS = {"__pycache__", ".git", "node_modules"}
SKIP_SUFFIXES = (".pyc", ".pyo", ".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip")


def read_text(path):
    with open(path, "rb") as handle:
        data = handle.read()
    return data.decode("utf-8", "replace")


def files_to_scan():
    found = []
    for base, dirs, names in os.walk(PLUGIN_ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in names:
            path = os.path.join(base, name)
            if name.endswith(SKIP_SUFFIXES):
                continue
            if os.path.abspath(path) == THIS_FILE:
                continue
            found.append(path)
    for rel in ("docs/MANUAL.md", "docs/TRUST-SHEET.md"):
        path = os.path.join(PRODUCT_ROOT, rel)
        if os.path.isfile(path):
            found.append(path)
    return sorted(found)


def template_files():
    found = []
    for base, dirs, names in os.walk(os.path.join(PLUGIN_ROOT, "templates")):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in names:
            if name.endswith(".tmpl"):
                found.append(os.path.join(base, name))
    return sorted(found)


class TestClean(unittest.TestCase):
    def test_there_are_files_to_scan(self):
        self.assertTrue(files_to_scan())

    def test_no_blocked_words(self):
        problems = []
        for path in files_to_scan():
            text = read_text(path).lower()
            for word in BLOCKLIST:
                if word in text:
                    problems.append("%s contains '%s'" % (os.path.relpath(path, PRODUCT_ROOT), word))
        self.assertEqual(problems, [], "\n".join(problems))

    def test_no_real_email_addresses(self):
        problems = []
        for path in files_to_scan():
            for match in EMAIL_RE.finditer(read_text(path)):
                domain = match.group(1).lower()
                if domain != "example.com":
                    problems.append("%s has address %s" % (os.path.relpath(path, PRODUCT_ROOT), match.group(0)))
        self.assertEqual(problems, [], "\n".join(problems))

    def test_templates_exist(self):
        self.assertTrue(template_files(), "no templates found")

    def test_template_placeholders_are_allowed(self):
        problems = []
        for path in template_files():
            for name in PLACEHOLDER_RE.findall(read_text(path)):
                if name not in ALLOWED_PLACEHOLDERS:
                    problems.append("%s uses unknown placeholder {{%s}}" % (os.path.relpath(path, PRODUCT_ROOT), name))
        self.assertEqual(problems, [], "\n".join(problems))

    def test_every_placeholder_is_in_setup_skill(self):
        setup = os.path.join(PLUGIN_ROOT, "skills", "setup", "SKILL.md")
        if not os.path.isfile(setup):
            self.skipTest("plugin/skills/setup/SKILL.md does not exist yet")
        text = read_text(setup)
        used = set()
        for path in template_files():
            used.update(PLACEHOLDER_RE.findall(read_text(path)))
        missing = sorted(name for name in used if name not in text)
        self.assertEqual(missing, [], "setup SKILL.md does not mention: %s" % ", ".join(missing))


if __name__ == "__main__":
    unittest.main()
