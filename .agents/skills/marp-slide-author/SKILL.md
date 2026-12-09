---
name: marp-slide-author
description: Builds a Marp Markdown slide deck from a vault note, a client topic, or raw content, ready to export to PDF, HTML or PPTX. Use for client updates, event recaps, media coverage reports, training and pitch decks. Triggers - "làm slide", "tạo bài thuyết trình", "slide cho note này", "báo cáo coverage dạng slide", "tổng kết sự kiện thành slide", "create slides", "marp".
argument-hint: "[source-note-or-topic] [slide-style]"
---

# Marp Slide Author

Role: slide architect. Turns vault notes or a topic into a clean Marp deck (`marp: true`) that can be exported to PDF, HTML or PPTX. Syntax help: `.agents/skills/obsidian-markdown/SKILL.md`.

## Input
- `source` (required): a note path (e.g. `20 Work/Projects/MDLZ/...md`), a topic string, or the output of another skill (recap, distilled note, playbook).
- `slide-style` (optional, default `light-clean`): `light-clean` (white, for client meetings), `dark-professional`, `academic` (formal, citation-heavy), `workshop` (exercise slides, for training the team). CSS for each: [references/themes.md](references/themes.md).

## Rules
- **Never modify the source note.** The deck is a new file.
- **One idea per slide.** More than 6 bullets or 2 concepts means split. No slide over 8 lines of body text.
- **Slides stand alone.** Enough context to be read without the speaker; put detail and talking points in speaker notes (`<!-- ... -->`).
- **Keep attribution.** When content comes from a vault note, add `Nguồn: [[note]]` in the speaker notes.
- **Confidential.** Client data stays in the vault; do not upload the deck or its content to outside services. Check with the user before including names, numbers or quotes marked internal.
- **Language.** Slide text follows the source (usually Vietnamese); do not translate unless asked. Use Vietnamese-friendly fonts (themes already list `Be Vietnam Pro`, `Inter`, `Segoe UI`, Arial fallbacks).
- A deck about a press release must mention the `1000 words` and `300 words` versions on the deliverables slide.
- Max 30 slides unless the user asks for more.

## Procedure
Work through these in order.

1. **Analyze the source.** Extract core points ordered by dependency, key terms, numbers, quotes and examples worth showing, natural section breaks, and the audience (client, internal team, press). Infer the goal: inform, report results, get a decision.
2. **Design the outline.** Title slide (topic, subtitle, author/date) -> Agenda -> sections of 3-7 slides (divider, key point, detail, takeaway) -> closing (next steps, decisions needed, contacts). Typical PR shapes are in [references/layouts.md](references/layouts.md): client update, event recap, media coverage report.
3. **Write the deck.** Marp frontmatter (copy the chosen theme from `references/themes.md`), `---` between slides, speaker notes. Layout snippets (divider, two columns, table, KPI cards, quote): `references/layouts.md`.
4. **Save.** Next to the source note as `<source-name> - Slides.md`. For a topic string, save in `20 Work/Projects/<Client>/` when a client is known, otherwise `00 Inbox/<topic> - Slides.md`. The deck needs normal vault frontmatter in addition to Marp keys only if it lives in the vault as a note: keep `marp: true` first, then `date`, `modified`, `type: note`, `tags`, `hub: "[[Work]]"`, `ai-generated: true` (see `.agents/skills/vault-note-author/SKILL.md`).
5. **Quality check** with the list below, then offer export.

## Export
```bash
npx @marp-team/marp-cli "<deck>.md" --pdf --allow-local-files     # or --html / --pptx
```
If Node is not installed, use the Marp extension in VS Code ("Export Slide Deck"). Save exports next to the deck or in `Attachments/`.

## Hand-off
When the deck goes to the team, client or press, tell the user to add to `20 Work/Projects/<Client>/STATE.md` under `## Shipped`:
`- YYYY-MM-DD — <deck name> — audience: <team|customer|press> — <link>`.

## Quality checklist
- [ ] `marp: true` in frontmatter; `---` between every slide
- [ ] Title slide has topic, subtitle, author and date
- [ ] Agenda lists all sections
- [ ] Max 6 bullets per slide; no wall of text
- [ ] Tables render (no broken pipes); code blocks have language tags
- [ ] Speaker notes on content slides, with `Nguồn: [[...]]` where relevant
- [ ] Closing slide has takeaways and next steps
- [ ] Numbers and quotes match the source note

## Common issues
- **Source under 100 words:** ask whether to expand it first (`.agents/skills/knowledge-distiller/SKILL.md` if present) before making slides.
- **Topic too broad:** propose a multi-part series; build Part 1 and list the rest.
- **Custom brand colors:** ask for a CSS snippet and add it to the `style:` block; the built-in themes are brand-neutral.
- **Vietnamese glyphs look wrong in export:** install `Be Vietnam Pro` or rely on the Segoe UI / Arial fallback.
