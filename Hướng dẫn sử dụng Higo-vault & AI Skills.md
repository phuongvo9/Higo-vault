---
date: 2026-12-03T20:38
modified: 2026-12-03
type: note
tags:
  - guide
  - onboarding
  - ai-skills
  - obsidian
hub: "[[Work]]"
ai-generated: true
---

# 🧭 Hướng dẫn sử dụng Higo-vault & AI Skills cho người mới

> [!info] Dành cho Hạnh
> Tài liệu này giúp bạn dùng **Obsidian** (nơi lưu và nối kiến thức) kết hợp với **Antigravity AI** (trợ lý chạy 19 skills trong vault) mà không cần nhớ nhiều quy tắc kỹ thuật.

---

## 1. Bức tranh tổng thể: Obsidian + Antigravity phối hợp thế nào?

Obsidian là **cuốn sổ thông minh** để bạn đọc, viết và xem bản đồ liên kết. Antigravity là **người trợ lý ngồi ngay trong cùng thư mục đó**: tự đọc luật ở [[AGENTS]] và dùng các **Skills** (kỹ năng dựng sẵn) để làm phần việc tay chân cho bạn.

```mermaid
flowchart LR
    H["Hạnh (Người dùng)"] -->|"Viết ghi chú, đọc lại, suy ngẫm"| O["Obsidian (Giao diện ghi chú)"]
    H -->|"Ra lệnh bằng tiếng Việt/Anh"| A["Antigravity AI (Trợ lý)"]
    O <-->|"Cùng mở 1 thư mục"| V["Higo-vault (Dữ liệu trên máy)"]
    A -->|"Đọc luật"| R["AGENTS.md"]
    A -->|"Chạy kỹ năng"| S["19 AI Skills (.agents/skills)"]
    S -->|"Tạo / Sắp xếp / Tóm tắt"| V
```

> [!tip] Điều quan trọng nhất cần nhớ
> Bạn **không cần nhớ tên kỹ thuật của skill**. Chỉ cần nói mục đích bằng ngôn ngữ tự nhiên (ví dụ: *"dọn inbox giúp mình"* hoặc *"tóm tắt cuộc họp này"*), Antigravity sẽ tự chọn đúng skill.

---

## 2. Bản đồ thư mục & Vòng đời một ghi chú

Thay vì để mọi file lẫn lộn ngoài màn hình chính, vault chia thành các ngăn rõ ràng theo mục đích sử dụng:

```mermaid
flowchart TD
    IN["00 Inbox (Ghi nhanh chưa kịp xếp)"] -->|"Cuối ngày / cuối tuần gọi: vault-triage"| SORT{"Phân loại theo nội dung"}
    SORT -->|"Học tập, khái niệm, flashcard"| ST["10 Study"]
    SORT -->|"Công việc, dự án, họp hành"| WK["20 Work"]
    SORT -->|"Bài đọc, sách, link web"| RD["30 Reading"]

    WK --> P["Projects (BDD-HAECO / MDLZ / P&G)"]
    WK --> M["Meetings (Biên bản họp)"]
    WK --> PP["People (Đồng nghiệp / Đối tác)"]
    WK --> RV["Reviews (Tổng kết tuần / tháng)"]

    RD --> CL["Clips (Bài web lưu thô)"]
    CL -->|"Rút gọn bằng lời của mình: knowledge-distiller"| RD

    ST -->|"Gắn hub: Study"| HS["Hubs/Study"]
    WK -->|"Gắn hub: Work"| HW["Hubs/Work"]
    RD -->|"Gắn hub: Reading"| HR["Hubs/Reading"]
```

### Quy ước 4 thành phần cơ bản trong Obsidian (cho người mới)

```mermaid
flowchart LR
    FM["1. Frontmatter (Thuộc tính đầu note)"] --- WL["2. Wikilink [[Tên Note]]"]
    WL --- TP["3. Templates (Mẫu có sẵn)"]
    TP --- HB["4. Hubs + Bases (Trang tổng hợp tự động)"]
```

