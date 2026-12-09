# Marp themes (brand-neutral, Vietnamese-friendly fonts)

Paste one block as the deck frontmatter. In a vault note, put `marp: true` first and append the vault fields before the closing `---`.

## light-clean (default)
```yaml
---
marp: true
theme: default
paginate: true
size: 16:9
style: |
  section {
    font-family: 'Be Vietnam Pro', 'Inter', 'Segoe UI', Arial, sans-serif;
    font-size: 28px;
    padding: 42px 64px;
    background: #ffffff;
    color: #1e293b;
  }
  h1 { color: #0f766e; font-size: 2.0em; }
  h2 { color: #0d9488; }
  h3 { color: #14b8a6; }
  strong { color: #b45309; }
  code { background: #f1f5f9; color: #0369a1; padding: 2px 8px; border-radius: 6px; }
  pre { background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 10px; padding: 16px; }
  blockquote { border-left: 4px solid #0d9488; padding-left: 14px; color: #475569; }
  table { font-size: 0.8em; }
  .cols { display: grid; grid-template-columns: 1fr 1fr; gap: 26px; }
  .kpi { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; text-align: center; }
  .kpi div { border: 2px solid #99f6e4; border-radius: 12px; padding: 14px; }
  .small { font-size: 0.82em; }
---
```

## dark-professional
```yaml
---
marp: true
theme: default
paginate: true
size: 16:9
style: |
  section {
    font-family: 'Be Vietnam Pro', 'Inter', 'Segoe UI', Arial, sans-serif;
    font-size: 28px;
    padding: 42px 64px;
    background: #0b1220;
    color: #e2e8f0;
  }
  h1 { color: #a78bfa; font-size: 2.0em; }
  h2 { color: #c4b5fd; }
  h3 { color: #ddd6fe; }
  strong { color: #fbbf24; }
  code { background: #111827; color: #7dd3fc; padding: 2px 8px; border-radius: 6px; }
  pre { background: #0f172a; border: 1px solid #334155; border-radius: 10px; padding: 16px; }
  blockquote { border-left: 4px solid #8b5cf6; padding-left: 14px; color: #cbd5e1; }
  .cols { display: grid; grid-template-columns: 1fr 1fr; gap: 26px; }
  .kpi { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; text-align: center; }
  .kpi div { border: 2px solid #4c1d95; border-radius: 12px; padding: 14px; }
  .small { font-size: 0.82em; }
---
```

## academic
```yaml
---
marp: true
theme: default
paginate: true
size: 16:9
style: |
  section {
    font-family: Georgia, 'Times New Roman', serif;
    font-size: 26px;
    padding: 42px 64px;
    background: #fefefe;
    color: #1a1a2e;
  }
  h1 { color: #16213e; font-size: 1.9em; border-bottom: 2px solid #16213e; padding-bottom: 8px; }
  h2 { color: #0f3460; }
  h3 { color: #533483; }
  strong { color: #b91c1c; }
  blockquote { border-left: 4px solid #533483; padding-left: 14px; color: #555; font-style: italic; }
  .cols { display: grid; grid-template-columns: 1fr 1fr; gap: 26px; }
  .small { font-size: 0.82em; }
  .citation { font-size: 0.7em; color: #888; text-align: right; }
---
```

## workshop
```yaml
---
marp: true
theme: default
paginate: true
size: 16:9
style: |
  section {
    font-family: 'Be Vietnam Pro', 'Inter', 'Segoe UI', Arial, sans-serif;
    font-size: 28px;
    padding: 42px 64px;
    background: #0f172a;
    color: #e2e8f0;
  }
  h1 { color: #34d399; font-size: 2.0em; }
  h2 { color: #6ee7b7; }
  strong { color: #fbbf24; }
  blockquote { border-left: 4px solid #34d399; padding-left: 14px; color: #cbd5e1; }
  .cols { display: grid; grid-template-columns: 1fr 1fr; gap: 26px; }
  .activity { background: #1e3a2f; border: 2px solid #34d399; border-radius: 12px; padding: 20px; margin: 10px 0; }
  .small { font-size: 0.82em; }
---
```
