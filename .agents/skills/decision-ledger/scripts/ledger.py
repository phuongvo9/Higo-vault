#!/usr/bin/env python3
"""decision-ledger helper: read-only queries over decision notes in `20 Work/Decisions/`
(files named `YYYY-MM-DD Decision - <title>.md`, tags include `decision`).

Subcommands: list, due, calibrate, scoreboard, validate. Standard library only. Never writes.
"""
import argparse
import datetime as dt
import json
import os
import re
import sys

DEFAULT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
EXCLUDE_DIRS = {".obsidian", ".trash", ".git", ".agents", ".claude", ".github", "node_modules"}
DECISION_DIR = os.path.join("20 Work", "Decisions")
REQUIRED = ["date", "type", "status", "confidence", "expected-outcome", "review-date", "assumptions"]
BUCKETS = [(50, 59), (60, 69), (70, 79), (80, 89), (90, 100)]
MIN_REVIEWED = 20
MIN_DUAL_REVIEWED = 10


def unquote(v):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    return v


def parse_frontmatter(text):
    """Tolerant parser: `---` fenced block, or legacy block with only a closing `---`.
    Supports scalars, `key: [a, b]`, and `- item` lists. Returns dict (maybe empty)."""
    lines = text.replace("\r\n", "\n").split("\n")
    if lines and lines[0].strip() == "---":
        body = lines[1:]
    else:
        body = lines
    block = []
    closed = False
    for ln in body:
        if ln.strip() == "---":
            closed = True
            break
        block.append(ln)
    if not closed:
        return {}
    data, key = {}, None
    for ln in block:
        if not ln.strip() or ln.lstrip().startswith("#"):
            continue
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", ln)
        if m and not ln.startswith((" ", "\t")):
            key, val = m.group(1), m.group(2).strip()
            if val == "":
                data[key] = []
            elif val.startswith("[") and val.endswith("]") and not val.startswith("[["):
                data[key] = [unquote(x) for x in val[1:-1].split(",") if x.strip()]
            else:
                data[key] = unquote(val)
        elif key is not None and re.match(r"^\s+-\s+", ln):
            item = unquote(re.sub(r"^\s+-\s+", "", ln))
            if not isinstance(data.get(key), list):
                data[key] = []
            data[key].append(item)
    return data


def scalar(v):
    if isinstance(v, list):
        return ""
    return str(v).strip() if v is not None else ""


def to_conf(v):
    try:
        c = float(scalar(v).rstrip("%"))
    except ValueError:
        return None
    if c > 1:
        c /= 100.0
    return c if 0 <= c <= 1 else None


def to_date(v):
    m = re.match(r"^(\d{4}-\d{2}-\d{2})", scalar(v))
    if not m:
        return None
    try:
        return dt.date.fromisoformat(m.group(1))
    except ValueError:
        return None


def hit_value(v):
    s = scalar(v).lower()
    return {"true": 1.0, "partial": 0.5, "false": 0.0}.get(s)


def find_decisions(root):
    out = []
    base = os.path.join(root, DECISION_DIR)
    if not os.path.isdir(base):
        return out  # zero decision notes yet: not an error
    for dirpath, dirnames, filenames in os.walk(base):
        dirnames[:] = [d for d in dirnames if d not in EXCLUDE_DIRS and not d.startswith(".")
                       and not os.path.islink(os.path.join(dirpath, d))]
        for fn in filenames:
            if not fn.endswith(".md"):
                continue
            p = os.path.join(dirpath, fn)
            if os.path.islink(p):
                continue
            try:
                with open(p, "rb") as f:
                    head = f.read(12000).decode("utf-8", errors="replace")
            except OSError:
                continue
            if " Decision - " not in fn:
                continue
            fm = parse_frontmatter(head)
            if fm and "decision" in (fm.get("tags") or []):
                out.append((p, fm))
    out.sort(key=lambda x: scalar(x[1].get("review-date")) or "9999")
    return out


def rel(p, root):
    return os.path.relpath(p, root)


