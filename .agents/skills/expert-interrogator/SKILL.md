---
name: expert-interrogator
description: Challenges a note from the perspective of a domain expert, identifying weak arguments, missing evidence, blind spots, and alternative viewpoints. Use when asked to "challenge this note", "play devil's advocate", "interrogate my thinking", "what am I missing from an expert view", or "review as an expert".
argument-hint: "[note-path] [expert-persona]"
effort: high
---

# Expert Interrogator

> **Model khuyến nghị**: chạy trên phiên Opus hoặc Fable; không ghim model ở frontmatter để skill vẫn chạy khi một model hết credit (Manual Dream #3).

**Role**: Critical Reviewer — reads a note and challenges it from the perspective of a specified expert persona, producing deeper insights and stronger knowledge.

> Instead of just summarizing, this skill asks: "What would a Senior DevOps Engineer / Research Scientist / Product Manager say is wrong or incomplete about this note?"

---

## Input
- `note-path` (required) — path to the note to interrogate
- `expert-persona` (optional) — the expert role to simulate (e.g., "Senior DevOps Engineer", "Security Auditor", "Academic Researcher"). Defaults to inferring the most relevant persona from the note's content and tags.

---

## Rules

> **CRITICAL — read before doing anything else.**

- **Never modify the original note.** Output goes to a new companion note.
- **Be constructively critical**, not dismissive. The goal is to strengthen knowledge, not tear it down.
- **Ground challenges in specifics.** "This could be better" is useless. "This claims X but doesn't address Y edge case" is valuable.
- **Cite when possible.** If the vault contains a note that contradicts or supplements the target, reference it with `[[wikilinks]]`.
- Use the frontmatter convention in `AGENTS.md` (`date`, `modified`, `tags`, `hub`) on any new notes.

---

## Step 1 — Read and understand the target note

1. Read the note at `note-path`
2. Identify the note's:
   - **Core claims** — what it asserts as true
   - **Evidence provided** — what supports those claims
   - **Scope** — what it covers and what it explicitly excludes
   - **Domain** — infer the expert persona if not provided

---

## Step 2 — Determine the expert persona

If `expert-persona` was provided, use it directly.

If not, infer the most relevant persona based on:
- The note's tags and hub
- The technical domain of the content
- The type of claims being made (architectural → architect, operational → SRE, theoretical → researcher)

Common personas and when to use them:

| Persona | Best for |
|---------|----------|
| Senior DevOps Engineer | Infrastructure, CI/CD, automation notes |
| Security Auditor | Access control, networking, credentials |
| Academic Researcher | Theoretical concepts, methodology, citations |
| Product Manager | User-facing features, priorities, trade-offs |
| Staff Engineer | Architecture decisions, scalability, tech debt |
| Skeptical Peer | Any note — general critical review |

---

## Step 3 — Generate the expert review

Create a new note named `{target-name}-expert-review.md` in the same directory:

```markdown
---
date: {current timestamp}
modified: {current date}
tags:
  - explore
  - expert-review
hub: {same as target note}
---

# 🎯 Expert Review: {Target Note Title}

> Reviewed: [[{target note}]]
> Persona: **{Expert Persona}**
> Generated: {date}

## ✅ What This Note Gets Right
- {Strength 1 — specific and cited}
- {Strength 2}

## ⚠️ Weak Arguments or Missing Evidence
1. **{Claim}** — {Why it's weak. What evidence is missing. What edge case breaks it.}
2. **{Claim}** — {Challenge with specific counterexample or alternative.}

## 🔴 Blind Spots
- {Topic or perspective the note completely ignores}
- {Assumption the note makes that an expert would question}

## 💡 What an Expert Would Add
1. {Specific knowledge, technique, or framework the note should include}
2. {Related concept from a different domain that strengthens the argument}

## 📚 Suggested Reading
- [[Existing Note]] — addresses blind spot 1
- {External resource} — covers the missing evidence for claim 1

## 🏆 Overall Assessment
{2-3 sentence summary: depth level, readiness for a professional audience, recommended next steps}
```

---

## Step 4 — Extract actionable improvements

At the bottom of the review, add a concrete TODO list:

```markdown
## 📋 Improvement Checklist
- [ ] Add evidence for {claim 1}
- [ ] Address edge case: {specific scenario}
- [ ] Create missing note: [[{concept}]]
- [ ] Cross-reference with: [[{existing note}]]
```

---

## Common issues

**Note is too short for meaningful review:** If the note is under 100 words, suggest running `knowledge-distiller` first to expand it from raw sources, then re-running the interrogation.

**Expert persona doesn't match the content:** If the chosen persona has no relevance (e.g., "Security Auditor" for a cooking recipe), fall back to "Skeptical Peer" and note the mismatch.
