# Template: Checklist-driven skill (checklist driven: true)

Use when the skill has multiple distinct steps that benefit from upfront planning.

Key rules:
- **Step 0** writes the full numbered checklist upfront, one item per step, before any other work
- Each checklist item **must be fully self-contained** — no placeholders, no back-references. All values (filenames, folder paths, etc.) must be resolved and written into the item at creation time
- **Step 1** is a single "Execute the checklist" step that works through the list in order

The body should follow this structure (write it directly as Markdown, not inside a code block):

```
## Input
- `param1` (required) — description
- `param2` (optional) — description

---

## Rules

> **CRITICAL — read before doing anything else.**

- [Constraint or prohibition the skill must enforce]
- [Another rule, e.g. "Do NOT read source files", "Stop and report on failure — do not debug"]

---

## Step 0 — Write the checklist

> **DO NOT read any files, run any commands, or do any work until the checklist is written.**
> This step is mandatory. Skipping it or deferring it is not allowed.

Write a numbered checklist with one item per step listed below **right now**, before doing anything else.

> **CRITICAL: Each item MUST be fully self-contained.** Do not use vague
> placeholders. All values must be inferred and fully resolved from the input upfront.
> An item that requires going back to the input is incomplete.

### Item 1 — [First action]

Full details of what to do, including exact values, commands, and expected output.

    $ concrete-command --with resolved-values

### Item 2 — [Next action]

Full details...

---

## Step 1 — Execute the checklist

> **The checklist must exist before this step begins.** If you reach here without
> having written it, go back and write it now.

Work through each item in order.
Tick each item off when done.
Do not proceed to the next item until the current one is complete.

---

## Common issues

**[Error or edge case]:** [How to handle it]
```
