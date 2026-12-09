---
name: before-you-start
description: Read-only brief on prior work, people, decisions, open loops and risks before starting a task, client call or meeting, using the client STATE.md, the vault, git history and optionally recent Gmail. Use when asked "before you start", "trước khi bắt đầu", "chuẩn bị họp", "brief me về MDLZ", "mình đã làm việc này chưa", "meeting prep", "have we done this before".
argument-hint: "[task | client | meeting title]"
---

# before-you-start

The moment before starting is when an old note is most valuable. Search, then give a short brief in chat. Aim for under 2 minutes. Output in Vietnamese.

## Rules

- Read-only. Write nothing unless the user explicitly asks to save the brief (then `00 Inbox/Brief - <topic>.md` with the standard frontmatter, `type: note`, `hub: "[[Work]]"`, `source:` list, `ai-generated: true`).
- Every claim cites a note path, a Gmail subject, or a short commit hash. Nothing found: write `không tìm thấy`. Never invent.
- Say why each hit matches (same client, same person, same deliverable). Mark sources that are drafts or `ai-generated: true`.
- Do not translate Vietnamese notes. Never edit `.obsidian/`; never commit; work notes are confidential.
- Gmail: agy's `gmail` plugin with `AGY_ACCOUNT=hanh.pm@brandidasq.com`, readonly commands only. Never send.

## Steps

1. **Pick the client** from the query (`MDLZ`, `P&G`, `SCCVN`, `BDD-HAECO`) and read `20 Work/Projects/<Client>/STATE.md` if it exists. If its `modified:` is older than 7 days, say the STATE may be stale.
2. **Search the vault and git**:
   ```
   python3 .agents/skills/before-you-start/scripts/find_prior_work.py "<query>" [--since 2026-01-01] [--limit 20] [--json]
   ```
   It scores note titles, aliases, headings and body, flags Playbook / Decision / STATE / Review / press / media paths, and lists matching commits. Also check `20 Work/People/`, `20 Work/Meetings/`, `20 Work/Playbooks/` directly when the query names a person or meeting.
3. **Read the top 3 to 5 hits fully**, and follow `[[wikilinks]]` up to two hops when needed to be accurate.
4. **Optional Gmail**: if useful, `gmail readonly search "<keywords> newer_than:30d" --max 10`, then `gmail readonly get-thread <THREAD_ID>` for the latest thread. Skip when the user wants vault only.
5. **Write the brief** (at most 20 lines) per [references/brief-template.md](references/brief-template.md): Bối cảnh, Người liên quan, Quyết định trước đó, Việc đang mở, Rủi ro, Con trỏ. Name gaps explicitly ("chưa có decision note").

## Example

Query "chuẩn bị họp follow-up MDLZ Mindful Snacking roundtable": read MDLZ STATE; the script surfaces the translator brief and the 2026-12 roundtable workstream note; open loops include the VietnamNews PO and the 1000/300-word press release cut. The brief lists these with paths and notes that no decision note exists for the media list.

## Common issues

- Too many generic hits: add a client, person or deliverable name, or use `--since`.
- No hits: say so, list the keywords searched, suggest a broader query.
- Brand-new topic: tell the user a brief adds little and stop.
