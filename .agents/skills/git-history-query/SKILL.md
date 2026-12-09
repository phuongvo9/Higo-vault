---
name: git-history-query
description: Answers questions about the past from this vault's git log, citing short commit hashes, grouped by scope. Read-only. Use when asked "tháng trước mình làm gì ở MDLZ", "what did we do last week", "note này đổi khi nào", "changelog tháng 12", "lần cuối đụng vào chủ đề này", "git history", "lịch sử thay đổi".
argument-hint: "[câu hỏi về quá khứ] [recall|note-history|changelog]"
---

# git-history-query

Turn the git log into memory: answer "what did we do / when did it change" with hashes the user can verify. Reply in Vietnamese.

## Rules

- Read-only: only `git log`, `git show`, `git diff`. Never checkout, reset, stash, commit, rebase. Write a changelog file only if asked (into `00 Inbox/`, standard frontmatter, `ai-generated: true`).
- Every claim carries a short hash, for example `(da8be0e)`.
- State only what git shows. Quote intent only if it appears in the commit message or body; otherwise say "(suy đoán) từ tên file".
- Merge commits are ignored. Do not translate Vietnamese notes.

## Step 1: map the question to a command

Scopes: `mdlz`, `pg`, `sccvn`, `bdd`, `work`, `inbox`, `study`, `reading`, `vault` (paths in `.agents/skills/vault-commit/SKILL.md`). Old commits may have no scope prefix; cite them as-is.

| Question | Command |
|---|---|
| "tháng này mình làm gì ở MDLZ?" | `recall --since 2026-12-01 --until 2026-12-31 --scope mdlz` |
| "tuần trước làm gì" | `recall --since <Monday> --until <Sunday>` |
| "note X đổi khi nào" | `thinking-diff "<path>"` (history of one note, follows renames) |
| "changelog tháng 12" | `changelog --month 2026-12 [--scope mdlz]` |
| "lần cuối nhắc tới <chủ đề>" | `git log --no-merges -S'<term>' --format='%h %ad %s' --date=short` |

```
python3 .agents/skills/git-history-query/scripts/git_history.py recall --since 2026-12-01 [--until D] [--scope mdlz]
python3 .agents/skills/git-history-query/scripts/git_history.py thinking-diff "<path>"
python3 .agents/skills/git-history-query/scripts/git_history.py changelog --month 2026-12 [--scope pg]
```

Run from the vault root. `recall` groups commits by `scope(subarea):`; `thinking-diff` lists commits touching one note with +/- counts and changed `modified:` and headings; `changelog` prints Markdown by scope.

## Step 2: dig deeper if needed

`git show <hash> -- "<path>"` or `git diff <old>..<new> -- "<path>"` to see what a claim changed. State at a past date: `git log --until=<date> -1 --format='%h %ad'`, then `git show <hash>:"<path>"`.

## Step 3: answer

Short, grouped by scope or subarea, one hash per claim. Mention limits (a bare commit message carries no intent).

## Example

Q "tháng 12 mình làm gì ở MDLZ?" runs `recall --since 2026-12-01 --scope mdlz`, then summarizes by subarea (for example `roundtable`) with hashes such as `(da8be0e)`.

## Common issues

- Path not found: the note may be renamed; try `git log --diff-filter=R --name-status` or ask for the old name.
- Very few commits: this vault's history is short; say so rather than stretching.
