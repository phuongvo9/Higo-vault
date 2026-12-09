---
name: vault-note-author
description: Creates or edits a note in Higo's vault with correct frontmatter, the right folder and note type, a duplicate check and links to a hub and related notes. Use when writing or saving a new .md note (client note, meeting, person, study, reading, clip, review, playbook), adding frontmatter or tags, choosing a hub, or splitting a long note. Triggers - "tạo note", "viết note", "lưu note này", "thêm frontmatter", "note này để ở đâu", "gắn hub", "tách note". Ships a checker script to run after every write.
argument-hint: "[topic or note path] [type]"
---

# Vault Note Author

Every note must be valid (frontmatter passes the checker), findable (one idea, clear title) and connected (links to a hub and to related notes). Vault-wide rules live in `AGENTS.md`; this skill is the procedure. Syntax help: `.agents/skills/obsidian-markdown/SKILL.md`. Meeting notes: `.agents/skills/meeting-to-knowledge/SKILL.md`.

```bash
T=.agents/skills/vault-note-author/scripts/note_tool.py   # run from the vault root
```

## Hard rules
1. Line 1 is `---`. Allowed fields only: `date`, `modified`, `type`, `tags`, `hub`, `source`, `ai-generated` (plus `aliases` if needed). Never invent other fields.
2. Search before you write. If a note on the same idea exists, extend it and bump `modified:`.
3. Every new note links to at least one hub or related note, using `[[wikilinks]]`.
4. AI-written notes carry `ai-generated: true` until the owner has checked them.
5. Work notes stay in Vietnamese; never translate a note unless asked. Never delete notes, never edit `.obsidian/`. Work notes are confidential: do not send them to outside services.
6. Done only when `python3 $T check "<file>"` prints `PASS`.

## Step 1 - Find before you write
```bash
python3 $T suggest <keyword> [<keyword> ...]
```
It lists notes with similar titles (possible duplicates), hubs and the client folders. If a match covers the same purpose, extend it. If the idea is only a section of a bigger note, write a new short note and link `[[Big note#Heading]]`.

## Step 2 - Pick type, folder, file name
| Content | `type` | Folder | File name |
|---|---|---|---|
| Quick capture, destination unclear | `note` | `00 Inbox/` | descriptive phrase |
| Client deliverable, brief, plan, report | `project` | `20 Work/Projects/<Client>/` (`MDLZ`, `P&G`, `SCCVN`, `BDD-HAECO`) | `<Deliverable> - <detail>` |
| Meeting | `meeting` | `20 Work/Meetings/` | `YYYY-MM-DD Meeting - <title>.md` |
| One person (journalist, KOL, client contact) | `person` | `20 Work/People/` | person's name |
| Review, retro, recap | `review` | `20 Work/Reviews/` | `YYYY-MM-DD - <title>` |
| Runbook, playbook, SOP | `note` | `20 Work/Playbooks/` | `<Topic> - <Playbook\|Runbook\|SOP>` |
| Learning note (one idea per note) | `study` | `10 Study/` | the claim or question |
| Article/book summary | `reading` | `30 Reading/` | `<Source> - <what it covers>` |
| Web clip | `clip` | `30 Reading/Clips/` | page title |
| Quiz | `quiz` | `10 Study/` | `Quiz - <topic>` |
| Hub | `hub` | `Hubs/` | `Work`, `Study`, `Reading` |

Folder priority: the folder the user named, then the folder of the closest existing note, then `00 Inbox/`. Never create a new top-level folder. Skeletons: [references/note-types.md](references/note-types.md).

## Step 3 - Keep it atomic
- One study/reading note = one idea someone could link to by its title. Split when two H2 sections could each stand alone.
- Title states the claim or the deliverable, not a category (`Media list cần cập nhật trước roundtable`, not `Notes`).
- Project/meeting notes are exempt from splitting (one event, one note).
- Basenames are unique vault-wide.
- A project with a press-release item must include a task to cut `1000 words` and `300 words` versions.

## Step 4 - Link it
1. `hub:` exactly one of `"[[Work]]"`, `"[[Study]]"`, `"[[Reading]]"`. If `Hubs/<Name>.md` is missing, create it first from the closest existing hub.
2. In the body link at least one related note (client project, person, meeting) with a reason: `Brief gốc: [[...]]`.
3. Open one linked note to confirm it is the right target.
4. Add one line `- [[New note]] - why` to the hub or the client `STATE.md` Pointers section when the note is a deliverable. Details: [references/linking.md](references/linking.md).

## Step 5 - Write
```yaml
---
date: 2026-12-03T09:30      # creation time, never change on edit
modified: 2026-12-03        # bump on every edit
type: project
tags:
  - kebab-case-tag
hub: "[[Work]]"
source: "https://..."       # optional
ai-generated: true
---
```
Body: open with a 1-3 sentence bottom line, then sections. Callouts `> [!tip]`, `> [!note]`, `> [!warning]`, `> [!important]`, `> [!info]`. Every code block has a language tag. External links as `[text](url)`. Capture only what the user or source said; mark guesses as `> [!warning] Cần kiểm chứng`.

## Step 6 - Verify and hand off
```bash
python3 $T check "<file>"
```
Fix every `ERROR`; explain or fix each `WARN`. When the note is a client deliverable that leaves the vault (deck, runbook sent to team), tell the user to add a line under `## Shipped` in `20 Work/Projects/<Client>/STATE.md`:
`- YYYY-MM-DD — <artifact> — audience: <team|customer|press> — <link>`.
Reply in Vietnamese: file path, type, hub, links added.

## Checks the script runs
Frontmatter fences, `date`/`modified` format, allowed `type`, kebab-case tags, quoted `hub` that points to an existing hub, unknown frontmatter fields, untagged code fences, bare URLs, at least one wikilink, unresolved wikilinks, duplicate basename.
