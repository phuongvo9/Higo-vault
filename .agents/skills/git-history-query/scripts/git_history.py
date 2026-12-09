#!/usr/bin/env python3
"""git_history.py - read-only history queries for the vault repo.

Subcommands: recall, thinking-diff, changelog.
Only runs `git log` (never checkout/reset/stash/commit). Standard library only.
"""
import argparse
import calendar
import collections
import re
import subprocess
import sys

SCOPE_RE = re.compile(r"^(\w[\w-]*)\(([^)]*)\):\s*(.*)$")
MARK = "\x01"


def git(args, root):
    r = subprocess.run(["git", "-C", root, "--no-pager"] + args, capture_output=True,
                       text=True, errors="replace")
    if r.returncode != 0:
        sys.stderr.write(r.stderr)
        sys.exit(r.returncode)
    return r.stdout


def toplevel():
    r = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True)
    return r.stdout.strip() or "."


def is_backup(subject):
    return False  # no auto-backup commits in this vault; hook kept for simplicity


def split_scope(subject):
    m = SCOPE_RE.match(subject)
    if m:
        return m.group(1), m.group(2) or "-", m.group(3)
    m2 = re.match(r"^(\w[\w-]*):\s*(.*)$", subject)
    if m2:
        m3 = re.match(r"^([\w-]+):\s*(.*)$", m2.group(2))  # legacy "scope: subarea: msg"
        if m3:
            return m2.group(1), m3.group(1), m3.group(2)
        return m2.group(1), "-", m2.group(2)
    return "(unscoped)", "-", subject


def load_commits(root, since, until, names=False):
    args = ["log", "--no-merges", "--format=" + MARK + "%h\t%ad\t%s", "--date=short"]
    if names:
        args.append("--name-only")
    if since:
        args.append("--since=" + since)
    if until:
        args.append("--until=" + until)
    out = git(args, root)
    commits = []
    for chunk in out.split(MARK)[1:]:
        lines = chunk.split("\n")
        parts = lines[0].split("\t", 2)
        if len(parts) < 3:
            continue
        files = [l for l in lines[1:] if l.strip()]
        commits.append({"hash": parts[0], "date": parts[1], "subject": parts[2], "files": files})
    return commits


def group(commits, scope):
    g = collections.OrderedDict()
    for c in commits:
        sc, sub, msg = split_scope(c["subject"])
        if scope and sc != scope:
            continue
        g.setdefault(sc, []).append((sub, c, msg))
    return g


def cmd_recall(a):
    root = toplevel()
    commits = load_commits(root, a.since, a.until, names=True)
    backups = [c for c in commits if is_backup(c["subject"])]
    meaningful = [c for c in commits if not is_backup(c["subject"])]
    shown = commits if a.include_backup else meaningful
    g = group(shown, a.scope)
    total = sum(len(v) for v in g.values())
    print("# recall: %s .. %s%s" % (a.since or "start", a.until or "now",
                                      " (scope=%s)" % a.scope if a.scope else ""))
    print("Commits: %d (merge commits excluded)" % len(meaningful))
    if not a.include_backup and backups:
        folders = collections.Counter()
        for c in backups:
            for f in {("/".join(p.split("/")[:2]) if "/" in p else p) for p in c["files"]}:
                folders[f] += 1
        top = ", ".join("%s (%d)" % kv for kv in folders.most_common(8))
        print("Top folders touched by excluded backups: " + (top or "n/a"))
        print("(backup commits carry no intent; folder list is inferred from file names, not messages)")
    print("Shown: %d\n" % total)
    for sc, items in sorted(g.items(), key=lambda kv: -len(kv[1])):
        print("## %s (%d)" % (sc, len(items)))
        subs = collections.Counter(s for s, _, _ in items)
        print("subareas: " + ", ".join("%s=%d" % kv for kv in subs.most_common()))
        for sub, c, msg in items:
            if sc == "(unscoped)":
                print("- %s %s %s" % (c["hash"], c["date"], c["subject"]))
            else:
                print("- %s %s [%s] %s" % (c["hash"], c["date"], sub, msg))
        print()
    return 0