1. **Frontmatter (Properties ở đầu mỗi note)**: Giống như "nhãn dán" trên bìa hồ sơ gồm `date`, `type` (loại note), `tags` (từ khoá), `hub` (thuộc ngăn nào). Trong Obsidian, phần này hiển thị thành bảng gọn gàng ở đầu trang.
2. **Wikilink `[[...]]`**: Chỉ cần gõ `[[` rồi chọn tên một note khác để nối chúng lại. Khi mở **Graph view** hoặc **Backlinks**, bạn sẽ thấy toàn bộ mạng lưới ý tưởng liên quan tới nhau (ví dụ: `[[P&G]]` nối tới `[[P&G Mid-Autumn Visit 2026]]`).
3. **Templates (`Templates/`)**: Mẫu dựng sẵn khi tạo note mới (gồm `Note`, `Project`, `Meeting`, `Study`, `Reading`). Bạn bấm biểu tượng *Insert template* trong Obsidian để khỏi phải gõ lại khung từ đầu.
4. **Hubs (`Hubs/`)**: Các trang tổng hợp trung tâm ([[Work]], [[Study]], [[Reading]]). Nhờ file [[Hubs.base]], mọi note bạn bỏ vào đúng thư mục hoặc gắn đúng `hub:` sẽ **tự động hiện ra thành bảng**.

---

## 3. Nhịp làm việc hằng ngày & Hằng tuần (Daily & Weekly Flow)

Đây là cách bạn dùng vault nhẹ nhàng mỗi ngày mà không bị quá tải:

```mermaid
flowchart LR
    S["Sáng: Lên kế hoạch (chief-of-staff)"] --> T["Trong ngày: Làm việc / Họp / Đọc"]
    T --> N["Ném nhanh ghi chú thô vào 00 Inbox"]
    T --> M["Họp xong -> meeting-to-knowledge"]
    T --> D["Đọc bài web -> defuddle + knowledge-distiller"]
    N --> C["Cuối ngày: Viết Reflection & Shutdown"]
    M --> C
    D --> C
    C --> W["Cuối tuần: Dọn Inbox + Tổng kết + Khám sức khoẻ vault"]
```

### A. Buổi sáng (5–10 phút): Lên kế hoạch ngày
- Mở Antigravity và gõ: **`Plan my day`**
- Skill `chief-of-staff` sẽ hỏi bạn vài câu ngắn (hôm nay năng lượng thế nào, việc gì bắt buộc phải xong, lịch họp ra sao) → sau đó sắp xếp theo **Ma trận Eisenhower** (Khẩn cấp / Quan trọng) thành kế hoạch rõ ràng.

### B. Trong ngày: Xử lý cuộc họp, tài liệu & ý tưởng bất chợt
Xem luồng phối hợp giữa bạn và AI khi có một cuộc họp hoặc một bài viết mới:

```mermaid
sequenceDiagram
    participant Hanh as Hạnh
    participant Inbox as 00 Inbox / Ghi chú thô
    participant AI as Antigravity Skill
    participant Work as 20 Work / 30 Reading

    Hanh->>Inbox: Dán transcript họp hoặc gửi link bài viết
    Hanh->>AI: "Process this meeting" hoặc "Clip & distill URL này"
    AI->>AI: Đọc cấu trúc vault & tìm note liên quan (People, Projects)
    AI->>Work: Tạo note sạch (Decisions, Actions, Links)
    AI-->>Hanh: Báo cáo kết quả & giữ nguyên thông tin gốc để bạn duyệt
```

- **Khi đang bận / có ý tưởng bất chợt**: Tạo một note nhanh bỏ thẳng vào `00 Inbox/`. Đừng mất công nghĩ xem nên đặt tên hay để thư mục nào ngay lúc đó.
- **Sau cuộc họp**: Dán ghi chú rời rạc hoặc transcript cho AI và nói: *"Process this meeting"* (`meeting-to-knowledge`). AI tự tách thành **Decisions** (đã chốt gì), **Actions** (việc gì, ai làm, hạn nào), **Open questions** (câu hỏi còn mở).

### C. Cuối ngày: Reflections (Suy ngẫm) & Evening Shutdown
> [!important] Tại sao Reflections là phần giá trị nhất trong vault?
> AI có thể tóm tắt tài liệu, nhưng **chỉ có bạn** mới biết mình đã rút ra bài học gì, cảm thấy điều gì hiệu quả hay chưa ổn trong một chiến dịch (như `MDLZ` hay `P&G`).

