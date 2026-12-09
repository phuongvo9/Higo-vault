---
name: incident-to-runbook
description: Turns a finished PR event, crisis, or repeated procedure into a draft runbook, SOP, or "Do-Not-Repeat" row, with Failed Attempts and automation candidates, saved in 20 Work/Playbooks/. Modes runbook, sop, do-not-repeat. Use after a media roundtable, press release distribution, social crisis monitoring (e.g. the Cosy "dậy thì sớm" case), event logistics, or a client visit. Triggers - "viết playbook", "tổng kết sự kiện thành quy trình", "rút kinh nghiệm", "viết runbook", "làm SOP", "ghi vào Do Not Repeat", "lần sau đừng lặp lại".
argument-hint: "[note path(s) or event name] [--mode runbook|sop|do-not-repeat]"
---

# incident-to-runbook

Turns the notes of ONE finished event, crisis or repeated procedure into reusable knowledge: a draft runbook, an SOP, or one Do-Not-Repeat row. AI writes the proposal; the owner confirms the truth. Output is always a draft.

Existing examples to imitate and link, not copy:
- `20 Work/Playbooks/Media Roundtable - Translator Briefing Playbook.md`
- `20 Work/Projects/P&G/P&G Mid-Autumn Visit 2026 - PR Operations Runbook.md`

Frontmatter, linking and hub rules: `.agents/skills/vault-note-author/SKILL.md`.

## Input
- `target` (required): note paths, or an event name to search for (meeting notes, recap, transcript, brief, STATE.md).
- `--mode`: `runbook` (default for an event or crisis), `sop` (same procedure seen in 2 or more notes), `do-not-repeat`. Infer from the request; ask one compact question only if truly ambiguous.

Escalation ladder: seen once = a Do-Not-Repeat row; twice = runbook or SOP; three times = automation candidate. A high-stakes crisis (press, client reputation) gets a runbook at the first occurrence.

## Rules
- **Draft only.** Frontmatter `type: note`, `ai-generated: true`, `tags` include `playbook` (or `runbook`/`sop`) and the client. Do not mark anything as verified or reviewed; the owner decides.
- **Every step cites a source** (`<- [[note]]`, section). A step with no source gets `> [!warning] Chưa kiểm chứng`. Never state a step more confidently than the evidence.
- **Never automate judgment.** Automation candidates only cover evidence collection, timelines, checklists, monitoring digests and drafts. Decisions such as "auto-reply to a negative comment" or "auto-send a statement" are listed as `rejected` with the reason.
- **No duplicates.** Search `20 Work/Playbooks/` and the client folder for a playbook on the same topic. If one exists, propose a diff to it; never create a second.
- `Do Not Repeat` rows are append-only: add at the end, never edit, reorder or delete old rows; IDs continue the last `DNR-NNN`.
- Show the full draft (or diff) in chat first. Write only after approval, or when the user said "làm luôn" / "proceed".
- Do not translate Vietnamese notes. Headings follow the templates; body language follows the sources.
- Confidential: client data stays in the vault; no external services. Never delete notes; never edit `.obsidian/`.
- If the work leaves the vault (runbook sent to the team), tell the user to add to `20 Work/Projects/<Client>/STATE.md` under `## Shipped`: `- YYYY-MM-DD — <artifact> — audience: <team|customer|press> — <link>`.
- A runbook for a press-release flow must include a step to cut `1000 words` and `300 words` versions.

## Procedure
Work through these in order.

1. **Gather.** Resolve the target to a note set: search `20 Work/` for the event name; read frontmatter then body; follow one hop of wikilinks that matter (brief, transcript, recap, people). Output a source list.
2. **Extract facts**, one source per line: timeline (planned vs actual), what went wrong or nearly did, hypotheses and what confirmed or refuted them, the fix or workaround, failed attempts and wrong turns, roles involved, open questions. Mark unproven items open. Do not invent.
3. **Check for existing playbook** in `20 Work/Playbooks/`, the client folder, and a `Do Not Repeat` note. Decide: new file, or diff to an existing one.
4. **Draft by mode.**
   - `runbook`: [references/runbook-template.md](references/runbook-template.md) -> `20 Work/Playbooks/<Topic> - Runbook.md` (use the situation in the title, not a date).
   - `sop`: [references/sop-template.md](references/sop-template.md) -> `20 Work/Playbooks/<Topic> - SOP.md`; require 2 or more occurrences, otherwise say so and suggest a Do-Not-Repeat row.
   - `do-not-repeat`: 1-3 rows per [references/do-not-repeat-format.md](references/do-not-repeat-format.md), appended to `20 Work/Playbooks/Do Not Repeat.md`. In runbook/sop mode also propose rows for its Do Not Repeat section.
5. **Approve, then write.** Write the new file or append the rows. Touch no other note. Do not commit unless asked.
6. **List automation candidates.** Table: `task | why repeated | minutes per occurrence | frequency | evidence`. Include rejected judgment-automation with reasons. Do not create a backlog note unless asked.

## Example
`incident-to-runbook "MS Roundtable 2026-12-08" --mode runbook` -> sources: roundtable brief, translator brief, transcript, recap, MDLZ `STATE.md`; existing translator playbook is linked, not copied. Proposed file: `20 Work/Playbooks/Media Roundtable - Day-of Runbook.md`, plus a row such as "Không gửi brief cho phiên dịch sau ngày T-1 vì họ không kịp học thuật ngữ; thay bằng gửi T-3".

Social crisis (Cosy "dậy thì sớm"): runbook sections = trigger signals, monitoring checks, holding statement approval chain (who decides), escalation to client, log of what was said when.

## Common issues
- **Playbook already exists:** propose a diff; do not create `... 2.md`.
- **Event still running or root cause open:** write open questions under Chẩn đoán with a warning callout; do not state a cause as fact.
- **No source notes, only a topic:** ask once for the note path, then proceed.
- **Notes in several client folders:** use the main note's client; state the assumption in one line.
