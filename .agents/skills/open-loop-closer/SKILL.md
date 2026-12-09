---
name: open-loop-closer
description: Reconciles open loops across client STATE.md files, unchecked items in recent 20 Work notes and optionally flagged Gmail, proposes a disposition per loop (do, delegate, drop, schedule) and updates STATE after approval. Use when asked to "đóng vòng mở", "đóng việc tồn", "quét việc còn dang dở", "open loops", "cuối tuần dọn việc", "close open loops", "week sweep".
argument-hint: "[client: mdlz|pg|sccvn|bdd|all] [--days 7]"
---

# Open Loop Closer

Mechanical reconciliation of what is still open and who owns it. Reply in Vietnamese. Propose, the user decides.

## Rules

- Every loop gets one disposition: **làm** (do, with a time box), **giao** (delegate, to a named person), **bỏ** (drop, with reason), **hẹn lịch** (schedule, dated). Never invent an owner or date; ask when unknown.
- Ask the user one compact question at a time, giving your recommended answer first.
- Show the exact STATE diff first; write only after approval (or if the user already said "cứ làm").
- Do not tick or delete items inside non-STATE notes. Never delete notes; never edit `.obsidian/`.
- Gmail: use agy's `gmail` plugin with `AGY_ACCOUNT=hanh.pm@brandidasq.com`, readonly commands only. Never send; a reply may only be saved with `gmail mutate create-draft`, and only if the user asks.
- Work notes are confidential: do not paste them to services other than the user's own requested Google Workspace actions.

## Steps

1. **Scan** from the vault root:
   ```
   python3 .agents/skills/open-loop-closer/scripts/scan_open_loops.py [--days 7] [--json]
   ```
   It lists (a) every `## Open loops` line of `20 Work/Projects/*/STATE.md` with age since `since YYYY-MM-DD`, and (b) unchecked `- [ ]` items in `20 Work/` notes modified in the last N days.
2. **Optional Gmail** (only if the user wants it): `gmail readonly search "is:unread newer_than:7d" --max 10` or `"is:starred"`, then `gmail readonly get-thread <THREAD_ID>` for the relevant ones. Each mail that needs action becomes a candidate loop with the mail subject as its link.
3. **Propose dispositions** in a table (format: [references/disposition-table.md](references/disposition-table.md)). Flag loops older than 3 days first and lean to drop or schedule; repeated "làm" is how debt grows. Ask for missing owners/dates, one question at a time.
4. **Show the STATE diff**: exact lines to tick, add, change or remove in each client's `## Open loops`, and the Decisions line for any "bỏ" that was a real decision. Line formats: `.agents/skills/vault-commit/references/state-formats.md`.
5. **Apply after approval**: edit only those lines, set `modified:` to today, keep STATE at 60 lines or fewer. A dropped loop is ticked `- [x] ~~<việc>~~ — bỏ: <lý do>`, then removed on the next cleanup.
6. **Hand off**: suggest running `vault-commit`. Do not commit here.

## Example

STATE line `- [ ] PO bài VietnamNews — Buu To Gia (MDLZ) — since 2026-11-04 ...` is 35 days old. Proposed: **hẹn lịch** 2026-12-11, owner Hạnh nhắc Buu To Gia lần 2 qua mail (soạn draft bằng `gmail mutate create-draft` nếu Hạnh muốn). After approval, update the line with the new date; nothing else changes.

## Common issues

- Scan shows many unchecked items from checklists in templates or playbooks: ignore notes that are not about live work and say so.
- No STATE for a client: report it; do not create one unless the user asks (AGENTS.md defines STATE).
- Nothing old: report that as a good result.
