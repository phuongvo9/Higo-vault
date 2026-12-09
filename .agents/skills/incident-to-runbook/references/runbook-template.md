# Runbook template (mode `runbook`)

File: `20 Work/Playbooks/<Topic> - Runbook.md`. Replace every `<...>`. Failed Attempts and Do Not Repeat are mandatory.

````markdown
---
date: <YYYY-MM-DDTHH:MM>
modified: <YYYY-MM-DD>
type: note
tags:
  - runbook
  - <client-kebab>
  - <topic-kebab>
hub: "[[Work]]"
source: "[[<event or recap note>]]"
ai-generated: true
---

# <Topic> - Runbook

> [!warning] Bản nháp do AI viết
> Chưa được kiểm tra. Bước đánh dấu `chưa kiểm chứng` không có nguồn trong ghi chú.

## Khi nào dùng
- Tình huống / tín hiệu: <what triggers this> <- <source>
- Không dùng khi: <look-alike needing another playbook> <- <source>

## Kiểm tra nhanh
1. <read-only check: who, what to look at> <- <source>

## Chẩn đoán
| Giả thuyết | Bằng chứng cần có | Trạng thái | Nguồn |
|---|---|---|---|
| <hypothesis> | <what proves or refutes> | confirmed / rejected / open | <note> |

- Nếu <observation A> -> <branch 1>
- Nếu không rõ -> thu thêm bằng chứng, hỏi người duyệt, đừng gửi phản hồi vội

## Xử lý
1. **Thu bằng chứng trước** (chụp màn hình, lưu link, ghi giờ): <...>
2. **Quyết định** (người duyệt: <role>; ảnh hưởng tới client: <...>)
3. <action step> <- <source>
4. Kiểm tra sau khi xử lý: <...>

> Link, don't copy: xem [[<existing playbook>]].

## Failed Attempts
| Đã thử | Vì sao không hiệu quả | Nguồn |
|---|---|---|
| <attempt> | <reason> | <note> |

## Do Not Repeat
- Không <X> vì <Y> (-> `DNR-NNN` trong [[Do Not Repeat]])

## Liên hệ / vai trò
| Người / vai trò | Khi nào gọi | Việc họ làm |
|---|---|---|
| [[<person>]] | <condition> | <role> |

## Câu hỏi mở
- <unproven item>

## Nguồn
- [[<note>]] - <what was taken from it>
````
