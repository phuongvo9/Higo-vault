---
name: vault-broken-link-fixer
description: Scans the vault for dangling `[[wikilinks]]` (links to notes that don't exist) and proposes fixes via fuzzy filename match and frontmatter alias lookup. Dry-run only — never edits notes without explicit confirmation. Use when asked to "find broken wikilinks", "fix dangling links", "repair broken references", "show me link rot", "check for missing notes", or "tìm link hỏng".
argument-hint: "[scope-folder]"
---

# Vault Broken Link Fixer

**Role**: Link-Rot Inspector — surfaces every dangling `[[wikilink]]` in the vault, proposes the closest plausible target via fuzzy match + alias lookup, and produces a dry-run report. Never auto-edits source notes.

> A wikilink resolves when a note with that filename (without `.md`) exists anywhere in the vault, or when a note lists the name under `aliases:` in its frontmatter.

---

## Input
- `scope-folder` (optional) — directory to scan. Default: vault root. Common scopes: `10 Study/`, `20 Work/`, `30 Reading/`.

---

## Rules

> **CRITICAL — read before doing anything else.**

1. **Read-only on source notes.** This skill produces a report. It MUST NOT edit any `.md` note without explicit per-edit user confirmation. Bulk auto-edit is forbidden.
2. **Report goes to `00 Inbox/`** as `broken-links-report-<YYYYMMDD>.md`.
3. **Excluded from the scan:** `.obsidian/`, `.agents/`, `.trash/`, `Templates/` (templates intentionally contain placeholder wikilinks like `[[YYYY-MM-DD]]`), and anything inside fenced code blocks or inline code.
4. **Confidence-grade every suggestion.** Never propose a fix without labeling its confidence (`high`, `medium`, `low`). The user decides.
5. **Preserve aliases** — when suggesting a rename, account for the source link possibly using the pipe form `[[Target|Display]]`.

---

## Step 1 — Enumerate all wikilinks

1. Search `<scope-folder>/**/*.md` with this wikilink regex (also matches `![[embeds]]`):
   ```regex
   \[\[([^\]|#^]+)(?:[#^][^\]|]*)?(?:\|[^\]]*)?\]\]
   ```
   Group 1 is the target name (alias- and anchor-stripped).
2. For each hit, capture:
   - Source file path
   - Line number
   - Raw match (`[[…]]`)
   - Target name (alias-stripped, anchor-stripped)
3. Dedupe `(source_file, target_name)` pairs — same link mentioned 5× in one file is one entry.

---

## Step 2 — Resolve each target

For each unique target name:

1. Look for a file named `<target>.md` anywhere in scope (case-sensitive), then for a note with the target in its `aliases:` list.
2. Bucket the result:
   - **`resolved`** — drop (not broken).
   - **`unresolved`** — keep for Step 3.

---

## Step 3 — Propose fixes for unresolved links

For each unresolved target, run these probes in order and stop at the first hit:

### Probe A — Case-insensitive filename match (confidence: **high**)
`file_search` for `**/<target>.md` with case-insensitive comparison. If a file exists with the same name but different casing, that's almost certainly the intended target.

### Probe B — Alias match (confidence: **high**)
`grep_search` for the target string inside any `aliases:` YAML block:
```regex
^\s*-\s*["']?<escaped_target>["']?\s*$
```
For each candidate, read its frontmatter and confirm the alias is present.

### Probe C — Levenshtein distance ≤ 2 on filenames (confidence: **medium**)
Enumerate all `.md` filenames (without extension) in the vault. Find ones within edit distance 2 of the target. Common cases this catches: typos, missing spaces, plural/singular.

> The agent does not need to implement Levenshtein from scratch — for small candidate sets (under 100 plausible matches), compare by eye using a simple heuristic: same length ± 2, share ≥ 70% characters in the same positions.

### Probe D — Substring match (confidence: **low**)
`file_search` for `**/*<target>*.md` AND for `**/<first-word>*.md`. Reports any filename that contains the target as a substring.

### Probe E — Unresolved (confidence: **none**)
If all probes fail, mark the link as truly orphaned. Likely action: create the note (frontmatter per `AGENTS.md`), OR remove the link.

---

## Step 4 — Group by source file

Reorganize the unresolved+suggested list into `{source_file → [broken_links]}` so the user can fix one file at a time.

---

## Step 5 — Write the report

Create `00 Inbox/broken-links-report-<YYYYMMDD>.md`:

```markdown
---
date: <ISO timestamp>
modified: <YYYY-MM-DD>
tags:
  - vault-maintenance
  - broken-links
hub: "[[Vault maintenance]]"
type: audit-report
---

# 🔗 Broken Wikilinks Report

> Generated: <YYYY-MM-DD HH:mm>
> Scope: `<scope-folder>`
> Files scanned: <N>
> Total wikilinks found: <M>
> Unresolved: <K>

## Summary by Source File

### `<source-file-path>`

| Line | Broken Link | Suggested Fix | Confidence | Probe |
|------|-------------|---------------|------------|-------|
| 42 | `[[Apolo Project]]` | `[[Apollo Project]]` | high | A (case) |
| 88 | `[[Bob]]` | `[[Robert Paulson]]` (alias) | high | B (alias) |
| 105 | `[[K8s Setup]]` | `[[Kubernetes Setup]]` | medium | C (Levenshtein) |
| 130 | `[[Unknown Concept]]` | _no suggestion_ | none | E |

### `<next-source-file>`
...

## True Orphans (no suggestion possible)

Links where no probe returned a candidate. Decide per case:
- Create the missing note
- Remove the wikilink from the source
- Convert to plain text

| Source | Line | Link | Suggestion |
|--------|------|------|------------|
| ... | ... | ... | Create or remove |

## Next Steps

1. Review the **high-confidence** rows first — usually safe to apply.
2. For **medium**, verify the suggestion matches intent before applying.
3. For **low**, the suggested target is a guess — read both notes first.
4. For **none / orphans**, decide create vs. remove per link.

To apply fixes, ask the agent: *"Apply the high-confidence fixes from `<report-path>`"* — the agent will then make per-edit edits with confirmation.
```

---

## Step 6 — Optional: Apply fixes (only on explicit request)

If and only if the user explicitly asks to apply fixes:

1. Read the report.
2. For each row the user approves (or "apply all `high`"), open the source file at the specified line.
3. Use `replace_string_in_file` to swap the broken `[[…]]` for the suggested one, preserving any pipe-alias the user originally had.
4. After each edit, re-verify the file parses and no other links were affected.
5. NEVER apply `low` or `none` rows automatically.

---

## Output discipline

- Chat reply: short summary — `Scanned <N> files. Found <K> broken links (<H> high-confidence, <M> medium, <L> low, <O> orphans). Report: <path>`.
- Always link to the report file as a workspace-relative markdown link.
- Do not paraphrase the report content in chat — let the user read it.

---

## Related skills
- `vault-health-auditor` — broader vault health checks beyond just links.
