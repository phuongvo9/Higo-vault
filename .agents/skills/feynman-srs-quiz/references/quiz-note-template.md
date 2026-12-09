# Quiz note template

Section order for a note built by this skill's Build mode.

```markdown
---
date: {timestamp}
modified: {date}
type: study
tags:
  - {subject, e.g. english}
  - feynman
  - flashcards/{deck}
hub: "[[{hub of the source note}]]"
source: {source path} ({source date/version}) + corrections from {newer source, if any}
---

# Feynman — {Topic}

> [!warning] Freshness banner — only include if the source is stale
> {What's stale, what corrected it, and where the current truth lives}

---

## 🧱 First principles — what has to be true for these facts to hold

3–5 axioms, each: states the axiom, cites ≥2 concrete facts from the source,
names what observation would falsify it, states its cost. See the axiom-derivation method in `SKILL.md` (Step 3).

---

## 🧭 The central analogy: {analogy name}

One table or short list mapping analogy concepts → real concepts. Reused
throughout the whole note — don't introduce a second analogy later.

### ⚠️ Where the analogy breaks
Explicit bullets. A leaky analogy that isn't flagged is worse than no
analogy — per feynman-learning-coach's rule, pivot rather than defend it.

---

## 🧒 Explain it like I'm 12

One short, jargon-free paragraph per concept. Translate any unavoidable
term immediately with a plain comparison.

---

## 🕳️ Gap map (per `references/gap-analysis-method.md`)

- **Stated** — concepts fully defined in this note
- **Referenced but undefined** — named but not explained; candidates for a
  follow-up note (use `[[wikilinks]]`)
- **Assumed knowledge** — terms used without explanation, expected as prior
  knowledge
- **Unanswered questions / open contradictions** — from the source, not
  invented
- **Knowledge depth score** — defined / (defined + undefined)

---

## 🔍 Knowledge-gap questions

8–10 "why" / "what breaks if" questions, drawing on the gap map and the
axioms. These test mechanism, not recall — recall belongs in the cards.

---

## ⚔️ Challenges — apply it to a new scenario

5–6 folded `> [!question]-` callouts. Concrete scenarios, not abstract
quizzing — "X is slow, what do you check?" not "explain module routing."

---

## 🪤 Planted misconceptions — find what's wrong

4–5 folded `> [!question]-` callouts, each a false statement to correct.
Draw these from the gap map's contradictions and any stale/corrected facts
— a real error is more useful than an invented one.

---

## 🃏 Spaced-repetition cards

`#flashcards/{deck}` tag, then cards per `references/card-format.md`.
Convert recall + mechanism + discrimination questions into cards.
Application and edge-case scenarios stay as Challenges — too long for a
clean card.

---

## ✍️ My explanation (teach-back log)

> [!tip] Review schedule (until a Spaced Repetition plugin is installed)
> D1 / D3 / D7 / D14 / D30 from {build date}

### {Concept 1}
*(fill in after the teach-back round)*

### {Concept 2}
*(fill in after the teach-back round)*

---

## 🎯 Final teaching anchor

*(fill in once mastery is demonstrated)*

---

## Related

Wikilinks to the source note and any sibling chapters/notes.
```