def cmd_thinking_diff(a):
    root = toplevel()
    out = git(["log", "--no-merges", "--follow", "-p", "-U0", "--format=" + MARK + "%h\t%ad\t%s", "--date=short",
               "--", a.path], root)
    chunks = out.split(MARK)[1:]
    if not chunks:
        print("No commits found for %s" % a.path)
        return 0
    print("# thinking-diff: %s  (%d commits, newest first)\n" % (a.path, len(chunks)))
    for ch in chunks:
        lines = ch.split("\n")
        h, d, s = (lines[0].split("\t", 2) + ["", ""])[:3]
        plus = minus = 0
        fm, heads = [], []
        for ln in lines[1:]:
            if ln.startswith("+++") or ln.startswith("---"):
                continue
            if ln.startswith("+"):
                plus += 1
            elif ln.startswith("-"):
                minus += 1
            else:
                continue
            body = ln[1:]
            if re.match(r"^(modified|date):", body):
                fm.append(ln.strip())
            elif re.match(r"^#{1,6}\s", body):
                heads.append(ln.strip())
        tag = " [backup, intent unknown]" if is_backup(s) else ""
        print("- %s %s %s%s  (+%d/-%d)" % (h, d, s, tag, plus, minus))
        if fm:
            print("    frontmatter: " + " | ".join(fm[:4]))
        if heads:
            for hd in heads[:6]:
                print("    heading: " + hd[:120])
            if len(heads) > 6:
                print("    ... +%d more heading changes" % (len(heads) - 6))
    print("\nNext: read diffs with `git show <hash> -- <path>` or `git diff <old>..<new> -- <path>`.")
    return 0


def cmd_changelog(a):
    root = toplevel()
    m = re.match(r"^(\d{4})-(\d{2})$", a.month)
    if not m:
        sys.stderr.write("--month must be YYYY-MM\n")
        return 2
    y, mo = int(m.group(1)), int(m.group(2))
    last = calendar.monthrange(y, mo)[1]
    since, until = "%04d-%02d-01" % (y, mo), "%04d-%02d-%02d 23:59:59" % (y, mo, last)
    commits = [c for c in load_commits(root, since, until) if not is_backup(c["subject"])]
    g = group(commits, a.scope)
    n = sum(len(v) for v in g.values())
    print("# Changelog %s%s\n" % (a.month, " (scope: %s)" % a.scope if a.scope else ""))
    print("%d meaningful commits (merge commits excluded).\n" % n)
    for sc, items in sorted(g.items(), key=lambda kv: -len(kv[1])):
        print("## %s (%d)\n" % (sc, len(items)))
        bysub = collections.OrderedDict()
        for sub, c, msg in items:
            bysub.setdefault(sub, []).append((c, msg))
        for sub, lst in sorted(bysub.items(), key=lambda kv: -len(kv[1])):
            print("### %s" % sub)
            for c, msg in sorted(lst, key=lambda x: x[0]["date"]):
                print("- %s %s: %s" % (c["date"], msg if sc != "(unscoped)" else c["subject"], "(`%s`)" % c["hash"]))
            print()
    return 0


def main():
    ap = argparse.ArgumentParser(description="Read-only git history queries for the vault (recall, thinking-diff, changelog).")
    sp = ap.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("recall", help="meaningful commits grouped by scope")
    r.add_argument("--since", help="date, e.g. 2026-09-01")
    r.add_argument("--until", help="date")
    r.add_argument("--scope", help="scope prefix, e.g. mdlz")
    r.add_argument("--include-backup", action="store_true", help="(legacy, no effect here)")
    r.set_defaults(fn=cmd_recall)
    t = sp.add_parser("thinking-diff", help="life of one note across commits (--follow)")
    t.add_argument("path", help="note path relative to repo root")
    t.set_defaults(fn=cmd_thinking_diff)
    c = sp.add_parser("changelog", help="Markdown changelog for a month")
    c.add_argument("--month", required=True, help="YYYY-MM")
    c.add_argument("--scope", help="scope prefix")
    c.set_defaults(fn=cmd_changelog)
    a = ap.parse_args()
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