**Cách viết Reflection đơn giản (3–5 phút cuối ngày):**
1. Dùng câu lệnh **`evening shutdown`** (qua `chief-of-staff`) hoặc tạo một note theo ngày trong `20 Work/` (ví dụ `2026-12-03.md`).
2. Trả lời nhanh 3 câu ngắn bằng chính giọng văn của bạn:
   - *Hôm nay việc gì chạy mượt, việc gì bị vướng?*
   - *Mình học được một bài học / lưu ý gì cho lần sau?*
   - *Link tới note dự án liên quan* (ví dụ `[[Mondelez Kinh Đô - Tết 2027 PR Plan]]`).
3. Nếu vừa làm xong một phiên nghiên cứu hoặc lập kế hoạch phức tạp với AI, gõ **`/teach`** để AI hỏi kiểm tra lại xem bạn đã nắm chắc hết các quyết định chưa.

### D. Cuối tuần (15 phút): Dọn dẹp & Tổng kết
1. **`Triage my inbox`** (`vault-triage`): AI đọc toàn bộ `00 Inbox/`, đề xuất bảng phân loại (chỉ di chuyển sau khi bạn đồng ý).
2. **`Summarize my work notes for this week`** (`work-journal-processor`): Gom các việc đã làm, quyết định và TODO còn tồn thành báo cáo tuần trong `20 Work/Reviews/`.
3. **`Kiểm tra sức khoẻ vault`** (`vault-health-auditor` + `vault-broken-link-fixer`): Tìm note bị bỏ quên (mồ côi) hoặc link `[[...]]` bị gãy để giữ vault luôn sạch.

---

## 4. Bản đồ 19 AI Skills: Khi nào dùng cái nào?

```mermaid
flowchart TD
    Q{"Bạn đang muốn làm gì?"}

    Q -->|"1. Công việc & Dự án"| W1["Plan my day / evening shutdown -> chief-of-staff"]
    Q -->|"1. Công việc & Dự án"| W2["Tóm tắt cuộc họp -> meeting-to-knowledge"]
    Q -->|"1. Công việc & Dự án"| W3["Tổng kết tuần/tháng -> work-journal-processor"]
    Q -->|"1. Công việc & Dự án"| W4["Tạo bảng theo dõi dữ liệu -> obsidian-bases"]

    Q -->|"2. Học & Tư duy sâu"| S1["Hiểu nhanh khái niệm khó -> feynman-learning-coach"]
    Q -->|"2. Học & Tư duy sâu"| S2["Tạo & ôn flashcard -> feynman-srs-quiz"]
    Q -->|"2. Học & Tư duy sâu"| S3["Học từ số 0 / gộp tài liệu rối -> zero-to-mastery-breakdown"]
    Q -->|"2. Học & Tư duy sâu"| S4["Tư duy từ gốc (tiếng Việt) -> huong-dan-tu-duy"]
    Q -->|"2. Học & Tư duy sâu"| S5["Hỏi vặn kế hoạch / Phản biện -> grill-me / expert-interrogator"]
    Q -->|"2. Học & Tư duy sâu"| S6["Ôn lại phiên làm việc -> teach"]

    Q -->|"3. Đọc & Viết ghi chú"| R1["Lưu bài web sạch quảng cáo -> defuddle"]
    Q -->|"3. Đọc & Viết ghi chú"| R2["Rút thành các note nhỏ -> knowledge-distiller"]
    Q -->|"3. Đọc & Viết ghi chú"| R3["Trình bày chuẩn Obsidian -> obsidian-markdown"]

    Q -->|"4. Sắp xếp & Bảo trì Vault"| T1["Dọn 00 Inbox -> vault-triage"]
    Q -->|"4. Sắp xếp & Bảo trì Vault"| T2["Tìm note mồ côi / trùng -> vault-health-auditor"]
    Q -->|"4. Sắp xếp & Bảo trì Vault"| T3["Sửa link bị gãy -> vault-broken-link-fixer"]
    Q -->|"4. Sắp xếp & Bảo trì Vault"| T4["Tạo Hub mới khi chủ đề lớn -> auto-moc-updater"]
    Q -->|"4. Sắp xếp & Bảo trì Vault"| T5["Tạo skill mới lặp lại -> create-skill"]
```