def md_cell(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def cmd_list(a):
    rows = []
    for p, fm in find_decisions(a.root):
        st = scalar(fm.get("status"))
        if a.status and st != a.status:
            continue
        rows.append((p, fm))
    if a.json:
        print(json.dumps([{"path": rel(p, a.root), **{k: v for k, v in fm.items()}} for p, fm in rows],
                         ensure_ascii=False, indent=2))
        return 0
    print(f"{len(rows)} decision(s)" + (f" with status={a.status}" if a.status else ""))
    if rows:
        print("\n| Path | Status | Confidence | Review-date | Expected outcome |\n|---|---|---|---|---|")
        for p, fm in rows:
            print(f"| {md_cell(rel(p, a.root))} | {scalar(fm.get('status'))} | {scalar(fm.get('confidence'))} "
                  f"| {scalar(fm.get('review-date'))} | {md_cell(scalar(fm.get('expected-outcome'))[:80])} |")
    return 0


def cmd_due(a):
    today = to_date(a.today) if a.today else dt.date.today()
    rows = []
    for p, fm in find_decisions(a.root):
        if scalar(fm.get("status")) != "open":
            continue
        rd = to_date(fm.get("review-date"))
        if rd is not None and rd <= today:
            rows.append((p, fm, (today - rd).days))
    if a.json:
        print(json.dumps([{"path": rel(p, a.root), "days_overdue": d, **fm} for p, fm, d in rows],
                         ensure_ascii=False, indent=2))
        return 0
    print(f"Decisions due on or before {today}: {len(rows)}")
    if rows:
        print("\n| Path | Review-date | Overdue (days) | Confidence | Expected outcome |\n|---|---|---|---|---|")
        for p, fm, d in rows:
            print(f"| {md_cell(rel(p, a.root))} | {scalar(fm.get('review-date'))} | {d} "
                  f"| {scalar(fm.get('confidence'))} | {md_cell(scalar(fm.get('expected-outcome'))[:80])} |")
    return 0


def cmd_calibrate(a):
    pairs, skipped = [], 0
    for p, fm in find_decisions(a.root):
        if scalar(fm.get("status")) != "reviewed":
            continue
        c, h = to_conf(fm.get("confidence")), hit_value(fm.get("prediction-hit"))
        if c is None or h is None:
            skipped += 1
            continue
        pairs.append((c, h))
    n = len(pairs)
    print(f"Reviewed decisions with usable confidence + prediction-hit: {n}" +
          (f" (skipped {skipped} incomplete)" if skipped else ""))
    if n < MIN_REVIEWED:
        print(f"\n> WARNING: chưa đủ dữ liệu ({n} < {MIN_REVIEWED} reviewed), mới là giai thoại, "
              "chưa phải phép đo. Đọc bảng như gợi ý, đừng đổi hành vi dựa trên nó.")
    if n == 0:
        return 0
    print("\n| Bucket | Count | Hit rate | Mean confidence | Gap (hit - conf) | Brier |\n|---|---|---|---|---|---|")
    labelled = [(f"{lo}-{hi}", lo, hi) for lo, hi in BUCKETS]
    for label, lo, hi in [("<50", 0, 49)] + labelled:
        sel = [(c, h) for c, h in pairs if lo <= int(c * 100 + 1e-9) <= hi]
        if not sel:
            if label != "<50":
                print(f"| {label} | 0 | - | - | - | - |")
            continue
        hr = sum(h for _, h in sel) / len(sel)
        mc = sum(c for c, _ in sel) / len(sel)
        br = sum((c - h) ** 2 for c, h in sel) / len(sel)
        print(f"| {label} | {len(sel)} | {hr:.0%} | {mc:.0%} | {(hr - mc) * 100:+.0f} pts | {br:.3f} |")
    hr = sum(h for _, h in pairs) / n
    mc = sum(c for c, _ in pairs) / n
    br = sum((c - h) ** 2 for c, h in pairs) / n
    print(f"| **All** | {n} | {hr:.0%} | {mc:.0%} | {(hr - mc) * 100:+.0f} pts | {br:.3f} |")
    print("\nNote: `partial` counts as 0.5. Negative gap = overconfident. Brier: 0 is perfect, 0.25 = always guessing 50%.")
    return 0


def cmd_scoreboard(a):
    dual = [(p, fm) for p, fm in find_decisions(a.root) if scalar(fm.get("track")) == "dual"]
    skipped = sum(1 for _, fm in dual if scalar(fm.get("self-first")) == "skipped")
    reviewed = [(p, fm) for p, fm in dual if scalar(fm.get("status")) == "reviewed"]
    tracks = {"gut": [], "self": [], "ai": []}
    for _, fm in reviewed:
        g = hit_value(fm.get("gut-hit"))
        if g is not None:
            tracks["gut"].append((None, g))
        for t in ("self", "ai"):
            h = hit_value(fm.get(t + "-hit"))
            c = to_conf(fm.get(t + "-confidence"))
            if h is not None:
                tracks[t].append((c, h))
    rows = []
    for t, items in tracks.items():
        n = len(items)
        confs = [(c, h) for c, h in items if c is not None]
        r = {"track": t, "count": n, "hit_rate": sum(h for _, h in items) / n if n else None,
             "mean_confidence": sum(c for c, _ in confs) / len(confs) if confs else None,
             "brier": sum((c - h) ** 2 for c, h in confs) / len(confs) if confs else None}
        rows.append(r)
    skip_rate = skipped / len(dual) if dual else None
    if a.json:
        print(json.dumps({"dual_total": len(dual), "dual_reviewed": len(reviewed), "skipped": skipped,
                          "skip_rate": skip_rate, "tracks": rows}, ensure_ascii=False, indent=2))
        return 0
    sr = f"{skip_rate:.0%}" if skip_rate is not None else "-"
    print(f"Dual-track notes: {len(dual)} (reviewed: {len(reviewed)}); self-first skipped: {skipped} ({sr})")
    if skip_rate is not None and skip_rate > 0.5:
        print("\n> WARNING: skip rate > 50%, thói quen tự nghĩ trước đang thất bại.")
    if len(reviewed) < MIN_DUAL_REVIEWED:
        print(f"\n> WARNING: chưa đủ dữ liệu ({len(reviewed)} < {MIN_DUAL_REVIEWED} reviewed), mới là giai thoại, "
              "chưa phải phép đo.")
    if not reviewed:
        return 0
    f = lambda v, pct=True: "-" if v is None else (f"{v:.0%}" if pct else f"{v:.3f}")
    print("\n| Track | Count | Hit rate | Mean confidence | Brier |\n|---|---|---|---|---|")
    for r in rows:
        print(f"| {r['track']} | {r['count']} | {f(r['hit_rate'])} | {f(r['mean_confidence'])} | {f(r['brier'], False)} |")
    print("\nNote: `partial` counts 0.5. Gut has no confidence, so no Brier. Brier: 0 is perfect, 0.25 = always guessing 50%.")
    return 0


def validate_one(path):
    problems = []
    try:
        with open(path, "rb") as f:
            text = f.read().decode("utf-8", errors="replace")
    except OSError as e:
        return [f"cannot read: {e}"]
    fm = parse_frontmatter(text)
    if not fm:
        return ["no parsable frontmatter"]
    for k in REQUIRED:
        v = fm.get(k)
        if v is None or v == "" or v == []:
            problems.append(f"missing or empty: {k}")
    if scalar(fm.get("type")) and scalar(fm.get("type")) != "note":
        problems.append("type must be `note` (decisions are identified by the `decision` tag)")
    st = scalar(fm.get("status"))
    if st and st not in ("open", "reviewed"):
        problems.append("status must be open|reviewed")
    if fm.get("confidence") not in (None, "") and to_conf(fm.get("confidence")) is None:
        problems.append("confidence must be a number between 0 and 1")
    if fm.get("review-date") not in (None, "") and to_date(fm.get("review-date")) is None:
        problems.append("review-date must be YYYY-MM-DD")
    if st == "reviewed":
        if not scalar(fm.get("outcome")):
            problems.append("status reviewed but outcome is empty")
        if hit_value(fm.get("prediction-hit")) is None:
            problems.append("status reviewed but prediction-hit not true|false|partial")
    if scalar(fm.get("track")) == "dual":
        sf = scalar(fm.get("self-first"))
        if sf not in ("done", "skipped"):
            problems.append("track dual requires self-first: done|skipped")
        for k in ("self-confidence", "ai-confidence"):
            if scalar(fm.get(k)) and to_conf(fm.get(k)) is None:
                problems.append(f"{k} must be a number between 0 and 1")
        if st == "reviewed" and sf == "done":
            for k in ("self-hit", "ai-hit"):
                if hit_value(fm.get(k)) is None:
                    problems.append(f"reviewed dual-track (self-first done) but {k} not true|false|partial")
    if "tags" not in fm:
        problems.append("missing tags")
    if scalar(fm.get("hub")) != "[[Work]]":
        problems.append('hub should be "[[Work]]"')
    if "decision" not in (fm.get("tags") or []):
        problems.append("tags should include `decision`")
    return problems


def cmd_validate(a):
    bad = 0
    for p in a.paths:
        probs = validate_one(p)
        if probs:
            bad += 1
            print(f"FAIL {p}")
            for x in probs:
                print(f"  - {x}")
        else:
            print(f"OK   {p}")
    return 1 if bad else 0


def main():
    ap = argparse.ArgumentParser(description="Read-only queries over decision notes in 20 Work/Decisions/.")
    ap.add_argument("--root", default=DEFAULT_ROOT, help="vault root (default: parent of .agents)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--root", default=argparse.SUPPRESS, help="vault root (also accepted after the subcommand)")
    s = sub.add_parser("list", parents=[common], help="list decisions")
    s.add_argument("--status", choices=["open", "reviewed"])
    s.add_argument("--json", action="store_true")
    s.set_defaults(fn=cmd_list)
    s = sub.add_parser("due", parents=[common], help="open decisions with review-date <= today")
    s.add_argument("--today", help="override today (YYYY-MM-DD)")
    s.add_argument("--json", action="store_true")
    s.set_defaults(fn=cmd_due)
    s = sub.add_parser("calibrate", parents=[common], help="confidence buckets vs hit rate, Brier score")
    s.set_defaults(fn=cmd_calibrate)
    s = sub.add_parser("scoreboard", parents=[common], help="dual-track: gut vs self vs AI hit rate, Brier, skip rate")
    s.add_argument("--json", action="store_true")
    s.set_defaults(fn=cmd_scoreboard)
    s = sub.add_parser("validate", parents=[common], help="check required fields of decision note(s)")
    s.add_argument("paths", nargs="+")
    s.set_defaults(fn=cmd_validate)
    a = ap.parse_args()
    a.root = os.path.abspath(a.root)
    sys.exit(a.fn(a))


if __name__ == "__main__":
    main()
