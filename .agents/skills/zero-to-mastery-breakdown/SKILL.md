---
name: zero-to-mastery-breakdown
description: Breaks a topic or a pile of messy source material down step by step from first principles, taking a reader from zero knowledge to full comprehension — with a comprehension checklist and a Vietnamese summary callout closing every section. Mode A (synthesizing a file/folder of messy or contradictory sources) is the primary lane; Mode B (a topic from general knowledge) is only for a single-document explainer — for a multi-chapter book, split it into several notes by chapter; for a thinking scaffold use `huong-dan-tu-duy`. Use when asked to "explain X from zero", "break this down step by step", "tổng hợp lại toàn bộ thông tin", "write it so someone new can understand", or to consolidate a folder of contradictory notes/tickets/chat logs into one teaching document.
argument-hint: "[topic or path to source folder]"
metadata:
  version: 1.0.0
---

## Input

- `subject` (required) — either a topic to explain (Mode B), or a path to a file/folder of source material to synthesize (Mode A). If it resolves to an existing path, it's Mode A; otherwise Mode B.
- `output_path` (optional) — where to write the result. Mode A defaults to alongside the source folder; Mode B defaults to asking the user, falling back to `00 Inbox/`.
- `language` (optional) — default is an English body with a Vietnamese `Tóm tắt` callout closing every section. If the user asks for a different split, follow that instead.

---

## Rules

> **CRITICAL — read before doing anything else.**

1. **Read every source in full before writing a single line.** Excerpt-reading is how contradictions get missed. In Mode A, if the sources exceed comfortable context, delegate full reads to a subagent if your agent supports it (otherwise read the sources in chunks and keep a running extraction note) and work from the extraction — never skim and never summarize from partial reads.
2. **Never silently resolve a contradiction.** If two sources disagree on a date, a number, or a cause, put both versions in the document and log the disagreement in the Open Questions register (Step 1, task N+1). Picking a winner without evidence is fabrication.
3. **Caveats travel with their headline claim.** A metric that improved but has a known exception gets reported *with* the exception, in the same section — never stripped out for a cleaner-sounding story.
4. **Never auto-generate a `reflection`.** If the target folder uses a frontmatter `type:` field, the output is `type: practice` unless it is synthesizing the user's own lived experience, decisions, or conversations — that distinction belongs to the human, not to this skill.
5. **Hunt for the wrong mental model.** Before writing the primer chapter, explicitly ask: *what does every source imply that is subtly false?* This is usually a plausible-sounding shortcut everyone repeats (a sequencing claim that's really a resource-contention issue, a "the vendor caused it" claim that's really a downstream symptom, etc.). If found, give it its own `> [!warning]` box early, and restate the correction wherever the false model would resurface. This single move is the highest-value output of the whole method — do not skip it even under time pressure.
6. **No fact that isn't in the sources** (Mode A). Flag the gap as an open question rather than filling it with something plausible.
7. **Stop and ask before assuming document shape.** Step 0 below is not optional — a wrong assumption about audience or output shape wastes the whole write.

---

## When NOT to use this skill

| Situation | Use instead |
|---|---|
| A whole multi-chapter book | Plan the chapters first, then run this skill once per chapter |
| Finding what you don't know about an existing note | `expert-interrogator` (critique) or `feynman-srs-quiz` (gap questions + cards) |
| Stress-testing a plan or decision by relentless questioning | `grill-me` |
| Distilling one article/note into one atomic note | `knowledge-distiller` |

This skill's lane is specifically: **take a reader from zero to verified understanding**, of either a topic (Mode B) or a pile of real, possibly-contradictory source material (Mode A) — with comprehension checkpoints, not just prose. Mode A is the primary lane; Mode B is scoped to a single-document explainer only — a multi-chapter book should be split into one run per chapter, and a reusable thinking scaffold belongs to `huong-dan-tu-duy`.

---

## Step 0 — Detect mode and gather framing decisions

