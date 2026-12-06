# Rà soát logic UX toàn luồng (2026-12-06)

Người dùng muốn: kiểm tra logic luồng UX thật kỹ, thử như một người thật dùng app, với mọi trường hợp, trước khi sang code.

## App
"Tạ Nhỏ": PWA tập gym cho một nhóm bạn ở Hà Nội. Mỗi người có một bạn đồng hành bằng nỉ (Khăn, Bình, Găng…), tập theo lời hứa số buổi mỗi tuần, gom mảnh để nhận đồ bỏ quên, vào một hội với bạn bè. Bản đầu có 79 màn, chia 7 nhánh: 0 onboarding, 1 vòng lặp hằng ngày, 2 hội, 3 tủ đồ, 4 tiến độ, 5 tôi và cài đặt, 6 hệ thống và tình huống đặc biệt.

## Nguồn (đọc theo thứ tự)
1. `CLAUDE.md`: các quyết định người dùng đã chốt. Đây là luật cao nhất.
2. `TRACKING.md`: danh sách màn và mục "Quyết định cần chốt" (D1–D17).
3. `design/08-screen-plan.md` và `design/screens.json`: đặc tả từng màn, các trạng thái, đường đi giữa các màn.
4. `design/06-avatar-wardrobe.md` và `design/11-wardrobe-catalog.md`: luật mảnh, món, bản màu, mốc chuỗi tuần.
5. `design/ux-review/text/<mã>.txt`: nội dung chữ của từng prototype (đã bỏ ảnh). Mỗi `<section class="unit">` là một trạng thái, `<p class="cap">` là ý đồ của trạng thái đó. Phần JS cho biết bấm gì thì đi đâu.
6. Ảnh màn thật: `shots/<mã>.jpg`, `shots/<mã>-2.jpg`… Xem khi cần biết người dùng thật sự thấy gì.

## Cách soát
- Đóng vai nhiều người dùng thật khác nhau. Ví dụ:
  - người mới hoàn toàn;
  - người tập đều;
  - người hay bỏ buổi;
  - người đang đau hoặc có chấn thương;
  - người ốm cả tuần;
  - người đổi máy hoặc mất dữ liệu;
  - người không có mạng ở phòng tập;
  - người lập hội rồi rời hội;
  - người vào hội giữa tuần;
  - người chỉ đi bộ;
  - người tập 1 buổi/tuần và người tập 6 buổi/tuần;
  - người đổi bạn đồng hành;
  - người bấm lung tung, bấm lùi, thoát giữa chừng;
  - người mở app lúc nửa đêm hoặc vắt qua tuần mới.
- Với mỗi người, đi từng bước qua các màn, theo đúng những gì màn cho phép bấm. Hỏi ở mỗi bước:
  - Có đường đi tiếp không, hay bị kẹt?
  - Có đường quay lại không?
  - Số liệu có khớp với màn trước và màn sau không (buổi, mảnh, chuỗi tuần, phút, món)?
  - Luật trên màn có khớp `CLAUDE.md` và tài liệu không?
  - Có trường hợp nào không có màn hay trạng thái nào xử lý (trống, lỗi, mất mạng, lần đầu, số 0, số rất lớn, hết phép, hết món)?
  - Người dùng có hiểu chuyện gì vừa xảy ra và vì sao không?
  - Có chỗ nào app nói một đằng, làm một nẻo không?
- Soát cả luật hệ thống:
  - khi nào một buổi được tính;
  - khi nào được mảnh;
  - chuỗi tuần cá nhân và chuỗi tuần của hội;
  - phép nghỉ;
  - mục tiêu thử thách;
  - thứ tự nhận món, bản màu;
  - đổi lịch giữa tuần;
  - buổi vắt qua nửa đêm hoặc qua tuần;
  - khôi phục dữ liệu.
  Tìm chỗ hai luật đá nhau, hoặc chỗ người dùng có thể "lách luật" theo cách hại sức khoẻ.
- Không chấm đồ hoạ hay câu chữ, trừ khi chữ làm sai logic hoặc gây hiểu nhầm.

## Kết quả
Ghi vào file được giao trong `design/ux-review/`. Mỗi lỗi một mục:
- **Mã** (ví dụ U1-03), **Mức**: `chặn` (kẹt hoặc mất dữ liệu hoặc sai luật cốt lõi), `nặng`, `vừa`, `nhẹ`.
- **Người và kịch bản**: ai, đang làm gì.
- **Các bước**: theo mã màn và trạng thái (ví dụ 1.2 B → 1.2b A).
- **Mong đợi** và **thực tế** (trích tài liệu hoặc prototype, ghi rõ file và dòng hoặc trạng thái).
- **Đề xuất sửa**: ngắn gọn. Ghi "CẦN NGƯỜI DÙNG QUYẾT" nếu đây là lựa chọn sản phẩm chứ không phải lỗi rõ ràng.

Cuối file liệt kê:
- các kịch bản đã đi qua mà không thấy lỗi, để biết phạm vi đã soát;
- các câu hỏi còn mở.

Viết tiếng Việt. Không sửa file nào khác.
