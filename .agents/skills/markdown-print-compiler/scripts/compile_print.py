#!/usr/bin/env python3
"""Combine Markdown files in a folder into one printable file, stripping YAML frontmatter.

Run from the vault root, e.g.:
  python3 .agents/skills/markdown-print-compiler/scripts/compile_print.py "20 Work/Projects/MDLZ/Plan" --dry-run
"""
import argparse
import sys
from pathlib import Path


def strip_frontmatter(text):
    lines = text.split("\n")
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return "\n".join(lines[i + 1:]).lstrip("\n")
    return text


def main():
    ap = argparse.ArgumentParser(description="Combine Markdown files of a folder into one file without YAML frontmatter.")
    ap.add_argument("folder", help="folder containing the notes")
    ap.add_argument("--glob", default="*.md", help="file pattern (default *.md)")
    ap.add_argument("--out", help="output path (default: 00 Inbox/<folder name> - Printable.md)")
    ap.add_argument("--title", help="H1 title placed at the top")
    ap.add_argument("--headings", action="store_true", help="insert each file name as an H1 before its content")
    ap.add_argument("--page-breaks", action="store_true", help="insert a print page break between files")
    ap.add_argument("--dry-run", action="store_true", help="list files in order, write nothing")
    ap.add_argument("--force", action="store_true", help="overwrite an existing output file")
    a = ap.parse_args()

    folder = Path(a.folder)
    if not folder.is_dir():
        sys.exit(f"Not a folder: {folder}")
    out = Path(a.out) if a.out else Path("00 Inbox") / f"{folder.name} - Printable.md"
    files = [p for p in sorted(folder.glob(a.glob))
             if p.is_file() and p.name != "_Printable.md" and "Printable" not in p.stem
             and p.resolve() != out.resolve()]
    if not files:
        sys.exit("No matching files.")
    for i, p in enumerate(files, 1):
        print(f"{i:>3}. {p.name}")
    if a.dry_run:
        print(f"(dry run) would write {out}")
        return
    if out.exists() and not a.force:
        sys.exit(f"{out} exists; use --force to overwrite.")
    parts = []
    if a.title:
        parts.append(f"# {a.title}\n")
    for i, p in enumerate(files):
        body = strip_frontmatter(p.read_text(encoding="utf-8")).strip("\n")
        chunk = (f"# {p.stem}\n\n" if a.headings else "") + body
        if a.page_breaks and (i or a.title):
            chunk = '<div style="page-break-after: always;"></div>\n\n' + chunk
        parts.append(chunk)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    print(f"Wrote {out} ({len(files)} files)")


if __name__ == "__main__":
    main()
