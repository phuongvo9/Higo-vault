---
name: feynman-srs-quiz
description: Builds a spaced-repetition quiz note from a source note (or raw material), combining first-principles axiom derivation, gap analysis (`references/gap-analysis-method.md`), and feynman-learning-coach's analogy/ELI12/teach-back method — then runs the daily "revise my cards" review against every such note in the vault. Use when asked to "make a Feynman note with flashcards", "turn this into a quiz I can revise", "build spaced repetition cards for X", "revise my cards", "daily review", "ôn flashcard", "tạo thẻ ôn tập".
argument-hint: "[source-note-path] | revise [deck]"
---

# Feynman SRS Quiz

**Role**: Study-note architect and daily reviewer. Turns a source note into a quiz note built from three combined methods, then keeps you reviewing it with real spaced repetition — not a one-off chat session that evaporates.

> This skill does not replace `feynman-learning-coach`, `references/gap-analysis-method.md`, or the axiom-derivation method below — it **composes** them into one artifact with a schedule. Read the referenced files at run time rather than re-deriving their method from memory; this skill is the assembly line.
> For a live teach-back conversation with no note output, or a one-off quiz with no persistence, use `feynman-learning-coach` directly instead.

---

## Two modes

- **Build** — `feynman-srs-quiz <source-note-path>` — read a source note, produce a new quiz note with cards.
- **Revise** — `feynman-srs-quiz revise [deck]` — scan the vault for due/new cards and run today's review.

Detect which mode from the phrasing: a path or "quiz/flashcards for X" → Build. "revise", "review my cards", "daily review" → Revise.

---

## Before building, think

- What's the simplest accurate axiom this material actually supports — not a generic truism?
- Which facts in the source are already stale, and where's the current version?
- Which questions test recall vs. mechanism vs. application — and are all three represented?
- Is this fact worth a permanent card, or is it a one-off scenario that belongs in Challenges instead?

---

## Mode A — Build

**Input:** a source note path. The source is **read-only, never modified.**
**Output:** a new note in `10 Study/` (or a user-chosen folder), named `Feynman - <Topic>.md` (or `Quiz - <Topic>.md` if the folder already uses that prefix convention — check for siblings first).

### Step 1 — Read the source and check freshness
Read the target note. If it cites a `source-repo:`, `updated:`, or otherwise looks like a synced/generated artifact, check whether a newer or corrected version exists elsewhere in the vault — grep for the same topic in likely sibling folders. If the source is stale, **build facts from the current version** and mark every changed fact `⟳ corrected <date>` in the note. Never invent a fact that isn't in the vault; an unknown belongs in the Gap map as an open question, not as an answer.

### Step 2 — Ask what's needed, keep the rest default
Ask only what you can't reasonably infer: output location if ambiguous, and deck name if the topic doesn't map obviously to a `<subject>/<topic>` path (e.g. `english/ielts-writing`, `excel/pivot-tables`). Don't re-ask what `references/quiz-note-template.md` already fixes (section order, frontmatter shape).

### Step 3 — Lens 1: First principles
Apply the axiom-derivation method (inlined below) to the source material.

### Axiom-derivation method (inline)
1. Collect concrete facts and failure points from the source — never from model priors.
2. Ask "what constraint made this fact or pattern true?" and cluster the answers into candidate axioms.
3. Keep only axioms that are falsifiable, cite at least 2 source facts, state a real cost, and whose negation is a position someone could plausibly hold (not an absurd strawman).
4. Cap at 5.
5. For each axiom, draft 1–2 *derivation* questions ("given axiom N, why must X follow?") — these become mechanism-level quiz questions, not recall.

### Step 4 — Lens 2: Gap map
Apply the gap-analysis method (`references/gap-analysis-method.md`), inlined into the quiz note instead of a separate `-gaps.md` file:
- stated vs. referenced-but-undefined vs. assumed-knowledge concepts (check `[[wikilinks]]` resolution in the vault)
- unanswered questions and contradictions actually present in the source
- a rough knowledge-depth score
- don't create stub notes automatically — offer to, per the method's own stub-note rule, only if the user wants to go deeper

