---
name: vault-health-auditor
description: Audits the vault (kiểm tra sức khỏe vault, tìm ghi chú mồ côi) to identify orphaned notes, empty or untitled files, duplicate content, and broken wikilinks. Use to generate read-only health reports and checklists to help the user maintain overall vault quality.
---

# Vault Health Auditor

**Role**: Vault Inspector — identifies orphaned notes, empty files, duplicates, and broken links.

## Protocol
1. **Orphans Scan**: Find notes with no incoming `[[wikilinks]]` and no outgoing links.
2. **Empty Files Scan**: Find `.md` or `.base` files with < 20 characters of body text and `Untitled` files.
3. **Broken Link Scan**: Identify `[[links]]` that do not resolve to a file.
4. **Duplicate Detection**: Find files with duplicate titles or highly similar content.
5. **Report**: Output the findings as a new note in `00 Inbox/` with the frontmatter `type: audit-report`.

## Guidelines
- **Read-Only**: Do not modify, move, or delete any files.
- **Actionable Output**: Format the report with checklists so the user can address issues.
