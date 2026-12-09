#!/usr/bin/env python3
"""
srs.py — deterministic parser + SM-2-style scheduler for flashcards embedded
in vault markdown notes. Stdlib only. See ../references/card-format.md for
the exact syntax this parses and writes.

Commands:
  scan   [--deck SUBSTR] [--today YYYY-MM-DD] [--new-limit N] [--root DIR]
  grade  <file> <line> <again|hard|good|easy> [--side 1|2]
  stats  [--root DIR] [--today YYYY-MM-DD]
  --selftest

Design notes:
- A "card" is anchored by its first line number (1-indexed) in its file.
  `scan` reports that line; `grade` looks a card up by (file, line).
- Only the touched card's line(s) are ever rewritten — nothing else in the
  file is reformatted, so `git diff` stays a single-line diff per grade.
"""

import argparse
import json
import os
import re
import sys
import tempfile
from datetime import date, timedelta

EXCLUDE_DIRS = {".obsidian", ".git", ".trash", ".agents", "Templates", "node_modules"}

SR_RE = re.compile(r"<!--SR:!([^!]+)(?:!([^!]+))?-->\s*$")
DECK_TAG_RE = re.compile(r"#flashcards/(\S+)")
FRONTMATTER_TAG_RE = re.compile(r'^\s*-\s*["\']?(flashcards/\S+?)["\']?\s*$')
SINGLE_CARD_RE = re.compile(r"^(?!\s*[|#>-])(.*?)\s*(:{2,3})\s*(.*)$")

EASE_START = 250
EASE_FLOOR = 130


def parse_state(s):
    # "YYYY-MM-DD,interval,ease"
    parts = s.split(",")
    d = date.fromisoformat(parts[0].lstrip("!"))
    interval = int(parts[1])
    ease = int(parts[2])
    return {"due": d, "interval": interval, "ease": ease}


def format_state(d, interval, ease):
    return f"!{d.isoformat()},{interval},{ease}"


def next_state(prev, grade, today):
    """prev: dict(due, interval, ease) or None. Returns dict(due, interval, ease)."""
    if prev is None:
        ease = EASE_START
        if grade == "again":
            interval = 1
        elif grade == "hard":
            interval = 1
        elif grade == "good":
            interval = 3
        else:  # easy
            interval = 4
        due = today + timedelta(days=interval)
        return {"due": due, "interval": interval, "ease": ease}

    ease = prev["ease"]
    interval = prev["interval"]
    if grade == "again":
        ease = max(EASE_FLOOR, ease - 20)
        interval = 1
    elif grade == "hard":
        ease = max(EASE_FLOOR, ease - 15)
        interval = max(1, round(interval * 0.5))
    elif grade == "good":
        interval = max(1, round(interval * ease / 100))
    else:  # easy
        ease = ease + 15
        interval = max(1, round(interval * ease / 100 * 1.3))
    due = today + timedelta(days=interval)
    return {"due": due, "interval": interval, "ease": ease}


class Card:
    def __init__(self, file, start_line, end_line, ctype, question, answer,
                 deck, sr_line=None, state1=None, state2=None, question2=None, answer2=None):
        self.file = file
        self.start_line = start_line
        self.end_line = end_line
        self.ctype = ctype  # "single" | "two-way" | "multi"
        self.question = question
        self.answer = answer
        self.deck = deck
        self.sr_line = sr_line  # 1-indexed line holding the SR comment, or None
        self.state1 = state1
        self.state2 = state2

    def is_new(self):
        return self.state1 is None

    def due_entries(self, today):
        """Yield (side, question, answer, state) for due-scan purposes."""
        if self.ctype == "two-way":
            yield 1, self.question, self.answer, self.state1
            yield 2, self.answer, self.question, self.state2
        else:
            yield 1, self.question, self.answer, self.state1


def iter_vault_files(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in EXCLUDE_DIRS and not d.startswith(".")]
        for fn in filenames:
            if fn.endswith(".md"):
                yield os.path.join(dirpath, fn)


