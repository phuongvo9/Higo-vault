#!/usr/bin/env python3
"""find_prior_work.py - read-only search for prior work in the vault.

Extracts keywords from a query, scores .md notes (filename/alias weighted
higher than headings, then body) and lists matching git commits.
Never writes anything. Python 3 standard library only.
"""
import argparse
import json
import os
import re
import subprocess
import sys
from datetime import datetime

EXCLUDE_DIRS = {".obsidian", ".obsidian-git", ".trash", ".git", "node_modules", ".agents", ".claude", ".github"}
STOP = set("""a an the and or of to in on at for with from by is are was were be been this that these those it its
as if then than so do does did done have has had having can could should would will shall may might must not no
i me my we our you your he she they them their what which who whom how why when where about before after any
some all more most other into over under again once only own same too very just also have brief task
before-you-start meeting prep mode seen done already ever worked work working start starting
va la cua cho cac mot nhung duoc de trong voi khi nay do da co khong thi ma nhu cung se dang
và là của cho các một những được để trong với khi này đó đã có không thì mà như cũng sẽ đang việc làm
họp từng chưa lần tôi mình""".split())
FLAG_RE = re.compile(r"playbook|decision|state|review|crisis|how[ -]to|press|media", re.I)
ID_RE = re.compile(r"^[A-Za-z]{2,6}-\d{2,}$")
HOST_RE = re.compile(r"^[A-Za-z]{2,}\d+[A-Za-z0-9]*$")


def keywords(query):
    seen, out = set(), []
    for tok in re.findall(r"[\w][\w.\-]*", query, re.UNICODE):
        tok = tok.strip(".-_")
        low = tok.lower()
        if not tok or low in STOP or low in seen:
            continue
        is_special = bool(ID_RE.match(tok) or HOST_RE.match(tok) or re.search(r"\d", tok))
        if len(tok) < 3 and not is_special:
            continue
        seen.add(low)
        out.append(low)
    return out


def read_text(path):
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return ""


def parse_front(text):
    """Return (aliases, modified, body). Legacy pseudo-YAML => no frontmatter."""
    aliases, modified, body = [], None, text
    lines = text.split("\n")
    if lines and lines[0].strip() == "---":
        end = None
        for i in range(1, min(len(lines), 80)):
            if lines[i].strip() == "---":
                end = i
                break
        if end:
            fm = lines[1:end]
            body = "\n".join(lines[end + 1:])
            in_alias = False
            for ln in fm:
                m = re.match(r"^(\w+):\s*(.*)$", ln)
                if m:
                    key, val = m.group(1).lower(), m.group(2).strip()
                    in_alias = key == "aliases"
                    if key == "aliases" and val:
                        aliases += [a.strip(" \"'") for a in val.strip("[]").split(",") if a.strip()]
                    if key in ("modified", "date") and val and (key == "modified" or not modified):
                        m2 = re.match(r"(\d{4}-\d{2}-\d{2})", val.strip("\"'"))
                        if m2:
                            modified = m2.group(1) if key == "modified" else (modified or m2.group(1))
                elif in_alias:
                    m3 = re.match(r"^\s+-\s*(.+)$", ln)
                    if m3:
                        aliases.append(m3.group(1).strip(" \"'"))
                    else:
                        in_alias = False
    return aliases, modified, body


def walk_notes(root):
    for dp, dns, fns in os.walk(root, followlinks=False):
        dns[:] = [d for d in dns if d not in EXCLUDE_DIRS and not d.startswith(".")]
        for fn in fns:
            if fn.endswith(".md") and not fn.startswith("."):
                yield os.path.join(dp, fn)


