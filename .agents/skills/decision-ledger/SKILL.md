---
name: decision-ledger
description: Logs a decision as a note with a verifiable expected outcome, confidence and review date, reviews decisions when due, and checks calibration of confidence against hit rate. Use when asked to "ghi quyết định", "log this decision", "decision review", "quyết định đến hạn xem lại", "mình đoán chuẩn không", "calibrate", "ghi lại quyết định này".
argument-hint: "[new|review|calibrate] [topic or path]"
---

# Decision Ledger

Closes the loop Decision, Outcome, Learning. Notes live in `20 Work/Decisions/` and each also gets one line in the client's STATE. Reply in Vietnamese; this skill's instructions stay in English.

## Rules

- **Draft, show, then write.** Show the full note and path; write only after approval. `scripts/ledger.py` is read-only.
- **Reject vague expectations.** "Mọi thứ sẽ tốt" is invalid. Ask one compact question at a time, recommended answer first: "tốt nghĩa là gì, đo bằng gì, đến ngày nào?". `confidence` = probability that exactly one verifiable `expected-outcome` comes true.
- **Never rewrite history.** `review` only appends `## Review` and sets `outcome`, `prediction-hit`, `status`, `modified`. Never edit the original context, options, choice, `confidence`, `expected-outcome`, `assumptions`.
- **Never change `confidence` yourself**; at most suggest a calibration change.
- **Resulting check**: judge the reasoning given what was known then, not just the result.
- Leave `### Bài học` empty for the owner to write.
- Small reversible decisions (đổi tên file, thử một công cụ) do not need an entry; say so.
- Never delete notes, never edit `.obsidian/`, do not translate Vietnamese notes. Commits only via `vault-commit`.

## Note format

File: `20 Work/Decisions/YYYY-MM-DD Decision - <title>.md`. Frontmatter: `date`, `modified`, `type: note`, `status: open|reviewed`, `confidence` (0-1), `expected-outcome`, `review-date`, `assumptions` (list), `outcome`, `prediction-hit` (true|false|partial), `tags` (kebab-case, includes `decision` and the client, e.g. `mdlz`), `hub: "[[Work]]"`, `source`, `ai-generated: true` when the agent drafted it. Template and worked example: [references/decision-note-template.md](references/decision-note-template.md).

## Mode `new`

1. Gather, skipping what the user already said: context, at least 2 options, chosen option and why, 2-3 verifiable assumptions, one verifiable expected outcome with a measure and a date, `review-date` (default about 30 days), confidence %. Infer the client; ask only if ambiguous.
2. If confidence is 80% or more or stakes are high, offer a premortem: "6 tháng sau quyết định này thất bại, câu chuyện khả dĩ nhất là gì?" It must name which assumption breaks; otherwise discard it.
3. Show the note, write after approval, then run `python3 .agents/skills/decision-ledger/scripts/ledger.py validate "<path>"`.
4. Add one line at the top of `## Decisions` in `20 Work/Projects/<Client>/STATE.md` (format in `.agents/skills/vault-commit/references/state-formats.md`) linking `[[<note name>]]`; set STATE `modified:`.

## Mode `review`

1. `python3 .agents/skills/decision-ledger/scripts/ledger.py due` lists open decisions whose `review-date` has passed. None: say so and stop.
2. For each: restate expected outcome, confidence, assumptions; ask the actual outcome, which assumption failed, and whether the reasoning was sound given what was known. After the user approves the diff, set `outcome`, `prediction-hit`, `status: reviewed`, `modified`, and append `## Review - <date>` with facts only (Outcome thực, Lỗi dự đoán, Assumption sai).

## Mode `calibrate`

Run `python3 .agents/skills/decision-ledger/scripts/ledger.py calibrate`. Show the table (buckets 50-59 to 90-100: count, hit rate, gap, Brier; `partial` = 0.5). Relay the warning when fewer than 20 are reviewed ("chưa đủ dữ liệu, mới là giai thoại"). Give one concrete reading, e.g. "nhóm 80% chỉ đúng 60%: khi thấy 80% hãy ghi 60-65%".

## Script reference

`ledger.py list [--status open|reviewed] [--json]`, `due [--today YYYY-MM-DD] [--json]`, `calibrate`, `validate <path>...`. Global `--root <dir>`. Works with zero decision notes (reports 0). Standard library only.

## Example

"Ghi quyết định: giao Thu (BDD) làm demo frame cho Talkshow MS, mình 70% chắc, xem lại 20/12." Missing measure, so ask: "demo frame được MDLZ duyệt trước 2026-12-20, đúng không?" Then draft `20 Work/Decisions/2026-12-09 Decision - Giao BDD demo frame Talkshow MS.md` with `confidence: 0.7`; below 80%, skip premortem.
