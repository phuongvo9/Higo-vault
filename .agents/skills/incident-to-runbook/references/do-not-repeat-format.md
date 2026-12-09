# Do Not Repeat format (mode `do-not-repeat`)

File: `20 Work/Playbooks/Do Not Repeat.md`. One row per lesson. Append-only: never edit, reorder or delete existing rows; the new row goes at the end with the next ID.

## Columns
`ID | Ngày | Bài học (không làm X vì Y) | Nguồn | Phát hiện bởi`

- ID: `DNR-NNN`, next after the highest existing number.
- Ngày: date the lesson was learned, `YYYY-MM-DD`.
- Bài học: "Không <X> vì <Y>", plus "thay bằng <Z>" if known. One lesson per row.
- Nguồn: `[[note]]` link.
- Phát hiện bởi: a person `[[Name]]`, or `AI-proposed (unconfirmed)`. Do not attribute words to the owner.

## File skeleton (create only if missing)
````markdown
---
date: <YYYY-MM-DDTHH:MM>
modified: <YYYY-MM-DD>
type: note
tags:
  - do-not-repeat
  - playbook
hub: "[[Work]]"
ai-generated: true
---

# Do Not Repeat

Bảng bài học "không làm X vì Y", chỉ thêm dòng mới, không sửa dòng cũ. Đọc trước mỗi sự kiện mới. Xem thêm [[Media Roundtable - Translator Briefing Playbook]].

| ID | Ngày | Bài học (không làm X vì Y) | Nguồn | Phát hiện bởi |
|---|---|---|---|---|
````

## Example row
`| DNR-001 | 2026-12-08 | Không gửi brief cho phiên dịch sát ngày sự kiện vì họ không kịp học thuật ngữ ngành; thay bằng gửi trước T-3 kèm glossary | [[2026-12-08 - MS Roundtable Translator Brief]] | AI-proposed (unconfirmed) |`

## Appending safely
Append at end of file (add a trailing newline first if missing). Show the exact row(s) in chat before writing.