def parse_file(path):
    """Returns list of Card."""
    with open(path, "r", encoding="utf-8") as f:
        lines = f.read().split("\n")

    cards = []
    in_frontmatter = False
    fm_seen_start = False
    in_codeblock = False
    current_deck = None
    frontmatter_deck = None

    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        stripped = line.strip()

        # frontmatter
        if i == 0 and stripped == "---":
            in_frontmatter = True
            fm_seen_start = True
            i += 1
            continue
        if in_frontmatter:
            if stripped == "---":
                in_frontmatter = False
            else:
                m = FRONTMATTER_TAG_RE.match(line)
                if m:
                    frontmatter_deck = m.group(1).split("/", 1)[1] if "/" in m.group(1) else m.group(1)
            i += 1
            continue

        if stripped.startswith("```"):
            in_codeblock = not in_codeblock
            i += 1
            continue
        if in_codeblock:
            i += 1
            continue

        deck_m = DECK_TAG_RE.search(line)
        if deck_m and stripped.startswith("#flashcards/"):
            current_deck = deck_m.group(1)
            i += 1
            continue

        if stripped == "":
            i += 1
            continue

        deck_for_card = current_deck or frontmatter_deck or "default"

        # Multi-line card: look ahead for a line that is exactly "?"
        # within this blank-separated block.
        block_end = i
        has_qmark = False
        while block_end < n and lines[block_end].strip() != "":
            if lines[block_end].strip() == "?":
                has_qmark = True
            block_end += 1
        # block is [i, block_end)

        if has_qmark:
            qmark_idx = i
            while lines[qmark_idx].strip() != "?":
                qmark_idx += 1
            question = "\n".join(lines[i:qmark_idx]).strip()
            answer_lines = lines[qmark_idx + 1:block_end]
            sr_line = None
            state1 = None
            if answer_lines and SR_RE.search(answer_lines[-1]):
                m = SR_RE.search(answer_lines[-1])
                sr_line = qmark_idx + 1 + len(answer_lines)  # 1-indexed line of SR comment
                state1 = parse_state(m.group(1))
                answer_lines = answer_lines[:-1]
            answer = "\n".join(answer_lines).strip()
            cards.append(Card(path, i + 1, block_end, "multi", question, answer,
                               deck_for_card, sr_line=sr_line, state1=state1))
            i = block_end + 1
            continue

        # Single-line / two-way card
        m = SINGLE_CARD_RE.match(line)
        if m and "|" not in line:
            q, sep, rest = m.group(1), m.group(2), m.group(3)
            sr_m = SR_RE.search(rest)
            state1 = state2 = None
            sr_line = None
            if sr_m:
                sr_line = i + 1
                if sep == ":::" and sr_m.group(2):
                    state1 = parse_state(sr_m.group(1))
                    state2 = parse_state(sr_m.group(2))
                else:
                    state1 = parse_state(sr_m.group(1))
                rest = rest[: sr_m.start()].strip()
            ctype = "two-way" if sep == ":::" else "single"
            cards.append(Card(path, i + 1, i + 1, ctype, q.strip(), rest.strip(),
                               deck_for_card, sr_line=sr_line, state1=state1, state2=state2))
        i += 1

    return cards


def cmd_scan(args):
    root = args.root or "."
    today = date.fromisoformat(args.today) if args.today else date.today()
    due = []
    new = []
    errors = []
    for path in iter_vault_files(root):
        try:
            cards = parse_file(path)
        except Exception as e:  # pragma: no cover - defensive
            errors.append({"file": path, "error": str(e)})
            continue
        for c in cards:
            if args.deck and args.deck not in c.deck:
                continue
            for side, q, a, state in c.due_entries(today):
                entry = {
                    "file": os.path.relpath(c.file, root),
                    "line": c.start_line,
                    "deck": c.deck,
                    "type": c.ctype,
                    "side": side,
                    "question": q,
                    "answer": a,
                }
                if state is None:
                    new.append(entry)
                elif state["due"] <= today:
                    entry["due"] = state["due"].isoformat()
                    entry["interval"] = state["interval"]
                    due.append(entry)
    new = new[: args.new_limit]
    print(json.dumps({"due": due, "new": new, "errors": errors,
                       "counts": {"due": len(due), "new": len(new)}}, indent=2))


