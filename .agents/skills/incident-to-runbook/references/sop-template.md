# SOP template (mode `sop`)

Use when the SAME procedure appears in 2 or more notes (for example press release distribution, media list update). File: `20 Work/Playbooks/<Topic> - SOP.md`. Same draft rules as runbooks.

````markdown
---
date: <YYYY-MM-DDTHH:MM>
modified: <YYYY-MM-DD>
type: note
tags:
  - sop
  - <client-kebab>
hub: "[[Work]]"
source: "[[<occurrence 1>]]"
ai-generated: true
---

# <Topic> - SOP

> [!warning] Bản nháp do AI viết, chưa kiểm tra.

## Mục đích & khi nào dùng
<outcome, trigger, how often; occurrences with [[links]]>

## Điều kiện tiên quyết
- Quyền / công cụ / thông tin cần có: <...>

## Các bước
1. <step> <- <source>
2. <step> <- <source>
   - Kiểm tra: <expected result>

## Biến thể đã thấy
| Lần | Khác biệt so với chuẩn | Nguồn |
|---|---|---|

## Failed Attempts / Do Not Repeat
- <what went wrong and why> (-> `DNR-NNN` nếu đã ghi)

## Người liên quan
- [[<person>]] - <role>

## Ứng viên tự động hóa
- <evidence collection, checklists, digests only; never decisions>

## Nguồn
- [[<note>]]
````
For a press-release SOP add the steps: cut `1000 words` and `300 words` versions, then client approval, then distribution.
