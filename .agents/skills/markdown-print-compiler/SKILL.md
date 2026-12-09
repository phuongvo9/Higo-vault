---
name: markdown-print-compiler
description: Combines several Markdown notes from a folder into one printable file with all YAML frontmatter stripped, ready for PDF export or paper. Use when asked to "gộp các note thành một file để in", "chuẩn bị file in", "xuất PDF cả thư mục", "combine markdown files without YAML", "print all content to paper". Output goes to 00 Inbox/ unless the user names a place.
argument-hint: "[folder] [glob, e.g. '[0-9]*.md']"
---

# Markdown Print Compiler

Concatenates the Markdown files of one folder into a single `_Printable.md` without YAML frontmatter, so the user can export one PDF or print it. Source notes are never changed.

## Rules
- Read-only on source notes. Write only the output file.
- Output defaults to `00 Inbox/<folder name> - Printable.md`. Use another path only if the user names one.
- Never overwrite an existing file without `--force` and the user's agreement.
- Work notes are confidential: keep the output in the vault; do not upload it.
- Do not edit `.obsidian/`. Never delete the sources.

## Procedure
1. Confirm the folder and which files (default `*.md`, sorted by name; `_Printable.md` and previous outputs are skipped automatically). Ask one compact question only if the folder is unclear, recommending the most likely one.
2. Dry run first to show the order:
```bash
python3 .agents/skills/markdown-print-compiler/scripts/compile_print.py "<folder>" --dry-run
```
3. Compile (run from the vault root):
```bash
python3 .agents/skills/markdown-print-compiler/scripts/compile_print.py "<folder>" --glob "*.md" --out "00 Inbox/<name> - Printable.md"
```
Options: `--title "<H1 title>"` adds a title page heading, `--headings` inserts each file name as an H1 before its content, `--page-breaks` inserts a print page break between files.
4. Tell the user (in Vietnamese): open the output note in Obsidian, then `...` menu -> **Export to PDF**. Mention the file count and path.

## Notes
- Only a leading `---` ... `---` block at the very top of each file is stripped; horizontal rules inside the body stay.
- For a deck, use `.agents/skills/marp-slide-author/SKILL.md` instead.
