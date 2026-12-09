# Gap analysis method

Used by `feynman-srs-quiz` Build mode's Lens 2 (Gap map) to identify what a source note doesn't yet cover, without creating a separate `-gaps.md` file — the gap map lives inside the quiz note itself.

## Step 1 — Read and map the target note

Extract:
- **Stated concepts** — explicitly defined terms and ideas.
- **Referenced but undefined** — `[[wikilinks]]` that point to non-existent notes, or terms named but never explained.
- **Assumed knowledge** — concepts mentioned without explanation that the reader is expected to already know.
- **Source attribution** — what raw sources this note draws from.

## Step 2 — Scan the vault for context

- Check which `[[wikilinks]]` in the note resolve to existing notes vs. orphans.
- Scan sibling raw material (e.g. `30 Reading/Clips/`) for source content that covers the same topic but wasn't referenced.
- Search for notes with overlapping tags that might provide connections worth noting.

## Step 3 — The gap map itself

Structure the findings as:
- **Stated** — concepts fully defined in the note.
- **Referenced but undefined** — named but not explained; candidates for a follow-up note.
- **Assumed knowledge** — terms used without explanation, expected as prior knowledge.
- **Unanswered questions / open contradictions** — from the source, not invented.
- **Knowledge depth score** — defined / (defined + undefined).

## Rule — offer, don't auto-create stub notes

Never automatically create follow-up stub notes for gaps found. Identify the top gaps and **offer** to create stub notes for the most impactful ones (prioritized by frequency of mention and centrality — how many other concepts they'd connect to), but only act on explicit approval. This preserves the user's control over how much the vault grows per session.

## Common issues

**Note has no wikilinks at all:** it may be a raw dump — suggest running it through `knowledge-distiller` first before gap analysis.

**Too many gaps found:** prioritize by frequency (concepts mentioned most often) and centrality (concepts that would connect to the most existing notes). Cap the report at 10 gaps maximum.

**Topic is too broad for one gap map:** ask the user to narrow to one sub-area before drafting the map — the same fix as narrowing a quiz topic.
