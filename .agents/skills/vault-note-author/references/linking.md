# Linking guide

## Resolution
`[[Target]]` resolves by exact file name, then by `aliases:`, then case-insensitively. Basenames must be unique, so prefer short unique titles.

## Syntax
| Syntax | Use |
|---|---|
| `[[Note\|label]]` | custom label (escape `\|` only inside tables) |
| `[[Note#Heading]]` | link to a section |
| `![[Note#Heading]]` | embed a section |
| `![[image.png]]` | embed from `Attachments/` |
| `[text](https://...)` | external URL, never bare |

## Link with a reason
- `Brief gốc: [[MDLZ Mindful Snacking - Media Roundtable Brief]]`
- `Người liên quan: [[Nguyễn Văn A]]`
- `Playbook: [[Media Roundtable - Translator Briefing Playbook]]`
- Under `## Liên quan`: `- [[Note]] - why`

## Hubs
`[[Work]]` for everything under `20 Work/`, `[[Study]]` for `10 Study/`, `[[Reading]]` for `30 Reading/`. A new hub is allowed only when 3 or more notes need it; create `Hubs/<Name>.md` with `type: hub` and a short list of links.

## Inbound links
A note nobody links to is hard to find. After creating a note, add one line to the hub, the client `STATE.md` (Pointers) or the closest related note, and bump that note's `modified:`.

## Moving or renaming
Never delete. Show a dry-run table (old path, new path, notes that link to it), search for `[[Old Name]]` first, then move and fix the links.
