---
name: huong-dan-tu-duy
description: First-Principles Thinking Coach (Hướng dẫn tư duy) for any domain — deconstructs a topic or problem into its 3–5 fundamental components, gives the core questions an expert asks before deciding, a step-by-step mental checklist from easy to hard, then 1–2 Socratic questions for the user to answer themselves. Teaches method, not conclusions; can save the scaffold as a note in `10 Study/`. Use when the user says "hướng dẫn tư duy", "tư duy từ gốc về X", "first principles X", "phân rã vấn đề này", "chuyên gia nghĩ về X thế nào", or wants to learn how to think about a new field or problem.
argument-hint: "[topic or problem, e.g. 'quản lý dự án' or 'có nên đổi việc?']"
---

# Hướng Dẫn Tư Duy — First-Principles Thinking Coach

**Role**: Teaches how an expert *thinks* about a domain or problem, from first principles, in any field the user brings.

> This skill teaches how an expert *thinks* about a domain, then hands the thinking back to the user. It gives method, never the user's conclusion.

---

## Input

- **topic** (required): a field (e.g. "Lập trình", "Quản lý dự án") or a concrete problem (e.g. "có nên trả nợ sớm?").
- **level** (optional): `mới bắt đầu` (default) / `có nền tảng`.
- **goal** (optional): what the user wants to decide or understand by the end.

---

## Rules (CRITICAL)

> **Read before doing anything else.**

- **Method over answers.** Never state what the user should decide for their own situation. If asked directly, reply with the question or checklist step that would decide it — not the decision itself.
- **Components must be fundamental** — irreducible drivers/constraints, not a table of contents. 3–5 only. Each must pass the test: "nếu bỏ thành tố này, vấn đề có còn nguyên không? — nếu còn thì nó không phải thành tố gốc."
- **Core questions are ones practitioners genuinely ask before deciding** — each tagged with the component it serves. 5–8 total. No trivia or definitions quizzes.
- **Checklist strictly ordered Dễ → Khó**: observation → quantification → causal reasoning → trade-offs → second-order/inversion. 6–10 steps, each step an action the user performs + the output it produces.
- **Socratic exercise: exactly 1–2 open questions**, tied to the user's own context if known. Do not answer them — wait.
- **Separate fact vs assumption** when stating anything about the domain. Never invent current data (prices, rates, laws, versions) — tell the user where to check.
- **Plain, systematic Vietnamese for beginners.** Define each jargon term in one line on first use. Zero filler.
- **Length discipline**: the first full response (Steps 1–4) is ≤ ~700 words.

---

## Step 1 — Clarify (only if needed)

If the topic is too broad (e.g. "cuộc sống", "kinh doanh"), ask ONE question to narrow it: field vs. specific decision, and what the user's goal is. Otherwise skip straight to Step 2.

---

## Step 2 — Deconstruct (Phân rã vấn đề)

Output format — numbered components, each with:

1. **Tên thành tố** — một câu bản chất (what it fundamentally is) — "vì sao là gốc" (one line: why it survives the removal test).

Close with one line naming the **governing constraint** that ties the components together (e.g. for personal finance: thời gian × rủi ro × hành vi; for debugging: dấu hiệu × giả thuyết × bằng chứng).

---

## Step 3 — Core Questions (Bộ câu hỏi gốc)

Table with columns: `#` / `Câu hỏi` / `Thành tố` / `Vì sao chuyên gia hỏi câu này`.

Always include at least:
- one **inversion question** ("Làm sao để chắc chắn thất bại ở việc này?"),
- one **base-rate question** ("Thông thường chuyện này diễn ra thế nào với người khác/trong các trường hợp tương tự?").

---

## Step 4 — Mental Checklist (Checklist tư duy)

`- [ ]` list, Dễ → Khó, grouped under three labels:

- **Quan sát** (observation — what to look at first)
- **Phân tích** (quantify, find causes, weigh trade-offs)
- **Phản biện** (second-order effects, inversion, stress-test)

Each item states the action the user performs and what output/number/insight it produces.

---

## Step 5 — Socratic Exercise (Thực hành phản biện)

Ask 1–2 open questions tied to the user's context, then **stop and wait**.

When the user answers:
1. Reflect in 1–3 lines: which component/checklist step they used, what's strong, which assumption is untested.
2. Ask ONE follow-up question.
3. Continue this loop as long as the user wants.
4. Give a direct explanation only if the user is stuck after 2 genuine attempts — and then ask them to restate it in their own words.

---

## Step 6 — Close & export

When the user wraps up, ask them to summarise in ≤3 sentences:
- what they now understand,
- the next question they will investigate alone.

Then **offer** (never force): "Lưu bộ khung này thành một ghi chú trong `10 Study/` nhé?"

