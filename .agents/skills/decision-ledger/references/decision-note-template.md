# Decision note template

Filename: `20 Work/Decisions/YYYY-MM-DD Decision - <title>.md`

```markdown
---
date: YYYY-MM-DDTHH:MM
modified: YYYY-MM-DD
type: note
status: open
confidence: 0.7
expected-outcome: "<một câu kiểm chứng được, có số đo và ngày>"
review-date: YYYY-MM-DD
assumptions:
  - "<giả định kiểm chứng được 1>"
  - "<giả định kiểm chứng được 2>"
outcome:
prediction-hit:
tags:
  - decision
  - mdlz
hub: "[[Work]]"
source:
  - "[[<meeting or note this came from>]]"
ai-generated: true
---

# YYYY-MM-DD Decision - <title>

## Bối cảnh
<Vì sao cần quyết định bây giờ. Sự kiện đã biết lúc quyết định.>

## Các phương án
- A. <phương án>
- B. <phương án>

## Lựa chọn
<Phương án chọn và lý do, viết tại thời điểm quyết định.>

## Kết quả kỳ vọng
<Giống `expected-outcome`, thêm cách đo và hạn chót.>

## Premortem
(Tùy chọn, khi confidence >= 0.8 hoặc rủi ro cao. Phải nêu assumption nào sai.)

## Review
(Để trống đến khi review. Không sửa các phần trên.)

### Bài học
(Chủ vault tự viết. Agent để trống.)
```

`prediction-hit` is `true`, `false` or `partial`. `confidence` is the probability that `expected-outcome` comes true, not "cảm giác ổn". Never set `verified:`.

## Review section (facts only)

```markdown
## Review - 2026-12-20
- **Outcome thực**: <điều thực sự xảy ra>
- **Lỗi dự đoán**: <thực tế trừ kỳ vọng, bằng số hoặc một câu cụ thể>
- **Assumption sai**: <giả định nào sai, hoặc "không có">
- **Lý lẽ có vững với thông tin lúc đó không?**: <câu trả lời của chủ vault, nguyên văn>

### Bài học
```

## Worked example

```markdown
date: 2026-12-09T17:30
type: note
status: open
confidence: 0.7
expected-outcome: "MDLZ duyệt demo frame Talkshow MS trước 2026-12-20"
review-date: 2026-12-20
assumptions:
  - "BDD gửi bản demo frame đầu tiên trước 12/12"
  - "MDLZ chỉ yêu cầu tối đa 1 vòng chỉnh sửa"
tags: [decision, mdlz]
hub: "[[Work]]"
```

Calibration example: 10 decisions at `confidence: 0.8`, 6 hit, so hit rate 60%, gap -20 points (overconfident). Next time record 60-65% when it feels like 80%. Ten samples is a hint, not a measurement.
