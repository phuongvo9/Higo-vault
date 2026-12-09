---
date: 2026-12-03T20:30
modified: 2026-12-03
type: note
tags:
  - start-here
hub: "[[Work]]"
---

# 👋 Bắt đầu ở đây / Start here

> [!tip] Hướng dẫn trực quan cho người mới (có sơ đồ)
> Xem ngay [[Hướng dẫn sử dụng Higo-vault & AI Skills]] để nắm cách dùng Obsidian + 19 AI Skills theo nhịp làm việc hằng ngày qua sơ đồ minh hoạ.

## 1. Vault này để làm gì / What this vault is for
- **Công việc & Dự án** → `20 Work/` (`Projects/BDD-HAECO/`, `Projects/MDLZ/`, `Projects/P&G/`, `Meetings/`, `People/`, `Reviews/`)
- **Học tập** → `10 Study/` · **Đọc & viết** → `30 Reading/`
- Chưa biết để đâu? Ném vào `00 Inbox/`, cuối tuần nhờ agent sắp xếp (`vault-triage`).

## 2. Ba thói quen / Three habits
1. **Ghi bằng lời của mình** — không copy cả bài; giữ link nguồn trong `source:`.
2. **Mỗi note đều có kết nối** — gắn `hub:` (`[[Work]]`, `[[Study]]`, `[[Reading]]`) hoặc link tới một note liên quan.
3. **Học là phải tự kiểm tra** — biến note học thành flashcard (`feynman-srs-quiz`) hoặc ôn qua `/teach` mỗi ngày 10 phút.

## 3. Nói gì với Antigravity / What to say to the agent
Mở thư mục vault này trong Antigravity (*File → Open Folder*). Agent tự đọc `AGENTS.md` và 19 skill trong `.agents/skills/`.

| Bạn muốn | Gõ thử |
|---|---|
| Lưu một bài web | `Clip this page into 30 Reading/Clips: <URL>` |
| Rút ý từ bài đã clip | `Distill the clip "<tên note>" into atomic notes` |
| Hiểu một khái niệm | `Feynman this: <khái niệm>` / `giải thích đơn giản <khái niệm>` |
| Làm flashcard | `Make flashcards from 10 Study/<note>.md` |
| Ôn bài hằng ngày | `revise my cards` |
| Tự kiểm tra lại buổi làm việc | `/teach <chủ đề hoặc đường dẫn file>` |
| Tóm tắt cuộc họp | `Process this meeting:` rồi dán transcript/ghi chú |
| Lên kế hoạch ngày | `Plan my day` |
| Tổng kết tuần | `Summarize my work notes for this week` |
| Dọn Inbox | `Triage my inbox` |
| Bị hỏi vặn kế hoạch | `Grill me on this plan: …` |
| Tư duy từ gốc | `hướng dẫn tư duy về <chủ đề>` |

> [!tip] Cấu hình Obsidian đã bật sẵn
> Core plugins **Templates** (trỏ tới `Templates/`), **Bases** (dùng cho [[Work]], [[Study]], [[Reading]] qua [[Hubs.base]]), **Backlinks**, **Properties view**, và **Attachments** mặc định vào `Attachments/`.

> [!note] Lưu ý nếu dùng `defuddle`
> `defuddle` chưa cài trên máy này — bạn có thể cài bằng `npm install -g defuddle` nếu muốn clip web qua CLI, hoặc để agent dùng công cụ đọc web có sẵn.

> [!warning] An toàn & Bảo mật
> Agent không được xoá note khi chưa có xác nhận dry-run. Note công việc (`20 Work/`) có thể chứa thông tin bảo mật của khách hàng — không gửi lên website hoặc dịch vụ bên ngoài.