def cmd_grade(args):
    today = date.fromisoformat(args.today) if args.today else date.today()
    cards = parse_file(args.file)
    target = None
    for c in cards:
        if c.start_line == args.line:
            target = c
            break
    if target is None:
        print(json.dumps({"error": f"no card starting at {args.file}:{args.line}"}))
        sys.exit(1)

    side = args.side or 1
    prev_state = target.state1 if side == 1 else target.state2
    new_st = next_state(prev_state, args.grade, today)
    new_comment_content = format_state(new_st["due"], new_st["interval"], new_st["ease"])

    with open(args.file, "r", encoding="utf-8") as f:
        lines = f.read().split("\n")

    if target.ctype == "two-way":
        other_state = target.state2 if side == 1 else target.state1
        other_content = (
            format_state(other_state["due"], other_state["interval"], other_state["ease"])
            if other_state else "!new"
        )
        parts = [new_comment_content, other_content] if side == 1 else [other_content, new_comment_content]
        comment = f"<!--SR:{parts[0]}{parts[1]}-->"
    else:
        comment = f"<!--SR:{new_comment_content}-->"

    if target.sr_line:
        idx = target.sr_line - 1
        lines[idx] = SR_RE.sub("", lines[idx]).rstrip() + (" " if target.ctype != "multi" else "")
        if target.ctype == "multi":
            lines[idx] = comment
        else:
            lines[idx] = lines[idx].rstrip() + " " + comment
    else:
        if target.ctype == "multi":
            insert_at = target.end_line  # 0-indexed insert position == end_line (1-indexed exclusive)
            lines.insert(insert_at, comment)
        else:
            idx = target.start_line - 1
            lines[idx] = lines[idx].rstrip() + " " + comment

    with open(args.file, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(json.dumps({"file": args.file, "line": args.line, "grade": args.grade,
                       "new_due": new_st["due"].isoformat(), "new_interval": new_st["interval"]}))


def cmd_stats(args):
    root = args.root or "."
    today = date.fromisoformat(args.today) if args.today else date.today()
    by_deck = {}
    for path in iter_vault_files(root):
        for c in parse_file(path):
            d = by_deck.setdefault(c.deck, {"due": 0, "new": 0, "learned": 0})
            for _, _, _, state in c.due_entries(today):
                if state is None:
                    d["new"] += 1
                elif state["due"] <= today:
                    d["due"] += 1
                else:
                    d["learned"] += 1
    print(json.dumps(by_deck, indent=2))


def selftest():
    tmpdir = tempfile.mkdtemp()
    path = os.path.join(tmpdir, "test.md")
    content = """---
tags:
  - flashcards/test/deck
---

#flashcards/test/deck

What is 2+2?::4

Multi-line question
with two lines
?
Multi-line answer
also two lines

Side A:::Side B
"""
    with open(path, "w") as f:
        f.write(content)

    cards = parse_file(path)
    assert len(cards) == 3, f"expected 3 cards, got {len(cards)}: {[c.question for c in cards]}"
    assert cards[0].question == "What is 2+2?"
    assert cards[0].answer == "4"
    assert cards[0].deck == "test/deck"
    assert cards[1].ctype == "multi"
    assert "Multi-line question" in cards[1].question
    assert "Multi-line answer" in cards[1].answer
    assert cards[2].ctype == "two-way"

    today = date(2026, 9, 23)
    st = next_state(None, "good", today)
    assert st["interval"] == 3 and st["due"] == today + timedelta(days=3), st
    st2 = next_state(st, "good", today + timedelta(days=3))
    assert st2["interval"] > 0

    # grade round-trip on the single-line card (line 8: "What is 2+2?::4")
    class A:
        file = path
        line = cards[0].start_line
        grade = "good"
        side = 1
        today = "2026-09-23"

    cmd_grade(A())
    cards2 = parse_file(path)
    assert cards2[0].state1 is not None
    assert cards2[0].state1["due"] == date(2026, 9, 26)
    assert cards2[0].answer == "4"

    print("OK — all selftest assertions passed")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--selftest", action="store_true")
    sub = p.add_subparsers(dest="command")

    ps = sub.add_parser("scan")
    ps.add_argument("--deck", default=None)
    ps.add_argument("--today", default=None)
    ps.add_argument("--new-limit", type=int, default=10)
    ps.add_argument("--root", default=".")

    pg = sub.add_parser("grade")
    pg.add_argument("file")
    pg.add_argument("line", type=int)
    pg.add_argument("grade", choices=["again", "hard", "good", "easy"])
    pg.add_argument("--side", type=int, choices=[1, 2], default=1)
    pg.add_argument("--today", default=None)

    pst = sub.add_parser("stats")
    pst.add_argument("--root", default=".")
    pst.add_argument("--today", default=None)

    args = p.parse_args()

    if args.selftest:
        selftest()
        return

    if args.command == "scan":
        cmd_scan(args)
    elif args.command == "grade":
        cmd_grade(args)
    elif args.command == "stats":
        cmd_stats(args)
    else:
        p.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