**Mode detection:** if `subject` resolves to an existing file or folder path, this is **Mode A** (synthesize from sources). Otherwise it's **Mode B** (explain a topic from general knowledge).

**Mode A only — read everything first.** Before asking the user anything, read every source file in full (if the volume is large, delegate to a subagent if your agent supports it; otherwise read in chunks and keep a running extraction note — see Rules #1). Do not go to the question step on a partial read; the questions below must be grounded in real gaps found in the material, not a generic checklist.

**Then ask the user** (ask up to 4 questions in one message — these change the document's shape and should not be defaulted silently):

1. **Audience** — a reader starting from zero / the user themselves as presenter-prepping / both (primer layer + defense/evidence layer)
2. **Output shape** — one note with a table of contents / a multi-chapter folder
3. *(Mode A, only if the sources genuinely disagree on a root cause or key fact)* — present the competing explanations as a **chronological evolution** (what was believed, then what replaced it, and why) or as **one settled chain** with the losing hypotheses only mentioned in passing
4. *(Only if real unresolved gaps exist)* — grill the user on those specific gaps before writing, or write now and mark every gap `UNVERIFIED` inline plus in the Open Questions register

Do not ask generic versions of these questions if Mode A's reading pass already makes the answer obvious (e.g. if the sources don't actually disagree on anything material, skip question 3 entirely).

---

## Step 1 — Write the task list

> **DO NOT read source files or write any content until all tasks are created**, aside from the Mode A pre-read required to ask grounded questions in Step 0.

Write a numbered checklist with one item per task below, **fully resolved** — real filenames, real chapter titles, real output path, no placeholders left for later:

<list-tasks>

### Task 1 — Extraction / scoping
Mode A: confirm the full-source extraction from Step 0 is complete and captured (dates, names, numbers, causal claims, contradictions, quotes that matter). Mode B: write a scope outline — what the reader needs to know, in dependency order (nothing used before it's defined).

### Task 2 — Identify the atomic mechanism and the wrong mental model
State, in one paragraph each: (a) the deepest "why" that cannot be decomposed further — the axiom the rest of the document derives from; (b) the plausible-but-wrong model a reader would default to, and the specific evidence that breaks it.

### Task 3 — Orientation table + table of contents
A short table (who/what/when/what broke/what fixed it/what's still open, or the Mode B equivalent — key terms/core claim/what's settled/what's open) plus a linked TOC for every chapter that follows.

### Task 4 — From-zero primer chapter
Define every system, term, and actor the rest of the document uses, in dependency order. Include the wrong-mental-model correction from Task 2 as its own `> [!warning]` box. End with a comprehension check + Vietnamese Tóm tắt.

### Task 5 — Timeline or conceptual build-up
Mode A: one master timeline table, each row sourced to a file. Mode B: the conceptual build-up from simplest case to full complexity. End with a comprehension check + Tóm tắt.

### Task 6..N — One task per body chapter
For each competing explanation, mechanism, or major sub-topic: what was believed / how it works, what evidence supports it, what breaks or supersedes it (if applicable). Every mechanism explanation follows plain-language-first, numbered-steps, then supporting numbers — never open with a raw data dump. Each chapter ends with a comprehension check + Tóm tắt.

### Task N+1 — Open Questions register
A table (`ID | Question | Why it matters | Answerable only by | Status`) collecting every contradiction, unverified claim, and unattributed anomaly surfaced anywhere in the document. Nothing in this table may also appear elsewhere in the body as settled fact.

### Task N+2 — Appendix and cross-links
Raw evidence too detailed for the body (data tables, full quote transcripts, roster of people/tickets), plus links to related existing notes/skills rather than restating their content.

### Task N+3 — Verification pass
Re-read the finished document once, cold, specifically checking: (a) the wrong-mental-model correction from Task 2 is unambiguous on first read; (b) every Open Questions item is absent from the body as settled fact; (c) every chapter has both callouts; (d) frontmatter and any wikilinks are valid for this vault, if applicable.

</list-tasks>

---

## Step 2 — Execute tasks

Work through the list in order. Tick each task off when done. Do not start writing chapter content before Task 1 and Task 2 are both complete — the mechanism and the wrong model discovered there are what every later chapter is built to teach toward.

---

## The breakdown protocol

The method every chapter follows, not just advice:

1. **Find the atomic layer.** Keep asking "but why does *that* happen" until the answer is a property of the system that can't be decomposed further. That's the axiom — stop there and build forward from it, don't keep digging past the point where further digging stops changing the explanation.
2. **Name the wrong model before teaching the right one.** State the reader's likely prior, say plainly why it's a reasonable thing to believe, then show the specific evidence that breaks it. Don't just assert the correct model — a reader who never had the wrong one named won't feel the correction land.
3. **Primer before mechanism before evidence.** Never use a term in chapter N that wasn't defined in an earlier chapter.
4. **One idea per numbered step** in any mechanism explanation. A 6–7 step numbered walk from cause to consequence beats one dense paragraph every time.
5. **Plain language first, numbers second.** State the mechanism in words a non-specialist can follow before showing the measurements that prove it.
6. **Competing explanations get chronological treatment**, not a single retrofitted chain. For each: what was believed, what supported it, what it got right, what disproved or superseded it. Where it helps, label each hypothesis's role (transmitter / amplifier / origin, or the domain-appropriate equivalent) so the reader learns the *layering* of the explanation, not just the final answer.

---

## Comprehension checks — exact format

Every chapter (primer through the last body chapter, plus any forward-risk chapter) ends with exactly this pair:

```markdown
> [!check] Comprehension check
> - [ ] I can explain why <mechanism>, without looking.
> - [ ] I can distinguish <X> from <Y> in one sentence each.

> [!summary] Tóm tắt
> <2–3 câu tiếng Việt tóm tắt chương này>
```

Rules:
- Phrase every checklist item as **"I can explain…"** or **"I can distinguish…"** — never "Do you know…?" or "Understand that…". The test is whether the reader can *reproduce the reasoning*, not recall a fact.
- 2–4 items per chapter. More than 4 means the chapter is trying to teach too much at once — split it.
- At least one item per chapter must test a **causal link** (why X leads to Y), not a bare definition.
- The Vietnamese Tóm tắt is a real, standalone summary — written so someone who skipped the English prose entirely still gets the chapter's point. It is not a translation of the checklist.

---

## Output document skeleton

The default shape (deviate only if Step 0's audience/shape answers call for something else):

```
0. Orientation table + table of contents
1. From-zero primer — with the wrong-mental-model warning box
2. Timeline (Mode A) or conceptual build-up (Mode B)
3..N. Body chapters — mechanism, competing explanations, evidence
N+1. Forward risk / what's still open or unresolved
N+2. Open Questions register
N+3. Who's who (Mode A, if multiple named people/orgs are involved)
N+4. Appendix — raw evidence, source list, cross-links
```

Every chapter from 1 through N+1 carries the comprehension-check + Tóm tắt pair; the register and appendix chapters don't need it.

---

## Common issues

**Sources exceed comfortable context (Mode A):** delegate full reads to a subagent if your agent supports it (otherwise read the sources in chunks and keep a running extraction note) and work from the complete extraction — never skim the raw files yourself to save time; a skimmed contradiction is a contradiction that ends up silently resolved.

**Sources contradict on a load-bearing fact:** both versions go in the body where relevant, the disagreement goes in the Open Questions register — never pick one silently, even if one source seems more authoritative.

**Mode B and the topic is genuinely unfamiliar or under-specified:** say so plainly and narrow the scope rather than generating confident-sounding filler. A shorter, honest primer beats a longer invented one.

**Audience unclear and the user doesn't answer Step 0's question:** default to "engineer/reader starting from zero" and state that assumption explicitly at the top of the document so it's visible and correctable.

**A single wrong mental model can't be found:** don't force one. Some topics genuinely don't have a popular misconception to correct — in that case, skip the warning box rather than inventing a strawman.
