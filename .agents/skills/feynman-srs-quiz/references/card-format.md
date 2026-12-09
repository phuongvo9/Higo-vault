# Card format

Card syntax is a simplified, forward-compatible subset of the Obsidian **Spaced Repetition** community plugin's syntax. The plugin does not need to be installed — cards read fine as plain text, and become directly reviewable in the plugin if it is installed later. `scripts/srs.py` is the parser/scheduler until then.

## Card types

**Single-line** — `Question::Answer`
```
Photosynthesis happens in which organelle?::Chloroplast
```

**Two-way** (reviewed in both directions, two independent schedules) — `Front:::Back`
```
Pivot table:::A summary table that groups and aggregates rows of a data range
```

**Multi-line** — question line(s), a line containing only `?`, then answer line(s). Blank line before and after the block.
```
Which three parts make up an IELTS Task 2 essay body paragraph?
?
Topic sentence, explanation with an example, and a link back to the question
```

> The `?` line goes **after** the question, never before it. A `?` before the question is the single most common mistake — `srs.py scan` will silently misparse it as an empty question, so always re-run `scan` after writing cards and check the count.

## Deck tagging

A standalone tag line `#flashcards/<deck>` (e.g. `#flashcards/english/ielts-writing`) sets the deck for every card below it, until the next such line. As a fallback, a `flashcards/<deck>` entry in the note's frontmatter `tags:` list sets the deck for the whole file if no inline tag is found first.

Use a deck path that mirrors the topic's place in the vault, e.g. `<subject>/<topic>` (`english/ielts-writing`, `excel/pivot-tables`).

## Scheduling state

An HTML comment, invisible in Obsidian reading view, holds the SM-2-style schedule. **No comment = new card.**

- Single-line: appended to the end of the card's own line — `Photosynthesis happens in which organelle?::Chloroplast <!--SR:!2026-09-26,3,250-->`
- Multi-line: its own line, immediately after the last answer line (still inside the block, before the trailing blank line)
- Two-way: `<!--SR:!<due1>,<interval1>,<ease1>!<due2>,<interval2>,<ease2>-->`

Format of one triplet: `!YYYY-MM-DD,interval-in-days,ease` (ease starts at 250, floor 130).

**Never hand-edit this comment.** Always go through `srs.py grade <file> <line> <grade>` — it is the only thing that should touch it, and it rewrites nothing else on the line or in the file.

## What NOT to make a card

- Volatile point-in-time facts (current prices, today's exchange rate, "as of this week" statistics) — these decay before the next review and would train you on stale numbers. Note them as prose instead, or as a dated callout.
- Multi-step scenarios that need judgment (a case study with trade-offs) — those belong in the note's Challenges section as folded `> [!question]-` callouts, not as cards. A card should have one clear, checkable answer.
- Anything you'd need to re-verify live before trusting operationally (flagged in the source as "unconfirmed" or "check first") — card the *caveat itself* ("is this figure confirmed or still unverified?"), not the unconfirmed value as if it were settled fact.
