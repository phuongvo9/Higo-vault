# STATE.md line formats

File: `20 Work/Projects/<Client>/STATE.md`. Sections: Now / Next / Open loops / Decisions (last 10) / Shipped (last 10) / Pointers. At most 60 lines. Frontmatter `modified: YYYY-MM-DD` must be today after any edit.

- Open loop: `- [ ] <việc> — <owner> — since YYYY-MM-DD — <link: mail subject / [[note]]>`
- Decision: `- YYYY-MM-DD — <quyết định> — owner: <ai> — told: <ai, kênh nào>`
- Shipped: `- YYYY-MM-DD — <artifact> — audience: <team|customer|press> — <link>`

Examples (MDLZ):

- `- [ ] PO bài VietnamNews — Buu To Gia (MDLZ) — since 2026-11-04 — mail "MS | Vietnam News Article"`
- `- 2026-12-09 — Mass release cắt 2 bản 1000 words và 300 words — owner: Hạnh — told: Louise Phan, mail`
- `- 2026-12-08 — Translator brief cho Roundtable — audience: team — [[2026-12-08 - MS Roundtable Translator Brief]]`

Rules: new lines go at the top of Decisions / Shipped; never link STATE by bare name (many files share it), link the project note instead; any press-release item needs a task to cut the `1000 words` and `300 words` versions.
