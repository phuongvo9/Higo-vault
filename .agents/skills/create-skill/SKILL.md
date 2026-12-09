---
name: create-skill
argument-hint: "[no input needed]"
description: Interactive guide for creating a new agent skill from scratch. Walks through use case definition, folder/file naming, YAML frontmatter, instruction writing, and validation. Use when asked to "create a skill", "build a new skill", "add a skill", "make a skill for X", or "tạo skill mới".
---

## Step 1 — Gather inputs interactively

Collect the required information one question at a time. Do NOT ask all questions at once, and do not move on until the user has replied.

**Question 1 — Use case (required):**
Ask: "What should this skill do? Give me 1–2 example requests that should trigger it."

If the response is vague or too broad, ask one clarifying follow-up before continuing.

**Question 2 — Skill name (optional):**
Ask: "What should the skill be named? (kebab-case, e.g. my-skill-name — or leave blank to auto-derive from the use case)"

If the user skips or gives an empty answer, derive the name from the use case.

**Question 3 — Checklist-driven? (optional, default: yes):**
Ask: "Should this skill write out a full checklist before doing any work? (recommended for multi-step workflows — yes/no, default: yes)"

If the user skips or answers "yes"/"y"/blank, set `checklist driven = true`. Otherwise set it to `false`.

Once all three inputs are collected, proceed to Step 2.

---

## Step 2 — Choose a name and location

**Naming rules (strictly enforced):**
- kebab-case only: `my-skill-name`
- No spaces, underscores, or capitals: ~~`My Skill`~~, ~~`my_skill`~~
- Should match the folder name exactly

**Location:**
- Create a real folder at `.agents/skills/<skill-name>/` in the vault root. No symlinks.
- The only required file inside is `SKILL.md` (case-sensitive, no variations)
- Keep the folder limited to `SKILL.md` plus optional `scripts/`, `references/`, and `assets/` subfolders — omit `README.md`

```
.agents/skills/your-skill-name/
├── SKILL.md          # required
├── scripts/          # optional — Python/Bash scripts
├── references/       # optional — supporting docs
└── assets/           # optional — templates, icons
```

---

## Step 3 — Write the YAML frontmatter

The frontmatter is the most critical part — it controls when the agent loads the skill.

**Minimal required format:**
```yaml
---
name: your-skill-name
description: [What it does]. Use when [specific trigger phrases].
argument-hint: "[no input needed]"   # or: "[arg1] [arg2]"
---
```

**Description formula:** `[What it does] + [When to use it] + [Key capabilities]`

**Good description examples:**
```yaml
# Specific + trigger phrases
description: Generates weekly sprint reports from a task list. Use when asked to "create sprint report", "summarize sprint", or "what did we ship this week".

# Clear scope + user phrases (English and Vietnamese)
description: Turns a pasted article into a short study note. Use when the user says "summarize this article", "make a study note", or "tóm tắt bài này".
```

**Bad description examples:**
```yaml
# Too vague — no triggers
description: Helps with projects.

# Missing triggers — won't auto-load
description: Creates sophisticated documentation systems.
```

**`argument-hint` (always include):**
- If the skill accepts arguments (e.g. a target name, path, or options), set it to a usage string: `"[arg1] [arg2]"`
- If the skill takes no arguments, set it to `"[no input needed]"`
- Derive this automatically from the use case — do not ask the user

**Optional frontmatter fields:**
```yaml
license: MIT
metadata:
  version: 1.0.0
```

**Restrictions (frontmatter only):**
- No XML angle brackets (`<` or `>`) in the frontmatter `name` or `description` fields
- Under 1024 characters for description

---

## Step 4 — Write the SKILL.md body

After the frontmatter, write instructions in Markdown. Keep it concise — the agent reads this on every activation.

**Code fence rule:** Write the SKILL.md body as plain Markdown prose. Use triple-backtick (` ``` `) code blocks for individual code snippets within it — the body itself is never inside a fence.

Choose the body structure based on `checklist driven`:

| `checklist driven` | When to use | Template |
|---|---|---|
| `false` | Simple skill — each step executes immediately, no upfront planning needed | [template-simple.md](template-simple.md) |
| `true` (default) | Multi-step skill — benefits from writing the full checklist before executing | [template-task-driven.md](template-task-driven.md) |

Read the relevant template file and use it as the starting structure for the skill body.

---

**Best practices (both modes):**
- Lead with the most critical instruction
- Use bullet points and numbered lists, not prose paragraphs
- Every step must be actionable — no vague directives like "validate properly"
- Add concrete examples only where the behavior isn't obvious
- Move large reference material to `references/` and link to it
- Keep SKILL.md under 5,000 words; longer = slower responses

---

## Step 5 — Create the files

1. Create the folder: `.agents/skills/<skill-name>/`
2. Write `SKILL.md` with the frontmatter followed by the body as plain Markdown prose. Use triple-backtick blocks only for individual code snippets within the body
3. Add any scripts/references if needed

---

## Step 6 — Validate

Run through this checklist before finishing:

- [ ] Folder name is kebab-case, matches `name` in frontmatter
- [ ] File is named exactly `SKILL.md`
- [ ] Frontmatter has `---` delimiters on both sides
- [ ] `description` includes WHAT the skill does AND WHEN to use it (trigger phrases)
- [ ] No XML angle brackets in frontmatter `name` or `description` fields (they are allowed in the body)
- [ ] SKILL.md body is plain Markdown prose with embedded triple-backtick code blocks for snippets
- [ ] Instructions are specific and actionable (not vague)
- [ ] At least one concrete example is included
- [ ] Real folder under `.agents/skills/` (no symlinks)

---

## Step 7 — Confirm

State the file path created and summarize the description + trigger phrases in 2–3 sentences. Suggest 3 test prompts the user can try to verify the skill triggers correctly.

---

## Additional resources

- For the simple body template, see [template-simple.md](template-simple.md)
- For the checklist-driven body template (default), see [template-task-driven.md](template-task-driven.md)