---

## 5. Ví dụ thực tế áp dụng ngay vào các dự án của Hạnh

| Tình huống thực tế trong `Higo-vault` | Câu bạn gõ cho Antigravity | Skill chạy ngầm & Kết quả |
|---|---|---|
| Muốn rà soát kế hoạch Tết trước khi gửi khách hàng | `Grill me on 20 Work/Projects/MDLZ/Mondelez Kinh Đô - Tết 2027 PR Plan.md` | `grill-me` hỏi vặn từng điểm yếu, rủi ro ngân sách/timeline để bạn vá lỗ hổng |
| Muốn một chuyên gia PR phản biện báo cáo HAECO | `Review 20 Work/Projects/BDD-HAECO/HAECO Group Desktop Research - Báo cáo.md as a Senior Employer Branding Director` | `expert-interrogator` chỉ ra lập luận yếu, thiếu số liệu và điểm mù |
| Có 10 file ghi chú/tài liệu lộn xộn về một chiến dịch mới | `Tổng hợp lại toàn bộ thông tin trong 20 Work/Projects/P&G/ để người mới đọc là hiểu` | `zero-to-mastery-breakdown` ghép thành 1 tài liệu mạch lạc từ gốc tới ngọn |
| Muốn hiểu một chủ đề chuyên ngành mới (vd: MRO hàng không hoặc CSDW) | `Feynman this: mô hình MRO hàng không` hoặc `hướng dẫn tư duy về employer branding ngành kỹ thuật` | `feynman-learning-coach` / `huong-dan-tu-duy` giải thích đơn giản + đặt câu hỏi gợi mở |
| Lưu một bài báo thị trường từ web về đọc và rút ý | `Clip this page into 30 Reading/Clips: <URL>` rồi `Distill the clip "<tên file>"` | `defuddle` lưu bài sạch + `knowledge-distiller` tách thành note ngắn trong `30 Reading/` |
| Ôn kiến thức đã học 10 phút mỗi ngày | `Make flashcards from 10 Study/<tên note>.md` rồi hôm sau gõ `revise my cards` | `feynman-srs-quiz` tạo thẻ và chấm bài theo lịch lặp lại ngắt quãng |
| Cuối tuần `00 Inbox/` bị đầy | `Triage my inbox` | `vault-triage` lập bảng gợi ý nơi chuyển từng file, chờ bạn duyệt mới chuyển |

---

## 6. Quy tắc an toàn của AI trong Vault

```mermaid
stateDiagram-v2
    [*] --> AiVietNote: AI tạo hoặc sửa note
    AiVietNote --> DanhDau: Gắn ai-generated true
    DanhDau --> HanhDuyet: Hạnh đọc & sửa theo ý mình
    HanhDuyet --> HoanThien: Gỡ ai-generated khi đã kiểm tra

    [*] --> DiChuyenNote: Muốn dọn hoặc đổi tên
    DiChuyenNote --> DryRun: AI phải hiện bảng Dry-run trước
    DryRun --> ThucThi: Chỉ thực hiện khi Hạnh đồng ý
```

> [!warning] 4 nguyên tắc không bao giờ phá vỡ
> 1. **Không tự xoá note**: AI chỉ di chuyển hoặc đổi tên sau khi đưa bảng xem trước (*dry-run*) cho bạn duyệt.
> 2. **Bảo mật thông tin khách hàng**: Ghi chú trong `20 Work/` (HAECO, MDLZ, P&G…) không được gửi lên website hay dịch vụ bên ngoài.
> 3. **Giữ nguyên ngôn ngữ**: Note viết bằng tiếng Việt hay tiếng Anh sẽ được giữ nguyên, AI không tự dịch trừ khi bạn yêu cầu.
> 4. **Luôn giữ link chạy được**: Khi đổi tên hoặc chuyển thư mục, các `[[wikilinks]]` phải được cập nhật theo.

---

## Liên kết nhanh trong Vault
- [[Welcome]] — Trang chào mừng & bảng câu lệnh nhanh
- [[AGENTS]] — Bộ luật dành cho AI agent
- [[Work]] · [[Study]] · [[Reading]] — 3 Hub trung tâm
- [[Hubs.base]] — Bảng tổng hợp tự động bằng Obsidian Bases
