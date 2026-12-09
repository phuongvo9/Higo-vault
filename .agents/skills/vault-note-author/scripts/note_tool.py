#!/usr/bin/env python3
"""Find similar notes (suggest) and validate a note (check). Standard library only.

Run from the vault root:
  python3 .agents/skills/vault-note-author/scripts/note_tool.py suggest <keyword> ...
  python3 .agents/skills/vault-note-author/scripts/note_tool.py check <file.md>
"""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path

SKIP_DIRS = {".obsidian", ".git", ".trash", ".agents", ".claude", ".github", "Attachments"}
TYPES = {"note", "project", "meeting", "person", "study", "reading", "clip", "quiz", "review", "hub"}
ALLOWED = {"date", "modified", "type", "tags", "hub", "source", "ai-generated", "aliases"}
LINK_RE = re.compile(r"(?<!\!)\[\[([^\]|#^]+)(?:[#^][^\]|]*)?(?:\|[^\]]*)?\]\]")


def notes(root):
    for p in root.rglob("*.md"):
        if not any(part in SKIP_DIRS or part.startswith(".") for part in p.relative_to(root).parts):
            yield p


def split_front(text):
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return None, text
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "\n".join(lines[1:i]), "\n".join(lines[i + 1:])
    return False, text


def fields(fm):
    out = {}
    for line in fm.split("\n"):
        m = re.match(r"^([A-Za-z][\w-]*):\s*(.*)$", line)
        if m:
            out[m.group(1)] = re.sub(r"\s+#.*$", "", m.group(2)).strip()
    return out


def suggest(args):
    root = Path.cwd()
    kws = [k.lower() for k in args.keywords]
    hits = []
    for p in notes(root):
        name = p.stem.lower()
        score = sum(k in name for k in kws)
        if score:
            hits.append((score, p))
    print("SIMILAR NOTES (extend instead of duplicating):")
    for _, p in sorted(hits, key=lambda x: (-x[0], str(x[1])))[:15] or []:
        print(f"  {p.relative_to(root)}")
    if not hits:
        print("  none found")
    hubs = sorted(p.stem for p in (root / "Hubs").glob("*.md")) if (root / "Hubs").is_dir() else []
    print("HUBS:", ", ".join(f"[[{h}]]" for h in hubs) or "none (create Hubs/<Name>.md first)")
    clients = root / "20 Work" / "Projects"
    if clients.is_dir():
        print("CLIENT FOLDERS:", ", ".join(sorted(d.name for d in clients.iterdir() if d.is_dir())))
    return 0


def check(args):
    root = Path.cwd()
    path = Path(args.file)
    text = path.read_text(encoding="utf-8")
    errors, warns = [], []
    fm, body = split_front(text)
    if fm is None:
        errors.append("E-FM-OPEN line 1 must be '---'")
    elif fm is False:
        errors.append("E-FM-CLOSE missing closing '---'")
    else:
        f = fields(fm)
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}", f.get("date", "")):
            errors.append("E-DATE date must be YYYY-MM-DDTHH:MM")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", f.get("modified", "")):
            errors.append("E-MODIFIED modified must be YYYY-MM-DD")
        if f.get("type") not in TYPES:
            errors.append(f"E-TYPE type must be one of {sorted(TYPES)}")
        for k in f:
            if k not in ALLOWED:
                errors.append(f"E-FIELD '{k}' is not a vault field (allowed: {sorted(ALLOWED)})")
        tag_block = []
        if "tags:" in fm:
            for line in fm.split("tags:", 1)[1].split("\n")[1:]:
                m = re.match(r"^\s+-\s+(\S.*)$", line)
                if not m:
                    break
                tag_block.append(m.group(1).strip())
        for t in tag_block:
            if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", t):
                errors.append(f"E-TAG '{t}' must be lowercase kebab-case without '#'")
        if not tag_block:
            warns.append("W-TAGS no tags")
        hub = f.get("hub", "")
        m = re.fullmatch(r'"\[\[([^\]]+)\]\]"', hub)
        if f.get("type") != "hub":
            if not m:
                errors.append('E-HUB hub must be a quoted link, e.g. hub: "[[Work]]"')
            elif not (root / "Hubs" / f"{m.group(1)}.md").exists():
                errors.append(f"E-HUB-MISSING Hubs/{m.group(1)}.md does not exist")
        if f.get("ai-generated", "") not in ("true", "false", ""):
            warns.append("W-AI ai-generated should be true or false")
    # body checks
    in_fence = False
    for n, line in enumerate(body.split("\n"), 1):
        s = line.strip()
        if s.startswith("```"):
            if not in_fence and s == "```":
                errors.append(f"E-CODE-FENCE body line {n}: code block needs a language")
            in_fence = not in_fence
            continue
        if not in_fence and re.search(r"(?<![\(\[\"<])https?://\S+", line) and not re.search(r"\]\(https?://", line):
            warns.append(f"W-BARE-URL body line {n}: wrap as [text](url)")
            break
    links = LINK_RE.findall(body)
    if not links:
        errors.append("E-LINKS note must contain at least one [[wikilink]]")
    names = {p.stem for p in notes(root)}
    for t in sorted(set(x.strip() for x in links)):
        if t not in names and not (root / "Attachments" / t).exists():
            warns.append(f"W-LINK-UNRESOLVED [[{t}]]")
    counts = Counter(p.stem for p in notes(root))
    if counts[path.stem] > 1:
        errors.append(f"E-DUPLICATE-NAME basename '{path.stem}' used more than once")
    for e in errors:
        print("ERROR", e)
    for w in warns:
        print("WARN ", w)
    print("PASS" if not errors else "FAIL")
    return 1 if errors else 0


def main():
    ap = argparse.ArgumentParser(description="Suggest similar notes and check note frontmatter/links (run from vault root).")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("suggest", help="list similar notes, hubs, client folders")
    s.add_argument("keywords", nargs="+")
    s.set_defaults(fn=suggest)
    c = sub.add_parser("check", help="validate one note")
    c.add_argument("file")
    c.set_defaults(fn=check)
    a = ap.parse_args()
    sys.exit(a.fn(a))


if __name__ == "__main__":
    main()
