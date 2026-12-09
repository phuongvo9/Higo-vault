#!/usr/bin/env python3
"""Scan the vault for open loops. Read-only; Python 3 standard library only.

Sources: (a) `## Open loops` of every `20 Work/Projects/*/STATE.md`,
(b) unchecked `- [ ]` items in `20 Work/` notes modified in the last N days.
Run from the vault root (or pass --root).
"""
import argparse
import datetime as dt
import glob
import json
import os
import re
import sys

LOOP = re.compile(r"^\s*[-*+]\s+\[ \]\s*(.*)$")
SINCE = re.compile(r"since\s+(\d{4}-\d{2}-\d{2})")
SKIP = {".obsidian", ".git", ".trash", "Attachments", "Templates"}


def read(p):
    with open(p, encoding="utf-8", errors="replace") as f:
        return f.read().split("\n")


def state_loops(root, today):
    out = []
    for p in sorted(glob.glob(os.path.join(root, "20 Work", "Projects", "*", "STATE.md"))):
        client = os.path.basename(os.path.dirname(p))
        sec, in_code = "", False
        for n, ln in enumerate(read(p), 1):
            if ln.startswith("```"):
                in_code = not in_code
            if in_code:
                continue
            if ln.startswith("## "):
                sec = ln[3:].strip().lower()
                continue
            m = LOOP.match(ln)
            if m and sec.startswith("open loops") and m.group(1).strip():
                s = SINCE.search(m.group(1))
                age = (today - dt.date.fromisoformat(s.group(1))).days if s else None
                out.append({"source": "STATE", "client": client, "path": os.path.relpath(p, root),
                            "line": n, "text": m.group(1).strip(), "age_days": age})
    return out


def note_loops(root, today, days):
    out, base = [], os.path.join(root, "20 Work")
    cutoff = today - dt.timedelta(days=days)
    for dp, dns, fns in os.walk(base):
        dns[:] = [d for d in dns if d not in SKIP and not d.startswith(".")]
        for fn in fns:
            if not fn.endswith(".md") or fn == "STATE.md":
                continue
            p = os.path.join(dp, fn)
            if dt.date.fromtimestamp(os.path.getmtime(p)) < cutoff:
                continue
            in_code = False
            for n, ln in enumerate(read(p), 1):
                if ln.startswith("```"):
                    in_code = not in_code
                m = LOOP.match(ln)
                if not in_code and m and m.group(1).strip():
                    out.append({"source": "note", "client": "", "path": os.path.relpath(p, root),
                                "line": n, "text": m.group(1).strip(), "age_days": None})
    return out


def main():
    ap = argparse.ArgumentParser(description="List open loops from STATE.md files and recent 20 Work notes (read-only).")
    ap.add_argument("--root", default=".", help="vault root (default: current directory)")
    ap.add_argument("--days", type=int, default=7, help="note modified window in days (default 7)")
    ap.add_argument("--today", help="override today, YYYY-MM-DD")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
    loops = state_loops(a.root, today) + note_loops(a.root, today, a.days)
    if a.json:
        print(json.dumps(loops, ensure_ascii=False, indent=2))
        return 0
    print("Open loops: %d (STATE: %d, notes modified <= %d days: %d)" % (
        len(loops), sum(l["source"] == "STATE" for l in loops), a.days,
        sum(l["source"] == "note" for l in loops)))
    for grp in ("STATE", "note"):
        items = [l for l in loops if l["source"] == grp]
        if not items:
            continue
        print("\n== %s ==" % ("STATE.md Open loops" if grp == "STATE" else "Unchecked items in recent notes"))
        for l in sorted(items, key=lambda x: -(x["age_days"] or 0)):
            age = " [%sd]" % l["age_days"] if l["age_days"] is not None else ""
            old = " (OLD >3d)" if (l["age_days"] or 0) > 3 else ""
            print("- %s:%d%s%s %s" % (l["path"], l["line"], age, old, l["text"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
