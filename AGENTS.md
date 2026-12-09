# AGENTS.md — Rules for AI Agents in Higo-vault

Read this file before doing anything in this vault. It is loaded by Antigravity (`agy`) automatically.

## Who and What
- Owner: Higo. Languages: **Vietnamese** and **English**. Never translate a note unless asked — the language is intentional.
- Uses: **client/PR & research work** (`20 Work/`), **study & learning** (`10 Study/`), **reading & writing** (`30 Reading/`).

## Folder Map
| Folder | What goes there |
|---|---|
| `00 Inbox/` | Quick captures, unsorted notes, reports from audit skills |
| `10 Study/` | Courses, books, concepts, flashcard (quiz) notes |
| `20 Work/` | Work notes: `Projects/` by client/campaign (`BDD-HAECO/`, `MDLZ/`, `P&G/`), `Meetings/` (one note per meeting), `People/` (one note per colleague/contact), `Reviews/` (weekly/monthly summaries) |
| `30 Reading/` | Article / book notes written in your own words; `Clips/` for raw web clips |
| `Hubs/` | Hub notes (Maps of Content) and `Hubs.base` views collecting notes by domain |
| `Templates/` | Note templates (Obsidian core plugin **Templates** points here) |
| `Attachments/` | Images, PDFs, and binary assets |

## Note Convention
```yaml
---
date: 2026-12-03T09:30
modified: 2026-12-03
type: note        # note | project | meeting | person | study | reading | clip | quiz | review | hub
tags:
  - kebab-case-tag
hub: "[[Work]]"
source: "https://…"   # optional: URL or [[note]] the content came from
---
```
- `tags:` is always a YAML list of `kebab-case` words.
- `hub:` is one quoted wikilink to a note in `Hubs/` (e.g., `"[[Work]]"`, `"[[Study]]"`, `"[[Reading]]"`); create the hub if it doesn't exist yet.
- Link notes with `[[wikilinks]]`; external links as `[text](url)`. Every new note links to at least one other note or hub — no orphans.
- One idea per note (atomic) for study/reading notes; keep client/campaign deliverables organized under `20 Work/Projects/<Client>/`.
- File names: plain descriptive titles; meetings `YYYY-MM-DD Meeting - <title>.md`; time-based logs `YYYY-MM-DD.md`.
- Code blocks always have a language tag. Callouts: `> [!tip]`, `> [!note]`, `> [!warning]`, `> [!important]`, `> [!info]`.

## Content & Research Review Guidelines
- Check factual claims against their cited sources, keep reference URLs and attribution close to the claim, and scan for unfinished placeholders such as `Untitled`.
- For research updates, distinguish **source facts** from **analysis**, and record the retrieval date when currency matters.
- Avoid renaming established notes without updating inbound `[[wikilinks]]`.

## Work & Task Update Conventions
- **Dự án release tin (Press Release / News Release)**: Mỗi khi cập nhật công việc hoặc lập checklist cho bất kỳ dự án nào có hạng mục **release tin**, luôn thêm/nhắc đầu việc **cắt các version `1000 words` và `300 words`** cho bài tin đó.

## STATE per project
- Mỗi khách hàng đang chạy có một `STATE.md` ở `20 Work/Projects/<Client>/STATE.md` (hiện có: `MDLZ`). Sections: Now / Next / Open loops / Decisions (last 10) / Shipped (last 10) / Pointers; ≤60 dòng.
- **Bắt đầu phiên**: đọc `STATE.md` của khách hàng liên quan trước khi làm. Nếu `modified:` cũ hơn 7 ngày, xác nhận lại Now/Next với chủ vault.
- **Trước mỗi commit**: cập nhật `STATE.md` (Now, Next, Open loops, Decisions, Shipped) và `modified:`, rồi commit cùng các note đã đổi.
- Open loop: `- [ ] <việc> — <owner> — since YYYY-MM-DD — <link: mail subject / [[note]]>`. Decision: `- YYYY-MM-DD — <quyết định> — owner: <ai> — told: <ai, kênh nào>`.
- Không link `STATE` bằng tên trần (nhiều file trùng tên); link tới note dự án thay vì vậy.

## Safety
1. Never delete notes — move or rename only, and show a dry-run table first.
2. Never edit `.obsidian/` without asking.
3. When moving/renaming, keep `[[wikilinks]]` working.
4. Work notes may be confidential: never send their content to an outside website or service.
5. Mark AI-written notes with `ai-generated: true` until the owner has checked them.

## Local Verification
```sh
find . -name '*.md' -not -path './.agents/*'   # list authored notes
grep -rn '\[\[' --include='*.md' .             # inspect internal-link usage
```
Open edited notes in Obsidian to confirm headings, Bases views, and `[[wikilinks]]` resolve cleanly. Do not hand-edit generated workspace state unless necessary.

## Skills (in `.agents/skills/`, shared with Claude Code via `.claude/skills` symlink)
| When | Skill |
|---|---|
| Write correct Obsidian syntax (callouts, embeds, properties) | `obsidian-markdown` |
| Build a table/database view of notes (`.base`) | `obsidian-bases` |
| Clip a web page into clean markdown | `defuddle` |
| Turn a clip/article into atomic notes | `knowledge-distiller` |
| Explain a topic from zero / merge messy sources | `zero-to-mastery-breakdown` |
| Learn a concept (Feynman) | `feynman-learning-coach` |
| Make flashcards + daily review | `feynman-srs-quiz` |
| Socratic quiz to lock in a session's decisions | `teach` |
| Think from first principles (Vietnamese) | `huong-dan-tu-duy` |
| Stress-test a plan by being questioned | `grill-me` |
| Get an expert critique of a note | `expert-interrogator` |
| Process a meeting into decisions/actions | `meeting-to-knowledge` |
| Plan the day (Eisenhower) | `chief-of-staff` |
| Weekly/monthly summary of work notes | `work-journal-processor` |
| Sort `00 Inbox/` | `vault-triage` |
| Health check, broken links, new hubs | `vault-health-auditor`, `vault-broken-link-fixer`, `auto-moc-updater` |
| Make a new skill | `create-skill` |
| Commit + push only the files this task touched, after updating the client's STATE.md | `vault-commit` |
| Reconcile open loops across STATE.md files and recent work notes | `open-loop-closer` |
| Log a decision with expected outcome, confidence and review date | `decision-ledger` |
| Brief yourself before a task, meeting or client call | `before-you-start` |
| Ask "what did we do on X / when did Y change" from git history | `git-history-query` |
| Create or edit any note with correct frontmatter, folder and links | `vault-note-author` |
| Turn a finished event, crisis or repeated procedure into a playbook/runbook | `incident-to-runbook` |
| Make a Marp slide deck from notes | `marp-slide-author` |
| Combine Markdown files into one printable file | `markdown-print-compiler` |
| PR work coach: morning Top 3, evening check, decide, weekly review | `coach` |

Skills are written agy-first: frontmatter `name` + `description` only, tool-neutral wording, Gmail/Drive/Docs through agy's readonly plugin commands.
