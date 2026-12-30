#!/usr/bin/env python3
"""Check that the skill is packaged consistently before a release.

Run from anywhere: python scripts/validate_package.py
Checks the SKILL.md frontmatter (standard fields only), that the version is the
same in SKILL.md, .claude-plugin/plugin.json, .cursor-plugin/plugin.json and the
latest CHANGELOG.md entry, that the marketplace points at the plugin, that
SKILL.md stays under 250 lines, and that the scripts compile.
"""

import json
import os
import py_compile
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALLOWED_FRONTMATTER = {"name", "description", "license", "metadata", "compatibility", "allowed-tools"}
MAX_SKILL_LINES = 250


def read(path):
    with open(os.path.join(ROOT, path), "r", encoding="utf-8") as handle:
        return handle.read()


def frontmatter(text):
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        return None, {}
    block = match.group(1)
    keys = re.findall(r"^([A-Za-z][\w-]*):", block, re.M)
    return block, {"keys": keys}


def main():
    errors = []
    skill = read("SKILL.md")
    block, info = frontmatter(skill)
    if block is None:
        errors.append("SKILL.md has no frontmatter")
        block = ""
    extra = set(info.get("keys", [])) - ALLOWED_FRONTMATTER
    if extra:
        errors.append("SKILL.md frontmatter has non-standard keys: %s" % ", ".join(sorted(extra)))
    name = re.search(r"^name:\s*(\S+)", block, re.M)
    if not name or name.group(1) != os.path.basename(ROOT):
        errors.append("SKILL.md name must equal the folder name (%s)" % os.path.basename(ROOT))
    description = re.search(r"^description:\s*(.+)", block, re.M)
    if not description or len(description.group(1)) > 1024 or "Use when" not in description.group(1):
        errors.append("SKILL.md description must be under 1024 characters and contain 'Use when'")
    skill_version = re.search(r'^\s+version:\s*"([^"]+)"', block, re.M)
    if not skill_version:
        errors.append("SKILL.md metadata.version missing or not quoted")
    lines = skill.count("\n") + 1
    if lines > MAX_SKILL_LINES:
        errors.append("SKILL.md has %d lines, limit is %d" % (lines, MAX_SKILL_LINES))

    versions = {"SKILL.md": skill_version.group(1) if skill_version else None}
    for path in (".claude-plugin/plugin.json", ".cursor-plugin/plugin.json"):
        try:
            data = json.loads(read(path))
        except (OSError, json.JSONDecodeError) as error:
            errors.append("%s: %s" % (path, error))
            continue
        versions[path] = data.get("version")
        if data.get("name") != os.path.basename(ROOT):
            errors.append("%s: name must be %s" % (path, os.path.basename(ROOT)))
        if path.startswith(".claude") and data.get("skills") != ["./"]:
            errors.append("%s: skills must be [\"./\"]" % path)
    try:
        marketplace = json.loads(read(".claude-plugin/marketplace.json"))
        plugins = marketplace.get("plugins") or []
        if not plugins or plugins[0].get("source") != "./" or plugins[0].get("name") != os.path.basename(ROOT):
            errors.append("marketplace.json must list the plugin with source \"./\"")
    except (OSError, json.JSONDecodeError) as error:
        errors.append("marketplace.json: %s" % error)

    changelog = read("CHANGELOG.md")
    latest = re.search(r"^## \[(\d+\.\d+\.\d+)\] - \d{4}-\d{2}-\d{2}", changelog, re.M)
    versions["CHANGELOG.md"] = latest.group(1) if latest else None
    if len({v for v in versions.values()}) != 1 or None in versions.values():
        errors.append("version mismatch: %s" % ", ".join("%s=%s" % item for item in versions.items()))

    for path in ("README.md", "LICENSE", "SECURITY.md", ".gitignore", "references/ledger-schema.md"):
        if not os.path.exists(os.path.join(ROOT, path)):
            errors.append("missing %s" % path)
    for name in ("scan_docs.py", "build_panel.py"):
        try:
            py_compile.compile(os.path.join(ROOT, "scripts", name), doraise=True)
        except py_compile.PyCompileError as error:
            errors.append("scripts/%s does not compile: %s" % (name, error))

    for error in errors:
        sys.stderr.write("error: %s\n" % error)
    if errors:
        return 1
    sys.stdout.write("ok: version %s, SKILL.md %d lines\n" % (versions["SKILL.md"], lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
