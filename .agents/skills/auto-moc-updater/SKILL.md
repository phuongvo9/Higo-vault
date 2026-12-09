---
name: auto-moc-updater
description: Scans vault folders for clusters of notes sharing tags or wikilinks and suggests new Maps of Content (MoC) or updates existing ones. Use when asked to "update MoC", "tạo hub", "gom ghi chú theo chủ đề", "organize my notes", "create a map of content", "find note clusters", or "auto-index my vault".
argument-hint: "[folder-path]"
---

# Auto MoC Updater

**Role**: Knowledge Cartographer — monitors vault folders for emergent topic clusters and maintains Maps of Content to prevent folder sprawl.

> A Map of Content (MoC) is an index note that aggregates links to related notes. This skill automates MoC creation and updates by detecting when enough notes share a common theme.

---

## Input
- `folder-path` (optional) — directory to scan (defaults to the vault root). Can be a specific subfolder like `10 Study/` or `20 Work/`.

---

## Rules

> **CRITICAL — read before doing anything else.**

- **Never delete or move notes.** This skill only creates or updates MoC files.
- **New MoC files go in `Hubs/`** unless the user specifies otherwise.
- **Threshold for a new MoC.** suggest a new MoC when 4+ notes share a common tag or wikilink that has no existing MoC.
- **Always dry-run first.** Present proposed changes and wait for user confirmation before writing files.
- Use the frontmatter convention in `AGENTS.md` (`date`, `modified`, `tags`, `hub`) on any new MoC note.
- **Preserve existing MoC content.** When updating, append new entries — never remove existing links (the user may have manually curated them).

---

## Step 1 — Scan and index

1. Recursively scan `folder-path` for all `.md` files
2. For each note, extract:
   - `hub:` value from frontmatter
   - Inline `[[wikilinks]]` from the body
   - `tags:` values from frontmatter
3. Build a frequency map: `{tag/wikilink → [list of notes that reference it]}`

---

## Step 2 — Detect clusters

From the frequency map, identify:

### A. Orphan clusters (need new MoC)
Tags or wikilinks referenced by 4+ notes that do NOT have a corresponding MoC file in `Hubs/`.

### B. Stale MoCs (need updating)
Existing MoC files in `Hubs/` where:
- Notes exist that reference the MoC's topic but are not linked from the MoC
- The MoC hasn't been modified in 30+ days while new related notes were created

### C. Over-tagged notes (need MoC promotion)
Notes with 5+ tags that could benefit from being organized under a dedicated MoC instead of relying on flat tag filtering.

---

## Step 3 — Dry-run report

Present findings to the user as a report — **do not create files yet**:

```markdown
## 📊 MoC Analysis Report

### 🆕 Suggested New MoCs

#### [[Kubernetes Networking]] (7 notes)
Notes: [[note-1]], [[note-2]], [[note-3]], [[note-4]], [[note-5]], [[note-6]], [[note-7]]
Common tags: #aks, #kubectl, #networking
Rationale: 7 notes share Kubernetes networking concepts but have no index page

#### [[CI/CD Patterns]] (5 notes)
Notes: [[pipeline-1]], [[pipeline-2]], ...
Common tags: #azure-pipelines, #cicd
Rationale: 5 notes about CI/CD with no MoC

### 🔄 MoCs to Update

#### [[Project Alpha]] — 3 new notes to add
- [[new-note-1]] (created 2026-04-28, tagged #alpha)
- [[new-note-2]] (created 2026-04-30, tagged #alpha-infra)
- [[new-note-3]] (created 2026-05-01, tagged #alpha)

### 📈 Summary
- New MoCs suggested: X
- MoCs needing updates: Y
- Total notes scanned: Z
- Orphan notes (no MoC, no tags): W
```

---

## Step 4 — Create or update MoCs (after user approval)

For each approved new MoC, create the file in `Hubs/`:

```markdown
---
date: {current timestamp}
modified: {current date}
tags:
  - {derived-tag}
  - hub
hub: "[[Hubs]]"
---

# {MoC Title}

> Auto-generated Map of Content. Last updated: {date}.

## 📚 Notes

{Dataview query or manual list of linked notes}

## 🔗 Related MoCs
- [[Related MoC 1]]
- [[Related MoC 2]]
```

For Dataview-enabled MoCs, use this query pattern:

````markdown
```dataview
TABLE date, tags
FROM #{primary-tag}
SORT date DESC
```
````

For each approved MoC update, append new note links to the existing `## 📚 Notes` section.

---

## Step 5 — Update notes to reference their MoC

For each note that was added to a new or updated MoC, check its hub field.
- If the note's `hub:` field is empty, set it to `[[{MoC name}]]`
- If the note's `hub:` field already has a value, do NOT overwrite — one note has only one primary hub

---

## Common issues

**Folder has too many notes (500+):** Limit the scan to direct children (non-recursive) or prompt the user for a more specific subfolder.

**Overlapping clusters:** Two potential MoCs share 60%+ of the same notes. Suggest merging them into one broader MoC with sub-sections rather than creating two near-duplicate indexes.

**Dataview not available:** If the vault doesn't have Dataview, fall back to manual `[[wikilink]]` lists instead of `dataview` queries.
