# Note skeletons

All use the frontmatter in SKILL.md. Replace `<...>`. Content language: Vietnamese for work notes.

## project (client deliverable)
```markdown
# <Deliverable>

> [!important] Tóm tắt
> <1-3 câu: mục tiêu, deadline, người duyệt>

## Bối cảnh
## Việc cần làm
- [ ] <task> - <owner> - <due>
## Rủi ro / câu hỏi mở
## Liên quan
- [[<Client> STATE]] - trạng thái client
```
If the project has a press-release item, add: `- [ ] Cắt bản 1000 words` and `- [ ] Cắt bản 300 words`.

## meeting
Use `20 Work/Meetings/YYYY-MM-DD Meeting - <title>.md`; see `.agents/skills/meeting-to-knowledge/SKILL.md`.

## person
```markdown
# <Name>

> [!info] Vai trò
> <outlet / company, role, phụ trách mảng gì>

## Liên hệ & sở thích viết
## Lịch sử làm việc cùng
- [[<meeting or project>]] - <what happened>
```

## review
```markdown
# <Event> - Rút kinh nghiệm

## Kết quả
## Điều làm tốt
## Điều cần cải thiện
## Hành động tiếp theo
```
For a reusable procedure use `.agents/skills/incident-to-runbook/SKILL.md`.

## study / reading
```markdown
# <Claim or question>

> [!important] Ý chính
> <one sentence>

## Giải thích
## Ví dụ
## Liên quan
- [[<note>]] - why
```
Reading notes add `source:` and a `## Trích dẫn` section.

## clip
`source:` required; keep the clipped text under `## Nội dung`, add `## Ghi chú` with your own words.

## hub
```markdown
# Work

> [!info] Hub
> Danh sách chính của <area>.

## Notes
- [[<note>]] - why
```
