Full example first response for topic: **"Lập trình — debug một lỗi production"** (level: mới bắt đầu), followed by a sample user answer and the coach's reflection + follow-up question.

---

## 🧩 Phân rã vấn đề

1. **Triệu chứng (Symptom)** — biểu hiện bên ngoài mà người dùng/hệ thống báo cáo (lỗi, log, crash) — vì bỏ nó thì không có gì để bắt đầu điều tra; mọi việc debug xuất phát từ một triệu chứng cụ thể.
2. **Giả thuyết (Hypothesis)** — một lý do có thể giải thích triệu chứng — vì bỏ nó thì bạn chỉ đang "thử ngẫu nhiên" chứ không suy luận; không có giả thuyết, không có gì để kiểm chứng hay bác bỏ.
3. **Bằng chứng (Evidence)** — dữ liệu thực tế xác nhận hoặc bác bỏ giả thuyết (log, trace, giá trị biến, lịch sử thay đổi) — vì bỏ nó, giả thuyết mãi chỉ là phỏng đoán, không bao giờ hội tụ về nguyên nhân thật.
4. **Phạm vi ảnh hưởng (Blast radius)** — ai/cái gì đang bị ảnh hưởng ngay bây giờ, và mức độ nghiêm trọng — vì bỏ nó, bạn không biết nên vá tạm ngay hay có thời gian điều tra kỹ.

Ràng buộc chi phối: **tốc độ khôi phục dịch vụ × độ chắc chắn của nguyên nhân gốc** — bạn luôn đánh đổi giữa vá nhanh (giảm blast radius ngay) và điều tra sâu (tránh lỗi tái diễn).

## ❓ Bộ câu hỏi gốc

| # | Câu hỏi | Thành tố | Vì sao chuyên gia hỏi câu này |
|---|---------|----------|-------------------------------|
| 1 | Triệu chứng này bắt đầu chính xác từ khi nào, và điều gì thay đổi ngay trước đó (deploy, cấu hình, traffic)? | Triệu chứng | Thời điểm bắt đầu là manh mối mạnh nhất — lỗi hiếm khi tự nhiên xuất hiện |
| 2 | Lỗi này xảy ra với TẤT CẢ người dùng/request, hay chỉ một tập con? Tập con đó có điểm chung gì? | Triệu chứng | Phân biệt lỗi hệ thống toàn cục với lỗi theo điều kiện cụ thể, thu hẹp không gian tìm kiếm |
| 3 | Giả thuyết hiện tại của bạn là gì, và bạn có thể chứng minh nó SAI bằng cách nào nhanh nhất? | Giả thuyết | Chuyên gia luôn tìm cách bác bỏ (falsify) trước, không tìm cách xác nhận (confirmation bias) |
| 4 | Bằng chứng bạn đang có đến từ đâu — log thật, hay bạn đang suy đoán dựa trên "chắc là"? | Bằng chứng | Phân biệt Fact với Assumption trước khi tốn thời gian theo một hướng sai |
| 5 | Nếu bạn CỐ Ý muốn gây ra đúng triệu chứng này, bạn sẽ viết đoạn code/cấu hình nào? | Giả thuyết (inversion) | Đảo ngược vấn đề thường lộ ra nguyên nhân nhanh hơn suy luận thuận |
| 6 | Thông thường, lỗi production kiểu này (theo kinh nghiệm chung) hay do nhóm nguyên nhân nào nhất — thay đổi cấu hình, race condition, hết tài nguyên, hay dữ liệu bất thường? | Bằng chứng (base-rate) | So sánh với tần suất phổ biến giúp ưu tiên giả thuyết nào kiểm tra trước |
| 7 | Ngay lúc này, bao nhiêu người dùng/hệ thống đang bị ảnh hưởng, và mức độ nghiêm trọng đến đâu (mất dữ liệu? chỉ chậm?)? | Blast radius | Quyết định có cần vá tạm ngay hay có thể điều tra kỹ trước |

## ✅ Checklist tư duy

**Quan sát**
- [ ] Đọc nguyên văn thông báo lỗi/log — ghi lại chính xác, không diễn giải
- [ ] Xác định thời điểm bắt đầu và tần suất xuất hiện (liên tục hay ngắt quãng)
- [ ] Kiểm tra lịch sử thay đổi gần nhất (deploy, config, dependency) trước thời điểm lỗi xuất hiện

**Phân tích**
- [ ] Liệt kê 2-3 giả thuyết khả dĩ, xếp theo base-rate (giả thuyết phổ biến nhất trước)
- [ ] Với mỗi giả thuyết, xác định MỘT bằng chứng có thể bác bỏ nó nhanh nhất — và đi tìm bằng chứng đó
- [ ] Tái hiện lỗi trong môi trường kiểm soát được (local/staging) nếu có thể

**Phản biện**
- [ ] Áp dụng inversion: "Nếu tôi cố tình gây lỗi này, tôi sẽ làm gì?" — so sánh với giả thuyết hiện tại
- [ ] Đánh giá blast radius và quyết định: vá tạm ngay hay điều tra tiếp?
- [ ] Sau khi vá, tự hỏi: bằng chứng nào chứng minh ĐÂY là nguyên nhân gốc, chứ không phải chỉ là thứ "biến mất sau khi tôi đổi code"?

## 🧠 Thực hành phản biện

1. Với lỗi bạn đang gặp: bằng chứng bạn có bây giờ đến từ log/trace thật, hay bạn đang dựa vào "chắc là do..."? Nếu là "chắc là", bạn sẽ đi lấy bằng chứng thật ở đâu?

---

### Ví dụ tương tác tiếp theo

> **User**: Tôi đang dựa vào "chắc là do" — tôi nghĩ deploy sáng nay gây ra lỗi vì thời điểm trùng khớp. Tôi chưa xem log thật.

> **Coach**: Bạn vừa dùng đúng manh mối tốt nhất (thời điểm trùng với deploy) — đó là một Estimate hợp lý, chưa phải Fact. Giả định chưa kiểm chứng ở đây: "trùng thời điểm" = "nguyên nhân" — hai cái này không luôn đi cùng nhau (có thể traffic tăng đúng lúc đó vì lý do khác). Trước khi kết luận: bạn có thể tra diff của bản deploy sáng nay và đối chiếu với dòng log lỗi đầu tiên xem chúng có liên quan trực tiếp không — bạn làm việc đó rồi quay lại được chứ?
