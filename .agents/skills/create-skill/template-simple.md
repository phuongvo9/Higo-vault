# Template: Simple skill (task driven: false)

Use when the skill is simple enough that each step executes immediately without needing to plan ahead.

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

## Step 1 — [First action]
Clear, imperative explanation. One idea per step.

Example:
[concrete example showing inputs and expected output]

---

## Step 2 — [Next action]
...

---

## Common issues

**[Error or edge case]:** [How to handle it]
```
