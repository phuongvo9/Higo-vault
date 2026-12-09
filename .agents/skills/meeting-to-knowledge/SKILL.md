---
name: meeting-to-knowledge
description: Turns one meeting transcript or raw meeting note into Decisions, Actions with owner and due date, Open questions and Knowledge candidates, linked to existing People notes. Use when the user says "process this meeting", "meeting to knowledge", "extract actions from this transcript", "xử lý transcript", "xử lý cuộc họp", "rút action từ cuộc họp", "biên bản họp".
argument-hint: "[path-to-transcript-or-note | pasted text] [--mode transcript|notes]"
---

# Meeting to Knowledge

**Role**: processes exactly ONE meeting. The value is not a summary but forcing every action to have an owner and a due date, so no action is born as a dead open loop.

## Permission level

Draft first: show the exact content (new note or marker block), and write only after approval (or directly if the user said "proceed" / "không cần hỏi", printing it first).

## Input

- `source` (required) — path to a transcript or raw meeting note, or pasted text.
- `--mode transcript` — source is a transcript or chat export: create a NEW note `YYYY-MM-DD Meeting - <title>.md` in `20 Work/Meetings/`.
- `--mode notes` — source is the user's own raw note: append a managed block into it. If mode is omitted: transcript for exported chats/ASR text, notes for hand-written notes; state the guess.

---

## Rules

> **CRITICAL — read before doing anything else.**

- Content stays inside the vault. Never send anything to an external service. Store signal, not noise: never paste the full chat.
- Never guess owner or due. Missing values are written `owner: ?` / `due: ?` and listed as questions to the user.
- Resolve participants to EXISTING notes only: search `20 Work/People/` by filename and `aliases:` (e.g. `[[An]]`). Never create person notes; unresolved people stay plain text.
- In `notes` mode write ONLY between `<!-- meeting-to-knowledge:start -->` and `<!-- meeting-to-knowledge:end -->`. Re-run replaces only inside the markers; the rest of the note is never edited. If markers are absent, append them at the end.
- In `transcript` mode never overwrite an existing meeting note. Frontmatter: `date`, `modified`, `type: meeting`, `tags:` (kebab-case YAML list), `hub:` (one existing hub), `source:`, `ai-generated: true`. Never set `verified:`.
- Do not create decision notes or atomic notes yourself. Knowledge candidates are listed only; the user decides which become notes.
- Never delete notes, never edit `.obsidian/`, do not translate content to another language.
- Do not write personal reflections or lessons in the user's voice.

---

## Procedure

Work through these steps in order, with the source path and mode resolved first.

1. **Read source and identify meta.** Read the source (path or pasted text). Determine date (from filename, frontmatter or content), title, mode, and participants. Resolve each participant to an existing note in `20 Work/People/` by filename and `aliases:`. Record unresolved names as plain text.
2. **Extract the four sections** using `references/meeting-note-template.md`:
   - Decisions: what was decided, by whom, rationale in one line.
   - Actions: table with Action / Owner / Due; `?` where missing.
   - Open questions: unresolved items, plus one "Questions for you" line per `?` owner/due.
   - Knowledge candidates: reusable facts only.
3. **Show the draft and ask.** Print the exact result: the new file path and content (transcript mode) or the marker block and target path (notes mode). Ask the user to fill the `?` owners/dues and approve. Skip asking only if the user said proceed (then still print it).
4. **Write after approval.** Transcript mode: create `20 Work/Meetings/YYYY-MM-DD Meeting - <title>.md` (hub copied from the source or an existing hub in `Hubs/`). Notes mode: insert or replace the marker block. Report the path.
5. **Report the metric:** actions with owner and due out of total (e.g. 3 of 4).

### Example

Source: `00 Inbox/Team planning chat.md` (mode `notes`). Decision: move the release to next Friday (decided by [[An]]; Bình agreed, no note, plain text). Action: "Update the release checklist" owner Bình, due 2026-03-06; action "Tell the client about the new date" owner `?`, due `?`, which becomes a question to the user. Result: a marker block appended to the note; 1 of 2 actions complete.

---

## Common issues

**Name matches several People notes:** list the candidates and ask; do not pick.

**No date found:** ask the user; do not default to today silently.

**Transcript is very long or noisy:** extract only decisions, actions, questions and knowledge; omit small talk.

**Source already has a marker block:** replace its content in place; report that it was a re-run.

---

## Success metric

Percentage of extracted actions that have both owner and due date.
