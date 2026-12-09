---
name: vault-commit
description: Updates the client STATE.md, then commits only the vault files the current task touched, grouped by scope, with a meaningful message, and pushes to origin main. Use when asked to "commit", "commit việc này", "lưu lên git", "đẩy lên git", "push vault", or at the natural end of a task that changed notes.
---

# Vault Commit

Turns "xong việc rồi" into clean, scoped git commits with explicit paths, then pushes. Reply to the user in Vietnamese.

## Hard rules

- **Never** `git add -A`, `git add .` or `git commit -a`. Other sessions or the owner's own Obsidian edits may be in the working copy; every commit is built from an explicit path list.
- Never `git pull --rebase`, force-push, amend, reset, or rewrite history. If the push is rejected, stop and report.
- Never commit secrets or credential files. Work notes are confidential; push only to the vault's own `origin`.
- Never delete notes; never touch `.obsidian/`.

## Attribution trailer

- If the running agent's own instructions define a commit trailer (for example `Co-Authored-By: ...`), copy it verbatim.
- If a delegating spec gives trailer lines, use them verbatim.
- Otherwise add none. Never invent one.

## Procedure

0. **Close the work (STATE).** Only when the task changed a client project that has `20 Work/Projects/<Client>/STATE.md` (currently `MDLZ`); skip for typo/format-only changes.
   - Set `modified:` to today. Adjust Now / Next. Tick finished open loops and add new ones. Add a Decisions line for each decision, and a Shipped line for anything sent out (mail, press release, doc). Line formats: [references/state-formats.md](references/state-formats.md).
   - Edit only the lines about your task; keep STATE at 60 lines or fewer (trim the oldest Decisions / Shipped).
   - If a Decisions line deserves its own note, see `decision-ledger`.
1. **See what is dirty.** `git status --short`.
2. **Keep only paths this task touched.** Intersect your own edits with the status output. Leave everything else uncommitted.
3. **Group by scope** with the table below. A task spanning two scopes makes two commits.
4. **Commit each group** with explicit paths:
   ```
   git add -- "<path>" ["<path>" ...]
   git commit -F <msgfile> -- "<path>" ["<path>" ...]
   ```
   `msgfile` = subject line, blank line, optional body, then the trailer (if any). Quote paths: this vault has spaces and `&`.
5. **Verify**: `git log -1 --format=%B` shows the message (and trailer, if one was required) exactly. If wrong, report it; do not amend.
6. **Push**: `git push origin main`. If rejected, stop and report; do not pull, rebase or force.
7. **Report** `git log --oneline -<n>` (one line per scope) and the push result.

## Scope table

| Scope | Paths |
|---|---|
| `mdlz` | `20 Work/Projects/MDLZ/` |
| `pg` | `20 Work/Projects/P&G/` |
| `sccvn` | `20 Work/Projects/SCCVN/` |
| `bdd` | `20 Work/Projects/BDD-HAECO/` |
| `work` | other `20 Work/` (People, Meetings, Reviews, Playbooks, Decisions) |
| `inbox` | `00 Inbox/` |
| `study` | `10 Study/` |
| `reading` | `30 Reading/` |
| `vault` | `AGENTS.md`, `CLAUDE.md`, `.agents/`, `.claude/`, `Templates/`, `Hubs/`, root notes |

Message format: `<scope>(<subarea>): <imperative summary>`, for example `mdlz(roundtable): add translator brief and update STATE`.

## When NOT to use

- Nothing in `git status --short` matches this task: say so instead of inventing a commit.
- The owner only asked to edit, not to commit.
