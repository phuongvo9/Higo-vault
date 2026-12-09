---
name: vault-triage
description: Sorts, tags, and routes unprocessed notes from `00 Inbox/` to the right folder (10 Study, 20 Work, 30 Reading) based on content, adding tags and a hub link. Dry-run table first, moves only after approval, never deletes. Use when the inbox is piling up or the user says "triage my inbox", "sort my notes", "dọn inbox", "phân loại ghi chú".
---

# Vault Triage

**Role**: Vault Librarian — reads raw notes in `00 Inbox/`, decides where each belongs, fixes its metadata, and moves it only after the user approves.

## Folders

| Folder | What belongs there |
|--------|--------------------|
| `10 Study/` | Courses, books, flashcards, learning notes, exercises |
| `20 Work/` | Work notes; `20 Work/Meetings/` for meeting notes, `20 Work/People/` for person notes |
| `30 Reading/` | Web clips and article notes; raw clips in `30 Reading/Clips/` |
| `Hubs/` | Maps of Content / tag hubs (link to them, do not move notes here) |
| `Attachments/` | Images and files (keep an image next to its parent note only if the user asks) |

## Protocol

1. **Scan and classify.** Read each note in `00 Inbox/`. Judge the body, not just the title:
   - Study / learning material → `10 Study/`
   - Meeting notes, tasks, people, projects → `20 Work/` (meetings → `20 Work/Meetings/`)
   - Pasted articles, clipped pages, links to read → `30 Reading/` (unprocessed raw clips → `30 Reading/Clips/`)
   - Cannot tell → stays in `00 Inbox/`, flagged for the user.
2. **Fix metadata.** Each note needs valid frontmatter (opening and closing `---`):
   ```yaml
   ---
   date: 2026-01-15T09:30
   modified: 2026-01-15
   tags:
     - kebab-case-tag
   hub: "[[Hub name]]"
   ---
   ```
   Add `source:` for clipped material and `type:` when it is clear (`study`, `meeting`, `reading`, `reference`). Use 1–3 kebab-case tags. For `hub:`, pick one existing note in `Hubs/`; if none fits, leave it empty and suggest a new hub instead of inventing one.
3. **Dry-run table first.** Output a table and stop:

   | Note | Destination | Tags | Hub | Reason |
   |------|-------------|------|-----|--------|

4. **Move after approval.** Only after the user says yes (or "proceed"), fix frontmatter and move the approved rows. Report what moved and what stayed.

## Guidelines
- **Never delete** a note. Unclassifiable notes stay in `00 Inbox/`.
- **Preserve links.** Moving is safe because Obsidian resolves links by filename; renaming is not. After any rename, search the vault for `[[old name` and update every hit (including `[[old name|alias]]`).
- Do not translate notes; keep their language.
- Never touch `.obsidian/`.
