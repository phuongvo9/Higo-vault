# Meeting note template

Used for both outputs: the managed block appended to a raw note, and the body of a new `YYYY-MM-DD Meeting - <title>.md` in `20 Work/Meetings/`.

## Managed block (mode `notes`)

Idempotent: re-running replaces only what is between the markers.

```markdown
<!-- meeting-to-knowledge:start -->
## 🗒️ Meeting digest (AI-generated, chưa verified)

**Date:** 2026-03-02 · **Participants:** [[An]], Bình (no note)

### Decisions
- Move the release to next Friday — decided by An, accepted by Bình

### Actions
| Action | Owner | Due |
|---|---|---|
| Update the release checklist | Bình | 2026-03-06 |
| Tell the client about the new date | ? | ? |

### Open questions
- Does the new date clash with the holiday freeze? (owner: ?)
- Questions for you: who tells the client, and by when?

### Knowledge candidates
- The release checklist must be re-approved whenever the date moves
<!-- meeting-to-knowledge:end -->
```

## New note (mode `transcript`)

Filename `YYYY-MM-DD Meeting - <title>.md`, in `20 Work/Meetings/`.

```markdown
---
date: 2026-03-02T10:00
modified: 2026-03-03
type: meeting
tags:
  - meeting
  - release-planning
hub: "[[Release Planning]]"
source: "[[Team planning chat]]"
ai-generated: true
---

# Meeting — <title> (YYYY-MM-DD)

Source: [[<transcript note>]] · Participants: ...

(then the Decisions / Actions / Open questions / Knowledge candidates sections exactly as in the managed block above, without the markers)
```

## Rules

- Hub choice for `hub:`: reuse the hub of the source's note (copy from the source frontmatter); never invent a hub that does not exist in `Hubs/`.
- Never set `verified:`. Always `ai-generated: true` and `source:`.
- Decisions state who decided. Actions use `?` for missing owner or due, never a guess; each `?` is repeated under Open questions as a question for the user.
- Store signal, not noise: no pasted full chat, no greetings, no small talk.
- Content stays in the vault.
