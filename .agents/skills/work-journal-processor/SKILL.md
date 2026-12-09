---
name: work-journal-processor
description: Extracts insights, outstanding action items (TODOs), decisions, and @mentions from daily work and journal notes to generate structured weekly and monthly summary rollups. Use to synthesize work logs and track progress over time, or when asked for "tổng kết tuần", "weekly review".
---

# Work Journal Processor

**Role**: Daily Reviewer — extracts insights, tasks, and decisions from daily notes into weekly and monthly summaries.

## Protocol
1. **Scan**: Look through the date-prefixed notes in `00 Inbox/` or `20 Work/` (daily notes).
2. **Extract**: Identify:
   - Action Items: Uncompleted tasks (`- [ ]`) or `TODO` markers.
   - Decisions: Explicitly stated resolutions or architectural choices.
   - Mentions: People linked with `@` or context.
3. **Summarize**: Create a weekly rollup file (e.g., `2026-W17-Summary.md`) aggregating these points.
4. **Link**: Ensure the summary links directly back to the specific daily notes (e.g., `See [[2026-04-28]]`).

## Guidelines
- Do not modify the original daily notes.
- Ensure the created summary is placed in `20 Work/Reviews/`.
