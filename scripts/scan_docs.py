#!/usr/bin/env python3
"""Inventory every Markdown file of a project so an agent can read them in order.

Usage:
    python scan_docs.py <project-root> [--out inventory.json] [--outline]
                        [--exclude name ...] [--include-hidden]

Writes a JSON inventory (path, size, headings with line numbers, version-like
strings and dates seen) and prints a short summary. With --outline it prints
every file with its heading tree, which is the fastest way to split the reading
between several agents. Never writes inside the scanned project unless --out
points there. Python 3.8+, standard library only, works on Windows.
"""

import argparse
import json
import os
import re
import sys
from datetime import datetime, timezone

DEFAULT_EXCLUDES = {
    "node_modules", ".git", ".hg", ".svn", "build", "dist", "out", "coverage",
    ".next", ".nuxt", ".expo", ".gradle", "Pods", "vendor", "__pycache__",
    ".venv", "venv", "env", ".tox", ".mypy_cache", ".pytest_cache", "target",
    ".idea", ".vscode", "site-packages", ".claude", ".agents", ".cursor",
}

HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
VERSION_RE = re.compile(r"\b(?:v(?:ersion)?\s*)?(\d+\.\d+\.\d+(?:\s*\(\d+\))?)\b", re.IGNORECASE)
DATE_RES = [
    re.compile(r"\b(\d{4}-\d{2}-\d{2})\b"),
    re.compile(r"\b(\d{1,2}[-/]\d{1,2}[-/]\d{4})\b"),
    re.compile(
        r"\b(\d{1,2}[-\s](?:ene|feb|mar|abr|may|jun|jul|ago|sep|oct|nov|dic|jan|apr|aug|dec)"
        r"[a-z]*\.?[-\s]?\d{2,4})\b",
        re.IGNORECASE,
    ),
]


def is_hidden(name):
    return name.startswith(".") and name not in (".", "..")


def read_text(path):
    with open(path, "rb") as handle:
        raw = handle.read()
    for encoding in ("utf-8-sig", "utf-8", "cp1252", "latin-1"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace")


def scan_file(path, rel_path):
    text = read_text(path)
    lines = text.splitlines()
    headings = []
    in_fence = False
    versions = {}
    dates = 0
    for number, line in enumerate(lines, start=1):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = HEADING_RE.match(line)
        if match:
            headings.append({"level": len(match.group(1)), "text": match.group(2).strip(), "line": number})
        for found in VERSION_RE.findall(line):
            key = re.sub(r"\s+", " ", found).strip()
            versions[key] = versions.get(key, 0) + 1
        for date_re in DATE_RES:
            dates += len(date_re.findall(line))
    title = next((h["text"] for h in headings if h["level"] == 1), None)
    stat = os.stat(path)
    return {
        "path": rel_path,
        "title": title,
        "bytes": stat.st_size,
        "lines": len(lines),
        "modified": datetime.fromtimestamp(stat.st_mtime, tz=timezone.utc).strftime("%Y-%m-%d"),
        "headings": headings,
        "versions_seen": sorted(versions, key=lambda key: -versions[key])[:12],
        "dates_seen": dates,
    }


def walk(root, excludes, include_hidden):
    for current, dirs, files in os.walk(root):
        dirs[:] = sorted(
            d for d in dirs
            if d not in excludes and (include_hidden or not is_hidden(d))
        )
        for name in sorted(files):
            if not name.lower().endswith((".md", ".mdx", ".markdown")):
                continue
            if not include_hidden and is_hidden(name):
                continue
            full = os.path.join(current, name)
            yield full, os.path.relpath(full, root).replace(os.sep, "/")


def group_by_folder(files):
    groups = {}
    for entry in files:
        folder = os.path.dirname(entry["path"]) or "."
        groups.setdefault(folder, []).append(entry)
    return groups


def print_summary(inventory, stream):
    files = inventory["files"]
    stream.write(
        "md-ledger scan: %d Markdown files, %d lines, under %s\n"
        % (len(files), inventory["totals"]["lines"], inventory["root"])
    )
    for folder, entries in sorted(group_by_folder(files).items()):
        total = sum(e["lines"] for e in entries)
        stream.write("  %-40s %3d files %6d lines\n" % (folder, len(entries), total))
    if inventory["totals"]["skipped_dirs"]:
        stream.write("  skipped folders: %s\n" % ", ".join(sorted(inventory["totals"]["skipped_dirs"])))


def print_outline(inventory, stream):
    for entry in inventory["files"]:
        stream.write("\n%s  (%d lines, modified %s)\n" % (entry["path"], entry["lines"], entry["modified"]))
        for heading in entry["headings"]:
            indent = "  " * (heading["level"] - 1)
            stream.write("  %sL%d %s\n" % (indent, heading["line"], heading["text"]))
        if entry["versions_seen"]:
            stream.write("  versions seen: %s\n" % ", ".join(entry["versions_seen"][:6]))


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("root", help="project folder to scan")
    parser.add_argument("--out", help="where to write the JSON inventory (default: stdout only summary)")
    parser.add_argument("--outline", action="store_true", help="print every file with its heading tree")
    parser.add_argument("--exclude", nargs="*", default=[], help="extra folder names to skip")
    parser.add_argument("--include-hidden", action="store_true", help="also scan dot-folders and dot-files")
    args = parser.parse_args(argv)

    root = os.path.abspath(args.root)
    if not os.path.isdir(root):
        parser.error("not a folder: %s" % root)
    excludes = DEFAULT_EXCLUDES | set(args.exclude)

    files = []
    skipped = set()
    for current, dirs, _ in os.walk(root):
        for d in dirs:
            if d in excludes:
                skipped.add(d)
    for full, rel in walk(root, excludes, args.include_hidden):
        try:
            files.append(scan_file(full, rel))
        except OSError as error:
            sys.stderr.write("skipping %s: %s\n" % (rel, error))

    inventory = {
        "schema": "md-ledger/inventory/1",
        "root": root,
        "scanned": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "files": files,
        "totals": {
            "files": len(files),
            "lines": sum(f["lines"] for f in files),
            "skipped_dirs": sorted(skipped),
        },
    }

    if args.out:
        out_path = os.path.abspath(args.out)
        os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
            json.dump(inventory, handle, ensure_ascii=False, indent=2)
        sys.stderr.write("inventory written to %s\n" % out_path)

    print_summary(inventory, sys.stdout)
    if args.outline:
        print_outline(inventory, sys.stdout)
    return 0


if __name__ == "__main__":
    sys.exit(main())
