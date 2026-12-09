# CLAUDE.md — Claude Code Guide for Higo-vault

Read `@AGENTS.md` first for all vault rules (folder map, note conventions, language rules, and safety).

## Accessing Hanh's Gmail, Google Drive, and Google Docs via Antigravity CLI (`agy`)

Do **not** call `gmail`, `gdrive`, or `gdocs` directly from a raw shell — their OAuth credentials for Hanh (`hanh.pm@brandidasq.com`) are managed by Antigravity and are only authenticated inside an Antigravity agent runtime.

Instead, delegate Gmail, Drive, and Docs operations to the Antigravity CLI in headless print mode (`-p`).

### Binary & Prerequisites

- CLI binary: `/Users/phuong.vohuy/.local/bin/agy` (use the full path if `agy` is not on `PATH` in non-interactive shells)
- Connected Google account: `hanh.pm@brandidasq.com` (Drive label: `"Hanh"`)
- Connected plugins: `gmail`, `gdrive`, `gdocs`
- Not connected (require user sign-in in Antigravity Plugins Manager if needed): `gcalendar`, `gsheets`

### How to Invoke `agy`

#### 1. Read-only operations (default — safe)

Run with `AGY_UNATTENDED=1` and instruct `agy` to use `readonly` commands with `AGY_ACCOUNT=hanh.pm@brandidasq.com`:

```bash
AGY_UNATTENDED=1 /Users/phuong.vohuy/.local/bin/agy -p \
  "Use gmail with AGY_ACCOUNT=hanh.pm@brandidasq.com (readonly commands only) to search the 5 latest unread emails and summarize sender, subject, date, and snippet." \
  --mode auto \
  --print-timeout 120s \
  --output-format text
```

Use `--output-format json` when you need structured JSON output (or `--output-format stream-json` for NDJSON progress events).

#### 2. Multi-step or follow-up queries

To continue the previous `agy` session or resume a specific conversation ID from JSON output:

```bash
AGY_UNATTENDED=1 /Users/phuong.vohuy/.local/bin/agy -c -p "Now export the attached doc or summarize thread ID ..." --mode auto
# or
AGY_UNATTENDED=1 /Users/phuong.vohuy/.local/bin/agy -r <CONVERSATION_ID> -p "..." --mode auto
```

#### 3. Write / mutate operations (only after explicit user confirmation)

- **Creating a Gmail draft (safe in unattended mode)**:
  `AGY_UNATTENDED=1` allows `gmail mutate create-draft`, while hard-blocking all send commands (`send`, `reply`, `forward`, `react`, `send-with-attachment`, `send-draft`).
- **Sending email, editing Docs, or uploading/sharing in Drive**:
  1. First confirm the exact action, target IDs/recipients, and content with the user.
  2. Only run with `--dangerously-skip-permissions` when the user explicitly approved the mutation (without it, headless `agy -p` cannot prompt interactively for `mutate` permissions).
  3. Never run `AGY_UNATTENDED=1` omitted on Gmail unless the user explicitly confirmed recipient, subject, and body for sending.

### Domain Cheat Sheet (for prompts you send to `agy`)

#### Gmail (`gmail`)
- Search/read: ask `agy` to run `gmail readonly search "<query>" --max N` or `gmail readonly read "<query>" --max N` (or `readonly get <MESSAGE_ID>`, `readonly get-thread <THREAD_ID>`).
- Drafts: ask `agy` to run `gmail mutate create-draft` (safe even with `AGY_UNATTENDED=1`).
- Note: Do not pipe `gmail` output to `grep`/`awk`; use Gmail search operators (`is:unread`, `from:`, `subject:`, `after:`, `has:attachment`).

#### Google Drive (`gdrive`)
- Browse/search: `gdrive readonly ls [FOLDER_ID] --max 50`, `gdrive readonly search --name-contains "..."`, `gdrive readonly info <FILE_ID>`, `gdrive readonly tree <FOLDER_ID>`.
- Export/download: `gdrive readonly export <FILE_ID> /tmp/out.md --format md` (or `pdf`, `docx`, `xlsx`, `csv`, `txt`) or `gdrive readonly download <FILE_ID> --out /tmp/file`.
- Never ask `agy` to run `mutate empty-trash` or `mutate share --type anyone` unless explicitly requested by the user.

#### Google Docs (`gdocs`)
- Read/inspect: `gdocs readonly read <DOC_ID>`, `gdocs readonly list-tabs <DOC_ID>`, `gdocs readonly get-url <DOC_ID>`, `gdocs readonly export <DOC_ID> --format md -o /tmp/doc.md`.
- Edit safely: prefer `gdocs mutate create` / `mutate append` / `mutate sed` / `mutate add-comment` over destructive overwrites, and preserve existing comments/tabs.
- Never ask `agy` to run `mutate delete-doc` or `mutate delete-comment` unless explicitly instructed by the user.

### Confidentiality & Workspace Hygiene

- Work notes in `20 Work/` may contain confidential client data — never send them to external services other than the user's own requested Google Workspace actions.
- Export temporary Drive/Docs files to `/tmp/` rather than cluttering `Higo-vault` unless the user wants the exported file saved in the vault.

## STATE per project

Follow the `STATE per project` section of `AGENTS.md`: read `20 Work/Projects/<Client>/STATE.md` at session start, and update it (plus `modified:`) before every commit so git always holds the latest progress.

## Skills

Vault skills live in `.agents/skills/` (agy-first) and are exposed to Claude Code through the `.claude/skills` symlink — edit them only in `.agents/skills/`. In this vault, always commit and push after verified work (see `.agents/skills/vault-commit/SKILL.md`).