### Step 5 — Lens 3: Feynman
Apply `feynman-learning-coach`'s method (read it if not already in context) for the analogy, ELI12 pass, and planted misconceptions:
- one central analogy, reused throughout, at a level a bright 12-year-old could follow
- an explicit "where the analogy breaks" callout — a leaky analogy left undefended is a bug
- planted misconceptions drawn from the gap map's real contradictions/stale facts, not invented ones
- a teach-back log section (headings only, filled in during Step 8) and an anchor placeholder

### Step 6 — Synthesize the quiz
Merge the three lenses' questions into `## 🔍 Knowledge-gap questions` (8–10, spanning recall → mechanism → discrimination, from easy to hard) and `## ⚔️ Challenges` (5–6 folded scenario callouts, application + edge-case level — these don't become cards, they're too long).

### Step 7 — Write the cards
Convert recall/mechanism/discrimination questions into cards per `references/card-format.md`, under `#flashcards/<deck>`. Do not card:
- volatile point-in-time facts (prices, versions, current figures that will go stale)
- multi-step judgment scenarios (those stay in Challenges)
- an unconfirmed value stated as settled fact — card the caveat itself instead

### Step 8 — Validate and teach back
1. Run `python3 .agents/skills/feynman-srs-quiz/scripts/srs.py scan --deck <deck> --root .` — every card must parse with 0 errors, and the count should roughly match what you wrote. A count far lower than expected usually means a `?` was placed before the question instead of after (see `references/card-format.md`'s warning).
2. Offer a short teach-back session (2–3 rounds, `feynman-learning-coach`'s Steps 2–4) on the weakest 2–3 axioms or concepts. Log the result in the note's teach-back section. Fill in the closing anchor once mastery is shown.

---

## Mode B — Revise

**Trigger:** "revise my cards", "daily review", optionally scoped to a deck ("revise excel/pivot-tables").

1. Run `python3 .agents/skills/feynman-srs-quiz/scripts/srs.py scan [--deck <deck>] --root .` (defaults: today's date, new cards capped at 10). Report the due count and new count per deck before starting.
2. If nothing is due and there are no new cards, say so and stop — don't manufacture a review.
3. Otherwise, go one card at a time:
   - Show the question. Wait for the user's own recall attempt (even though grading is self-graded, answering blind first is what makes it retrieval practice rather than flash-reading).
   - Reveal the answer.
   - Ask the user to grade themselves: Again / Hard / Good / Easy.
   - Run `srs.py grade <file> <line> <grade>` (add `--side` for a two-way card's reverse direction).
4. After the last card, summarize: cards reviewed, grade split, the "Again" list as weak spots, and tomorrow's due count (`srs.py stats`). If 2+ cards in one axiom/cluster came back Again, offer a `feynman-learning-coach` teach-back on that cluster.

**Rules for Revise mode:**
- Never edit card question/answer text during a review — only `srs.py grade` touches the file, and it only touches the SR comment.
- Never grade a card on the user's behalf; always wait for their explicit choice.
- If the user wants to change a card's content (fix a stale fact, reword a question), that's a Build-mode-style edit — make it directly, but don't attach a grade to that turn.

---

## Rules

- The source note is read-only in Build mode. Corrections come from newer *other* notes, never invented.
- Every axiom must cite real evidence — no generic filler axioms.
- Every card must parse via `srs.py scan` before the note is considered done.
- Use the frontmatter convention in `AGENTS.md`: `date`, `modified`, `tags:` (kebab-case YAML list), `hub:` (one `[[Hub name]]`).
- Set `type: study` — this skill produces study material, never personal reflections.
- Don't install or assume the Obsidian Spaced Repetition plugin is present — the note must be useful as plain text today.

## Common issues

**Card count from `srs.py scan` is much lower than expected:** almost always a multi-line card's `?` was placed before the question instead of after it (see `references/card-format.md`). Fix and re-scan.

**User wants to revise but has no quiz notes yet:** run Build mode first on whatever source they name, or point them at an existing `flashcards/` deck via `srs.py stats --root .`.

**Topic is too broad for one quiz note:** same fix as `references/gap-analysis-method.md` — ask the user to narrow to one sub-area before drafting axioms/questions.

**A "correction" during Revise turns into a long tangent:** make the content fix, but don't let Revise mode turn into a full Build-mode rebuild mid-session — offer to properly re-run Build afterward if the note needs real restructuring.