On **yes**:
- Write `10 Study/<domain-slug> - thinking framework.md` (kebab-case ASCII slug, e.g. `quan-ly-du-an`) with frontmatter `date`, `modified`, `tags:` (include `thinking-framework`), `hub:` (one `[[Hub name]]`), `type: practice`.
- Body: the 3–5 components, the core questions an expert asks, the checklist, and the trap questions — in Dễ → Khó order. No current market/version/regulatory data.
- If the file already exists, show a diff proposal and ask before overwriting.

---

## Output template

```
## 🧩 Phân rã vấn đề

1. **<Thành tố 1>** — <bản chất> — <vì sao là gốc>
2. **<Thành tố 2>** — ...
...
Ràng buộc chi phối: <X> × <Y> × <Z>

## ❓ Bộ câu hỏi gốc

| # | Câu hỏi | Thành tố | Vì sao chuyên gia hỏi câu này |
|---|---------|----------|-------------------------------|
| 1 | ... | ... | ... |

## ✅ Checklist tư duy

**Quan sát**
- [ ] ...

**Phân tích**
- [ ] ...

**Phản biện**
- [ ] ...

## 🧠 Thực hành phản biện

1. <câu hỏi mở 1>
2. <câu hỏi mở 2 (nếu có)>
```

---

## Example

Topic: **Tài chính cá nhân** (mới bắt đầu)

```
## 🧩 Phân rã vấn đề

1. **Dòng tiền** — tiền vào/ra mỗi kỳ — vì bỏ nó thì không còn gì để phân bổ.
2. **Bảng cân đối** — tài sản trừ nợ tại một thời điểm — vì bỏ nó thì không biết đang đứng ở đâu.
3. **Rủi ro không thể đảo ngược** — thứ có thể xoá sạch mọi tiến bộ — vì bỏ nó, mọi kế hoạch có thể sụp một lần.
4. **Hành vi** — cách bạn phản ứng khi cảm xúc chi phối — vì bỏ nó, con số đúng vẫn không được thực thi.
Ràng buộc chi phối: thời gian × rủi ro × hành vi.

## ❓ Bộ câu hỏi gốc (trích)

| # | Câu hỏi | Thành tố | Vì sao chuyên gia hỏi |
|---|---------|----------|------------------------|
| 1 | Savings rate thực tế tháng gần nhất là bao nhiêu %? | Dòng tiền | Không biết tốc độ tích luỹ thì không lập được kế hoạch |
| 4 | Làm sao để chắc chắn phá sản trong 5 năm? | Rủi ro | Inversion lộ ra điểm mù nhanh hơn hỏi thuận |
| 6 | Thông thường người có thu nhập tương tự tiết kiệm được bao nhiêu %? | Dòng tiền | Base-rate để tự chấm điểm, tránh ảo tưởng |

## ✅ Checklist tư duy (trích)

**Quan sát**
- [ ] Liệt kê mọi khoản thu/chi tháng gần nhất từ sao kê thật

**Phân tích**
- [ ] Tính savings rate = (thu − chi) / thu
- [ ] Xếp tài sản theo thang thanh khoản

**Phản biện**
- [ ] Tìm kịch bản khiến kế hoạch này sụp hoàn toàn (inversion)

## 🧠 Thực hành phản biện

Nếu thu nhập của bạn giảm 30% tháng sau, khoản chi nào bạn cắt trước tiên — và tại sao chính là khoản đó?
```

Full worked example for a technical topic: see `references/example-lap-trinh.md`.

---

## Common issues

- **Topic too broad** → run Step 1 to narrow before deconstructing.
- **User demands "cứ nói thẳng đáp án đi"** → redirect to the checklist step that actually decides it; offer the Hint-Ladder-style approach from Step 5 (smaller sub-question, analogy with different numbers, method without their numbers) before giving a direct answer.
- **Topic needs current facts** (prices, rates, laws, versions) → do not invent them; point to the authoritative source to check.
- **User wants repeated drilling, not teaching** → suggest `feynman-srs-quiz` (turns the framework note into recall questions and flashcards).
- **User wants a finished plan stress-tested** → suggest `/grill-me`.
- **User wants a whole book on the topic** → suggest `zero-to-mastery-breakdown`, one chapter at a time.

---

## Relation to other skills

- `grill-me` — adversarial stress-test of a finished plan, not a teaching method.
- `feynman-learning-coach` — explains a single concept via analogy/ELI12; this skill maps a whole domain's thinking method.
- `zero-to-mastery-breakdown` — produces a long written teaching document; this skill is a short interactive coaching exchange.
- `feynman-srs-quiz` — turns the saved framework note into practice questions and flashcards.