def score_note(path, root, kws, since):
    text = read_text(path)
    if not text:
        return None
    rel = os.path.relpath(path, root)
    name = os.path.splitext(os.path.basename(path))[0].lower()
    aliases, modified, body = parse_front(text)
    if not modified:
        modified = datetime.fromtimestamp(os.path.getmtime(path)).strftime("%Y-%m-%d")
    if since and modified < since:
        return None
    alias_l = " ".join(aliases).lower()
    path_l = rel.lower()
    headings = " ".join(l for l in body.split("\n") if l.startswith("#")).lower()
    body_l = body.lower()
    score, matched = 0, []
    for k in kws:
        s = 0
        if k in name:
            s += 10
        elif k in path_l:
            s += 3
        if k in alias_l:
            s += 8
        if k in headings:
            s += 4
        c = body_l.count(k)
        if c:
            s += min(c, 5)
        if s:
            special = bool(ID_RE.match(k) or HOST_RE.match(k))
            score += s * (2 if special else 1)
            matched.append(k)
    if not matched:
        return None
    score += 3 * len(matched) * len(matched)  # reward covering many distinct terms
    snippet = ""
    for ln in body.split("\n"):
        ll = ln.lower()
        if any(k in ll for k in matched) and ln.strip():
            snippet = re.sub(r"\s+", " ", ln.strip())[:160]
            break
    flags = sorted({m.group(0).lower() for m in FLAG_RE.finditer(rel)})
    return {"path": rel, "modified": modified, "score": score, "matched": matched,
            "snippet": snippet, "flags": flags}


def git_hits(root, kws, limit):
    hits = {}
    for k in kws:
        try:
            out = subprocess.run(
                ["git", "-C", root, "log", "--no-merges", "-i", "-F", "--grep=" + k,
                 "--format=%h\t%ad\t%s", "--date=short", "-n", "200"],
                capture_output=True, text=True, errors="replace", timeout=60).stdout
        except Exception:
            continue
        for ln in out.splitlines():
            parts = ln.split("\t", 2)
            if len(parts) < 3:
                continue
            h = hits.setdefault(parts[0], {"hash": parts[0], "date": parts[1], "subject": parts[2], "terms": []})
            h["terms"].append(k)
    res = sorted(hits.values(), key=lambda h: (-len(h["terms"]), h["date"]), reverse=False)
    res.sort(key=lambda h: (len(h["terms"]), h["date"]), reverse=True)
    return res[:limit]


def main():
    ap = argparse.ArgumentParser(description="Read-only search for prior work (notes + git log) in the vault.")
    ap.add_argument("query", help="task description, client, person or meeting title")
    ap.add_argument("--since", help="only notes modified on/after YYYY-MM-DD")
    ap.add_argument("--limit", type=int, default=20, help="max notes to list (default 20)")
    ap.add_argument("--json", action="store_true", help="print JSON instead of text")
    ap.add_argument("--root", default=None, help="vault root (default: git toplevel of cwd)")
    a = ap.parse_args()
    root = a.root
    if not root:
        r = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True)
        root = r.stdout.strip() or os.getcwd()
    kws = keywords(a.query)
    if not kws:
        print("No usable keywords in query.", file=sys.stderr)
        return 1
    notes = [n for n in (score_note(p, root, kws, a.since) for p in walk_notes(root)) if n]
    notes.sort(key=lambda n: (-n["score"], n["modified"]), reverse=False)
    notes.sort(key=lambda n: (n["score"], n["modified"]), reverse=True)
    notes = notes[:a.limit]
    commits = git_hits(root, kws, 15)
    if a.json:
        print(json.dumps({"keywords": kws, "notes": notes, "commits": commits}, ensure_ascii=False, indent=2))
        return 0
    print("Keywords: " + ", ".join(kws))
    print("\n== Notes (top %d) ==" % len(notes))
    if not notes:
        print("(không tìm thấy)")
    for i, n in enumerate(notes, 1):
        flag = ("  [FLAG: " + ", ".join(n["flags"]) + "]") if n["flags"] else ""
        print("%2d. %s%s" % (i, n["path"], flag))
        print("    modified %s | score %d | matched: %s" % (n["modified"], n["score"], ", ".join(n["matched"])))
        if n["snippet"]:
            print("    > " + n["snippet"])
    print("\n== Git commits (git log --grep, merges excluded) ==")
    if not commits:
        print("(không tìm thấy)")
    for c in commits:
        print("%s %s %s  [%s]" % (c["hash"], c["date"], c["subject"], ", ".join(c["terms"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
