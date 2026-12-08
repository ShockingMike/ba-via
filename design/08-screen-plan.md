# 08 — Danh sách màn hình và kế hoạch xây app Ba Vía

Ngày: 2026-11-20. Bản máy đọc: [screens.json](screens.json) (cùng nội dung, dùng để theo dõi tiến độ).

Đọc cùng: [00-plan.md](../research/00-plan.md), [01-programming.md](../research/01-programming.md), [03-app-patterns.md](../research/03-app-patterns.md), [06-avatar-wardrobe.md](06-avatar-wardrobe.md), [07-cast-pitches.md](07-cast-pitches.md) mục C, [screens-v2.html](screens-v2.html).

> **Cập nhật 2026-12-06:**
> - Luật hệ thống (tuần, buổi, mảnh, phép, hội, sổ thưởng, dữ liệu) nay nằm ở [12-system-rules.md](12-system-rules.md). Chỗ nào ở đây nói khác thì theo 12.
> - D1–D17 đã chốt hết (cột Đã chốt trong `TRACKING.md`). Tiến độ từng màn theo `TRACKING.md`, không theo bảng mục 2.
> - Tài liệu này viết trước khi đổi tên: "vía" là bạn đồng hành, "tổ" là hội, "cho vía" là đập tay, "streak" là chuỗi tuần.
> - Kế hoạch sửa màn theo luật mới: [ux-review/SCREEN-CHANGES.md](ux-review/SCREEN-CHANGES.md). Mọi mục ở mục 3 ghi "cần sửa theo ux-review/SCREEN-CHANGES.md" hoặc "chỉ sửa spec" đã viết lại theo kế hoạch đó (dùng tên mới: bạn đồng hành, hội, chuỗi tuần, đập tay). Thêm 6 màn bản đầu: 1.2c, 1.4h, 5.6b, 5.8a, 5.8b, 6.17. Chữ cái trong "Trạng thái và biến thể" là khung của bản mẫu (`<section id="uX">`); "(mới)" là khung chưa làm.
> - **Cập nhật 2026-12-09 (sổ luật lần 5):** thêm các khung Đợt 1 đã dựng ở 0.8, 0.8a, 1.1, 1.7, 5.1, 5.7, 6.1, ghi "(đã dựng, lần 5)": khung có trong bản mẫu từ đợt sửa lỗi Đợt 1 (RUN 14, fix15). Chữ của các trạng thái Đợt 1 sửa theo `12-system-rules.md` mục 22, lần 5 và `ux-review/SCREEN-CHANGES.md` mục "Bổ sung đợt 1 (lần 5, đã dựng)".

## 0. Tóm tắt

- App có **102 màn** (tính cả tấm trượt và thông báo có nội dung riêng), chia 7 luồng. **85 màn thuộc MVP** (79 màn ban đầu và 6 màn thêm ngày 2026-12-06), 13 màn để bản 1.1, 4 màn để về sau (2.2 vào bản đầu theo D10, 2.8 để sau theo D7).
- **6 màn đã thiết kế** ở bản v2 và đã được duyệt hướng; cả 6 đều còn thiếu trạng thái (ghi ở từng màn). Còn **90 màn chưa thiết kế**, trong đó 73 màn thuộc MVP.
- Việc lớn nhất chưa có lời giải không nằm ở màn hình mà ở hình: **vía đúng giống, đúng màu, mặc đúng đồ phải hiện được ở mọi màn** (quyết định D2). Bản v2 mới chỉ vẽ một con Khăn màu mint.
- Lộ trình: chốt quyết định → 4 đợt thiết kế → hình và spec chạy song song → 3 lát cắt code (một người, tổ, tủ đồ) → thử với nhóm thật.

| Luồng | Tổng | MVP | v1.1 | Về sau | Đã thiết kế |
|---|---|---|---|---|---|
| 0. Lần đầu mở app và onboarding | 19 | 18 | 1 | 0 | 0 |
| 1. Vòng lặp hằng ngày | 21 | 21 | 0 | 0 | 4 |
| 2. Nhóm (tổ) | 14 | 9 | 2 | 3 | 1 |
| 3. Tủ đồ | 6 | 3 | 2 | 1 | 1 |
| 4. Tiến độ | 9 | 6 | 3 | 0 | 0 |
| 5. Tôi và cài đặt | 16 | 14 | 2 | 0 | 0 |
| 6. Hệ thống và tình huống đặc biệt | 17 | 14 | 3 | 0 | 0 |
| **Cộng** | **102** | **85** | **13** | **4** | **6** |

## 1. Các quyết định đã khoá mà tài liệu này tuân theo

| Quyết định | Hệ quả trong danh sách màn |
|---|---|
| Không chia sẻ ra ngoài | "Thẻ chia sẻ Zalo/Messenger" của kế hoạch gốc thành bài đăng vào bảng tin của tổ (1.6, 2.1). Mời bạn bằng mã sao chép được (2.6) |
| Tổ có ngay trong MVP (Firebase) | Luồng 2 thuộc MVP. Các chỗ trong 03-app-patterns ghi "giai đoạn 2" cho bảng nhóm, feed, streak nhóm không còn đúng |
| Mỗi người nhiều phòng tập | 0.10–0.12, 5.4, 5.4a, chọn phòng ở check-in (1.2) |
| PWA cho iPhone và Android | 0.2 cài lên màn hình chính, 5.6 sao lưu, 6.10 máy mất dữ liệu đều thuộc MVP |
| 1 mảnh mỗi buổi, N mảnh ra 1 món, tối đa 1 món mỗi tuần | 1.6, 1.6a, 1.6b; trạng thái "tuần này đủ rồi" |
| Đồ phải mặc thật lên vía bằng mesh 3D | Mọi cột "hình cần làm" của món đồ tính theo cả ba giống |
| Hình làm mẫu là bóng trong gương | 1.4, 1.4a. Người que SVG của Q4 cũ đã bỏ |
| Chưa duyệt thiết kế thì chưa code | Các giai đoạn code có giao diện đứng sau các đợt thiết kế tương ứng |

Quy ước mã màn: `N.M` là một màn đầy đủ; thêm chữ cái (`1.4b`) là tấm trượt, thông báo hoặc khoảnh khắc mở từ màn `N.M`. Trạng thái đơn thuần (ngày nghỉ, mất mạng, trống) nằm trong mục "trạng thái" của màn chủ; luồng 6 chỉ giữ các tình huống cắt ngang nhiều màn.

## 2. Bảng theo dõi

Đánh dấu vào ô khi màn được người dùng duyệt thiết kế.

### Luồng 0: Lần đầu mở app và onboarding

| Duyệt | Mã | Màn | Ưu tiên | Trạng thái | Mục đích |
|---|---|---|---|---|---|
| ☐ | 0.1 | Chào mừng: hộp đồ bỏ quên | MVP | Chưa thiết kế | Giới thiệu thế giới Ba Vía trong một màn và mời bắt đầu. |
| ☐ | 0.2 | Cài lên màn hình chính | MVP | Chưa thiết kế | Đưa app ra màn hình chính trước khi nhập dữ liệu, để dữ liệu nằm đúng chỗ và ít bị iOS xoá. |
| ☐ | 0.3 | Nhận vía: chọn giống | MVP | Chưa thiết kế | Người dùng chọn một trong ba giống vía làm bạn tập và làm avatar. |
| ☐ | 0.4 | Đặt tên và chọn màu vía | MVP | Chưa thiết kế | Biến con vía thành của riêng người dùng: tên và màu. |
| ☐ | 0.5 | Hồ sơ: về người dùng | MVP | Chưa thiết kế | Lấy thông tin cơ bản để tính mức tạ khởi điểm và bước tăng tạ. |
| ☐ | 0.6 | Mục tiêu và trình độ | MVP | Chưa thiết kế | Chọn mục tiêu tập và trình độ để chọn khung tuần, khoảng rep và thuật toán tăng tạ. |
| ☐ | 0.7 | Lời hứa tuần và thời lượng | MVP | Chưa thiết kế | Người dùng tự chọn số buổi mỗi tuần (N) và số phút mặc định mỗi buổi. |
| ☐ | 0.8 | Sàng lọc sức khoẻ | MVP | Chưa thiết kế | Hỏi các câu sàng lọc trước khi tập (kiểu PAR-Q+) để biết ai cần hỏi bác sĩ trước. |
| ☐ | 0.8a | Khuyên hỏi bác sĩ trước | MVP | Chưa thiết kế | Báo cho người có câu trả lời "Có" rằng nên hỏi bác sĩ, và cho họ dùng app ở chế độ nhẹ trong lúc chờ. |
| ☐ | 0.9 | Vùng hay đau hoặc chấn thương cũ | MVP | Chưa thiết kế | Khai vùng cơ thể cần tránh để app chọn bài an toàn hơn. |
| ☐ | 0.10 | Phòng tập đầu tiên | MVP | Chưa thiết kế | Tạo hồ sơ phòng tập đầu tiên: tên và điểm xuất phát. |
| ☐ | 0.11 | Checklist dụng cụ của phòng | MVP | Chưa thiết kế | Đánh dấu phòng này có những dụng cụ gì, để app chỉ ra bài tập làm được. |
| ☐ | 0.12 | Bước tạ của phòng | MVP | Chưa thiết kế | Khai thanh đòn nặng bao nhiêu, đĩa nhỏ nhất, tạ tay nhảy mấy kg, để gợi ý tăng tạ đúng với tạ thật. |
| ☐ | 0.13 | Dụng cụ cá nhân | MVP | Chưa thiết kế | Khai dụng cụ người dùng luôn mang theo, coi là có sẵn ở mọi phòng. |
| ☐ | 0.14 | Tổ: tạo hoặc vào | MVP | Chưa thiết kế | Đưa người dùng vào nhóm bạn ngay từ đầu, hoặc cho bỏ qua. |
| ☐ | 0.14a | Lập tổ mới | MVP | Chưa thiết kế | Tạo một tổ và nhận mã để mời bạn. |
| ☐ | 0.14b | Vào tổ bằng mã | MVP | Chưa thiết kế | Nhập mã tổ bạn gửi để vào nhóm. |
| ☐ | 0.15 | Bộ khởi đầu và tuần đầu tiên | MVP | Chưa thiết kế | Kết thúc onboarding: tặng bộ khởi đầu và cho thấy tuần đầu trông thế nào. |
| ☐ | 0.16 | Bật thông báo | v1.1 | Chưa thiết kế | Xin quyền gửi thông báo, chỉ sau khi người dùng bấm nút. |

### Luồng 1: Vòng lặp hằng ngày

| Duyệt | Mã | Màn | Ưu tiên | Trạng thái | Mục đích |
|---|---|---|---|---|---|
| ☐ | 1.1 | Hôm nay | MVP | Đã thiết kế (v2) | Màn chính: hôm nay tập gì, tuần này đến đâu, một nút vào tập. |
| ☐ | 1.2 | Check-in | MVP | Đã thiết kế (v2) | Hỏi nhanh tình trạng hôm nay để chỉnh buổi tập; ngày bình thường chỉ cần một chạm. |
| ☐ | 1.2a | Hôm nay đau chỗ nào? (tấm trượt) | MVP | Chưa thiết kế | Khai vùng đang đau hôm nay và mức đau, để app tránh hoặc giảm bài chạm vùng đó. |
| ☐ | 1.2b | Hôm nay vùng đỏ: chọn cách tập | MVP | Chưa thiết kế | Khi rất mệt, cho chọn buổi rút gọn, đi bộ, hoặc nghỉ, và nói rõ cả ba đều ổn. |
| ☐ | 1.2c | Chỗ đau hôm qua giờ sao rồi? (tấm trượt) | MVP | Chưa thiết kế | Câu hỏi sáng hôm sau cho mọi lần báo đau đã áp một hàng luật (từ mức 3, hay mức 1–2 mà tăng dần hoặc nhói, tê, lan), để buổi tới biết hạ thêm hay đi tiếp. |
| ☐ | 1.3 | Buổi tập hôm nay (xem trước) | MVP | Chưa thiết kế | Cho xem cả buổi trước khi tập: bài nào, mấy set, vì sao khác mọi khi. |
| ☐ | 1.4 | Đang tập | MVP | Đã thiết kế (v2) | Ghi từng set bằng một chạm, có bóng trong gương làm mẫu và đồng hồ nghỉ. |
| ☐ | 1.4a | Hướng dẫn động tác | MVP | Chưa thiết kế | Xem kỹ một bài: bóng trong gương chạy chậm, các ý chính và lỗi hay gặp. |
| ☐ | 1.4b | Báo đau giữa buổi (tấm trượt) | MVP | Chưa thiết kế | Báo đau ngay trong lúc tập và nhận cách xử lý ngay. |
| ☐ | 1.4c | Hỏi bước tạ lần đầu dùng dụng cụ (tấm trượt) | MVP | Chưa thiết kế | Lần đầu gặp một dụng cụ chưa khai bước tạ, hỏi đúng một câu rồi nhớ cho phòng đó. |
| ☐ | 1.4d | Sửa số và ghi chú bài (tấm trượt) | MVP | Chưa thiết kế | Nhập tạ hoặc số lần bằng bàn phím số khi lệch nhiều, và ghim ghi chú cho bài. |
| ☐ | 1.4e | Kỷ lục mới tại chỗ (thông báo nổi) | MVP | Chưa thiết kế | Báo ngay khi set vừa xong là kỷ lục cá nhân của bài đó. |
| ☐ | 1.4f | App tự chỉnh giữa buổi (thông báo) | MVP | Chưa thiết kế | Nói rõ khi app hạ tạ hoặc hạ vùng vì set đầu hụt nhiều, hoặc nâng lại khi làm dư. |
| ☐ | 1.4g | Dừng buổi giữa chừng (xác nhận) | MVP | Chưa thiết kế | Cho thoát buổi mà không mất những gì đã ghi. |
| ☐ | 1.4h | Dò mức lần đầu làm bài (tấm trượt) | MVP | Chưa thiết kế | Hai lần đầu gặp một bài, dò mức tạ từ mức thử nhẹ; với người đã tập, hỏi mức đang nâng. |
| ☐ | 1.5 | Buổi này thế nào? | MVP | Chưa thiết kế | Một câu hỏi sau buổi, bỏ qua được, làm dữ liệu cho lần tăng tạ sau. |
| ☐ | 1.6 | Xong buổi | MVP | Đã thiết kế (v2) | Khen buổi tập trước, rồi mới tới mảnh đồ; mời gửi vào hội. |
| ☐ | 1.6a | Nhận món: thanh đầy | MVP | Chưa thiết kế | Khoảnh khắc mở khoá khi mảnh cuối làm đầy thanh: món đồ về tủ và vía mặc ngay. |
| ☐ | 1.6b | Chọn món kế tiếp (1 trong 3) | MVP | Chưa thiết kế | Sau khi nhận món, chọn món sẽ gom ở chu kỳ tới trong 3 món đang bày. |
| ☐ | 1.6c | Chạm mốc | MVP | Chưa thiết kế | Ăn mừng mốc thật: streak 4/12/26 tuần, buổi thứ 10/50/100, số tuần đạt cộng dồn. |
| ☐ | 1.7 | Buổi đi bộ | MVP | Chưa thiết kế | Ghi một buổi đi bộ 20–30 phút thay cho buổi tạ ở ngày vùng đỏ hoặc ngày cardio. |

### Luồng 2: Nhóm (tổ)

| Duyệt | Mã | Màn | Ưu tiên | Trạng thái | Mục đích |
|---|---|---|---|---|---|
| ☐ | 2.1 | Nhóm (bảng tổ) | MVP | Đã thiết kế (v2) | Một màn cho cả tổ: tuần này ai giữ lời hứa đến đâu, thử thách chung, bảng tin. |
| ☐ | 2.1a | Cho vía (khoảnh khắc) | MVP | Chưa thiết kế | Phản hồi một chạm khi cổ vũ bài của bạn, và phía người nhận thấy mình được cho vía. |
| ☐ | 2.2 | Chi tiết bài đăng | v1.1 | Chưa thiết kế | Xem đầy đủ một bài trong bảng tin: buổi tập, kỷ lục, ai đã cho vía. |
| ☐ | 2.3 | Thử thách tuần của tổ | MVP | Chưa thiết kế | Chi tiết mục tiêu chung tuần này và ai đã góp bao nhiêu buổi. |
| ☐ | 2.3a | Tổ làm được rồi (ăn mừng) | MVP | Chưa thiết kế | Ăn mừng khi cả tổ đủ buổi: phòng tập đổi khác và cả tổ cùng nhận thưởng. |
| ☐ | 2.4 | Streak của tổ | v1.1 | Chưa thiết kế | Lịch sử các tuần cả tổ cùng giữ lời hứa. |
| ☐ | 2.5 | Thành viên | MVP | Chưa thiết kế | Danh sách người trong tổ và vía của họ. |
| ☐ | 2.5a | Hồ sơ bạn tập | v1.1 | Chưa thiết kế | Xem vía của một người bạn: đồ đang mặc, streak, huy hiệu. |
| ☐ | 2.6 | Mời vào tổ | MVP | Chưa thiết kế | Lấy mã tổ để gửi cho bạn. |
| ☐ | 2.7 | Cài đặt tổ | MVP | Chưa thiết kế | Đổi tên tổ, rời tổ, và (về sau) đặt tên, màu cho áo đội. |
| ☐ | 2.8 | Phòng tập của tổ | MVP | Chưa thiết kế | Lấy hồ sơ phòng tập bạn đã nhập, để khỏi nhập lại dụng cụ và bước tạ. |
| ☐ | 2.9 | Chưa có tổ | MVP | Chưa thiết kế | Tab Nhóm khi người dùng đang tập một mình: mời lập hoặc vào tổ. |
| ☐ | 2.10 | Mảnh ký ức (mùa truyện "Ai để quên?") | Về sau | Chưa thiết kế | Mỗi mốc của tổ mở một mảnh chuyện về ba người chủ cũ. |
| ☐ | 2.11 | Chọc bạn và thi 1-1 | Về sau | Chưa thiết kế | Nhắc bạn chưa tập và thi đấu 7 ngày theo % mục tiêu riêng. |

### Luồng 3: Tủ đồ

| Duyệt | Mã | Màn | Ưu tiên | Trạng thái | Mục đích |
|---|---|---|---|---|---|
| ☐ | 3.1 | Tủ đồ | MVP | Đã thiết kế (2026-11-30, làm lại) | Xem vía đang mặc gì, các món đã có, món đang gom và món chưa mở. |
| ☐ | 3.2 | Chi tiết món | MVP | Đã thiết kế (2026-11-30) | Xem kỹ một món: chuyện của nó, cách mở, bản màu. |
| ☐ | 3.3 | Mặc thử | MVP | Đã thiết kế (2026-11-30) | Thay đồ toàn màn hình theo từng ô trang bị. |
| ☐ | 3.3a | Bộ phối sẵn | v1.1 | Chưa thiết kế | Lưu tối đa 3 bộ phối để đổi nhanh. |
| ☐ | 3.4 | Bộ sưu tập và các bộ đồ | v1.1 | Chưa thiết kế | Thấy tiến độ sưu tập và các bộ theo chủ đề; đủ bộ thì có dáng ăn mừng riêng. |
| ☐ | 3.5 | Đồ theo mùa | Về sau | Chưa thiết kế | Món theo dịp (Tết, hè, Trung thu) mở trong 4 tuần và năm nào cũng quay lại. |

### Luồng 4: Tiến độ

| Duyệt | Mã | Màn | Ưu tiên | Trạng thái | Mục đích |
|---|---|---|---|---|---|
| ☐ | 4.1 | Tiến độ (tổng quan) | MVP | Chưa thiết kế | Một màn thấy mình đã đều đến đâu: streak, số tuần đạt, kỷ lục gần đây. |
| ☐ | 4.2 | Lịch sử buổi tập | MVP | Chưa thiết kế | Danh sách các buổi đã tập, mới nhất ở trên. |
| ☐ | 4.3 | Chi tiết một buổi | MVP | Chưa thiết kế | Xem lại một buổi: từng bài, từng set. |
| ☐ | 4.4 | Chi tiết bài tập | MVP | Chưa thiết kế | Theo dõi tiến bộ của một bài: biểu đồ, kỷ lục, các lần gần đây. |
| ☐ | 4.5 | Cân nặng | MVP | Chưa thiết kế | Ghi và xem cân nặng theo thời gian, riêng tư. |
| ☐ | 4.6 | Tổng kết tuần | v1.1 | Chưa thiết kế | Đầu tuần mới, tóm tắt tuần vừa qua và lời hứa tuần này. |
| ☐ | 4.7 | Huy hiệu | MVP | Chưa thiết kế | Các mốc thật đã chạm và sắp chạm. |
| ☐ | 4.8 | Số set theo nhóm cơ | v1.1 | Chưa thiết kế | Xem tuần này mỗi nhóm cơ được tập bao nhiêu set so với khoảng nên có. |
| ☐ | 4.9 | Thư viện bài tập | v1.1 | Chưa thiết kế | Duyệt 90 bài theo kiểu chuyển động và dụng cụ, ngoài giờ tập. |

### Luồng 5: Tôi và cài đặt

| Duyệt | Mã | Màn | Ưu tiên | Trạng thái | Mục đích |
|---|---|---|---|---|---|
| ☐ | 5.1 | Tôi | MVP | Chưa thiết kế | Trang cá nhân: vía của mình, tiến độ, và mọi cài đặt. |
| ☐ | 5.2 | Sửa hồ sơ | MVP | Chưa thiết kế | Đổi tên, mục tiêu, trình độ, cân nặng. |
| ☐ | 5.3 | Sửa lịch tập | MVP | Chưa thiết kế | Đổi số buổi mỗi tuần (lời hứa N) và thời lượng mặc định. |
| ☐ | 5.4 | Phòng tập của tôi | MVP | Chưa thiết kế | Quản lý nhiều hồ sơ phòng tập. |
| ☐ | 5.4a | Chi tiết phòng tập | MVP | Chưa thiết kế | Sửa dụng cụ, bước tạ của một phòng và chia sẻ phòng cho tổ. |
| ☐ | 5.5 | Vía của tôi | MVP | Chưa thiết kế | Đổi tên và màu vía; xem giống vía của mình. |
| ☐ | 5.6 | Sao lưu | MVP | Chưa thiết kế | Xuất toàn bộ dữ liệu ra file và nhập lại, vì iOS có thể tự xoá dữ liệu của web app. |
| ☐ | 5.6a | Khôi phục từ file | MVP | Chưa thiết kế | Nhập file sao lưu trên máy mới hoặc sau khi mất dữ liệu. |
| ☐ | 5.6b | Nối Google | MVP | Chưa thiết kế | Giữ danh tính, chỗ trong hội và sổ tóm tắt khi máy mất dữ liệu; nối, gỡ, gộp, máy thứ hai. |
| ☐ | 5.7 | Sức khoẻ và vùng đau | MVP | Chưa thiết kế | Xem và sửa câu trả lời sàng lọc, vùng hay đau, và nhật ký đau. |
| ☐ | 5.8 | Cài đặt | MVP | Chưa thiết kế | Các tuỳ chọn chung của app. |
| ☐ | 5.8a | Buổi đã xoá | MVP | Chưa thiết kế | Lấy lại buổi đã xoá mềm trong 30 ngày. |
| ☐ | 5.8b | Xoá dữ liệu của tôi | MVP | Chưa thiết kế | Hai mức xoá dữ liệu của chính chủ, đều có xác nhận. |
| ☐ | 5.9 | Thông báo | v1.1 | Chưa thiết kế | Chọn loại thông báo muốn nhận. |
| ☐ | 5.10 | Giới thiệu và lưu ý y tế | MVP | Chưa thiết kế | Thông tin app, lưu ý y tế, nguồn của các luật tập. |
| ☐ | 5.11 | Bài ưa dùng và bài đã loại | v1.1 | Chưa thiết kế | Xem và gỡ các lựa chọn "từ giờ về sau" khi đổi bài. |

### Luồng 6: Hệ thống và tình huống đặc biệt

| Duyệt | Mã | Màn | Ưu tiên | Trạng thái | Mục đích |
|---|---|---|---|---|---|
| ☐ | 6.1 | Dừng ngay: dấu hiệu nguy hiểm | MVP | Chưa thiết kế | Màn dừng buổi khi có dấu hiệu nguy hiểm toàn thân, có nút gọi cấp cứu. |
| ☐ | 6.2 | Nên đi khám | MVP | Chưa thiết kế | Khuyên đi khám khi đau kéo dài quá 14 ngày hoặc có dấu hiệu cảnh báo theo vùng. |
| ☐ | 6.3 | Xin tuần nghỉ có phép | MVP | Chưa thiết kế | Khai báo ốm, chấn thương hoặc đi xa để tuần đó không tính, mọi bộ đếm đứng yên. |
| ☐ | 6.4 | Quay lại sau khi vắng | MVP | Chưa thiết kế | Đón người dùng quay lại sau tuần hụt hoặc vài tuần vắng, và nói rõ buổi hôm nay nhẹ hơn thế nào. |
| ☐ | 6.5 | Gợi ý tuần giảm tải | v1.1 | Chưa thiết kế | Khi nhiều bài cùng chững hoặc mệt kéo dài, đề nghị một tuần tập nhẹ. |
| ☐ | 6.6 | Bắt đầu lại sau nghỉ dài | v1.1 | Chưa thiết kế | Sau hơn 8 tuần vắng, bắt đầu lại từ 50–60% mức tạ cũ với 2–4 tuần làm quen. |
| ☐ | 6.7 | Gợi ý giảm số buổi | v1.1 | Chưa thiết kế | Khi hơn nửa số buổi trong 3 tuần là vàng hoặc đỏ, gợi ý xem lại giấc ngủ, ăn uống hoặc bớt số buổi. |
| ☐ | 6.8 | Hết giai đoạn học kỹ thuật | MVP | Chưa thiết kế | Báo khi người mới xong 4 tuần đầu và cách tập sẽ đổi thế nào. |
| ☐ | 6.9 | Mất mạng và đồng bộ | MVP | Chưa thiết kế | Cho thấy app vẫn chạy khi mất mạng và phần nào của tổ đang chờ gửi. |
| ☐ | 6.10 | Máy mất dữ liệu | MVP | Chưa thiết kế | Khi app mở ra thấy máy trống dù từng có dữ liệu, dẫn người dùng khôi phục. |
| ☐ | 6.11 | Nhắc sao lưu | MVP | Chưa thiết kế | Nhắc định kỳ xuất file sao lưu, đặt ở chỗ không cản việc tập. |
| ☐ | 6.12 | Buổi dở dang | MVP | Chưa thiết kế | Khôi phục buổi đang tập khi app bị tắt hoặc điện thoại khoá lâu. |
| ☐ | 6.13 | Bộ trạng thái trống | MVP | Chưa thiết kế | Mẫu chung cho mọi màn chưa có dữ liệu. |
| ☐ | 6.14 | Bộ thông báo lỗi | MVP | Chưa thiết kế | Mẫu chung cho lỗi: không lưu được, không vào được tổ, file hỏng, hết chỗ lưu. |
| ☐ | 6.15 | Có bản mới | MVP | Chưa thiết kế | Báo khi app có bản cập nhật và cho tải lại. |
| ☐ | 6.16 | Màn chờ mở app | MVP | Chưa thiết kế | Hình đầu tiên khi mở app từ màn hình chính, trong lúc tải. |
| ☐ | 6.17 | Sang bài thường (ra khỏi chế độ nhẹ) | MVP | Chưa thiết kế | Hỏi một lần khi người ở chế độ nhẹ đủ điều kiện ra, và nói rõ hai tuần chuyển tiếp. |

## 3. Chi tiết từng màn

### Luồng 0: Lần đầu mở app và onboarding

#### 0.1 · Chào mừng: hộp đồ bỏ quên

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 5)
- **Mục đích:** Giới thiệu thế giới đồ bỏ quên trong một màn và mời bắt đầu.
- **Nội dung:** Hộp các-tông "ĐỒ BỎ QUÊN" ở quầy lễ tân, ba bạn đồng hành ló ra; Nút chính "Mở hộp"; Dòng "Đã dùng app rồi? Lấy lại dữ liệu" mở 6.10 (trên iPhone chỉ hiện khi đã cài).
- **Trạng thái và biến thể:** A mở lần đầu trong trình duyệt (iPhone chưa cài thì không có dòng lấy lại dữ liệu); B mở từ màn hình chính (đã cài): dòng lấy lại dữ liệu sang 6.10; khung "máy trống từng có dữ liệu" đã bỏ vì 6.10 làm việc này.
- **Vào từ:** Mở app lần đầu, sau 6.16. **Đi tới:** → 0.2 nếu chưa cài, đã cài thì → 0.3; hoặc → 6.10.
- **Khoảnh khắc của vía:** Ba bạn đồng hành chồng lên nhau đẩy nắp hộp.
- **Hình cần làm:** Có sẵn: k3_box, k3_trio, hộp ĐỒ BỎ QUÊN. Không cần render mới.
- **Phụ thuộc:** không.
- **Ghi chú:** Không hỏi gì ở màn này, không nhắc chuyện bỏ tập. Luật: 12-system-rules.md R13.10, R14.4 (F9, Q12).

#### 0.2 · Cài app

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 5)
- **Mục đích:** Đưa app ra màn hình chính trước khi nhập dữ liệu, để dữ liệu nằm đúng chỗ và ít bị iOS xoá.
- **Nội dung:** iPhone: 3 bước có hình (Chia sẻ, Thêm vào MH chính, mở lại từ biểu tượng); Android: nút "Cài app" gọi hộp thoại cài của trình duyệt; Một câu lý do: "Cài rồi thì hộp của chủ mới không bị dọn mất."; iPhone Safari có "Để sau" kèm câu "Dùng trong trình duyệt thì dữ liệu sẽ không theo sang bản cài."
- **Trạng thái và biến thể:** I iPhone Safari: có "Để sau" và câu cảnh báo; O iPhone trong Zalo, Messenger, trình duyệt khác: không có "Để sau", nút chính "Chép đường dẫn" để mở bằng Safari; A Android Chrome; D máy tính: chỉ gợi ý mở trên điện thoại; E Android cài xong (mới); F Android, trình duyệt không cài được: mở bằng Chrome (mới); G Android bấm Huỷ ở hộp thoại: "Cài lại" hoặc "Để sau" (mới); H mở từ thẻ "Cài app" ở 5.1: ba bước Sao lưu, Cài, Khôi phục, không thanh tiến độ (mới); Đã cài: bỏ qua màn này.
- **Vào từ:** 0.1, hoặc thẻ "Cài app" trong 5.1. **Đi tới:** → 0.3; từ 5.1 thì → 5.6 (bước sao lưu) rồi về lại.
- **Khoảnh khắc của vía:** Găng ngồi trên mép nút, hai tay chỉ xuống nút Cài app.
- **Hình cần làm:** Có sẵn: Găng chỉ nút Cài app. Hình bước cài iOS vẽ bằng giao diện. Không cần render mới.
- **Phụ thuộc:** 0.1.
- **Ghi chú:** Luật tạm, chờ phép thử B0 trên iPhone thật. Khôi phục dữ liệu chỉ có sau khi cài. Luật: 12-system-rules.md R14.1–R14.5 (F29, F24, Q12).

#### 0.3 · Nhận vía: chọn giống

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, không cần sửa (ux-review/SCREEN-CHANGES.md mục 8)
- **Mục đích:** Người dùng chọn một trong ba giống vía làm bạn tập và làm avatar.
- **Nội dung:** Ba vía đứng cạnh nhau, vuốt ngang để xem từng con; Tên giống + một dòng tính cách + một câu thoại mẫu; Nút "Nhận vía này".
- **Trạng thái và biến thể:** Đang xem Khăn / Bình / Găng; Đã chọn.
- **Vào từ:** 0.2. **Đi tới:** → 0.4.
- **Khoảnh khắc của vía:** Con đang xem bước lên một bước và diễn món nhận diện: Khăn hất mép khăn, Bình bật nắp, Găng giơ ngón cái.
- **Hình cần làm:** Có sẵn: hero.png, expr_*.png của cả ba (blender/out/via/khan|binh|gang). Cần mới: 1 dáng "bước lên chào" cho mỗi giống (3 render).
- **Phụ thuộc:** 0.1.
- **Ghi chú:** Không gắn giống vía với giới tính hay trình độ. Bốn người cùng chọn một giống vẫn khác nhau nhờ tên và màu (0.4).

#### 0.4 · Đặt tên và chọn màu bạn đồng hành

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 4)
- **Mục đích:** Biến bạn đồng hành thành của riêng chủ: tên và màu.
- **Nội dung:** Bạn đồng hành đứng giữa, đổi màu ngay khi chọn; Ô nhập tên (gợi ý sẵn: Khăn Mây, Bình Chanh, Găng Lì…); Dòng "Đây là tên bạn đồng hành. Trong hội, mọi người gọi chủ bằng tên chủ (hỏi ở bước sau)."; Bảng 6 màu của bạn đồng hành; Nút "Tiếp".
- **Trạng thái và biến thể:** K Khăn, tên gợi ý sẵn; KE để trống tên (dùng tên gợi ý); KL tên quá dài; KX đã đặt tên; B Bình màu Vàng nghệ; G Găng màu Bạc hà; khung "trùng tên bạn trong hội" đã bỏ (kiểm trùng tên chủ ở 0.14b); lùi về 0.3 chọn bạn khác thì tên chủ tự gõ được giữ, chỉ tên gợi ý đổi theo.
- **Vào từ:** 0.3. **Đi tới:** → 0.5.
- **Khoảnh khắc của vía:** Bạn đồng hành xoay một vòng, nhảy lên rồi đổi màu.
- **Hình cần làm:** Có sẵn: ảnh đứng của cả ba ở đủ 6 màu. Không cần render mới.
- **Phụ thuộc:** 0.3.
- **Ghi chú:** Mọi chữ "tổ" thành "hội". Luật: 12-system-rules.md R4.17, R8.4 (F31, F48, F25).

#### 0.5 · Hồ sơ: về chủ

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 1)
- **Mục đích:** Lấy thông tin cơ bản để chọn mức tạ thử đầu tiên và chặn người dưới 18 tuổi.
- **Nội dung:** Tên gọi hiển thị trong hội (tối đa 16 ký tự); Giới tính (nam / nữ / không muốn nói); Tuổi (18–90); Cân nặng (kg), ghi rõ "chỉ mình chủ thấy"; Dòng "Giới tính và cân nặng chỉ dùng để chọn mức tạ thử đầu tiên. Bỏ trống thì Khăn bắt đầu ở mức nhẹ nhất."
- **Trạng thái và biến thể:** M đang điền; W bỏ trống cân nặng; R số ngoài khoảng (tuổi 18–90); A dưới 18 tuổi: "Tạ Nhỏ dành cho người từ 18 tuổi.", nút Tiếp tắt, không có nhánh 16–17 (mới); L tên quá 16 ký tự (mới).
- **Vào từ:** 0.4. **Đi tới:** → 0.6.
- **Khoảnh khắc của vía:** Bạn đồng hành cầm sổ, đổi nét mặt theo số chủ gõ.
- **Hình cần làm:** Có sẵn: "Khăn Mây cầm sổ tay". Không cần render mới.
- **Phụ thuộc:** 0.4.
- **Ghi chú:** Giới tính và cân nặng chỉ để chọn cột mức thử (R17.36); giới tính Nam thì ẩn câu 7 ở 0.8. Số cân ở đây là lần ghi đầu của 4.5. Luật: 12-system-rules.md R17.4, R8.4, R17.36 (F48, Q23).

#### 0.6 · Mục tiêu và trình độ

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 2)
- **Mục đích:** Chọn mục tiêu tập và trình độ để chọn khung tuần, khoảng số lần và cách tăng tạ; với người đã tập, biết lần cuối tập đều là khi nào.
- **Nội dung:** Bước 1 mục tiêu: giảm mỡ / tăng cơ / sức mạnh / khoẻ tổng quát; Bước 2 trình độ: mới tập / đã tập, thẻ được chọn nói giai đoạn đầu trông thế nào; Thẻ "Đã tập" hỏi thêm "Lần gần nhất chủ tập đều là khi nào?" (dưới 2 tháng / 2–6 tháng / 6 tháng tới 2 năm / hơn 2 năm); Dòng "Nghỉ lâu rồi? Chọn Mới tập cũng được."
- **Trạng thái và biến thể:** E, F bước 1 chưa chọn, đã chọn; Z bước 2 chưa chọn; L giảm mỡ, mới tập: "Giai đoạn học kỹ thuật: ít nhất 4 tuần có tập và 8 buổi"; O sức mạnh, đã tập, có câu lần cuối tập đều; P nghỉ 2–6 tháng: bắt đầu ở khoảng một nửa mức cũ (mới); Q nghỉ trên 6 tháng: dò mức từ nhẹ, hơn 2 năm thì chuyển sang Mới tập (mới).
- **Vào từ:** 0.5. **Đi tới:** → 0.7.
- **Khoảnh khắc của vía:** Bạn đồng hành gật đầu, giơ đúng món đồ của mục tiêu ấy; không bình phẩm mục tiêu.
- **Hình cần làm:** Có sẵn: dáng cầm sổ và 4 biểu tượng nỉ của mục tiêu. Không cần render mới.
- **Phụ thuộc:** 0.5.
- **Ghi chú:** Mục tiêu có thể bị khoá sau ở 0.8a (chế độ nhẹ khoá Sức mạnh, mang bầu khoá Giảm mỡ và Sức mạnh). Mốc 2 năm chờ chốt (SCREEN-CHANGES mục 7 L11). Luật: 12-system-rules.md R17.39, R17.41, R17.44 (F48, Q25).

#### 0.7 · Lời hứa tuần và thời lượng

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 3)
- **Mục đích:** Chủ tự chọn số buổi tạ mỗi tuần (N, từ 1 tới 6) và số phút mặc định mỗi buổi.
- **Nội dung:** Bước 1 số buổi 1–6: bạn đồng hành xếp viên nỉ lên bàn, tên buổi dưới mỗi viên, dòng "Ví dụ thôi, ngày tập chủ tự chọn"; Bước 2 số phút 30 / 45 / 60 / 75 / 90, mỗi lựa chọn nói buổi gồm mấy bài; Dòng "Đây là lời hứa của chủ. Chuỗi tuần và mảnh đồ tính theo số này."
- **Trạng thái và biến thể:** Q vừa mở; M 3 buổi; T 2 buổi; R 1 buổi: toàn thân 3 bài chính, mỗi món 1 mảnh, nút trừ tắt ở 1 (mới); S người mới chọn 6: gợi ý 3–4 buổi tạ, ngày còn lại đi bộ (đi bộ không tính vào lời hứa); X đã tập, 5 buổi; N bước 2 số phút.
- **Vào từ:** 0.6. **Đi tới:** → 0.8.
- **Khoảnh khắc của vía:** Bạn đồng hành đặt từng viên nỉ lên bàn.
- **Hình cần làm:** Có sẵn: "Khăn Mây đứng sau chiếc bàn nhỏ, xếp viên nỉ". Không cần render mới.
- **Phụ thuộc:** 0.6.
- **Ghi chú:** Không có ngày tập cố định. Mảnh lưu bằng số; đổi N theo 12-system-rules.md R3.3, R4.4–R4.8. Người ở chế độ nhẹ được gợi ý khoảng 3 buổi ở 0.8a. Luật: R3.1, R3.2, R2.12 (Q8, Q17).

#### 0.8 · Sàng lọc sức khoẻ

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 1)
- **Mục đích:** Tám câu sàng lọc để chia nhóm xanh, vàng, đỏ và biết ai cần hỏi bác sĩ trước khi tập tạ.
- **Nội dung:** 8 câu Có / Không, mỗi câu một bước: bệnh tim, huyết áp cao, đau tức ngực hay khó thở bất thường hay tim đập loạn, ngất hay chóng mặt mất thăng bằng trong 12 tháng, bệnh lâu năm khác hay thuốc đều, mổ trong 12 tháng, mang bầu hay sinh trong 12 tháng (ẩn khi giới tính Nam), bác sĩ dặn hạn chế vận động; Mỗi câu có một dòng giải thích; Câu phụ hiện ngay trong khung khi cần.
- **Trạng thái và biến thể:** F câu 1 vừa mở; C câu 3 chọn Không; Y câu 6 (mổ) chọn Có; L câu 7 (mang bầu); H câu phụ của câu 2: huyết áp lúc nghỉ từ 160/90, Có / Không / Không biết (mới); B câu phụ của câu 5: "Bệnh của chủ đang ổn chứ?" kèm dòng gợi ý "Ổn là uống thuốc đều, bác sĩ không dặn kiêng vận động.", ô chọn tiểu đường, bệnh thận, khác (mới); M câu phụ của câu 6: bao lâu, mổ gì (tim · khớp, cột sống, dây chằng · loại khác), bác sĩ mổ cho tập chưa (mới); MW số tuần sau mổ: "Mổ cách đây mấy tuần?" khi mổ dưới 12 tuần, đứng sau câu 7 và bỏ qua với chính ca sinh mổ của câu 7 (đã dựng, lần 5); P câu phụ của câu 7: đang bầu (tuần thai) hay đã sinh, sinh thường hay mổ, "Sinh cách đây mấy tuần?" (ô số, app tự đếm tới mốc 6 và 12 tuần), đã khám hậu sản chưa (chỉ hỏi từ tuần 6), sinh mổ chỉ hỏi số tuần và "bác sĩ cho tập chưa" một lần (mới); N giới tính Nam: 7 câu (mới); E hết câu: chia nhóm và sang đúng biến thể (mới); R mở lại từ 5.7, sau 12 tháng hoặc từ 6.4: không thanh tiến độ, nhóm không đổi hoặc toàn Không thì Xong về 5.7 (mới); RX trả lời lại mà nhóm đổi: Tiếp sang dạng mở lại của 0.8a (RE, RV, RB, RM, RS, RT, RU, RH, RJ) (đã dựng, lần 5).
- **Vào từ:** 0.7; 5.7 ("Trả lời lại"); dải 12 tháng ở 1.1; 6.4 G. **Đi tới:** → 0.9 (toàn Không) hoặc → 0.8a (đỏ, vàng, mổ, mang bầu, sau sinh); mở lại thì → màn gốc.
- **Khoảnh khắc của vía:** Bạn đồng hành nghiêm túc, chăm chú nghe; không đùa ở màn này.
- **Hình cần làm:** Có sẵn: "Khăn cầm sổ tay, chăm chú nghe chủ" với ba nét mặt. Không cần render mới.
- **Phụ thuộc:** 0.7.
- **Ghi chú:** Câu do Tạ Nhỏ soạn, dựa theo PAR-Q+ và thuật toán sàng lọc ACSM, không gọi là PAR-Q+. Nguyên văn ở research/02 mục 2.2 A, chờ người rà chuyên môn (D16). Câu "chấn thương" chuyển sang 0.9. Luật: 12-system-rules.md R17.5–R17.7, R17.11–R17.14 (Q23).

#### 0.8a · Khuyên hỏi bác sĩ trước

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 1)
- **Mục đích:** Nói cho người nhóm đỏ, vàng, mới mổ, mang bầu hay sau sinh biết nên làm gì, và đưa họ vào đúng chế độ: chỉ đi bộ, chế độ nhẹ hoặc bài thường.
- **Nội dung:** Tiêu đề theo nhóm ("Chủ nên hỏi bác sĩ trước khi tập tạ." hoặc "Chủ nên hỏi bác sĩ khi tiện. Trong lúc chờ, chủ tập được ở chế độ nhẹ."); Thẻ "Vì sao" kê các câu trả lời Có; Hai nút theo nhóm; Dòng "Xem và đổi ở Tôi › Sức khoẻ".
- **Trạng thái và biến thể:** E nhóm đỏ vừa mở: "Tôi đã hỏi bác sĩ, được tập" và "Tôi sẽ hỏi. Trong lúc chờ, cho tôi đi bộ"; O đỏ đã hỏi bác sĩ: vào chế độ nhẹ (bệnh tim, câu 8 ở lại tới khi bác sĩ cho tập bình thường), xác nhận lúc đang chỉ đi bộ thì tuần đó vẫn giữ chuỗi tới Chủ nhật và buổi tạ có mảnh như thường; L đã chọn chế độ nhẹ; V nhóm vàng: tập ngay ở chế độ nhẹ, hoặc "đã hỏi bác sĩ, được tập bình thường" (mới); W đỏ chọn chờ: chỉ đi bộ và học động tác không tạ, hỏi xong bấm "Tôi đã hỏi bác sĩ, được tập" ở 5.7, chuỗi tuần không mất, báo trước "Từ tuần sau, hội thấy chủ có nhãn Nghỉ ốm. Không ai thấy lý do." (mới); K lời hứa trên 3: gợi ý đổi thành khoảng 3 buổi, hỏi một lần (mới); G mục tiêu bị khoá: "Mục tiêu này đang tạm khoá.", chọn lại mục tiêu (mới); B đang mang bầu: hỏi bác sĩ sản, nói thật app chưa có chương trình riêng (mới); S sau sinh thường dưới 6 tuần: chỉ đi bộ nhẹ, "Còn {n} tuần nữa tới mốc khám hậu sản.", không có học động tác (mới); M mới mổ chưa được cho tập: theo bảng R17.12, mổ đặc biệt 3–12 tháng thêm dòng lịch tập lại riêng (kỹ thuật viên vật lý trị liệu) (mới); C mở lại từ 5.7 để xác nhận được tập bình thường: lối ra bài thường, sang 6.17 B (mới); T sau sinh, chế độ nhẹ tới ít nhất tuần 12, tạm bỏ gập bụng, plank, bài nhảy (đã dựng, lần 5); U mổ dưới 12 tuần đã được cho tập: chế độ nhẹ tới hết tuần 12 sau mổ (đã dựng, lần 5); UJ mổ tim, khớp, cột sống, dây chằng 3–12 tháng đã được cho tập: chế độ nhẹ tới khi xác nhận được tập bình thường (đã dựng, lần 5); VH vàng có "giữ" (bầu, sau sinh, mổ chưa tới mốc): không có lối sang bài thường (đã dựng, lần 5); D xác nhận lúc đang chỉ đi bộ (đỏ): vào chế độ nhẹ, tuần đó vẫn giữ chuỗi, về màn vừa rời (đã dựng, lần 5); DB mang bầu xác nhận "Bác sĩ đã đồng ý cho tôi tập": chế độ nhẹ suốt thai kỳ (đã dựng, lần 5); GB mục tiêu bị khoá khi mang bầu: "Hai mục tiêu này đang tạm khoá." (đã dựng, lần 5); DS sau sinh thường xác nhận "Tôi đã khám hậu sản, được tập": chế độ nhẹ tới ít nhất tuần 12 (đã dựng, lần 5); DC sinh mổ xác nhận "Bác sĩ đã cho tập": chế độ nhẹ ngay, kể cả dưới 6 tuần (đã dựng, lần 5); EP đỏ kèm lý do chỉ đi bộ khác: nút "Tôi đã hỏi bác sĩ rồi", vẫn chỉ đi bộ, thẻ nói lý do còn lại (đã dựng, lần 5); DP xác nhận của người mẫu EP: Khăn ghi lại, vẫn chỉ đi bộ tới khi hết mọi lý do (đã dựng, lần 5); SW sau sinh thường từ tuần 6, chưa khám: không đếm tuần, "Chủ khám hậu sản xong thì báo Khăn ở Hôm nay hoặc Tôi › Sức khoẻ." (đã dựng, lần 5); SC sinh mổ, bác sĩ chưa cho tập: chỉ đi bộ, không đếm tuần, chữ chờ "chờ bác sĩ cho tập" (đã dựng, lần 5); RE, RV, RB, RM, RS, RT, RU, RH, RJ dạng mở lại (K6) của E, V, B, M, S (cả SW, SC), T, U, VH, UJ khi trả lời lại 0.8 mà nhóm đổi: nút cuối Xong về 5.7, nhãn Nghỉ ốm có ngay tuần này (đã dựng, lần 5).
- **Vào từ:** 0.8; 0.8 RX (dạng mở lại); 5.7 và 1.1 (khung C, D, DB, DS, DC, DP); 6.1 H (khung G, K). **Đi tới:** → 0.9; dạng mở lại và khung xác nhận → màn vừa rời (K7); khung C → 6.17 B.
- **Khoảnh khắc của vía:** Bạn đồng hành đứng yên bên cạnh, chăm chú; không doạ.
- **Hình cần làm:** Có sẵn: "Khăn đứng yên bên cạnh, chăm chú". Không cần render mới.
- **Phụ thuộc:** 0.8.
- **Ghi chú:** Lời khuyên, không phải cửa chặn, trừ nhóm đỏ chưa xác nhận (chỉ đi bộ). "Đã hỏi bác sĩ" là lời chủ tự khai, app ghi ngày và hỏi lại sau 12 tháng. Mọi trạng thái chỉ đi bộ (đỏ chưa xác nhận, mang bầu chưa được cho tập, sau sinh, mổ chưa được cho tập) tính như Nghỉ ốm: chuỗi đứng yên, hội thấy nhãn "Nghỉ ốm", màn báo trước điều này; tuần không còn kịp thì tính như thường. Lần 5: người có nhiều lý do chỉ đi bộ tới khi gỡ hết (điều kiện chặt hơn thắng, R17.10); vàng có "giữ" không có lối sang bài thường (R17.9); trả lời lại 0.8 mà nhóm đổi thì đi qua dạng mở lại (R16.4). Chữ chờ D16. Luật: 12-system-rules.md R17.7–R17.14, R17.17, R17.18, R17.20, R17.23, R17.24 (F47, Q22, Q23).

#### 0.9 · Vùng hay đau hoặc chấn thương cũ

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 1)
- **Mục đích:** Khai chấn thương và chỗ hay đau trong 12 tháng để app chọn bài an toàn hơn.
- **Nội dung:** Câu hỏi "12 tháng qua chủ có chấn thương, hoặc chỗ nào ở xương, khớp, gân, cơ hay đau khi vận động không?"; Hình trong gương với 4 vùng chạm được: vai, lưng dưới, cổ tay, gối; Nút "Chỗ khác" mở danh sách: cổ, khuỷu tay, hông, cổ chân, bàn chân, vết mổ (chỉ khi câu 6 của 0.8 là Có); Nút "Không đau chỗ nào". Không có "Ngực".
- **Trạng thái và biến thể:** E chưa chọn; P chọn cổ tay; B chọn lưng dưới, hình tự quay lưng; K chọn gối; S chọn vai; M chọn nhiều vùng; N không đau chỗ nào; Q từ câu 6 (mổ) của 0.8: mời chỉ chỗ mổ; O tấm Chỗ khác (mới); X hỏi lại "Chỗ mổ giờ ổn hẳn rồi à?" khi đã khai mổ hay vừa bỏ chỗ đã chọn mà bấm Không đau (mới); R mở lại từ 5.7, nút cuối "Xong" (mới).
- **Vào từ:** 0.8, 0.8a; 5.7 (Sửa). **Đi tới:** → 0.10; mở lại thì → 5.7.
- **Khoảnh khắc của vía:** Bạn đồng hành sờ vào đúng chỗ trên người mình khi chủ chạm một vùng.
- **Hình cần làm:** Có sẵn: hình người trong gương mặt trước và mặt sau. "Chỗ khác" là danh sách chữ, không thêm lớp hình. Không cần render mới.
- **Phụ thuộc:** 0.8.
- **Ghi chú:** Danh sách chỗ đau dùng chung với 1.2a, 1.4b, 5.7. Vùng đã khai không bị hỏi lại mỗi ngày, chỉ hỏi khi có báo đau trong 14 ngày gần nhất. Chữ chờ D16. Luật: 12-system-rules.md R17.12, R17.15 (F24, F25, Q23, Q24).

#### 0.10 · Phòng tập đầu tiên

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 7)
- **Mục đích:** Tạo hồ sơ phòng tập đầu tiên: tên và kiểu phòng.
- **Nội dung:** Bước 1 tên phòng (gõ hoặc chạm tên gợi ý), tên hiện trên tấm biển cửa kính; Bước 2 kiểu phòng: phòng gym đầy đủ / phòng chung cư / tập ở nhà, kiểu này tích sẵn dụng cụ ở 0.11.
- **Trạng thái và biến thể:** E bước 1 vừa mở; N đang gõ tên; T chọn phòng gym đầy đủ; M tập ở nhà; khung "Lấy phòng của bạn trong hội" đã bỏ (D7).
- **Vào từ:** 0.9; 5.4 (Thêm phòng). **Đi tới:** → 0.11.
- **Khoảnh khắc của vía:** Bạn đồng hành đứng trước cửa kính phòng tập.
- **Hình cần làm:** Có sẵn: "Khăn đứng cạnh cửa kính của phòng tập" và 3 biểu tượng mẫu phòng. Không cần render mới.
- **Phụ thuộc:** 0.9.
- **Ghi chú:** Mỗi người giữ nhiều phòng (5.4). Bản đầu không chia sẻ phòng tập (D7, F18).

#### 0.11 · Checklist dụng cụ của phòng

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 7)
- **Mục đích:** Đánh dấu phòng này có dụng cụ gì, để app chỉ ra bài làm được.
- **Nội dung:** 21 loại dụng cụ trong năm nhóm gập mở, ô hai cột; Kiểu phòng ở 0.10 tích sẵn; Số "bài chủ tập được ở đây" đổi ngay khi tích, ghi "chưa trừ chỗ đau"; Tích ít thì thẻ nói thật nhóm động tác nào chưa có bài và gợi ý khung toàn thân.
- **Trạng thái và biến thể:** F phòng gym đầy đủ, tích sẵn tất cả; W tập ở nhà, tích rất ít: nói thật nhóm Kéo, Đẩy qua đầu chưa có bài, có tính dây nếu khai ở 0.13; B vừa tích lại thanh đòn; C chung cư, mở nhóm Cáp; D chung cư, vừa tích tạ tay.
- **Vào từ:** 0.10, hoặc 5.4a. **Đi tới:** → 0.12.
- **Khoảnh khắc của vía:** Bạn đồng hành cầm sổ, đánh dấu dụng cụ của phòng.
- **Hình cần làm:** Có sẵn: biểu tượng nỉ cho dụng cụ và "Khăn cầm sổ". Không cần render mới.
- **Phụ thuộc:** 0.10.
- **Ghi chú:** App không đòi mức dụng cụ tối thiểu; số bài tính lại ở 0.15 sau khi trừ chỗ đau. Luật: 12-system-rules.md R16.10 (F28, Q21b).

#### 0.12 · Bước tạ của phòng

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 7)
- **Mục đích:** Hỏi bước tạ của từng dụng cụ đã tích, để gợi ý tăng tạ đúng với tạ thật.
- **Nội dung:** Mỗi dụng cụ một câu: thanh đòn nặng bao nhiêu, đĩa nhỏ nhất, tạ tay hơn nhau mấy kg, tạ ấm có những quả nào, thanh khung Smith nặng bao nhiêu; Lựa chọn có hình nỉ đúng cỡ và nghĩa thực tế; "Số khác" (0,25–50 kg); "Tạ lẻ, không đều" cho tạ tay; "Chưa biết" là lựa chọn bình thường.
- **Trạng thái và biến thể:** B câu thanh đòn, đã chọn 20 kg; P đĩa nhỏ nhất chưa chọn; S chọn Chưa biết; D đã chọn 1,25 kg; T tạ tay (có Số khác, Tạ lẻ); K tạ ấm (mới); M khung Smith (mới); không có món nào cần hỏi thì bỏ qua màn này.
- **Vào từ:** 0.11, hoặc 5.4a. **Đi tới:** → 0.13.
- **Khoảnh khắc của vía:** Bạn đồng hành nhấc thử cái đĩa tạ nhỏ nhất.
- **Hình cần làm:** Có sẵn: hình nỉ thanh đòn, đĩa, tạ tay, và biểu tượng tạ ấm, khung Smith của 0.11 (lựa chọn của tạ ấm, Smith là chữ). Không cần render mới.
- **Phụ thuộc:** 0.11.
- **Ghi chú:** Chưa biết thì app hỏi ở lần đầu dùng (1.4c). Luật: 12-system-rules.md R16.6 (F26).

#### 0.13 · Dụng cụ cá nhân

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 7)
- **Mục đích:** Khai dụng cụ chủ luôn mang theo, coi là có sẵn ở mọi phòng.
- **Nội dung:** Dây kháng lực (khuyên dùng) dạng ô tích; Dòng "Không mang gì" dưới vạch ngăn; Một dòng lý do: có dây thì nhóm động tác nào cũng có bài thay thế; Dòng "sửa ở Tôi › Phòng tập".
- **Trạng thái và biến thể:** E vừa mở; B có dây kháng lực; N không mang gì: nói thật nhóm động tác thiếu bài ở phòng vừa nhập; khung "dây và găng tay" đã bỏ (app không dùng găng tay, đai lưng); mở lại từ 5.4 thì nút cuối "Xong" về 5.4.
- **Vào từ:** 0.12; 5.4 ("Đồ chủ mang theo"). **Đi tới:** → 0.14; mở lại thì → 5.4.
- **Khoảnh khắc của vía:** Bạn đồng hành cầm sợi dây kháng lực.
- **Hình cần làm:** Có sẵn: "Khăn cầm sợi dây kháng lực". Không cần render mới.
- **Phụ thuộc:** 0.12.
- **Ghi chú:** Luật: 12-system-rules.md R16.10 (F27, F28, F24).

#### 0.14 · Hội: lập hoặc vào

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 4)
- **Mục đích:** Đưa chủ vào hội bạn tập ngay từ đầu, hoặc cho tập một mình trước.
- **Nội dung:** Hai lựa chọn lớn: "Lập hội mới" và "Vào hội của bạn"; Nút phụ "Tập một mình trước"; Một dòng: vào hội bằng mã, không cần tài khoản.
- **Trạng thái và biến thể:** E vừa mở; C đã chọn lập hội mới; O không có mạng: hai lựa chọn khoá, nút chính "Tập một mình trước"; H đã có hội (lùi từ 0.15): chỉ hiện hội đang có, nút "Tiếp" (mới).
- **Vào từ:** 0.13; lùi từ 0.15. **Đi tới:** → 0.14a, 0.14b, hoặc → 0.15.
- **Khoảnh khắc của vía:** Bạn đồng hành đứng cạnh ba chiếc hộp đồ bỏ quên của những nhà khác.
- **Hình cần làm:** Có sẵn: "Khăn đứng cạnh ba chiếc hộp đồ bỏ quên". Không cần render mới.
- **Phụ thuộc:** 0.13.
- **Ghi chú:** Lập hoặc vào hội cần mạng. Đã lập hay vào rồi thì onboarding không lùi về chỗ lập, vào nữa. Luật: 12-system-rules.md R8.1, R8.5 (D1, F8).

#### 0.14a · Lập hội mới

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 4)
- **Mục đích:** Tạo một hội và nhận mã để mời bạn.
- **Nội dung:** Ô tên hội (tối đa 16 ký tự), tên hiện trên nhãn giấy dán lên hộp; Mã mời 6 ký tự chia 3 + 3; Nút chính "Tiếp", nút phụ "Chia sẻ mã" gửi mã, tên hội và địa chỉ web của app; Nút "Sao chép" trong thẻ mã.
- **Trạng thái và biến thể:** N đang gõ tên hội; W đang tạo; D tạo xong: nút chính "Tiếp", "Chia sẻ mã" là nút phụ; X lỗi mạng: "Thử lại", tên hội vẫn giữ; mở từ 2.9: không thanh tiến độ, xong về 2.1.
- **Vào từ:** 0.14, hoặc 2.9. **Đi tới:** → 0.15 (lần đầu) hoặc → 2.1.
- **Khoảnh khắc của vía:** Bạn đồng hành dán nhãn tên hội lên chiếc hộp của mình.
- **Hình cần làm:** Có sẵn: "Khăn dán nhãn tên hội lên chiếc hộp". Không cần render mới.
- **Phụ thuộc:** 0.14.
- **Ghi chú:** Cần mạng. Hội lấy múi giờ của máy người lập. Ngoài lời mời, không có nội dung nào ra ngoài app. Luật: 12-system-rules.md R1.6, R15.1 (F8, F24).

#### 0.14b · Vào hội bằng mã

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 4)
- **Mục đích:** Nhập mã bạn gửi để vào hội, kiểm tên chủ không trùng ai trong hội.
- **Nội dung:** Ô nhập mã 6 ký tự, chữ hoa tự động; Thẻ xem trước: tên hội, số người, các bạn đồng hành; Nút "Vào hội"; Nút phụ "Tập một mình trước".
- **Trạng thái và biến thể:** T đang gõ mã; P mã đúng, xem trước (trùng cả bạn đồng hành lẫn màu thì gợi ý nhẹ đổi màu); W mã sai: "Không có hội nào có mã này, hoặc mã đã được đổi."; F hội đã đủ 10 người: "Lập hội mới" và "Tập một mình trước"; O không có mạng; S vào thành công, kèm dòng tuần làm quen với hội; D tên chủ trùng với một người trong hội: sửa tên ngay trên thẻ (mới); V vào lại hội cũ trong 8 tuần: "Tuần này chủ vẫn được tính." (mới); X mã của hội đã đóng: "Mã này đã hết dùng." (mới); R vào lại bị chặn: đã vào lại hội này một lần trong 8 tuần, báo ngày được vào lại (mới); mở từ 2.9: không thanh tiến độ.
- **Vào từ:** 0.14, hoặc 2.9. **Đi tới:** → 0.15 (lần đầu) hoặc → 2.1.
- **Khoảnh khắc của vía:** Cả hội vẫy chào, bạn đồng hành của chủ vẫy lại.
- **Hình cần làm:** Có sẵn: "Khăn chờ chủ gõ mã" và avatar của các thành viên. Không cần render mới.
- **Phụ thuộc:** 0.14.
- **Ghi chú:** Mọi màn phân biệt người bằng tên, không bằng màu. Tuần vào hội là tuần làm quen với hội, trừ khi vào lại hội cũ trong 8 tuần. Vào lại cùng một hội cũ tối đa 1 lần mỗi 8 tuần. Luật: 12-system-rules.md R7.3, R8.3, R8.4, R8.6, R8.12, R8.16, R15.2 (F30, F31, Q21a).

#### 0.15 · Bộ khởi đầu và tuần đầu tiên

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 1, 3, 4, 7)
- **Mục đích:** Kết thúc onboarding: tặng bộ khởi đầu và cho thấy tuần đầu trông thế nào.
- **Nội dung:** Bạn đồng hành mặc bộ khởi đầu (Băng cổ tay vải, Tất lệch đôi) và giơ tay khoe; Thẻ tóm tắt: phòng, lời hứa và số phút, số bài làm được sau khi trừ chỗ đau, hội hoặc tập một mình, chế độ nhẹ nếu đang bật; Món đầu tiên Băng đô len 1996 đang chờ, thanh 0/N; Liên kết nhỏ "Tập ở chế độ nhẹ"; Nút "Vào Hôm nay".
- **Trạng thái và biến thể:** H có hội (không phải Thứ Hai thì có dòng tuần làm quen); S tập một mình; L chế độ nhẹ đang bật; W chờ bác sĩ: dòng chờ theo trạng thái (học động tác không tạ chỉ cho nhóm đỏ), "Chủ tập tạ thì mới bắt đầu có mảnh." (mới); O từ 65 tuổi: "Chủ ngoài 65 rồi, Khăn cho mình bắt đầu chậm hơn một chút…", nút "Tập ở chế độ nhẹ", dòng mảnh ngắn "Mỗi buổi xong: 1 mảnh. Đủ 3 mảnh là của Khăn." (mới); R lời hứa 1: thanh 0/1 (mới); lùi về thì 0.14 hiện hội đang có.
- **Vào từ:** 0.14, 0.14a, 0.14b. **Đi tới:** → 1.1.
- **Khoảnh khắc của vía:** Bạn đồng hành mặc món đầu tiên và khoe: khoảnh khắc mặc đồ đầu tiên.
- **Hình cần làm:** Có sẵn: "Khăn mặc băng cổ tay vải và tất lệch đôi, giơ tay khoe". Không cần render mới.
- **Phụ thuộc:** 0.4, 0.7, 0.10.
- **Ghi chú:** Bấm "Vào Hôm nay" là xong onboarding (R16.8). Bộ khởi đầu chỉ nhận một lần. Luật: 12-system-rules.md R3.1, R4.11, R7.1, R7.2, R16.10, R17.8, R17.16, R17.17 (F8, F28, F48).

#### 0.16 · Bật thông báo

- **Ưu tiên / trạng thái:** v1.1 · Chưa thiết kế
- **Mục đích:** Xin quyền gửi thông báo, chỉ sau khi người dùng bấm nút.
- **Nội dung:** Giải thích app sẽ báo gì: bạn cho vía, tổ đủ buổi; Nút "Bật" và "Không cần".
- **Trạng thái và biến thể:** iOS: chỉ xin được khi app đã cài lên màn hình chính; Bị từ chối: không hỏi lại, để mục trong 5.9.
- **Vào từ:** 5.9, hoặc lời mời sau lần đầu được cho vía. **Đi tới:** → quay lại màn trước.
- **Khoảnh khắc của vía:** Vía ghé tai nghe ngóng.
- **Hình cần làm:** Cần mới: 1 dáng "ghé tai" (3 render) nếu làm.
- **Phụ thuộc:** 0.2.
- **Ghi chú:** Push cần máy chủ gửi và không có trong MVP. Không bao giờ có thông báo nhắc món đồ đang dở hay nhắc ngày nghỉ.

### Luồng 1: Vòng lặp hằng ngày

#### 1.1 · Hôm nay

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 1, 2, 3, 4, 6)
- **Mục đích:** Màn chính: hôm nay tập gì, tuần này còn mấy buổi, một nút vào tập.
- **Nội dung:** Ngày, chuỗi tuần; Bạn đồng hành chào một câu; Thẻ buổi hôm nay: tên buổi, phòng, số bài, số phút; Chip tuần "còn k buổi tuần này"; Nút chính "Vào tập"; Hai lối nhỏ "Đi bộ" và "Xin nghỉ tuần này"; Một chỗ cho một dải (sao lưu, có bản mới, hỏi lại sức khoẻ, bị gỡ khỏi hội); Thanh điều hướng.
- **Trạng thái và biến thể:** A vừa mở: còn k buổi tuần này; R hôm qua vừa tập: gợi ý nghỉ, không chặn; D đã tập xong hôm nay: "Xem lại buổi tập" sang 4.3, buổi đã dừng thì "Tập tiếp buổi lúc sáng"; F tuần đã đủ: chuỗi 7, "Tập thêm" không tính, không có mảnh; U buổi tối qua đã tự kết thúc: chỉ báo; B vừa quay lại sau khi vắng (6.4); X tuần nghỉ có phép: thẻ bấm được sang 6.3 H, không có huỷ; W tuần làm quen; C hôm nay nghỉ theo ý chủ (mới); E đã đi bộ hôm nay (người ở trạng thái Y thì không có "Vào tập", Đợt 3) (mới); S tuần Nghỉ ốm: từ lúc khai không có mảnh, mảnh trước đó giữ (mới); N lời hứa 1 (mới); L chế độ nhẹ: viên nhãn nhỏ (mới); Y chỉ đi bộ (nhóm đỏ chưa xác nhận, mang bầu chưa được cho tập, sau sinh còn chỉ đi bộ, sau 6.1 nhóm gọi 115 hoặc nhóm hai): nút chính "Đi bộ", "Học trước động tác, không tạ" chỉ cho nhóm đỏ, chip theo chữ chờ, nút viền xác nhận trong thẻ (mới); H thẻ câu hỏi tuần từ tuần chỉ đi bộ liền thứ ba (câu theo trạng thái), chip "chờ chủ trả lời", "Chủ trả lời trong tuần này để Khăn giữ chuỗi nhé.", "Rồi" mở đúng màn xác nhận (mới); I tuần vừa được cho tập lại: giữ chuỗi tới Chủ nhật, buổi tạ có mảnh (mới); YL vào chỉ đi bộ khi tuần không còn kịp: "Tuần này vẫn tính như thường, từ Thứ Hai Khăn giữ chuỗi cho chủ." (đã dựng, lần 5); HS câu hỏi tuần sau "Dặn nghỉ thêm": "Bác sĩ cho tập lại chưa?", Rồi sang 6.1 H (đã dựng, lần 5); YP sau sinh thường trước tuần 6: "Còn 2 tuần nữa tới mốc khám hậu sản.", không có học động tác (đã dựng, lần 5); HP sau sinh thường từ tuần 6: "Chủ đã khám hậu sản chưa?", Rồi sang 0.8a DS (mẫu Thứ Hai 14/12) (đã dựng, lần 5); HB mang bầu sau nhóm sản khoa của 6.1: chỉ đi bộ, dòng dấu hiệu sản khoa, "Bác sĩ sản cho tập lại chưa?", Rồi sang 6.1 PR (đã dựng, lần 5); PD mang bầu, chính ngày dừng ở nhóm sản khoa: không mời đi bộ hay tập, nút "Mở điện thoại để gọi", liên kết "Tôi gọi rồi" (đã dựng, lần 5); YC sinh mổ, bác sĩ chưa cho tập: "Tuần 3 sau sinh", không đếm còn mấy tuần, nút viền "Bác sĩ đã cho tập" sang 0.8a DC (đã dựng, lần 5); Z dải hỏi lại sức khoẻ sau 12 tháng (mới); K thẻ "Chọn món kế tiếp" (mới); V dải bị gỡ khỏi hội (mới).
- **Vào từ:** Mở app; tab Hôm nay. **Đi tới:** → 1.2 (Vào tập); → 1.7 (Đi bộ); → 6.3; → 4.3; → 1.6b; → các tab khác.
- **Khoảnh khắc của vía:** Bạn đồng hành đẩy nắp hộp chui ra "Chủ đến!"; ngày nghỉ thì ngủ trong hộp đắp chiếc tất.
- **Hình cần làm:** Có sẵn: kh_box, kh_ready, kh_sleepy, dáng đi bộ của 1.7, dáng của Bình và Găng. Không cần render mới.
- **Phụ thuộc:** không.
- **Ghi chú:** Không có ngày tập cố định; "Tập thêm" chỉ dùng cho buổi không tính. Mỗi lần mở tối đa một màn chặn và một dải (R16.2). Luật: 12-system-rules.md R2.2, R2.8, R2.10, R2.12, R3.1, R3.2, R4.10, R6.4, R6.8, R6.9, R7.1, R7.2, R8.14, R17.8, R17.10, R17.11, R17.22 (F4, F5, F17, Q6, Q7, Q8, Q10).

#### 1.2 · Check-in

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 1, 2, 3)
- **Mục đích:** Hỏi nhanh tình trạng hôm nay để chỉnh buổi tập; ngày bình thường chỉ cần một chạm.
- **Nội dung:** Thẻ "Như mọi khi": phòng, sức, giấc ngủ, thời gian, dụng cụ, chỗ đau của lần trước; Nút "Như mọi khi" và "Hôm nay khác"; 5 câu: tập ở đâu, thấy thế nào, ngủ bao lâu, bao nhiêu phút, phòng thiếu gì; Dòng "Đau hôm nay" mở 1.2a; Kết quả bằng lời thường, có dòng chỗ đau.
- **Trạng thái và biến thể:** S một chạm như mọi khi; N lần đầu, chưa có mọi khi; F, L, M, E các câu 2–5; G kết quả bình thường (chế độ nhẹ chọn Sung thì vẫn giữ tạ); Y hơi mệt: mỗi bài bớt 1 lượt, tạ giữ nguyên; V ốm có sốt: "Nghỉ hôm nay" hoặc "Xin nghỉ cả tuần", chữ theo số phép và hạn còn kịp (sau 21:00 hôm nay không đếm, hết phép thì Nghỉ ốm chỉ cho tuần này, từ lúc khai không có mảnh, mảnh đã có giữ); P chưa trả lời câu sáng hôm sau: hỏi trước (như 1.2c), Hết đau / Như cũ / Đau hơn, đọc theo hàng luật đã áp; D đau 9–10: hôm nay nghỉ tạ, nút phụ "Đi bộ nhẹ, nếu đi không đau" (mới); B đang mang bầu: thẻ nhắc và dấu hiệu dừng (mới).
- **Vào từ:** 1.1. **Đi tới:** → 1.3; → 1.2b (rất mệt); → 1.1 C (nghỉ hôm nay); → 6.3 F (xin nghỉ cả tuần); → 1.7.
- **Khoảnh khắc của vía:** Bạn đồng hành hỏi nhỏ nhẹ; vùng là một chấm nhỏ trên chip, không đổi màu cả màn.
- **Hình cần làm:** Có sẵn: kh_ready, kh_expr_tired, "Khăn hỏi nhỏ nhẹ hôm nay chủ thế nào". Không cần render mới.
- **Phụ thuộc:** 1.1.
- **Ghi chú:** Vùng khai ở 0.9 không bị hỏi lại mỗi ngày. "Thiếu dụng cụ hôm nay" chỉ lưu cho buổi này. Chữ ốm và mang bầu chờ D16. Luật: 12-system-rules.md R6.3, R6.7, R6.8, R6.9, R17.13, R17.15, R17.19, R17.27, R17.29 (F11, F19, F21, Q2, Q24).

#### 1.2a · Hôm nay đau chỗ nào? (tấm trượt)

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 1)
- **Mục đích:** Khai chỗ đang đau hôm nay, mức và kiểu đau, để app giữ, hạ, đổi hoặc bỏ bài dùng chỗ đó.
- **Nội dung:** Dòng hổ phách ở đầu tấm "Đau ngực, chóng mặt, khó thở, tim đập loạn? Dừng ngay" sang 6.1; Chỗ đau trên hình trong gương (vai, lưng dưới, cổ tay, gối) và "Chỗ khác" (cổ, khuỷu tay, hông, cổ chân, bàn chân, vết mổ, Ngực); Mức đau năm bậc nỉ; Kiểu đau: âm ỉ / nhói, buốt / tê / lan; Kết quả nói app sẽ làm gì; Nút "Thêm chỗ đau khác".
- **Trạng thái và biến thể:** P vừa mở; K đã chọn gối; B lưng dưới, hình tự quay lưng; O Chỗ khác: chạm Ngực sang thẳng 6.1 Q (dựa trên khung C, có "Tôi bấm nhầm"); L mức đau; T kiểu đau; A kết quả 1–2: tập bình thường, ghi lại (mới); R kết quả 3–4: hạ một nấc, biên độ ngắn, không tăng tạ hôm nay; H kết quả 5–6: đổi bài cùng kiểu chỉ đau 0–2, không có thì bỏ nhóm bài; S kết quả 7–8: không tập chỗ đó hôm nay, mời xem 6.2 (mới); Z kết quả 9–10: sang 1.2 D (mới); X nhói, tê, lan ở mọi mức: không tập chỗ đó hôm nay, mời xem 6.2; M thêm chỗ đau thứ hai (mới); N không đau.
- **Vào từ:** 1.2 (dòng "Đau hôm nay"). **Đi tới:** → 1.2; → 6.1 Q; → 6.2.
- **Khoảnh khắc của vía:** Bạn đồng hành lo lắng nhẹ, tay đặt lên đúng chỗ đau.
- **Hình cần làm:** Có sẵn: "Khăn lo lắng, tay đặt lên đúng chỗ đau", hình trong gương. Không cần render mới.
- **Phụ thuộc:** 1.2, 0.9.
- **Ghi chú:** Đau cơ sau tập (ê mỏi hai bên, 1–3 ngày) không phải đau ở đây. Mọi lần báo từ mức 3 thì lần mở app sau hỏi 1.2c. Chữ chờ D16. Luật: 12-system-rules.md R17.15, R17.26, R17.27, R17.33 (F6, F21, Q24).

#### 1.2b · Hôm nay vùng đỏ: chọn cách tập

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 3)
- **Mục đích:** Khi rất mệt, cho chọn buổi rút gọn, đi bộ, hoặc nghỉ, và nói rõ cách tính của từng cách.
- **Nội dung:** Ba thẻ: buổi rút gọn (3 bài chính, nửa số set, tạ nhẹ 10%), đi bộ 20–30 phút (sang 1.7), nghỉ hôm nay; Mỗi thẻ một dòng "tính gì" lấy theo trạng thái thật của tuần.
- **Trạng thái và biến thể:** T vừa mở vì thấy rất tệ; S vì hai đêm ngủ ít, chọn buổi rút gọn; W chọn đi bộ; R chọn nghỉ (sang 1.1 C); dòng "tính gì" đổi khi tuần đã đủ (Tập thêm), khi tuần Nghỉ ốm (không có mảnh), khi đã có buổi tính hôm nay (Tập thêm).
- **Vào từ:** 1.2. **Đi tới:** → 1.3, → 1.7, hoặc → 1.1.
- **Khoảnh khắc của vía:** Bạn đồng hành ngồi bệt dựa vào hộp, mệt cùng chủ; không khuyên cố.
- **Hình cần làm:** Có sẵn: "Khăn ngồi bệt dựa vào hộp, mệt cùng chủ", k3_tired. Không cần render mới.
- **Phụ thuộc:** 1.2.
- **Ghi chú:** Buổi rút gọn đi hết 3 bài là buổi trọn, có mảnh. Đi bộ không tính. Luật: 12-system-rules.md R2.2, R2.3, R2.4, R2.12, R6.9 (D9, Q10).

#### 1.2c · Chỗ đau hôm qua giờ sao rồi? (tấm trượt)

- **Ưu tiên / trạng thái:** MVP · Chưa thiết kế (mới 2026-12-06, Đợt 1 của ux-review/SCREEN-CHANGES.md)
- **Mục đích:** Câu hỏi sáng hôm sau cho mọi lần báo đau đã áp một hàng luật (từ mức 3, hay mức 1–2 mà tăng dần hoặc nhói, tê, lan), để buổi tới biết hạ thêm hay đi tiếp.
- **Nội dung:** Tấm trượt nửa màn trên 1.1; Bạn đồng hành lo lắng, tay đặt lên đúng chỗ; Một câu "Gối trái hôm qua giờ sao rồi?"; Ba nút cao bằng nhau: Hết đau / Như cũ / Đau hơn; Một dòng kết quả nói buổi tới Khăn làm gì.
- **Trạng thái và biến thể:** A vừa mở; B hai chỗ đau: hỏi lần lượt, đầu tấm ghi 1/2; C chọn Hết đau: đi tiếp theo hàng luật đã áp hôm qua (bài đang khoá thì mở lại ở Tôi › Sức khoẻ); D chọn Như cũ: bài gốc đang dùng thì buổi tới hạ thêm một nấc và bớt một set, bài đang thay hay khoá thì giữ bài thay thế; E chọn Đau hơn: như D, thêm lối "Khi nào nên đi khám?" sang 6.2; F đã 14 ngày tập (ngày có check-in): "Gối vẫn đau qua 14 ngày tập", khuyên đi khám, nút chính sang 6.2 A.
- **Vào từ:** Tự hiện ở lần mở app kế tiếp sau một lần báo đau đã áp một hàng luật (từ mức 3, hay mức 1–2 mà tăng dần hoặc nhói, tê, lan; 1.2a, 1.4b), nhưng chỉ từ ngày hôm sau theo giờ máy; chưa trả lời (bỏ qua hay tấm bị dời) thì 1.2 hỏi ở bước đầu. **Đi tới:** → 1.1, hoặc tiếp check-in; → 6.2; → 5.7.
- **Khoảnh khắc của vía:** Bạn đồng hành lo lắng nhẹ, tay đặt lên đúng chỗ đau hôm qua.
- **Hình cần làm:** Dùng lại "Khăn lo lắng, tay đặt lên đúng chỗ đau" và hình trong gương của 1.2a. Không cần render mới.
- **Phụ thuộc:** 1.2a, 1.4b.
- **Ghi chú:** Đứng thứ 7 trong các màn chặn của R16.2. Chữ chờ D16. Luật: 12-system-rules.md R17.15, R17.29, R17.30, R17.31 (Q24).

#### 1.3 · Buổi tập hôm nay (xem trước)

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 1, 2, 3)
- **Mục đích:** Cho xem cả buổi trước khi tập: bài nào, mấy set, mức tạ, và vì sao khác mọi khi.
- **Nội dung:** Tên buổi, phòng, thời gian ước tính; Dòng thay đổi áp cho mọi bài (hơi mệt, chế độ nhẹ, chuyển tiếp, lên dần sau vắng, mang bầu); Danh sách bài: hình kiểu động tác, tên tiếng Việt, set × lần, mức tạ gợi ý; Nhãn riêng trên bài (dò mức, đổi vì đau, đổi vì chế độ nhẹ, tạ tay thay tạ đòn); Nút "Đổi bài", "Để sau"; Nút "Bắt đầu".
- **Trạng thái và biến thể:** G buổi đủ; Y hơi mệt: mỗi bài bớt 1 lượt; C cắt theo thời gian; B mượn kiểu chuyển động khác vì thiếu dụng cụ; P nhãn đau theo bậc (hạ nấc, đổi bài, không tập hôm nay, tạm khoá); V nhóm cơ dưới sàn volume tuần; D tuần nhẹ; T giai đoạn học kỹ thuật (4 tuần có tập và 8 buổi); M mở giữa buổi, lùi về 1.4, chạm bài đã xong mở 1.4d; L chế độ nhẹ: 10–15 lần, bài bị loại đổi sang máy, phần tạ tối đa 45 phút (mới); F lần đầu gặp bài: mức thử, nhãn dò mức (mới); X hai tuần chuyển tiếp (mới); E mang bầu, từ 65 tuổi (mới); R buổi rút gọn (mới); A lên dần sau khi vắng (mới); N lời hứa 1: toàn thân 3 bài (mới); H học trước động tác, không tạ, cho người chờ bác sĩ (mới).
- **Vào từ:** 1.2; 1.4 (danh sách bài); 1.1 Y (khung H). **Đi tới:** → 1.4; khung H → 1.4a.
- **Khoảnh khắc của vía:** Bạn đồng hành ôm sẵn tạ tay cho bài đầu tiên.
- **Hình cần làm:** Có sẵn: hình kiểu động tác và "Khăn ôm sẵn tạ tay cho bài đầu tiên". Không cần render mới.
- **Phụ thuộc:** 1.2.
- **Ghi chú:** Chữ vùng vàng giống 1.2 Y. Mức thử và cách dò ở 12-system-rules.md R17.36–R17.37. Luật: R3.1, R17.8, R17.13, R17.16, R17.19, R17.20, R17.22, R17.25, R17.27, R17.31, R17.36, R17.37, R17.41, R17.44, R17.46 (F11, F45, Q22, Q25).

#### 1.4 · Đang tập

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 1, 2, 3)
- **Mục đích:** Ghi từng set bằng một chạm, có bóng trong gương làm mẫu và đồng hồ nghỉ.
- **Nội dung:** Bóng trong gương làm mẫu, bạn đồng hành bắt chước bên ngoài; Tên bài, chấm set; Hai ô số điền sẵn mục tiêu, "Lần trước" chỉ khi đã từng làm bài, khoảng đích hoặc câu đích ("dừng khi còn dư 4 lần" ở chế độ nhẹ); Nút + / − theo bước tạ của phòng, chạm ô số mở 1.4d; Nút "Xong set"; Để sau, Đổi bài, Báo đau, Hướng dẫn, danh sách bài; Đồng hồ nghỉ (chế độ nhẹ 2–3 phút, không có nút bỏ qua).
- **Trạng thái và biến thể:** M set chính; W set khởi động; R đang nghỉ (chỗ của 1.4f và 1.4h); L set cuối của bài; T bài tính bằng giây; N bài không tạ; U bài một bên; E bài cuối, set cuối; Q bài để sau quay lại; K thanh đòn, số đĩa mỗi bên; S tấm Đổi bài; F lần đầu làm bài: mức thử, đích 10 lần (mới); H chế độ nhẹ, kèm biến thể hai tuần chuyển tiếp (mới); A lên dần sau khi vắng: dừng khi còn 4–5 lần, không có kỷ lục (mới); P bài đang hạ nấc vì đau (mới); C thả lỏng cuối buổi ở chế độ nhẹ: đi chậm 5 phút, bắt buộc với người khai huyết áp cao (mới).
- **Vào từ:** 1.3. **Đi tới:** → 1.5 khi hết bài; → 1.4a–1.4h; → 1.3 M.
- **Khoảnh khắc của vía:** Bạn đồng hành bắt chước bóng trong gương: "Chủ xuống, Khăn xuống!".
- **Hình cần làm:** Có sẵn: mir_0.0–1.0 (squat), carry_0–2, kh_copy; thả lỏng dùng dáng đi bộ của 1.7. Chuỗi riêng cho từng bài để sau (D4). Không cần render mới cho kế hoạch này.
- **Phụ thuộc:** 1.3.
- **Ghi chú:** Ghi xuống máy sau mỗi set. 20–30 phút không ghi set thì nhả khoá giữ màn hình sáng, lần chạm sau mở 6.12. Luật: 12-system-rules.md R2.11, R11.1, R17.19, R17.25, R17.31, R17.36, R17.37, R17.44, R17.46 (F11, F23, F45, Q22, Q25).

#### 1.4a · Hướng dẫn động tác

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 2)
- **Mục đích:** Xem kỹ một bài: bóng trong gương chạy chậm, các ý chính, lỗi hay gặp, và mức thử của chính chủ.
- **Nội dung:** Bóng trong gương lặp lại động tác, nhãn pha "XUỐNG · hít vào"; 3–4 ý chính; 2–3 lỗi hay gặp; Mức thử của chủ theo bảng mức thử ("Mức thử của chủ: 4 kg. Hai lần đầu Khăn dò lên dần."); Dụng cụ cần; Ghi chú ghim của chủ.
- **Trạng thái và biến thể:** V mở từ buổi tập; L mở ngoài buổi (cũng dùng cho học trước động tác của người chờ bác sĩ: "Chưa cầm tạ: học động tác trước."); bài chưa đối chiếu nguồn không bao giờ hiện.
- **Vào từ:** 1.4, 1.3 (khung H), 4.4. **Đi tới:** → quay lại màn trước.
- **Khoảnh khắc của vía:** Bạn đồng hành đứng ngoài gương bắt chước vụng về.
- **Hình cần làm:** Có sẵn: chuỗi bóng trong gương mẫu. Chuỗi riêng 90 bài để sau (D4). Không cần render mới cho kế hoạch này.
- **Phụ thuộc:** 1.4.
- **Ghi chú:** Mức thử lấy theo cột thấp hoặc cột cao của 12-system-rules.md R17.36, không ghi số theo nam, nữ. Luật: R17.8, R17.36.

#### 1.4b · Báo đau giữa buổi (tấm trượt)

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 1)
- **Mục đích:** Báo đau ngay trong lúc tập và nhận cách xử lý theo thang đau.
- **Nội dung:** Dòng hổ phách "Đau ngực, chóng mặt, khó thở, tim đập loạn? Dừng ngay" sang 6.1; Chỗ đau (danh sách chung, có Ngực sang 6.1 Q với "Tôi bấm nhầm"); Mức đau năm bậc nỉ; Kiểu đau: âm ỉ / nhói, buốt / tê, lan / tăng dần / nghe rắc, sưng nhanh, khớp lệch; Kết quả nói làm gì ngay và phần còn lại của buổi.
- **Trạng thái và biến thể:** P vừa mở; K lưng dưới, hình quay lưng; L mức đau; T kiểu đau (thêm "nghe rắc, sưng nhanh, khớp lệch" sang 6.1 N: dừng chỗ đó, chỗ khác tập tiếp, kèm mức 9–10 thì sang 6.1 NX); A 1–2: ghi lại, tập tiếp (dừng buổi khi chỉ báo 1–2 không tăng là tự dừng, không có mảnh); B 3–4: giảm tạ khoảng 20%, xuống chậm 3 giây, lần sau bắt đầu thấp hơn một nấc, không có nút giữ nguyên tạ; C 5–6 hoặc tăng dần ở mức 1–6 (tăng dần xử lý ít nhất như 5–6): đổi bài hoặc bỏ, các bài sau dùng chỗ đó hạ một nấc; X nhói, tê, lan: dừng bài, không tập chỗ đó nữa, mời 6.2; D 7–8: dừng bài, không tập chỗ đó nữa hôm nay (mới); E 9–10: nút chính "Kết thúc buổi", khuyên đi khám (mới); Q hỏi lại sau một set ở mức 3–4 (mới); S người sau sinh: dòng són tiểu, nặng tức vùng chậu (mới).
- **Vào từ:** 1.4 (nút "Báo đau"). **Đi tới:** → 1.4 với bài đã chỉnh; → 6.1; → 6.2; → 1.5 (kết thúc buổi).
- **Khoảnh khắc của vía:** Bạn đồng hành dừng bắt chước, quay sang nhìn chủ, lo.
- **Hình cần làm:** Có sẵn: hình trong gương và nét mặt lo của 1.2a. Không cần render mới.
- **Phụ thuộc:** 1.4, 1.2a.
- **Ghi chú:** Buổi dừng có mảnh (nếu đã xong ít nhất 1 bài) khi có một trong bốn cửa của "dừng vì an toàn": báo đau từ mức 3; đau nhói, buốt, tê, lan ở mọi mức; app bảo dừng bài hay dừng vùng (đau tăng dần, dấu hiệu sau sinh, "Chỉ dừng chỗ đang đau" của 6.1); kết thúc qua 6.1. Báo 1–2 không tăng rồi dừng là tự dừng. Trên tấm chỉ khung E có dòng K2; các cửa khác nói "có mảnh" ở 1.4g (Đợt 3). Chữ chờ D16. Luật: 12-system-rules.md R2.5, R2.6, R2.7, R17.14, R17.26, R17.28, R17.31, R17.33 (F2, F45, Q1, Q24).

#### 1.4c · Hỏi bước tạ lần đầu dùng dụng cụ (tấm trượt)

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 3)
- **Mục đích:** Lần đầu gặp một dụng cụ chưa khai bước tạ, hỏi đúng một câu lúc nghỉ rồi nhớ cho phòng đó.
- **Nội dung:** Câu hỏi theo dụng cụ: tạ tay hơn nhau mấy kg, thanh đòn nặng bao nhiêu rồi đĩa nhỏ nhất, máy mỗi nấc mấy kg; 3–4 lựa chọn nhanh, ô "Số khác" (0,25–50 kg), "Chưa biết"; Chạm ra ngoài tấm nghĩa là "Chưa biết".
- **Trạng thái và biến thể:** D tạ tay, hỏi lúc nghỉ; P đã chọn 2 kg; B thanh đòn; W đĩa nhỏ nhất (mới); M máy, mỗi nấc; S bỏ qua, dùng tạm 2 kg; E số ngoài khoảng (mới).
- **Vào từ:** 1.4, khi 0.12 còn bỏ trống. **Đi tới:** → 1.4.
- **Khoảnh khắc của vía:** Bạn đồng hành ôm cái đĩa tạ, nghiêng đầu hỏi.
- **Hình cần làm:** Có sẵn: hình nỉ của 0.12. Không cần render mới.
- **Phụ thuộc:** 1.4, 0.12.
- **Ghi chú:** Nấc nhảy quá 10% thì giữ tạ và bớt số lần đích. Luật: 12-system-rules.md R16.6 (F26).

#### 1.4d · Sửa số và ghi chú bài (tấm trượt)

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 3)
- **Mục đích:** Sửa tạ hoặc số lần bằng bàn phím số, thêm bớt set, ghim ghi chú cho bài.
- **Nội dung:** Danh sách set của bài, chạm ô để sửa (kể cả set đã xong); Thêm hoặc bớt set, có toast hoàn tác; Ghi chú ghim theo bài; Hỏi lại khi số lạ.
- **Trạng thái và biến thể:** C sửa set hiện tại; O sửa set cũ trong buổi; N thêm ghi chú ghim; ô rỗng thì nút Xong tắt; Z hỏi lại khi số bằng 0 hoặc lệch quá 2 lần so với lần trước (mới).
- **Vào từ:** 1.4 (chạm ô số). **Đi tới:** → 1.4.
- **Khoảnh khắc của vía:** Không có bạn đồng hành (màn công cụ).
- **Hình cần làm:** Không cần hình mới.
- **Phụ thuộc:** 1.4.
- **Ghi chú:** Mỗi set lưu ngay vào máy. Luật: 12-system-rules.md R16.6 (F12).

#### 1.4e · Kỷ lục mới tại chỗ (thông báo nổi)

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, chỉ sửa spec (bản mẫu giữ nguyên)
- **Mục đích:** Báo ngay khi set vừa xong là kỷ lục cá nhân của bài đó.
- **Nội dung:** Thẻ vàng trong khoảng trống của màn nghỉ, không che gương, không chặn nút; Chỉ có lời khen.
- **Trạng thái và biến thể:** K kỷ lục về tạ; R kỷ lục về số lần ở cùng mức tạ; F kỷ lục đầu tiên trong đời dùng app (món hiếm báo ở 1.6).
- **Vào từ:** 1.4, tự hiện. **Đi tới:** → tự tắt.
- **Khoảnh khắc của vía:** Bạn đồng hành nhảy lên một nhịp; Găng giơ ngón cái.
- **Hình cần làm:** Có sẵn: kh_cheer và dáng reo của Bình, Găng. Không cần render mới.
- **Phụ thuộc:** 1.4.
- **Ghi chú:** Hai lần tập đầu của một bài là dò mức, kỷ lục chỉ tính từ lần thứ ba. Ở chế độ nhẹ không có kỷ lục kg (khung K không hiện); trong giai đoạn lên dần sau vắng không có kỷ lục. Luật: 12-system-rules.md R11.1, R11.2, R11.4, R17.21, R17.46 (Q19).

#### 1.4f · App tự chỉnh giữa buổi (thông báo)

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 3)
- **Mục đích:** Nói rõ khi app hạ tạ vì set đầu hụt nhiều, hoặc nâng lại khi làm dư.
- **Nội dung:** Thẻ nhỏ có bạn đồng hành trên hai ô số; Một dòng lý do không trách chủ và mức tạ mới, làm tròn theo bước tạ của phòng; Nút từ chối riêng một dòng.
- **Trạng thái và biến thể:** D hạ một nấc vì set đầu hụt ("còn 10 kg"); U nâng lại vì làm dư; K chủ chọn giữ nguyên; G nấc tạ nhảy quá 10%: giữ tạ, hạ số lần đích (mới).
- **Vào từ:** 1.4, sau set đầu của bài chính. **Đi tới:** → 1.4.
- **Khoảnh khắc của vía:** Bạn đồng hành nói nhỏ, không báo động.
- **Hình cần làm:** Không cần hình mới.
- **Phụ thuộc:** 1.4.
- **Ghi chú:** Không còn hạ theo phần trăm; luôn làm tròn theo bước tạ. Luật: 12-system-rules.md R16.6 (F22).

#### 1.4g · Dừng buổi giữa chừng (xác nhận)

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 3)
- **Mục đích:** Cho thoát buổi mà không mất những gì đã ghi, và nói đúng buổi được tính thế nào.
- **Nội dung:** Nút chính an toàn "Tập tiếp"; "Kết thúc buổi tại đây" kèm dòng tính gì; "Để đó, tập tiếp trong hôm nay" kèm dòng "Quá 3 tiếng không ghi set thì buổi tự kết thúc ở đây."
- **Trạng thái và biến thể:** Y đã xong ít nhất 1 bài: tính 1 buổi, không có mảnh (tự dừng, kể cả khi chỉ báo hơi ê 1–2 không tăng); N chưa xong bài nào: nháp, chưa tính, tập tiếp được trong 3 tiếng; P buổi có một trong bốn cửa của dừng vì an toàn (báo đau từ mức 3, nhói, tê, lan, app đã bảo dừng bài hay vùng, hoặc qua 6.1): tính 1 buổi, có 1 mảnh (mới).
- **Vào từ:** 1.4 (nút đóng). **Đi tới:** → 1.5, → 1.1, hoặc → 1.4.
- **Khoảnh khắc của vía:** Bạn đồng hành không tỏ ra thất vọng.
- **Hình cần làm:** Không cần hình mới.
- **Phụ thuộc:** 1.4.
- **Ghi chú:** Buổi ngắn lúc mệt vẫn tính: ngưỡng thấp có chủ ý. Luật: 12-system-rules.md R2.5–R2.10 (Q1, Q6).

#### 1.4h · Dò mức lần đầu làm bài (tấm trượt)

- **Ưu tiên / trạng thái:** MVP · Chưa thiết kế (mới 2026-12-06, Đợt 2 của ux-review/SCREEN-CHANGES.md)
- **Mục đích:** Hai lần đầu gặp một bài, dò mức tạ từ mức thử nhẹ bằng một câu ba lựa chọn sau mỗi set; với người đã tập, hỏi mức đang nâng.
- **Nội dung:** Tấm thấp trên màn nghỉ, không che đồng hồ; Bạn đồng hành ôm đĩa tạ nghiêng đầu; Câu "Set này thế nào?" với ba nút: Nhẹ (còn làm được 5 lần nữa trở lên), Vừa (còn 2–4 lần), Nặng (còn 0–1 lần, hoặc động tác bị xấu đi); Một dòng nói set sau Khăn làm gì; Với người đã tập: hai ô số kg và số lần, nút "Bắt đầu từ đây", liên kết "Không nhớ" (dò mức, cột chọn theo bảng mức thử như mọi người).
- **Trạng thái và biến thể:** A sau set dò, chưa chọn; B chọn Nhẹ: set sau lên một nấc; C chọn Vừa: giữ; D chọn Nặng: set sau xuống một nấc; E đã lên 2 nấc hoặc đủ 2 set: dò tới đây thôi; F người đã tập, lần đầu gặp bài chính: hỏi mấy kg, mấy lần (số kiểm theo 0,25–50 kg); G sau khi khai: bắt đầu thấp hơn một nấc, buổi đầu dừng khi còn 3 lần (nghỉ 2–6 tháng thì bắt đầu ở khoảng một nửa).
- **Vào từ:** 1.4 (sau mỗi set dò, hoặc trước set đầu của bài chính với người đã tập). **Đi tới:** → 1.4.
- **Khoảnh khắc của vía:** Bạn đồng hành ôm cái đĩa tạ, nghiêng đầu hỏi.
- **Hình cần làm:** Dùng lại "Khăn nhấc thử cái đĩa tạ nhỏ nhất" của 1.4c. Không cần render mới.
- **Phụ thuộc:** 1.4.
- **Ghi chú:** Mức thử theo cột thấp hay cột cao của 12-system-rules.md R17.36. Mức khai của người nghỉ 8 tuần tới 180 ngày đi qua bảng vắng lâu (R17.39, R17.44). Hai lần dò không để set nào rơi vào Nặng; mỗi bài lên tối đa 2 nấc, tối đa 2 set mỗi buổi. Mức cuối của lần dò là mốc gốc, chưa phải kỷ lục. Mỗi lần gặp bài mới (đổi bài, đổi phòng) lại dò. Chữ chờ D16. Luật: R11.1, R16.6, R17.36–R17.40, R17.44 (Q19, Q25).

#### 1.5 · Buổi này thế nào?

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 2)
- **Mục đích:** Một câu hỏi sau buổi, bỏ qua được, làm dữ liệu cho lần tăng tạ sau.
- **Nội dung:** Ba quả len: Nhẹ / Vừa / Quá sức; Bạn đồng hành nói lần sau sẽ làm gì với mức tạ; Nút "Bỏ qua"; Tự sang 1.6 sau một nhịp.
- **Trạng thái và biến thể:** A vừa mở; L chọn Nhẹ (chữ khác ở chế độ nhẹ và ở hai lần dò mức); V chọn Vừa; Q chọn Quá sức; S đến từ 1.4g; B, G bạn đồng hành là Bình, Găng.
- **Vào từ:** 1.4 (hết bài), 1.4g, 1.4b E. **Đi tới:** → 1.6.
- **Khoảnh khắc của vía:** Bạn đồng hành lau mồ hôi và chờ.
- **Hình cần làm:** Có sẵn: dáng lau mồ hôi của cả ba. Không cần render mới.
- **Phụ thuộc:** 1.4.
- **Ghi chú:** Sửa câu trả lời ở 1.6 hoặc 4.3. Ở chế độ nhẹ, tăng tạ chỉ sau 2 buổi liền chạm đỉnh và chấm Nhẹ hoặc Vừa. Luật: 12-system-rules.md R16.3, R17.19, R17.37.

#### 1.6 · Xong buổi

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 3, 4, 6)
- **Mục đích:** Khen buổi tập trước, rồi mới tới mảnh đồ; nói đúng buổi được tính thế nào; mời gửi vào hội.
- **Nội dung:** Lời khen chỉ nhắc bài có trong buổi; Dòng nhỏ "Buổi này: Vừa · sửa"; Thẻ tuần: chuỗi tuần, các ngày đã tập, dòng "tính gì"; Thẻ mảnh: món đang gom, mảnh mới, thanh, một dòng chuyện của món; Nút chính: Xong, Nhận món (1.6a) hoặc Xem mốc (1.6c); Nút "Gửi vào hội", mỗi buổi một bài.
- **Trạng thái và biến thể:** A đủ tuần, chuỗi lên 7, thanh đầy; B buổi thường giữa tuần; C có kỷ lục (chế độ nhẹ và lúc lên dần không khen kỷ lục kg); D vượt lời hứa: tập thêm, không tính, không có mảnh; E buổi rút gọn: vẫn tính, có mảnh; F đi bộ; H tự dừng giữa chừng (kể cả chỉ báo hơi ê 1–2 rồi dừng): tính 1 buổi, không có mảnh; S dừng vì an toàn (báo đau từ mức 3, nhói, tê, lan, app bảo dừng bài hay vùng, hoặc qua 6.1): tính 1 buổi, có mảnh (mới); R buổi thứ hai trong ngày: tập thêm; I chưa có hội; J mất mạng; K tủ đồ đang ẩn: mảnh vẫn tích; M tấm gửi vào hội (thêm vào bài đã đăng); P chạm mốc; N, O Bình, Găng; W tuần làm quen (mới); Z chuỗi 0 lên 1 (mới); ZA chuỗi đang 0 sau tuần hụt: trung tính, có chuỗi dài nhất (mới); G vừa có thêm phép (mới); V tập trong tuần nghỉ có phép, đủ N thì phép trả lại (mới); Q tuần Nghỉ ốm: từ lúc khai không có mảnh, mảnh trước đó giữ (mới); T tập nốt buổi lúc sáng (mới); U thanh khác lời hứa sau khi giảm (mới); Y thanh đầy lần hai trong tuần: món vào tủ sáng Thứ Hai, nhiều món chờ thì mỗi tuần một món (mới); X hết món (mới); L chạm lại mốc đã có: một dòng khen (mới); ZB có kỷ lục đầu tiên: nút "Xem mốc" (mới); ZC buổi bắt đầu lúc giờ máy lùi quá 10 phút: Tập thêm, không tính cho tuần nào, không có mảnh (mới); ZD tuần vừa ra khỏi chỉ đi bộ: giữ chuỗi tới Chủ nhật, buổi tạ có mảnh (mới).
- **Vào từ:** 1.5; 1.7. **Đi tới:** → 1.6c, → 1.6a, → 1.1; đăng xong → 2.1.
- **Khoảnh khắc của vía:** Bạn đồng hành vui theo mức; đủ tuần hay chạm mốc thì Khăn hất mũ trùm thành áo choàng, Bình bật nắp, Găng nắm mào thành nắm đấm.
- **Hình cần làm:** Có sẵn: kh_win, kh_win2, dáng ăn mừng của Bình và Găng. Không cần render mới.
- **Phụ thuộc:** 1.5.
- **Ghi chú:** Phần thưởng ghi vào sổ lúc buổi kết thúc; 1.6x chỉ trình chiếu, chưa xem thì chạy lại lần mở sau. Thứ tự sau buổi: 1.6, 1.6c, quà, 1.6b, 2.3a, 1.1. Luật: 12-system-rules.md R1.5, R2.2–R2.6, R2.10, R4.6, R4.8, R4.13, R4.15, R5.5, R6.1, R6.4, R6.9, R7.1, R10.2, R17.10, R12.2, R16.1, R16.3, R16.7, R17.21, R17.46 (F11, F16, F43, F44, F45, Q1, Q9, Q10, Q11, Q15).

#### 1.6a · Nhận món: thanh đầy

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 6)
- **Mục đích:** Khoảnh khắc mở khoá khi thanh đầy hoặc chạm mốc: món về tủ và bạn đồng hành mặc ngay.
- **Nội dung:** Ba nhịp: mảnh bay lại, ghép thành món và bung sáng, bạn đồng hành đang mặc món; Tên món và chuyện của món (tối đa 3 dòng); Nút chính "Đeo luôn" (tạ thì "Cầm luôn"), nút phụ "Cất vào tủ"; Một dòng khi món mới thay món đang mặc cùng ô; "Gửi vào hội" thêm món vào bài của buổi.
- **Trạng thái và biến thể:** A món thường của lộ trình; G, X khoảnh khắc ghép; R món mốc 4 tuần; C bản màu; H món đầu tiên cần N mảnh (lời hứa 1 thì 1 mảnh); T món của kỷ lục đầu tiên; B Bình; L bản màu cuối, tủ đã đủ: về thẳng 1.1 (mới); O còn đúng 1 món thường: bỏ bước chọn (mới); M món chờ tới Thứ Hai, chạy ở lần mở app đầu tiên từ Thứ Hai, còn món chờ thì "Món kế tiếp về Thứ Hai tuần sau." (mới).
- **Vào từ:** 1.6 (thanh đầy), 1.6c. **Đi tới:** → 1.6b (món của lộ trình) hoặc → 1.1.
- **Khoảnh khắc của vía:** Bạn đồng hành lôi món từ hộp ra, mặc vào, xoay một vòng khoe.
- **Hình cần làm:** Có sẵn: ba nhịp ghép món, render mặc thật trên rig. Không cần render mới cho kế hoạch này.
- **Phụ thuộc:** 1.6, 3.1.
- **Ghi chú:** Băng tay "Hội mình" không đi qua 1.6a: tự vào tủ, xử lý ở 2.3a. Mỗi tuần tối đa một lần thanh đầy. Luật: 12-system-rules.md R3.1, R4.8, R4.11, R4.13, R10.2, R12.2 (F3, F43, F51).

#### 1.6b · Chọn món kế tiếp (1 trong 3)

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 6)
- **Mục đích:** Sau khi nhận món của lộ trình, chọn món gom ở chu kỳ tới; mảnh nhận trong lúc chưa chọn vẫn được giữ.
- **Nội dung:** Khăn bới hộp ĐỒ BỎ QUÊN; 3 món chưa có (ít hơn thì bày số còn lại), mỗi ô tên và một dòng chuyện; Chạm một ô là bạn đồng hành mặc thử; Nút "Gom món này"; Khi mở từ thẻ ở 1.1, 3.1: dòng số mảnh đang giữ.
- **Trạng thái và biến thể:** T còn từ 3 món thường; P đã chọn, mặc thử cạnh hộp; F còn ít hơn 3 món; A bày bản màu sau khi đủ 6 món thường; K mở từ thẻ "Chọn món kế tiếp", đang giữ 2 mảnh; số mảnh cần theo lời hứa của tuần có mảnh đầu tiên đang giữ (mới); thoát không chọn thì mảnh vẫn giữ, thẻ hiện ở 1.1 và 3.1; còn đúng 1 món thì không hiện màn này; tủ đồ ẩn thì app tự chọn.
- **Vào từ:** 1.6a; thẻ "Chọn món kế tiếp" ở 1.1, 3.1. **Đi tới:** → 1.1 (hoặc → 2.3a nếu buổi này làm hội đủ thử thách).
- **Khoảnh khắc của vía:** Bạn đồng hành bới hộp, giơ từng món lên.
- **Hình cần làm:** Có sẵn: render mặc thử các món. Không cần render mới.
- **Phụ thuộc:** 1.6a.
- **Ghi chú:** Không may rủi: chủ luôn thấy trước món sắp nhận. Món đầu tiên luôn là Băng đô len 1996. Luật: 12-system-rules.md R4.4, R4.8, R4.10, R4.11, R4.12, R4.15 (F4).

#### 1.6c · Chạm mốc

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 6)
- **Mục đích:** Ăn mừng mốc thật: chuỗi 4/12/26 tuần liền; 10/50/100 buổi giữ lời và 10 tuần giữ lời (chỉ huy hiệu); kỷ lục đầu tiên. Nhiều mốc một buổi gộp một màn.
- **Nội dung:** Tiêu đề chung "Chạm mốc rồi, chủ ơi!"; Con số mốc dưới huy hiệu nỉ; Mốc có quà: nút "Nhận quà" sang 1.6a; mốc chỉ có huy hiệu: "Xong"; "Gửi vào hội" thêm vào bài đã đăng của buổi.
- **Trạng thái và biến thể:** A 4 tuần liền (Kính bơi); B 12 tuần (Huy chương 2009); C 26 tuần (Vương miện giấy); D, E, F 10/50/100 buổi giữ lời; W 10 tuần giữ lời (không cần liền); R kỷ lục đầu tiên (từ lần tập thứ ba của một bài); G nhiều mốc một buổi (mới); mốc đã có thì không vào màn này.
- **Vào từ:** 1.6. **Đi tới:** → 1.6a hoặc → 1.1.
- **Khoảnh khắc của vía:** Ba bạn đồng hành chồng lên nhau ăn mừng; mốc lớn thì sáng hết cỡ.
- **Hình cần làm:** Có sẵn: k3_win, k3_trio, bộ huy hiệu nỉ nháp. Không cần render mới.
- **Phụ thuộc:** 1.6.
- **Ghi chú:** Mỗi mốc phát một lần trong đời. Quà theo thứ tự: mốc chuỗi, kỷ lục đầu tiên, món thường. Luật: 12-system-rules.md R5.4, R5.5, R10.2, R11.1, R11.2, R11.6, R11.7, R16.1 (F20, F43, Q15, Q19).

#### 1.7 · Buổi đi bộ

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 1, 3)
- **Mục đích:** Ghi một buổi đi bộ 20–30 phút ở ngày rất mệt, ngày chờ bác sĩ, hay ngày chủ muốn đi bộ.
- **Nội dung:** Ba chế độ: lúc mở (thẻ giải thích), đang đếm (số phút là tâm điểm), nhập tay (1–180 phút); Nút "Xong"; Một dòng "Đi bộ không tính vào lời hứa".
- **Trạng thái và biến thể:** A từ 1.2b; B từ nút "Đi bộ" của 1.1, lùi về 1.1; C đang đếm; D mở lại sau khi khoá máy; E tạm dừng; F, G chạm 20, 30 phút; I, K nhập tay; S dưới 20 phút vẫn ghi; L quên bấm Xong; M thoát giữa chừng; N, O Bình, Găng; W chờ bác sĩ hoặc đau 9–10: "Đi nhẹ thôi, vẫn nói được cả câu là vừa.", dòng lý do theo trạng thái (mới); V mang bầu chờ bác sĩ sản: thêm lời nhắc mỗi buổi và dòng dấu hiệu sản khoa (đã dựng, lần 5); WP sau sinh thường trước tuần 6: "Còn 2 tuần nữa tới mốc khám hậu sản." (đã dựng, lần 5).
- **Vào từ:** 1.2b; 1.1 (nút "Đi bộ", trạng thái chờ bác sĩ); 1.2 D. **Đi tới:** → 1.6.
- **Khoảnh khắc của vía:** Bạn đồng hành đi bộ bên cạnh chủ.
- **Hình cần làm:** Có sẵn: dáng đi bộ của cả ba. Không cần render mới.
- **Phụ thuộc:** 1.2b.
- **Ghi chú:** Không đếm bước, không dùng GPS. Đi bộ không tính, không chiếm suất trong ngày, vẫn đếm khi nhắc sao lưu. Luật: 12-system-rules.md R2.12, R13.9, R17.8, R17.13, R17.27 (D9, F5).

### Luồng 2: Nhóm (tổ)

#### 2.1 · Hội

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 4)
- **Mục đích:** Một màn cho cả hội: tuần này ai giữ lời hứa đến đâu, thử thách chung, chuỗi của hội, bảng tin.
- **Nội dung:** Tên hội, chuỗi tuần của hội cạnh ba bạn đồng hành chồng nhau, dòng "còn 2 người chưa đủ" (không nêu tên); Thẻ thử thách "8/15 · Mục tiêu 15 trên 19 buổi đã hứa"; Bảng tuần xếp theo phần trăm lời hứa (tối đa 100%, ai đủ thì đồng hạng), năm nhãn hội; Bảng tin: bài buổi tập, kỷ lục, món mới, nút đập tay; Dải báo cho người lập hội và người nhận quyền; Chấm báo trên tab Hội.
- **Trạng thái và biến thể:** A vừa mở (số chuỗi hội giữa tuần là số tạm, chốt hẳn sau Thứ Hai); B bảng tin đủ loại bài; C có bình luận mới hoặc có người trả lời bình luận của chủ; D đầu tuần, chưa ai tập; E bảng tin trống; F hội 1 người: chưa có thử thách, mời bạn; G có người nghỉ có phép (mục tiêu giữ phần người đó đã góp: "13 trên 17 buổi"); H đồng hạng; I mất mạng; J Thứ Hai: "Tuần trước: đang chờ Minh gửi" (mới); K đủ năm nhãn và dòng "Một thành viên đã rời" (mới); L chuỗi hội 0, có chuỗi dài nhất (mới); N dải "Có 1 bình luận bị báo" cho người lập hội (mới); O dải nhận quyền lập hội (mới); P có người vượt lời hứa: tối đa 100% (mới); Q tấm "Đây là tôi" cho bản mới khi người lập hội gỡ bản cũ (mới); chưa có hội thì là 2.9.
- **Vào từ:** Tab Hội; sau khi đăng ở 1.6. **Đi tới:** → 2.2, 2.3, 2.5, 2.6, 2.7.
- **Khoảnh khắc của vía:** Đập tay: bàn tay nỉ vàng bay từ hộp nhà này sang hộp nhà kia.
- **Hình cần làm:** Có sẵn: avatar có đồ, ba bạn chồng nhau, bàn tay nỉ. Không cần render mới.
- **Phụ thuộc:** 0.14.
- **Ghi chú:** Không bao giờ so mức tạ, không hiện cân nặng, số đo, chỗ đau, chế độ nhẹ. Người được tính, mục tiêu, chốt tuần: 12-system-rules.md R9. Luật: R5.7, R6.5, R8.11, R8.15, R8.17, R13.7, R9.1–R9.4, R9.6, R9.7, R9.9, R9.10, R9.12, R10.5 (F16, F32, F34, F35, Q3, Q4, Q7, Q13, Q14, Q16).

#### 2.1a · Cho vía (khoảnh khắc)

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, không cần sửa (ux-review/SCREEN-CHANGES.md mục 8)
- **Mục đích:** Phản hồi một chạm khi cổ vũ bài của bạn, và phía người nhận thấy mình được cho vía.
- **Nội dung:** Giọt vía bay từ nút sang avatar của bạn, số vía tăng; Phía người nhận: lần mở app sau, vía ôm các giọt vía được cho.
- **Trạng thái và biến thể:** Cho vía; Rút lại; Mất mạng: xếp hàng gửi sau; Người nhận xem lại ai đã cho vía.
- **Vào từ:** 2.1, 2.2. **Đi tới:** → ở lại màn đang xem.
- **Khoảnh khắc của vía:** "Cho vía" là kudos của thế giới này. Vía người nhận phồng lên một nhịp.
- **Hình cần làm:** Có sẵn: k3_icon_drop. Cần mới: 1 dáng "ôm vía được cho" cho mỗi giống (3 render).
- **Phụ thuộc:** 2.1.
- **Ghi chú:** **Đã chốt D10:** bản đầu có lời tự viết và bình luận (2.2; 12-system-rules.md R10).

#### 2.2 · Chi tiết bài đăng

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 4)
- **Mục đích:** Xem đầy đủ một bài: buổi tập, lời tự viết, đập tay, bình luận; xoá, báo, và xử lý báo cáo.
- **Nội dung:** Bạn đồng hành của người đăng nói một câu; Thẻ bài (mốc và món của cùng buổi chung một bài); Hàng đập tay; Bình luận: tên, giờ, chữ; Nút ba chấm: xoá của mình, báo của người khác (cả dòng tự viết); Ô viết bình luận tối đa 200 ký tự.
- **Trạng thái và biến thể:** A bài buổi tập; B bài kỷ lục (không ghi kg); C bài món mới; D bài mốc của hội; E xoá bài của chủ, có Hoàn tác; F danh sách bình luận; G đang viết (mất mạng thì xếp hàng, dấu đồng hồ); H xoá bình luận của chủ; I báo bình luận hay dòng tự viết: ẩn với người báo, có Hoàn tác; J ai đã đập tay; K người lập hội xử lý báo cáo: "Giữ lại" hoặc "Gỡ" (mới).
- **Vào từ:** 2.1; dải báo cáo ở 2.1. **Đi tới:** → 2.1.
- **Khoảnh khắc của vía:** Bạn đồng hành của người đăng ở dáng ăn mừng, mặc đúng đồ lúc đăng.
- **Hình cần làm:** Dùng avatar và dáng ăn mừng đã có. Không cần render mới.
- **Phụ thuộc:** 2.1.
- **Ghi chú:** Người viết không biết ai đã báo. Nội dung của người lập hội bị báo thì người vào sớm nhất còn hoạt động xử lý. Luật: 12-system-rules.md R10.2, R10.4, R10.5, R10.7 (D10, F32, F43, Q4).

#### 2.3 · Thử thách tuần của hội

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 4)
- **Mục đích:** Chi tiết mục tiêu chung tuần này và ai đã góp bao nhiêu buổi.
- **Nội dung:** Cảnh phòng tập với công tắc quạt trần; Số buổi cả hội góp trên mục tiêu ("8/15"), dòng "Mục tiêu 15 trên 19 buổi đã hứa"; Dòng "Quạt tính theo tổng buổi, chuỗi của hội tính theo từng người."; Dải hạt nỉ của tuần; Ai góp gì, giữ thứ tự hội, mỗi người góp tối đa bằng lời hứa, tên viết tắt dưới đoạn thanh; Phần thưởng cả hội cùng nhận.
- **Trạng thái và biến thể:** A đang chạy; B cuộn xuống, phần thưởng; C có người nghỉ có phép: buổi đã tập trước khi xin vẫn trên thanh và vẫn trong tổng lời hứa (8/13, "13 trên 17 buổi"); D đã đủ (15/15); E tuần trước chưa đủ: "hoãn sang tuần sau", Thứ Hai ghi đang chờ ai gửi; F mất mạng; G hội 10 người (13/24): phân biệt người bằng tên viết tắt; H tuần sau khi đã thắng (mới); I dưới 2 người được tính: chưa có thử thách (mới); J ai góp gì đủ ca: vượt lời hứa, tuần làm quen, Nghỉ ốm (mới).
- **Vào từ:** 2.1. **Đi tới:** → 2.3a, → 2.1.
- **Khoảnh khắc của vía:** "Ba bạn bằng một người": cả hội đủ buổi thì bật được quạt trần.
- **Hình cần làm:** Có sẵn: cảnh quạt trần (bản nháp render). Bản đầu chỉ có cảnh quạt. Không cần render mới.
- **Phụ thuộc:** 2.1.
- **Ghi chú:** Mục tiêu bằng 80% tổng lời hứa của người được tính, làm tròn xuống, tối thiểu 1. Không có chữ "thua". Luật: 12-system-rules.md R6.5, R7.3, R8.4, R9.2–R9.7, R9.9, R9.10, R9.14 (D11, F16, F34, F53, Q14, Q18).

#### 2.3a · Cả hội làm được rồi (ăn mừng)

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 4)
- **Mục đích:** Ăn mừng khi cả hội góp đủ buổi; lần thắng đầu cả hội nhận Băng tay "Hội mình".
- **Nội dung:** Nhịp 1: quạt quay, cả hội tản ra mỗi người một việc, một hàng tên (ai cũng có tên); Nhịp 2 (lần thắng đầu, hoặc người chưa có băng tay): Băng tay "Hội mình", nút "Đeo luôn" và "Cất vào tủ", cả hai về 2.1.
- **Trạng thái và biến thể:** A nhịp 1, tự hiện khi hội đủ buổi; B nhịp 2: băng tay đã tự vào tủ, "Đeo luôn" hoặc "Cất vào tủ"; C xem lại từ bảng tin; D mở khi thử thách xong lúc chủ vắng; E hội 10 người (24/24); F, G có người 0 buổi và người nghỉ có phép; H góc nhìn người góp 0 buổi: "Cả hội để phần chủ một chiếc." (mới); I góc nhìn người đang nghỉ: "Chủ cứ nghỉ, băng tay đã ở trong tủ." (mới); J lần thắng sau, chủ đã có băng tay: chỉ nhịp 1 (mới).
- **Vào từ:** 2.3, hoặc tự hiện khi mở app sau khi hội đủ buổi; sau 1.6b. **Đi tới:** → 2.1.
- **Khoảnh khắc của vía:** Cả hội bật được quạt trần; mỗi bạn đồng hành một góc phòng.
- **Hình cần làm:** Có sẵn: cảnh quạt và các dáng của nhịp 1, nhịp 2. Không cần render mới.
- **Phụ thuộc:** 2.3.
- **Ghi chú:** Thưởng cho mọi thành viên lúc thử thách xong, kể cả người nghỉ, người góp 0 buổi, người tuần làm quen, người Đang vắng. Băng tay không đi qua 1.6a. Luật: 12-system-rules.md R9.13, R9.14, R9.15 (F3, F33, Q18).

#### 2.4 · Streak của tổ

- **Ưu tiên / trạng thái:** v1.1 · Chưa thiết kế
- **Mục đích:** Lịch sử các tuần cả tổ cùng giữ lời hứa.
- **Nội dung:** Số tuần liền hiện tại và kỷ lục; Lưới các tuần: tuần nào đủ, tuần nào ai nghỉ có phép; Luật một dòng: tuần đạt khi mọi người được tính đều đạt mục tiêu riêng (D12, 12-system-rules.md R9.1, R9.8).
- **Trạng thái và biến thể:** Đang có streak; Vừa đứt: hiện kỷ lục, không có biểu tượng vỡ; Tổ mới.
- **Vào từ:** 2.1. **Đi tới:** → 2.1.
- **Khoảnh khắc của vía:** Vía các nhà sáng đèn cùng lúc.
- **Hình cần làm:** Không cần hình mới ngoài avatar.
- **Phụ thuộc:** 2.1.
- **Ghi chú:** Ở MVP con số streak tổ nằm ngay trên 2.1. **Đã chốt D12:** mọi người được tính (không phải 80%).

#### 2.5 · Thành viên

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 4)
- **Mục đích:** Danh sách người trong hội; người lập hội gỡ được thành viên.
- **Nội dung:** Hàng bạn đồng hành của cả hội; Mỗi dòng: bạn đồng hành đang mặc đồ, tên, tên bạn đồng hành, lời hứa, chuỗi tuần riêng thật, nhãn hội (Nghỉ có phép, Nghỉ ốm, Nghỉ, Tuần làm quen, Đang vắng), nhãn "lập hội" ở người đang giữ quyền; Chạm một dòng mở tấm thành viên; Nút "Mời bạn".
- **Trạng thái và biến thể:** A vừa mở; B có người mới vào: nhãn Tuần làm quen, chuỗi riêng thật; C có người nghỉ có phép; D hội đầy 10 người; E mất mạng; F tấm thành viên, người lập hội thấy "Gỡ khỏi hội" (mới); G xác nhận gỡ: người bị gỡ vẫn được tính tới hết tuần (mới); H Đang vắng, không có số ngày vắng (mới); I nhãn lập hội đã chuyển (mới); J chọn lý do gỡ: "Gỡ khỏi hội" hoặc "Đã có bản mới", chọn bản mới trong số người vào 2 tuần gần đây (mới); K chờ bản mới xác nhận (mới); L đã gỡ bản cũ: thôi tính từ đầu tuần gỡ, bản mới nhận lại tên (mới).
- **Vào từ:** 2.1. **Đi tới:** → 2.6; tấm thành viên.
- **Khoảnh khắc của vía:** Các bạn đồng hành đứng thành hàng.
- **Hình cần làm:** Dùng avatar có sẵn. Không cần render mới.
- **Phụ thuộc:** 2.1.
- **Ghi chú:** Không hiện cân nặng, số đo, chỗ đau, số kg. 2.5a để bản 1.1, dòng không mở 2.5a. Luật: 12-system-rules.md R5.7, R7.3, R8.4, R8.12, R8.7, R8.11, R8.13–R8.15, R8.17, R13.7 (F35, F49, Q4, Q7).

#### 2.5a · Hồ sơ bạn tập

- **Ưu tiên / trạng thái:** v1.1 · Chưa thiết kế
- **Mục đích:** Xem vía của một người bạn: đồ đang mặc, streak, huy hiệu.
- **Nội dung:** Vía toàn thân mặc đồ; Streak, số tuần đạt, huy hiệu; Kỷ lục gần đây nếu bạn đó cho hiện; Nút "Cho vía".
- **Trạng thái và biến thể:** Bạn bật / tắt chia sẻ kỷ lục.
- **Vào từ:** 2.5, 2.2. **Đi tới:** → 2.5.
- **Khoảnh khắc của vía:** Vía của bạn vẫy chào.
- **Hình cần làm:** Cần render toàn thân có đồ cho vía của người khác: cùng bộ ảnh với 3.3.
- **Phụ thuộc:** 2.5.

#### 2.6 · Mời vào hội

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 4)
- **Mục đích:** Lấy mã hội để gửi cho bạn.
- **Nội dung:** Bạn đồng hành giơ tấm bìa nỉ có mã (3 + 3); Hàng 10 chỗ; Thẻ 2 bước cho người được mời; Nút chính "Chia sẻ mã": gửi mã, tên hội và địa chỉ web của app; Nút phụ "Sao chép mã".
- **Trạng thái và biến thể:** A còn chỗ; B vừa sao chép; C hội đầy 10/10: không mời thêm; F mất mạng: mã đã lưu vẫn xem và chép được, kèm "Mã có thể đã đổi."; D, E Bình, Găng.
- **Vào từ:** 2.1, 2.5, 5.1. **Đi tới:** → màn trước.
- **Khoảnh khắc của vía:** Bạn đồng hành giơ tấm bìa có mã.
- **Hình cần làm:** Có sẵn: dáng giơ tấm bìa (bản nháp render). Không cần render mới.
- **Phụ thuộc:** 2.1.
- **Ghi chú:** Ngoài lời mời, không có nội dung tập nào ra ngoài app. Luật: 12-system-rules.md R15.1–R15.4 (F30, Q21c).

#### 2.7 · Cài đặt hội

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 4)
- **Mục đích:** Đổi tên hội, đổi mã, rời hội.
- **Nội dung:** Bạn đồng hành cạnh chiếc hộp có nhãn tên hội; Tên hội (tối đa 16 ký tự): "Huỷ" / "Lưu tên"; Đổi mã (người lập hội); Rời hội (tấm xác nhận theo số người thật); Áo đội (bản 1.1) chỉ hiện Sắp có.
- **Trạng thái và biến thể:** A người lập hội; B thành viên thường: chỉ xem; C đang sửa tên; D xác nhận rời hội: vẫn được tính tới hết tuần, quyền sang người vào sớm nhất còn hoạt động, vừa vào lại trong 8 tuần thì báo ngày được vào lại; E, F đổi mã; G mất mạng: "Mã có thể đã đổi."; H lỗi tên trống, tên dài (mới); I người cuối cùng rời: hội đóng, mã hết dùng (mới).
- **Vào từ:** 2.1; dải nhận quyền ở 2.1. **Đi tới:** → 2.1 hoặc → 2.9.
- **Khoảnh khắc của vía:** Bạn đồng hành cầm bút dạ viết lại nhãn hộp.
- **Hình cần làm:** Có sẵn: "Khăn dán nhãn tên hội lên chiếc hộp". Không cần render mới.
- **Phụ thuộc:** 2.1.
- **Ghi chú:** Rời hội không xoá nhật ký trên máy; bài cũ giữ dưới tên người rời. Chỉ người lập hội đổi tên, đổi mã, gỡ thành viên (ở 2.5), xử lý báo cáo. Luật: 12-system-rules.md R8.10, R8.12, R8.13, R8.15, R8.16, R15.2 (F35, F50).

#### 2.8 · Phòng tập của tổ

- **Ưu tiên / trạng thái:** Để sau (đã chốt D7: bản đầu không chia sẻ phòng tập) · Chưa thiết kế
- **Mục đích:** Lấy hồ sơ phòng tập bạn đã nhập, để khỏi nhập lại dụng cụ và bước tạ.
- **Nội dung:** Danh sách phòng các thành viên đã chia sẻ: tên, người nhập, số dụng cụ; Nút "Lấy về máy"; Sau khi lấy: là bản riêng, sửa không ảnh hưởng bạn.
- **Trạng thái và biến thể:** Chưa ai chia sẻ phòng nào; Đã có phòng trùng tên trên máy; Mất mạng.
- **Vào từ:** 5.4, 0.10. **Đi tới:** → 5.4a.
- **Khoảnh khắc của vía:** Vía chuyền một tờ sơ đồ phòng cho vía khác.
- **Hình cần làm:** Không cần hình mới.
- **Phụ thuộc:** 2.1, 5.4.
- **Ghi chú:** **Đã chốt D7:** bản đầu không có màn này; ai cũng tự nhập phòng.

#### 2.9 · Chưa có hội

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 4)
- **Mục đích:** Tab Hội khi chủ đang tập một mình: mời lập hoặc vào hội; báo khi chủ bị gỡ hoặc tự rời sau khi vắng.
- **Nội dung:** Bạn đồng hành ngồi trên nắp hộp, nhìn sang các hộp trống; Hai nút "Lập hội mới" và "Vào hội bằng mã"; Thẻ nói gọn hội là gì (tối đa 10 người, vào bằng mã).
- **Trạng thái và biến thể:** A chưa từng có hội; B vừa rời hội: nhật ký, chuỗi tuần, tủ đồ vẫn giữ; C mất mạng; D, E Bình, Găng; F bị gỡ khỏi hội (mới); G tự rời sau khi vắng lâu (mới).
- **Vào từ:** Tab Hội; dải ở 1.1. **Đi tới:** → 0.14a, → 0.14b (không thanh tiến độ, xong về 2.1).
- **Khoảnh khắc của vía:** Bạn đồng hành ngồi một mình trên nắp hộp; không buồn.
- **Hình cần làm:** Có sẵn: dáng ngồi trên nắp hộp của cả ba. Không cần render mới.
- **Phụ thuộc:** 0.14.
- **Ghi chú:** Không trách, không đếm ai. Luật: 12-system-rules.md R8.9, R8.12, R8.14 (F24).

#### 2.10 · Mảnh ký ức (mùa truyện "Ai để quên?")

- **Ưu tiên / trạng thái:** Về sau · Chưa thiết kế
- **Mục đích:** Mỗi mốc của tổ mở một mảnh chuyện về ba người chủ cũ.
- **Nội dung:** Thẻ truyện: hình + 2–3 câu; Bộ sưu tập các mảnh đã mở.
- **Trạng thái và biến thể:** Mảnh mới; Xem lại; Chưa mở: bóng mờ.
- **Vào từ:** 2.1 khi tổ chạm mốc. **Đi tới:** → 2.1.
- **Khoảnh khắc của vía:** Tờ biên lai combo ba người; chiếc găng bên phải; ba bóng người ngoài cửa kính.
- **Hình cần làm:** Cần mới: 3 cảnh truyện cho mùa một, mỗi cảnh 1–2 render.
- **Phụ thuộc:** 2.3a.
- **Ghi chú:** Viết khéo, không giải thích nhiều. Vía không bao giờ nhắc chuyện người dùng vắng mặt.

#### 2.11 · Chọc bạn và thi 1-1

- **Ưu tiên / trạng thái:** Về sau · Chưa thiết kế
- **Mục đích:** Nhắc bạn chưa tập và thi đấu 7 ngày theo % mục tiêu riêng.
- **Nội dung:** Nút "Gọi vía" trên dòng thành viên; Thi 1-1 trong 7 ngày, điểm có trần mỗi ngày.
- **Trạng thái và biến thể:** Cần thông báo đẩy.
- **Vào từ:** 2.5. **Đi tới:** → 2.1.
- **Khoảnh khắc của vía:** Vía gõ lên nắp hộp nhà bạn.
- **Hình cần làm:** Chưa cần.
- **Phụ thuộc:** 0.16, 2.5.
- **Ghi chú:** Giai đoạn 2 trong kế hoạch gốc. Cần push và máy chủ gửi.

### Luồng 3: Tủ đồ

#### 3.1 · Tủ đồ

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 6)
- **Mục đích:** Xem bạn đồng hành đang mặc gì, các món đã có, món đang gom và món chưa có.
- **Nội dung:** Bạn đồng hành mặc đồ thật, "Đang mặc N món"; Lưới 3 cột chia theo vùng: Đầu · Cổ và bụng · Cánh tay · Chân; Món chưa có mờ, khoá ở góc, một dòng cách lấy; Thanh mảnh của món đang gom; Thẻ "Chọn món kế tiếp" khi chủ chưa chọn; "Một món, ba dáng người".
- **Trạng thái và biến thể:** A giữa tuần; B cuộn xuống (Băng tay chưa có: chưa có hội thì "Lập hoặc vào hội để có"); C mới có bộ khởi đầu; D có món vừa nhận; E đang gom bản màu; F tủ đồ đang ẩn: mảnh và món vẫn tích, "Bật lại" mở 5.8; G một món ba dáng người; H, I Bình, Găng; J đã có băng tay (mới); K thẻ Chọn món kế tiếp (mới); L tủ đã đủ, chờ đợt món mới (mới).
- **Vào từ:** Tab Tủ đồ. **Đi tới:** → 3.2, → 3.3, → 1.6b, → 5.8.
- **Khoảnh khắc của vía:** Hộp đồ bỏ quên là tủ đồ: món nào lâu không ai nhận thì thuộc về bạn đồng hành.
- **Hình cần làm:** Có sẵn: ảnh mặc đồ đã render, băng tay trên Khăn từ 3.3 D. Không cần render mới.
- **Phụ thuộc:** 0.15.
- **Ghi chú:** Tắt tủ đồ chỉ là ẩn. Hết 6 món thường và 18 bản màu thì ngừng phát mảnh. Luật: 12-system-rules.md R4.10, R4.12, R4.13, R4.15, R9.15 (F3, F4, F49, F51).

#### 3.2 · Chi tiết món

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 6)
- **Mục đích:** Xem kỹ một món: chuyện của nó, cách lấy, bản màu.
- **Nội dung:** Bạn đồng hành mặc món đó ngay trên màn; Bậc và cách lấy; Tình trạng: đã có, đang gom, chưa có; Chuyện "Ai để quên?"; Hàng bản màu; Dòng "cùng chỗ cầm" cho Cốc và Tạ; Nút Đội / Đeo / Tháo.
- **Trạng thái và biến thể:** A đã có, chưa mặc; B đang mặc, món mốc; C đang gom; D chưa có, món huyền thoại (tuần liền); E Băng tay "Hội mình" (người vào sau nhận ở lần thắng kế tiếp); F bản màu đã có; G bản màu chưa có; H băng tay khi chưa có hội: nút chính "Lập hoặc vào hội" (mới).
- **Vào từ:** 3.1, 1.6a. **Đi tới:** → 3.1, → 3.3, → 2.9; nút lùi về màn vừa rời.
- **Khoảnh khắc của vía:** Bạn đồng hành kể chuyện món đồ bằng một câu.
- **Hình cần làm:** Có sẵn: ảnh mặc món trên ba dáng. Không cần render mới.
- **Phụ thuộc:** 3.1.
- **Ghi chú:** Bậc nói cách lấy, không phải xác suất. Mốc 12, 26 tuần chỉ tính chuỗi liền (Q20). Luật: 12-system-rules.md R9.14, R9.15 (F25, F51, F52, Q18).

#### 3.3 · Mặc thử

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 6)
- **Mục đích:** Thay đồ toàn màn hình theo từng vùng.
- **Nội dung:** Bạn đồng hành lớn ở giữa, đổi ngay khi chạm một món; Bốn ô: Đầu · Cổ và bụng · Cánh tay · Chân; Món chưa có mặc thử được, nhãn "Chưa có"; Nút "Mặc bộ này" hoặc "Mặc phần đã có".
- **Trạng thái và biến thể:** A ô Đầu; G bản màu; B mặc thử món chưa có: "Mặc phần đã có" trả lại món đã lưu của ô đang giữ món chưa có; C hai món khác chỗ gắn; D băng tay trên Khăn; E Bình đội mũ; F Găng đội mũ và đeo băng tay; X lùi khi bộ đồ đã đổi: "Bỏ bộ vừa thử?" (mới).
- **Vào từ:** 3.1, 3.2. **Đi tới:** → màn vừa rời.
- **Khoảnh khắc của vía:** Mỗi bạn đồng hành diễn món nhận diện với đồ mới.
- **Hình cần làm:** Có sẵn: các bộ đã render. Không cần render mới.
- **Phụ thuộc:** 3.1.
- **Ghi chú:** Mỗi chỗ gắn một món. Luật: F15, F25, F51.

#### 3.3a · Bộ phối sẵn

- **Ưu tiên / trạng thái:** v1.1 · Chưa thiết kế
- **Mục đích:** Lưu tối đa 3 bộ phối để đổi nhanh.
- **Nội dung:** 3 ô lưu; Nút "Lưu bộ đang mặc"; Chạm để mặc lại.
- **Trạng thái và biến thể:** Chưa lưu bộ nào; Đủ 3 bộ: ghi đè.
- **Vào từ:** 3.3. **Đi tới:** → 3.3.
- **Khoảnh khắc của vía:** Vía treo bộ đồ lên móc.
- **Hình cần làm:** Ảnh thu nhỏ của bộ: dùng lại avatar.
- **Phụ thuộc:** 3.3.

#### 3.4 · Bộ sưu tập và các bộ đồ

- **Ưu tiên / trạng thái:** v1.1 · Chưa thiết kế
- **Mục đích:** Thấy tiến độ sưu tập và các bộ theo chủ đề; đủ bộ thì có dáng ăn mừng riêng.
- **Nội dung:** Đã có X/Y món; Các bộ: món nào đã có, món nào còn thiếu; Dáng ăn mừng riêng của bộ đã đủ.
- **Trạng thái và biến thể:** Chưa đủ bộ nào; Vừa đủ một bộ: ăn mừng.
- **Vào từ:** 3.1. **Đi tới:** → 3.2.
- **Khoảnh khắc của vía:** Mặc đủ bộ thì vía có dáng ăn mừng riêng của bộ đó.
- **Hình cần làm:** Mỗi bộ: 1 dáng ăn mừng × 3 giống.
- **Phụ thuộc:** 3.1.
- **Ghi chú:** Cần danh mục Ba Vía chốt trước (D3).

#### 3.5 · Đồ theo mùa

- **Ưu tiên / trạng thái:** Về sau · Chưa thiết kế
- **Mục đích:** Món theo dịp (Tết, hè, Trung thu) mở trong 4 tuần và năm nào cũng quay lại.
- **Nội dung:** Món mùa trong danh sách 1 trong 3; Ghi "Quay lại vào dịp Tết" khi ngoài mùa.
- **Trạng thái và biến thể:** Trong mùa; Ngoài mùa; Nghỉ có phép trong mùa: giữ chỗ tới tuần quay lại.
- **Vào từ:** 1.6b, 3.1. **Đi tới:** → 3.2.
- **Khoảnh khắc của vía:** Hộp đồ bỏ quên có thêm đồ sau mỗi dịp lễ.
- **Hình cần làm:** Mỗi mùa 1–2 món × 3 giống.
- **Phụ thuộc:** 1.6b.
- **Ghi chú:** Không đồng hồ đếm ngược, không "chỉ còn 2 ngày".

### Luồng 4: Tiến độ

#### 4.1 · Tiến độ (tổng quan)

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 6)
- **Mục đích:** Một màn thấy mình đã đều đến đâu: chuỗi tuần, buổi giữ lời, kỷ lục, mốc tiếp theo.
- **Nội dung:** Con số chuỗi tuần liền; Ba ô: buổi giữ lời, kỷ lục đã lập, mốc tiếp theo (mốc gần nhất chưa có, có cả ba thì thành chuỗi dài nhất); Lịch 4 tuần (buổi tạ là viên nỉ, đi bộ là vòng rỗng); Lối vào 4.2, 4.5, 4.7 và tấm "Từng bài tập".
- **Trạng thái và biến thể:** A vừa mở; E cuộn xuống, kỷ lục mới nhất; B tuần đầu; C vừa lỡ một tuần (mốc tiếp theo là mốc chưa có); D đang nghỉ có phép; F có đi bộ, chưa có buổi tạ (mới); G tấm Từng bài tập: tên bài, mức tạ gần nhất, chạm sang 4.4 (mới); H đã có cả ba mốc (mới).
- **Vào từ:** 5.1 (mục Tiến độ). **Đi tới:** → 4.2, 4.4, 4.5, 4.7.
- **Khoảnh khắc của vía:** Bạn đồng hành sáng theo tuần này; chỉ đếm ngày chủ đến.
- **Hình cần làm:** Dùng dáng đứng có sẵn. Không cần render mới.
- **Phụ thuộc:** 1.6.
- **Ghi chú:** Tiến độ nằm trong tab Tôi (D5). Luật: 12-system-rules.md R2.12, R5.5, R11.7 (F39, F40, Q15).

#### 4.2 · Lịch sử buổi tập

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 5)
- **Mục đích:** Danh sách mọi buổi đã tập, chia theo tuần, mỗi tuần đủ mấy trên lời hứa.
- **Nội dung:** Số buổi tuần này to ở đầu; Dòng đếm bằng đúng số thẻ (buổi tạ, buổi giữ lời, đi bộ); Mỗi thẻ: ngày, tên buổi, phòng, số phút; Chip ngoại lệ nói luôn cách tính: "Dừng vì an toàn · có mảnh" (báo đau từ mức 3, nhói, tê, lan, app bảo dừng, hoặc qua 6.1), "Tự dừng · không mảnh" (kể cả chỉ báo hơi ê 1–2), "Tập thêm · không tính", "Tập thêm · giờ máy lùi", "Rút gọn · có mảnh", "Đi bộ"; Thẻ tuần trung tính cho tuần đặc biệt.
- **Trạng thái và biến thể:** A vừa mở; B tuần có buổi mệt, buổi báo đau, buổi rút gọn; C tuần nghỉ có phép và buổi đi bộ (thẻ đi bộ mở 4.3 L); E tuần lỡ; F vừa xoá buổi, dải Hoàn tác; D trống; G tuần Nghỉ ốm, tuần làm quen, tuần đứng yên sau khôi phục (mới).
- **Vào từ:** 4.1. **Đi tới:** → 4.3.
- **Khoảnh khắc của vía:** Không có bạn đồng hành (màn dữ liệu).
- **Hình cần làm:** Không cần hình mới.
- **Phụ thuộc:** 4.1.
- **Ghi chú:** Mỗi ngày tính tối đa 1 buổi tạ. Luật: 12-system-rules.md R1.5, R2.2–R2.6, R5.2, R6.8, R7.1 (F39, Q1).

#### 4.3 · Chi tiết một buổi

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 5)
- **Mục đích:** Xem lại, sửa hoặc xoá một buổi: từng bài, từng set, buổi được tính thế nào.
- **Nội dung:** Đầu màn: tên, ngày, phòng, số phút, chip "Trước buổi" và "Sau buổi" (chạm để sửa câu trả lời 1.5), dòng "tính gì"; Mỗi bài một thẻ, set là viên số lần; Sửa ở góc trên: chạm set để chỉnh, thêm và xoá set, "Lưu thay đổi"; Dòng "Sửa số không tạo kỷ lục hay quà mới."; Xoá là dòng chữ cuối danh sách.
- **Trạng thái và biến thể:** A buổi thường; B buổi có kỷ lục; C buổi rút gọn; D, G buổi báo đau rồi dừng: tính 1 buổi, có 1 mảnh khi buổi có một trong bốn cửa của dừng vì an toàn (báo đau từ mức 3, nhói, tê, lan, app bảo dừng bài hay vùng, hoặc qua 6.1), chỉ báo hơi ê 1–2 không tăng rồi dừng thì không có mảnh; E, H, I đang sửa; K huỷ khi đang có thay đổi; F, J xác nhận xoá: thêm "Huy hiệu và quà đã nhận vẫn giữ." và "Lấy lại trong 30 ngày ở Cài đặt › Buổi đã xoá."; L buổi đi bộ (mới); M hỏi lại khi số nhảy quá 2 nấc (mới).
- **Vào từ:** 4.2; 1.1 D. **Đi tới:** → 4.4, → 4.2, → 5.8a.
- **Khoảnh khắc của vía:** Không có bạn đồng hành.
- **Hình cần làm:** Không cần hình mới.
- **Phụ thuộc:** 4.2.
- **Ghi chú:** Sửa buổi cũ thì gợi ý tạ được tính lại. Xoá là xoá mềm. Luật: 12-system-rules.md R2.5, R2.6, R11.3, R12.3, R12.4, R12.7, R16.3, R16.5, R16.6 (F10, F12, F39, F44, Q15).

#### 4.4 · Chi tiết bài tập

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 2)
- **Mục đích:** Theo dõi tiến bộ của một bài: biểu đồ, kỷ lục, lần tới app gợi ý gì.
- **Nội dung:** Hình kiểu động tác; Một biểu đồ đường (tạ tốt nhất mỗi buổi, plank theo giây); Ba ô kỷ lục: tạ nặng nhất, nhiều lần nhất ở mức đó, sức nâng 1 lần ước tính (ẩn ở chế độ nhẹ); Lần tới và vì sao; Ghi chú ghim; Các lần gần đây; Nút hướng dẫn.
- **Trạng thái và biến thể:** A vừa mở; B cuộn xuống; C mới tập 1 lần: "Hai lần đầu là dò mức. Kỷ lục tính từ lần thứ ba."; D bài không tạ ("3 tuần chưa giữ lâu hơn" chỉ là mô tả, không gọi là chững); E, F đang hạ một nấc vì đau (không gọi là chững); G chế độ nhẹ: không có ô sức nâng 1 lần (mới); H chững thật: giữ thêm 2 buổi rồi đổi số lần, Giảm mỡ thì giữ tạ là đạt (mới).
- **Vào từ:** 4.1 (tấm Từng bài tập), 4.3, 1.4a. **Đi tới:** → 1.4a.
- **Khoảnh khắc của vía:** Bóng trong gương nhỏ ở đầu màn làm hình đại diện bài.
- **Hình cần làm:** Dùng lại hình kiểu động tác của 1.3. Không cần render mới.
- **Phụ thuộc:** 4.3.
- **Ghi chú:** Một biểu đồ, không có điểm sức mạnh tổng hợp. Chững: ít nhất 4 lần tập tính được liên tiếp không tăng và qua ít nhất 3 tuần có tập (chờ người rà chuyên môn). Luật: 12-system-rules.md R11.1, R11.5, R17.21, R17.31, R17.32, R17.42, R17.43, R17.46.

#### 4.5 · Cân nặng

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 7)
- **Mục đích:** Ghi và xem cân nặng theo thời gian, riêng tư.
- **Nội dung:** Dòng "chỉ mình chủ thấy, không vào hội, không gắn với quà"; Một biểu đồ màu trung tính, không mũi tên, không màu tốt xấu; Số cân ở 0.5 là lần ghi đầu; Nút "Ghi cân hôm nay"; Mỗi ngày một số.
- **Trạng thái và biến thể:** A có nhiều lần ghi; B ghi cân hôm nay (ghi lần hai trong ngày thì thay số hôm nay); E sửa hoặc xoá một lần ghi; C chưa có số nào; F lần ghi đầu; D mới 1 lần ghi.
- **Vào từ:** 4.1; 5.2. **Đi tới:** → màn vừa rời.
- **Khoảnh khắc của vía:** Không có bạn đồng hành bình phẩm cân nặng.
- **Hình cần làm:** Không cần hình mới.
- **Phụ thuộc:** 4.1.
- **Ghi chú:** Cân nặng không bao giờ lên hội hay Google. Người mang bầu không có gì kiểu theo dõi giảm cân. Luật: 12-system-rules.md R11.9, R17.13 (F48).

#### 4.6 · Tổng kết tuần

- **Ưu tiên / trạng thái:** v1.1 · Chưa thiết kế
- **Mục đích:** Đầu tuần mới, tóm tắt tuần vừa qua và lời hứa tuần này.
- **Nội dung:** Tuần trước: đạt mấy/mấy buổi, kỷ lục, mảnh đã gom; Tổ: cả tổ đủ hay chưa; Tuần này: khung buổi, lời hứa N.
- **Trạng thái và biến thể:** Tuần đạt; Tuần hụt: không trách, chỉ nói phần đã gom vẫn còn đó; Tuần nghỉ có phép.
- **Vào từ:** 1.1 vào thứ Hai. **Đi tới:** → 1.1.
- **Khoảnh khắc của vía:** Vía lật trang sổ.
- **Hình cần làm:** Cần mới: 1 dáng "lật sổ" (3 render).
- **Phụ thuộc:** 4.1.

#### 4.7 · Huy hiệu

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 6)
- **Mục đích:** Các mốc thật đã chạm và sắp chạm.
- **Nội dung:** Lưới huy hiệu nỉ: 4/12/26 tuần liền, 10/50/100 buổi giữ lời, 10 tuần giữ lời (không cần liền), kỷ lục đầu tiên; Đã có: ngày; chưa có: mờ, khoá ở góc, còn bao nhiêu.
- **Trạng thái và biến thể:** A vừa mở; C có huy hiệu mới; D chạm huy hiệu đã có; E chạm huy hiệu chưa có (thước "20/50 buổi giữ lời"); B chưa có huy hiệu nào; F cuộn xuống; sau tuần lỡ: huy hiệu đã có vẫn giữ, "sắp chạm" là mốc chưa có gần nhất.
- **Vào từ:** 4.1, 1.6c. **Đi tới:** → 4.1.
- **Khoảnh khắc của vía:** Huy hiệu là hình nỉ.
- **Hình cần làm:** Bộ huy hiệu nỉ đã có ở 1.6c. Không cần render mới.
- **Phụ thuộc:** 1.6c.
- **Ghi chú:** Huy hiệu số buổi chỉ đếm buổi giữ lời (tối đa N mỗi tuần). Không bao giờ thu hồi. Luật: 12-system-rules.md R5.5, R11.6–R11.8 (Q15, Q19, Q20).

#### 4.8 · Số set theo nhóm cơ

- **Ưu tiên / trạng thái:** v1.1 · Chưa thiết kế
- **Mục đích:** Xem tuần này mỗi nhóm cơ được tập bao nhiêu set so với khoảng nên có.
- **Nội dung:** Thanh ngang cho từng nhóm cơ: sàn, mục tiêu, trần; Tuần này so với tuần trước.
- **Trạng thái và biến thể:** Nhóm cơ dưới sàn; Đủ.
- **Vào từ:** 4.1. **Đi tới:** → 4.1.
- **Khoảnh khắc của vía:** Không có vía.
- **Hình cần làm:** Không cần hình mới.
- **Phụ thuộc:** 4.1.
- **Ghi chú:** Bộ máy vẫn đếm volume từ MVP; chỉ màn hiển thị là để sau.

#### 4.9 · Thư viện bài tập

- **Ưu tiên / trạng thái:** v1.1 · Chưa thiết kế
- **Mục đích:** Duyệt 90 bài theo kiểu chuyển động và dụng cụ, ngoài giờ tập.
- **Nội dung:** Lọc theo kiểu chuyển động (15 kiểu) và theo phòng tập; Mỗi bài: ảnh bóng trong gương, tên, dụng cụ.
- **Trạng thái và biến thể:** Lọc theo phòng đang chọn; Tìm theo tên.
- **Vào từ:** 5.1. **Đi tới:** → 1.4a, → 4.4.
- **Khoảnh khắc của vía:** Bóng trong gương cho từng bài.
- **Hình cần làm:** Cần ảnh đại diện cho cả 90 bài nếu không dùng chung theo kiểu chuyển động.
- **Phụ thuộc:** 1.4a.

### Luồng 5: Tôi và cài đặt

#### 5.1 · Tôi

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 1, 3, 5, 7)
- **Mục đích:** Trang cá nhân: bạn đồng hành của mình, tiến độ, và mọi cài đặt.
- **Nội dung:** Bạn đồng hành đang mặc đồ và tên chủ, chip chuỗi tuần; Thẻ Tiến độ (buổi giữ lời, tuần này); Của chủ: Hồ sơ, Lịch tập ("3 buổi · từ 30/11: 4 buổi" khi đang chờ áp dụng), Phép nghỉ ("Đang nghỉ · xem" khi đang nghỉ), Phòng tập, Bạn đồng hành, Sức khoẻ (chế độ nhẹ hoặc chờ bác sĩ nói một lần ở đây); Giữ dữ liệu: Sao lưu, Nối Google; Ứng dụng: Cài đặt, Giới thiệu; Thẻ "Cài app" khi chưa cài.
- **Trạng thái và biến thể:** A vừa mở (lịch chờ áp dụng, phép); B cuộn xuống: Sao lưu, Nối Google (sang 5.6b); C, H chưa sao lưu lần nào; D chưa cài app: thẻ dẫn qua Sao lưu, Cài, Khôi phục (0.2 H); E chế độ nhẹ (từ câu trả lời sức khoẻ); I chờ hỏi bác sĩ: dòng Sức khoẻ theo lý do còn lại ("Đang chờ hỏi bác sĩ · đi bộ nhẹ", "Đang chờ mốc khám hậu sản · đi bộ nhẹ"…), lời mời xin phép lúc chỉ đi bộ sửa ở Đợt 3 (đã dựng, lần 5); F, G Bình, Găng (chú thích: đổi bạn đồng hành giữ nguyên màu).
- **Vào từ:** Tab Tôi. **Đi tới:** → 4.1, 5.2–5.10, 5.6b, 6.3, 0.2.
- **Khoảnh khắc của vía:** Quả cầu tab Tôi là mặt bạn đồng hành của chính chủ.
- **Hình cần làm:** Có sẵn: mặt Khăn, Bình, Găng cỡ biểu tượng, ảnh mặc đồ của 3.1. Không cần render mới.
- **Phụ thuộc:** 0.15.
- **Ghi chú:** Đổi lời hứa có hiệu lực từ Thứ Hai tuần sau. Luật: 12-system-rules.md R3.3, R6.1, R6.4, R13.8, R14.4, R17.8, R17.22 (F5, F37, F56, Q12).

#### 5.2 · Sửa hồ sơ

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 2, 7)
- **Mục đích:** Đổi tên, giới tính, tuổi, mục tiêu, trình độ; mỗi câu một tấm, chọn xong là lưu.
- **Nội dung:** Bản tóm tắt câu trả lời của 0.5 và 0.6, chạm một dòng mở một câu hỏi; Tên tối đa 16 ký tự, không trùng ai trong hội; Tuổi từ 18; Cân nặng chỉ ghi ở 4.5 ("Chưa ghi · ghi ở Cân nặng" khi chưa có số); Đổi mục tiêu có bảng so với cách đang tập, mục tiêu bị khoá thì mờ và nói lý do; Đổi trình độ hai bước, nói rõ ảnh hưởng tới giai đoạn học kỹ thuật.
- **Trạng thái và biến thể:** A vừa mở; B đổi mục tiêu (thẻ bị khoá ở chế độ nhẹ hoặc khi mang bầu); C vừa chọn xong; D, E đổi trình độ: sang Đã tập thì hỏi lại câu "Lần gần nhất chủ tập đều là khi nào?" của 0.6, nghỉ dưới 2 năm thì ra khỏi giai đoạn học kỹ thuật và mỗi bài chính được hỏi mức đang nâng, nghỉ hơn 2 năm thì ở lại, sang Mới tập thì đếm lại từ đầu; F giới tính; G sửa tên; H tuổi (từ 65 thì có dòng bắt đầu chậm hơn); I lỗi tên quá dài hoặc trùng trong hội (mới).
- **Vào từ:** 5.1. **Đi tới:** → 5.1; → 4.5.
- **Khoảnh khắc của vía:** Bạn đồng hành cầm sổ ghi lại.
- **Hình cần làm:** Dùng lại dáng cầm sổ. Không cần render mới.
- **Phụ thuộc:** 5.1, 0.6.
- **Ghi chú:** Luật: 12-system-rules.md R3.4, R8.4, R17.4, R17.13, R17.16, R17.20, R17.39, R17.41 (F38, F48).

#### 5.3 · Sửa lịch tập

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 3)
- **Mục đích:** Đổi lời hứa N (1–6) và số phút mặc định, có hiệu lực từ Thứ Hai tuần sau.
- **Nội dung:** Cảnh bàn và viên nỉ của 0.7, bộ cộng trừ, các mức phút; Hai hàng tuần: Tuần này (lời hứa cũ) và Từ Thứ Hai (khung mới); Thẻ hệ quả: món bắt đầu từ Thứ Hai cần N mảnh mới, món đang gom giữ mảnh, khi giảm thì số mảnh còn thiếu không vượt N mới, tối đa 1 món mỗi tuần; Nút "Lưu"; Sau khi lưu có "Huỷ thay đổi".
- **Trạng thái và biến thể:** A vừa mở; B tăng lên 4: "Món bắt đầu từ Thứ Hai 30/11: mỗi món 4 mảnh. Chìa khoá đang gom vẫn cần 3."; C giảm xuống 2: nói đúng số mảnh còn thiếu, không nói "không mất gì"; D chỉ đổi số phút; E người mới bấm lên 5: gợi ý 4 buổi tạ; F đã lưu, chờ áp dụng, "Huỷ thay đổi" (mới); G lùi khi chưa lưu: hỏi lại (mới); H 1 buổi: toàn thân 3 bài, mỗi món 1 mảnh (mới); L chế độ nhẹ, tăng quá 3: hỏi một lần (mới).
- **Vào từ:** 5.1, 6.7. **Đi tới:** → 5.1.
- **Khoảnh khắc của vía:** Bạn đồng hành xếp lại các viên nỉ đánh dấu buổi.
- **Hình cần làm:** Dùng lại cảnh bàn và viên nỉ của 0.7. Không cần render mới.
- **Phụ thuộc:** 5.1, 0.7.
- **Ghi chú:** Mảnh lưu bằng số. Lưu nhiều lần trước Thứ Hai thì lần cuối thắng. 5.1 ghi "3 buổi · từ 30/11: 4 buổi". Luật: 12-system-rules.md R3.1, R3.3, R3.4, R4.4, R4.6–R4.8, R17.18 (F1, F25, F37, Q9, Q17).

#### 5.4 · Phòng tập của tôi

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 7)
- **Mục đích:** Quản lý nhiều hồ sơ phòng tập và đồ chủ mang theo.
- **Nội dung:** Mỗi phòng một thẻ: biểu tượng mẫu phòng, số món dụng cụ, số bài làm được, lần tập gần nhất; Nhãn "Lần trước"; Dòng "Đồ chủ mang theo · dây kháng lực" mở 0.13; Nút "Thêm phòng" dùng lại luồng 0.10–0.12.
- **Trạng thái và biến thể:** A hai phòng; B chỉ có một phòng; C vừa xoá phòng, thanh Hoàn tác.
- **Vào từ:** 5.1, 1.2 (phòng khác). **Đi tới:** → 5.4a, → 0.10, → 0.13.
- **Khoảnh khắc của vía:** Bạn đồng hành đứng cạnh cửa phòng tập.
- **Hình cần làm:** Dùng lại ảnh và biểu tượng của 0.10. Không cần render mới.
- **Phụ thuộc:** 5.1, 0.10.
- **Ghi chú:** Các hồ sơ phòng không ghi đè nhau. Không lấy hay chia sẻ phòng với hội ở bản đầu (D7). Luật: F27.

#### 5.4a · Chi tiết phòng tập

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, chỉ sửa spec (bản mẫu giữ nguyên)
- **Mục đích:** Sửa dụng cụ và bước tạ của một phòng.
- **Nội dung:** Tên phòng; Số bài làm được ở phòng này; Dụng cụ là năm nhóm gập mở của 0.11; Bước tạ là câu trả lời của 0.12; Sửa là lưu luôn; Xoá phòng là dòng chữ cuối trang.
- **Trạng thái và biến thể:** A vừa mở; B vừa bỏ tích thanh đòn; C, D phòng chung cư; E xoá phòng; F chỉ còn một phòng: không có nút xoá; G xoá phòng Lần trước.
- **Vào từ:** 5.4. **Đi tới:** → 5.4.
- **Khoảnh khắc của vía:** Không có bạn đồng hành riêng.
- **Hình cần làm:** Dùng lại biểu tượng dụng cụ của 0.11. Không cần render mới.
- **Phụ thuộc:** 5.4, 0.11, 0.12.
- **Ghi chú:** Bản đầu không chia sẻ phòng cho hội và không lấy phòng từ hội (D7). Luật: 12-system-rules.md R16.10.

#### 5.5 · Bạn đồng hành của tôi

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 6)
- **Mục đích:** Đổi tên, màu và bạn đồng hành.
- **Nội dung:** Hình mặc đúng các món đang mặc, đúng màu; Tên (tấm trượt), màu (chạm là lưu), loại bạn đồng hành; Đổi bạn đồng hành có xác nhận: đếm đủ món, bản màu và băng tay đều vừa, chuỗi, mảnh, huy hiệu, phép đi theo chủ, màu giữ nguyên, tên tự đặt giữ nguyên.
- **Trạng thái và biến thể:** A vừa mở; B đổi tên; C vừa đổi tên; D đổi màu; E chọn bạn khác; F xác nhận (đếm đủ món, bản màu, băng tay. Tên tự đặt được giữ, chỉ tên gợi ý đổi); G đã đổi.
- **Vào từ:** 5.1. **Đi tới:** → 5.1.
- **Khoảnh khắc của vía:** Bạn đồng hành soi gương ngắm màu mới.
- **Hình cần làm:** Dùng lại ảnh của 0.3, 0.4 và ảnh mặc đồ. Không cần render mới.
- **Phụ thuộc:** 5.1, 0.4.
- **Ghi chú:** Cho đổi, có xác nhận (D6). Luật: 12-system-rules.md R4.17 (F31, F53).

#### 5.6 · Sao lưu

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 5)
- **Mục đích:** Xuất toàn bộ dữ liệu ra file, vì iOS có thể tự xoá dữ liệu của web app.
- **Nội dung:** Lần sao lưu gần nhất ("Đã tạo file lúc …"); Một dòng vì sao; Thẻ "Trong file sao lưu": buổi tập, cân nặng, tủ đồ, hồ sơ, phòng tập, sức khoẻ và nhật ký đau, sổ tóm tắt; Dòng "File có cả phần sức khoẻ, chủ cất ở chỗ riêng."; Nhịp nhắc 2 tuần hoặc 1 tháng; Dòng "Nối Google" sang 5.6b; Đường chép bản sao lưu khi trình duyệt không cho tạo file.
- **Trạng thái và biến thể:** A vừa mở; B chưa sao lưu lần nào; C vừa tạo file: "Đã tạo file lúc 18:42."; D trình duyệt không cho tạo file; F vừa chép bản sao lưu; G đóng bảng chia sẻ mà chưa cất: "File chưa được cất", nút "Chia sẻ lại" (mới); khung "Đã cất xong" đã bỏ vì app không biết chắc.
- **Vào từ:** 5.1, 6.11. **Đi tới:** → 5.6a, → 5.6b, → 5.1.
- **Khoảnh khắc của vía:** Bạn đồng hành trong hộp đồ bỏ quên.
- **Hình cần làm:** Có sẵn: kh_box, k1_sleepbox, k3_box. Không cần render mới.
- **Phụ thuộc:** 5.1.
- **Ghi chú:** Chưa sao lưu lần nào thì nhắc lần đầu sau buổi thứ 3, đếm cả đi bộ. Luật: 12-system-rules.md R13.2, R13.9 (F36, F55).

#### 5.6a · Khôi phục từ file

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 5)
- **Mục đích:** Nhập file sao lưu (hoặc bản đã chép) trên máy mới hoặc sau khi mất dữ liệu.
- **Nội dung:** Chọn file hoặc dán bản đã chép; Xem trước: tên, bạn đồng hành, số buổi, ngày sao lưu, chuỗi tuần sẽ có sau khi khôi phục; Máy đang có dữ liệu: Gộp (mặc định) hoặc Thay toàn bộ; Câu hỏi một lần khi hai bên khác nhau ở phần lựa chọn; Nút "Khôi phục" đi qua khung kết quả.
- **Trạng thái và biến thể:** A vừa mở; B file hợp lệ, máy trống (chuỗi là số sau khi khôi phục); C máy đang có dữ liệu; D chọn Thay toàn bộ; E file hỏng; F xong, chưa nối Google: vào lại hội là thành viên mới, bản cũ thành Đang vắng, người lập hội gỡ bản cũ với lý do "Đã có bản mới" thì chủ lấy lại tên cũ; G xong, đã nối Google; H đã gộp: buổi trùng là buổi cùng mã, tuần trong sổ tóm tắt giữ nguyên; K, I, L đường dán; J Bình; M hỏi giữ bên nào cho bạn đồng hành, lịch tập (mới); N máy có dấu "đã tự xoá": quãng sau ngày sao lưu tính như thường, thiếu buổi là hụt (mới).
- **Vào từ:** 6.10, 5.6. **Đi tới:** → 1.1; nút lùi về màn đã mở.
- **Khoảnh khắc của vía:** "Hú vía! Tưởng mất." Bạn đồng hành chui ra từ hộp mới.
- **Hình cần làm:** Có sẵn: ảnh khôi phục xong của Khăn, Bình (nháp). Không cần render mới.
- **Phụ thuộc:** 5.6.
- **Ghi chú:** Chỉ mở được sau khi đã cài. Quãng sau ngày sao lưu đứng yên, không bao giờ tính hụt, trừ khi máy có dấu "đã tự xoá" (R13.11). Sức khoẻ lấy bên thận trọng hơn. Luật: 12-system-rules.md R13.2–R13.7, R13.11, R14.4, R16.4 (F9, F41, F56, Q5).

#### 5.6b · Nối Google

- **Ưu tiên / trạng thái:** MVP · Chưa thiết kế (mới 2026-12-06, Đợt 5 của ux-review/SCREEN-CHANGES.md)
- **Mục đích:** Giữ danh tính, chỗ trong hội và sổ tóm tắt khi máy mất dữ liệu; nối, gỡ nối, gộp hồ sơ, và xử lý khi tài khoản đăng nhập ở máy khác.
- **Nội dung:** Trang con của Tôi; Thẻ "Google giữ: tên, bạn đồng hành, chỗ trong hội, sổ tóm tắt (chuỗi tuần, phép, mốc, món đã có)"; Thẻ "Không bao giờ lên Google: nhật ký tập chi tiết, cân nặng, câu trả lời sức khoẻ, nhật ký đau"; Nút chính "Nối với Google"; Đã nối thì hiện tài khoản ẩn bớt, giờ đồng bộ, nút "Gỡ nối" cuối trang.
- **Trạng thái và biến thể:** A chưa nối; B đang nối; C nối xong; D huỷ ở cửa sổ Google; E lỗi; F tài khoản đã có hồ sơ khác: dùng hồ sơ trên Google và gộp, hoặc dùng tài khoản khác; G gộp: hỏi một câu giữ bạn đồng hành và lịch tập bên nào, nhật ký hợp lại, sức khoẻ lấy bên thận trọng hơn; H máy này đã nhường cho máy khác: màn chặn, máy này chỉ xem được, nút "Dùng máy này"; I gỡ nối: xác nhận, nút chính "Giữ nối"; J khôi phục chỉ bằng Google: lấy lại tên, chỗ trong hội, chuỗi, món, gợi ý tạ bắt đầu lại.
- **Vào từ:** 5.1, 5.6, 6.10 ("Nối lại Google"); khung H tự hiện lúc mở app. **Đi tới:** → màn đã mở nó; khung J → 1.1.
- **Khoảnh khắc của vía:** Bạn đồng hành đứng cạnh hộp đồ bỏ quên.
- **Hình cần làm:** Mặt Khăn trong thẻ Google lấy từ 6.10, hộp lấy từ 5.6a. Không cần render mới.
- **Phụ thuộc:** 5.1, 6.10.
- **Ghi chú:** Một tài khoản Google chỉ có một máy đang dùng. Khôi phục chỉ bằng Google thì gợi ý tạ bắt đầu lại theo cách của người đã tập. Phần iOS chờ phép thử B0. Luật: 12-system-rules.md R8.12, R13.1–R13.4, R13.7, R13.8, R14.4, R16.4 (D1, Q5).

#### 5.7 · Sức khoẻ và vùng đau

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 1)
- **Mục đích:** Xem và sửa câu trả lời sàng lọc, chế độ đang chạy, chỗ hay đau, nhật ký đau; xác nhận đã hỏi bác sĩ.
- **Nội dung:** Câu trả lời sức khoẻ: 8 câu, ngày trả lời, "Khăn hỏi lại sau 12 tháng", "Trả lời lại" sang 0.8, "Sức khoẻ có gì thay đổi?"; Chế độ: thường, chế độ nhẹ, chờ bác sĩ, mang bầu, kèm nút theo luật ra (xác nhận bác sĩ, hoặc tắt nếu tự chọn); Chỗ hay đau (Sửa sang 0.9); Nhật ký đau; Vùng đang theo dõi, đếm theo ngày có check-in; Bài đang khoá và nút "Hết đau rồi".
- **Trạng thái và biến thể:** A vừa mở; B không có gì; C đang theo dõi một vùng ("6 ngày tập"); D đau quá 14 ngày tập: khuyên đi khám; E chế độ nhẹ do câu trả lời: chỉ ra bằng "Tôi đã hỏi bác sĩ, được tập bình thường"; F xem 8 câu; G tắt chế độ nhẹ (chỉ người tự chọn, thẻ ghi "Chủ tự bật"); H bài đang khoá sau đau 7–10 hay nhói: "Hết đau rồi" mở lại ở khoảng một nửa mức cũ (mới); I chờ bác sĩ: nút "Tôi đã hỏi bác sĩ, được tập" (0.8a D), hoặc "Đã đi khám" sau 6.1 nhóm gọi 115, nhóm hai, từ tuần chỉ đi bộ liền thứ ba có câu "Chủ đã đi khám chưa?" và vẫn giữ liên kết nhỏ "Tôi đã hỏi bác sĩ, được tập" (mới); J đang mang bầu: không có nút tắt, nút "Tôi đã sinh em bé" và lựa chọn trung tính "Tôi không còn mang bầu" (mới); K "Tôi không còn mang bầu": không hỏi lý do, cảm ơn một câu rồi làm lại 0.8, ra đỏ thì chỉ đi bộ, ra vàng hoặc xanh thì ở chế độ nhẹ, ra theo xác nhận bác sĩ (mới); IB mang bầu chờ bác sĩ sản: nút "Bác sĩ đã đồng ý cho tôi tập" sang 0.8a DB (đã dựng, lần 5); IQ sau sinh thường trước tuần 6: "Còn 2 tuần nữa tới mốc khám hậu sản.", nút xác nhận chưa bấm được (đã dựng, lần 5); IP sau sinh thường từ tuần 6: nút "Tôi đã khám hậu sản, được tập" bấm được lúc nào cũng được (đã dựng, lần 5); IC sinh mổ, bác sĩ chưa cho tập: "Tuần 3 sau sinh", nút "Bác sĩ đã cho tập" sang 0.8a DC (đã dựng, lần 5); JP sau sinh, chế độ nhẹ tới ít nhất tuần 12: không có nút tắt hay lối sang bài thường trước mốc (đã dựng, lần 5); IO mang bầu sau nhóm sản khoa của 6.1: nút "Bác sĩ sản cho tập lại" sang 6.1 PR, không có "Cho tập bình thường" (đã dựng, lần 5).
- **Vào từ:** 5.1; 1.2c; 6.4 G. **Đi tới:** → 0.8, 0.8a C, D, DB, DS, DC, DP, 0.9, 6.2, 6.1 H, PR.
- **Khoảnh khắc của vía:** Bạn đồng hành nghiêm túc, chăm chú.
- **Hình cần làm:** Dùng lại dáng nghiêm túc của 0.8 và hình trong gương của 0.9. Không cần render mới.
- **Phụ thuộc:** 5.1, 0.8, 0.9.
- **Ghi chú:** Dữ liệu này không bao giờ lên hội hay Google. Chữ chờ D16. Luật: 12-system-rules.md R17.5, R17.10, R17.11, R17.13, R17.15, R17.17, R17.23, R17.24, R17.30, R17.31, R17.35, R17.45.

#### 5.8 · Cài đặt

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 2, 5, 6)
- **Mục đích:** Các tuỳ chọn chung của app.
- **Nội dung:** Âm thanh và rung khi hết giờ nghỉ; Giữ màn hình sáng khi tập; Thời gian nghỉ (chế độ nhẹ chỉ 2–3 phút); Tập ở chế độ nhẹ (công tắc cho người tự chọn); Tủ đồ (chỉ ẩn); Buổi đã xoá (n) sang 5.8a; Xoá dữ liệu của tôi sang 5.8b (cuối trang, chữ hổ phách); Đơn vị: chỉ kg.
- **Trạng thái và biến thể:** A vừa mở; B tủ đồ tắt: "Chỉ ẩn: mảnh, món, mốc vẫn tích. Bật lại là thấy đủ."; C máy không có rung hay giữ màn hình sáng; D tắt âm thanh; E chọn thời gian nghỉ; F dòng chế độ nhẹ: người vào do câu trả lời sức khoẻ thấy "xem ở Sức khoẻ" (mới).
- **Vào từ:** 5.1; 3.1 F. **Đi tới:** → 5.1, → 5.8a, → 5.8b, → 5.7.
- **Khoảnh khắc của vía:** Không có bạn đồng hành.
- **Hình cần làm:** Không cần hình mới.
- **Phụ thuộc:** 5.1.
- **Ghi chú:** Công tắc lưu luôn. Luật: 12-system-rules.md R4.15, R12.3, R13.11, R17.17, R17.19 (F10, Q4, Q15).

#### 5.8a · Buổi đã xoá

- **Ưu tiên / trạng thái:** MVP · Chưa thiết kế (mới 2026-12-06, Đợt 5 của ux-review/SCREEN-CHANGES.md)
- **Mục đích:** Lấy lại buổi đã xoá mềm trong 30 ngày, nói rõ cái gì được tính lại.
- **Nội dung:** Trang con kiểu 4.2, không có bạn đồng hành; Dòng đầu "Buổi đã xoá được giữ 30 ngày."; Mỗi buổi một thẻ: ngày, tên buổi, phòng, còn mấy ngày để lấy lại; Nút "Lấy lại" trên mỗi thẻ.
- **Trạng thái và biến thể:** A có buổi đã xoá; B xác nhận lấy lại: tuần và chuỗi tính lại, chỉ trả đúng số mảnh đã bớt lúc xoá, kết quả của hội không đổi; C vừa lấy lại: toast, thẻ rời khỏi danh sách; D trống (mẫu 6.13 cỡ nhỏ); E buổi đi bộ: chuỗi không đổi.
- **Vào từ:** 5.8 ("Buổi đã xoá (n)"); liên kết trong tấm xoá của 4.3 và 6.12. **Đi tới:** → 5.8.
- **Khoảnh khắc của vía:** Không có bạn đồng hành (màn dữ liệu).
- **Hình cần làm:** Không cần hình mới.
- **Phụ thuộc:** 5.8, 4.3.
- **Ghi chú:** Huy hiệu và quà đã nhận không đổi khi xoá hay lấy lại. Luật: 12-system-rules.md R9.11, R12.3–R12.5 (F10).

#### 5.8b · Xoá dữ liệu của tôi

- **Ưu tiên / trạng thái:** MVP · Chưa thiết kế (mới 2026-12-06, Đợt 5 của ux-review/SCREEN-CHANGES.md)
- **Mục đích:** Hai mức xoá dữ liệu của chính chủ, đều có xác nhận.
- **Nội dung:** Trang con, không có bạn đồng hành; Thẻ "Chỉ xoá trên máy này"; Thẻ "Xoá hết: máy này, hội và Google"; Liên kết "Sao lưu trước đã"; Xác nhận theo mẫu hành động xoá: nút chính an toàn "Giữ lại", nút viền chữ hổ phách để xoá; Mức 2 cần tích "Tôi hiểu là không lấy lại được".
- **Trạng thái và biến thể:** A chọn mức; B xác nhận mức 1 (chưa sao lưu, chưa nối Google thì nói rõ không lấy lại được, app để lại dấu "đã tự xoá" nên khôi phục từ file cũ sau này thì quãng trống tính như thường); C xác nhận mức 2: rời hội (hội giữ dòng "Một thành viên đã rời" tới hết tuần), xoá bài và bình luận, xoá sổ trên Google, người lập hội thì quyền chuyển cho người vào sớm nhất còn hoạt động; D mất mạng ở mức 2: cần mạng, mức 1 vẫn làm được; E đang xoá; F xong: về 6.16 rồi 0.1.
- **Vào từ:** 5.8. **Đi tới:** → 5.8 (huỷ); → 6.16, 0.1 (đã xoá).
- **Khoảnh khắc của vía:** Không có bạn đồng hành.
- **Hình cần làm:** Không cần hình mới.
- **Phụ thuộc:** 5.8, 5.6.
- **Ghi chú:** Không dùng màu đỏ (đỏ chỉ để gọi cấp cứu ở 6.1). Ra khỏi hội giữa tuần vẫn được tính tới hết tuần. Luật: 12-system-rules.md R8.11, R8.15, R10.7, R13.1, R13.3, R13.11 (Q4).

#### 5.9 · Thông báo

- **Ưu tiên / trạng thái:** v1.1 · Chưa thiết kế
- **Mục đích:** Chọn loại thông báo muốn nhận.
- **Nội dung:** Được cho vía; Tổ đủ buổi; Nhắc sao lưu.
- **Trạng thái và biến thể:** Chưa cấp quyền → 0.16; iOS chưa cài lên màn hình chính.
- **Vào từ:** 5.1. **Đi tới:** → 0.16.
- **Khoảnh khắc của vía:** Không có vía.
- **Hình cần làm:** Không cần hình mới.
- **Phụ thuộc:** 0.16.
- **Ghi chú:** Không có loại thông báo nào nhắc ngày nghỉ hay món đồ đang dở.

#### 5.10 · Giới thiệu và lưu ý y tế

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 7)
- **Mục đích:** Thông tin app, lưu ý y tế, nguồn của các luật tập, dữ liệu nằm ở đâu.
- **Nội dung:** Ba bạn đồng hành, tên app, khẩu hiệu; Lưu ý: app không thay bác sĩ, câu 115; Nguồn chính của luật tập, và "Câu hỏi sức khoẻ do Tạ Nhỏ soạn, dựa theo PAR-Q+ và hướng dẫn sàng lọc ACSM."; Thẻ dữ liệu: hội thấy gì, Google giữ danh tính và sổ tóm tắt, nhật ký chi tiết, cân nặng, sức khoẻ không bao giờ lên hội hay Google; Đọc lại chuyện; Phiên bản.
- **Trạng thái và biến thể:** A vừa mở; B cuộn xuống: nguồn, dữ liệu, đọc lại chuyện, phiên bản; C nguồn chính; D có bản mới.
- **Vào từ:** 5.1. **Đi tới:** → 5.1; → 0.1 (đọc lại chuyện).
- **Khoảnh khắc của vía:** Ba bạn đồng hành đứng cạnh nhau.
- **Hình cần làm:** Có sẵn: w01_trio. Không cần render mới.
- **Phụ thuộc:** 5.1.
- **Ghi chú:** Luật: 12-system-rules.md R13.1, R17.5.

#### 5.11 · Bài ưa dùng và bài đã loại

- **Ưu tiên / trạng thái:** v1.1 · Chưa thiết kế
- **Mục đích:** Xem và gỡ các lựa chọn "từ giờ về sau" khi đổi bài.
- **Nội dung:** Danh sách ô chuyển động và bài đang được ưu tiên; Nút gỡ.
- **Trạng thái và biến thể:** Trống.
- **Vào từ:** 5.1. **Đi tới:** → 5.1.
- **Khoảnh khắc của vía:** Không có vía.
- **Hình cần làm:** Không cần hình mới.
- **Phụ thuộc:** 1.4.
- **Ghi chú:** Ở MVP, lựa chọn "từ giờ về sau" vẫn được lưu; chỉ thiếu màn để xem lại.

### Luồng 6: Hệ thống và tình huống đặc biệt

#### 6.1 · Dừng ngay: dấu hiệu nguy hiểm

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 1)
- **Mục đích:** Màn dừng khi có dấu hiệu nguy hiểm toàn thân: gọi 115 khi cần, kết thúc buổi, và đi khám trước khi tập tạ lại.
- **Nội dung:** Ba nhóm theo mức gấp: nhóm gọi 115 (đau ngực bóp nghẹt, lan ra tay, cổ, hàm kèm vã mồ hôi hay khó thở · khó thở nặng, không nói hết câu · ngất) có nút Gọi 115; nhóm hai (chóng mặt, sắp ngất, khó thở quá mức, tim đập loạn): dừng buổi hôm nay, nghỉ có người ở cạnh, 10 phút không đỡ thì gọi 115, đỡ rồi cũng đi khám; nhóm ba (nghe rắc, sưng nhanh, khớp lệch): dừng chỗ đó, đi khám sớm; Dòng "Mệt lạ, buồn nôn, khó thở bất thường cũng có thể là dấu hiệu tim."; Mỗi nhóm một việc riêng: "Gọi 115", "Kết thúc buổi" (lưu mọi thứ), "Chỉ dừng chỗ đang đau", người mang bầu thêm nhóm sản khoa có "Kết thúc buổi" riêng; Lối "Không có dấu hiệu nào, quay lại" không kích hoạt gì (vào từ "Ngực" thì thay bằng "Tôi bấm nhầm", có hỏi lại); Khung trước buổi: nút của nhóm hai là "Hôm nay không tập tạ".
- **Trạng thái và biến thể:** A từ 1.4b giữa buổi (tính 1 buổi, có mảnh nếu đã xong ít nhất 1 bài); B sau khi gọi 115; C trước buổi, từ 1.2a (nhóm hai: "Hôm nay không tập tạ", kích hoạt R17.35); D từ 6.2 lưng dưới; E lần mở app sau (chỉ sau nhóm gọi 115 hoặc nhóm hai): vẫn khuyên đi khám trước khi tập tạ lại, chưa xong bài nào thì buổi chưa tính, người mang bầu không thấy khung này; F vẫn chưa khoẻ; G chọn Ổn rồi: Khăn chỉ xếp buổi đi bộ nhẹ tới khi đã đi khám (mới); H đã đi khám: "Bác sĩ cho tập" (chế độ nhẹ), "Cho tập bình thường" (hai tuần chuyển tiếp), "Dặn nghỉ thêm" (tấm S), ra giữa tuần thì tuần đó vẫn giữ chuỗi tới Chủ nhật, chỉ cho người không có "giữ" (mới); N nhóm ba: dừng chỗ đó, nút chính "Tập tiếp, bỏ bài dùng gối", mời 6.2, không chuyển sang chỉ đi bộ, dừng buổi sau đó có mảnh (mới); Q vào từ "Ngực": coi như nhóm gọi 115, "Tôi bấm nhầm" thay cho lối quay lại, mọi lối ra khác kể cả đóng app kích hoạt R17.35 (mới); R xác nhận bấm nhầm: "Chủ không đau ngực, chỉ bấm nhầm thôi?", nút chính "Tôi có đau ngực", nút phụ "Đúng, tôi bấm nhầm" (mới); S tấm "Dặn nghỉ thêm": "Khăn giữ chuỗi cho chủ, không tốn phép.", không qua 6.3, trỏ câu hỏi tuần 1.1 HS (mới); P đang mang bầu: nhóm sản khoa có nút "Kết thúc buổi" riêng (có mảnh, không kích hoạt R17.35), hai nút Kết thúc buổi cùng kiểu, chỉ Gọi 115 nổi (mới); GL Ổn rồi khi tuần không còn kịp: "Tuần này vẫn tính như thường, từ Thứ Hai Khăn giữ chuỗi cho chủ." (đã dựng, lần 5); SL "Dặn nghỉ thêm" khi tuần không còn kịp (đã dựng, lần 5); NX nhóm ba kèm mức 9–10: nút chính "Kết thúc buổi" (đã dựng, lần 5); NC nhóm ba trước buổi: "Vào tập, bỏ bài dùng gối" hoặc "Hôm nay nghỉ" (đã dựng, lần 5); EA lần mở sau khi 6.1 mở từ 1.2a: không có dòng tính buổi (đã dựng, lần 5); PE mang bầu, lần mở sau nhóm sản khoa: "Chủ gặp bác sĩ sản chưa?", không có "Cho tập bình thường" (đã dựng, lần 5); PG chưa gặp bác sĩ sản: chỉ đi bộ, giữ chuỗi, nhãn Nghỉ ốm (đã dựng, lần 5); PH "Bác sĩ sản dặn sao?": hai lựa chọn, có nút lùi (đã dựng, lần 5); PR PH mở từ 1.1 HB hoặc 5.7 IO: đã chọn sẵn "Bác sĩ sản cho tập lại", có nút lùi (đã dựng, lần 5); HH đã đi khám, người có "giữ": hai lựa chọn, "Bác sĩ cho tập" ghi "tới ít nhất tuần 12" (đã dựng, lần 5); PX mang bầu, lần mở sau "Gọi 115" hay nhóm chóng mặt: "Chủ đi khám chưa?", không có "Cho tập bình thường" (đã dựng, lần 5).
- **Vào từ:** 1.4b, 1.2a, 6.2; mọi nút "Dừng ngay". **Đi tới:** → gọi 115; → 1.1; → 6.17 B; → 0.8a G, K; → màn trước (bấm nhầm).
- **Khoảnh khắc của vía:** Bạn đồng hành nghiêm túc, đứng sát cạnh; không đùa, không hoạt ảnh.
- **Hình cần làm:** Dùng biểu cảm nghiêm túc của 0.8. Màn được phép phá quy tắc màu: một màu đỏ duy nhất cho "gọi cấp cứu". Không cần render mới.
- **Phụ thuộc:** 1.4b.
- **Ghi chú:** Không mức đau nào dẫn tới "tập bình thường" cho các dấu hiệu này. Sau 6.1 vì đau ngực, chóng mặt, khó thở quá mức, tim đập loạn hay ngất, chủ thành nhóm đỏ, chỉ đi bộ, tới khi chọn "Đã đi khám" (cách ra và cách biết nhóm: SCREEN-CHANGES mục 7 L9, L20). Nhóm ba chỉ dừng chỗ đó. Các tuần chỉ đi bộ tính như Nghỉ ốm, hội thấy nhãn "Nghỉ ốm"; khung G báo trước điều này. Chữ, mốc 10 phút và số 115 chờ D16. Luật: 12-system-rules.md R2.6, R2.7, R6.7, R17.8, R17.10, R17.13, R17.23, R17.25, R17.28, R17.33–R17.35.

#### 6.2 · Nên đi khám

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 1)
- **Mục đích:** Khuyên đi khám khi đau kéo dài 14 ngày có check-in, khi đau 7–10, nhói, tê, lan, hoặc có dấu hiệu theo vùng.
- **Nội dung:** Vì sao (vùng, số ngày có check-in, các lần báo đau); Khi nào nên đi sớm hơn (dấu hiệu theo vùng); Khăn làm gì trong lúc chờ; Câu 115 ở dạng chú thích; Nút "Đã đi khám rồi".
- **Trạng thái và biến thể:** A từ 5.7: đau 14 ngày tập; B từ 1.4b, 1.2a (nhói, 7–8) hoặc từ 1.2c "Đau hơn"; C lưng dưới, ô đỏ có nút Gọi 115; D đã đi khám: cho tập lại, dặn nghỉ thêm (sang 6.3, chọn sẵn Chấn thương, hết phép thì Nghỉ ốm), chưa đi; E bác sĩ cho tập lại: mở lại ở khoảng một nửa mức cũ, 2 set, mỗi buổi không đau lên một nấc; F tuần ốm thứ hai liền: "Chủ ốm sang tuần thứ hai rồi" (mới); G sau sinh: són tiểu, nặng tức vùng chậu, bụng còn hở, cho mọi người sinh trong 12 tháng (mới).
- **Vào từ:** 1.2a, 1.4b, 1.2c, 5.7, 6.3. **Đi tới:** → màn trước; → 6.3; → 6.1.
- **Khoảnh khắc của vía:** Bạn đồng hành nghiêm túc.
- **Hình cần làm:** Dùng lại hình trong gương của 0.9. Không cần render mới.
- **Phụ thuộc:** 1.2a.
- **Ghi chú:** Lời khuyên, không phải cửa chặn. Bộ đếm 14 ngày chỉ chạy ngày có check-in. Chữ chờ D16. Luật: 12-system-rules.md R6.7, R6.8, R6.10, R17.14, R17.27, R17.28, R17.30, R17.31 (F56).

#### 6.3 · Xin tuần nghỉ

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 3)
- **Mục đích:** Xin nghỉ có phép, ghi Nghỉ ốm khi hết phép, hoặc ghi tuần nghỉ không phép, và nói đúng chuỗi tuần, mảnh, hội sẽ ra sao.
- **Nội dung:** Bước 1 lý do: Ốm, Chấn thương, Đi xa, Bận; Bước 2 tuần: tuần này (chỉ khi còn kịp), tuần sau, cả hai tuần (khi có 2 phép); Bước 3 xem lại: chuỗi tuần đứng yên, buổi đã tập vẫn tính, tuần nghỉ mà vẫn tập thì có mảnh, đủ N thì phép trả lại, hội thấy nhãn không thấy lý do; Số phép (viên nỉ màu trà).
- **Trạng thái và biến thể:** A bước 1, còn 1 phép; B chọn Đi xa; C bước 2 chọn tuần ("Tuần này" tắt khi không còn kịp, có lý do, sau 21:00 hôm nay không đếm, "Tuần sau" chỉ cho nghỉ có phép); D bước 3 xem lại; E xong; F từ check-in ốm: chọn sẵn Ốm; G hết phép, Đi xa hoặc Bận: "Tuần nghỉ", một nút, hội thấy "Nghỉ" và vẫn tính; H đang nghỉ: không có huỷ, đủ N thì phép trả lại; J hết phép, Ốm hoặc Chấn thương: Nghỉ ốm chỉ cho tuần này, chuỗi đứng yên, từ lúc khai không có mảnh, mảnh trước đó giữ (mới); K từ 6.2 dặn nghỉ thêm: chọn sẵn Chấn thương (mới); L tuần ốm thứ hai liền: mời xem 6.2 (mới); khung "Huỷ nghỉ" đã bỏ.
- **Vào từ:** 1.1 (lối "Xin nghỉ tuần này", thẻ tuần nghỉ), 1.2 V ("Xin nghỉ cả tuần"), 5.1, 6.2 D. **Đi tới:** → 1.1; → 6.2.
- **Khoảnh khắc của vía:** Bạn đồng hành ngủ trong hộp, đắp cái tất. Không mờ đi, không buồn.
- **Hình cần làm:** Có sẵn: kh_sleepy, k3_sleepy. Không cần render mới.
- **Phụ thuộc:** 1.1.
- **Ghi chú:** Phép: bắt đầu 1, cứ 4 tuần đạt thêm 1, giữ tối đa 2; tuần 0 buổi mà chuỗi lớn hơn 0 và còn phép thì app tự dùng phép (chỉ giữ chuỗi riêng). Chữ khung Nghỉ ốm chờ D16. "Dặn nghỉ thêm" sau 6.1 không qua màn này (tấm 6.1 S). Luật: 12-system-rules.md R5.3, R6.1–R6.11, R9.2, R16.9 (F13, F56, Q2, Q3, Q10).

#### 6.4 · Quay lại sau khi vắng

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 3)
- **Mục đích:** Đón chủ quay lại sau tuần lỡ hoặc vắng lâu, nói rõ buổi hôm nay nhẹ hơn thế nào theo một bảng duy nhất.
- **Nội dung:** Bạn đồng hành nhô khỏi hộp mừng rỡ; Điều còn nguyên đứng trước: số tuần giữ lời, chuỗi dài nhất, tủ đồ và mảnh; Buổi hôm nay nhẹ hơn theo bảng vắng lâu; Dòng "Nghỉ ngắn không làm mất thành quả."; Nút "Vào tập".
- **Trạng thái và biến thể:** A trễ 4–10 ngày: giữ tạ; B 11–21 ngày: −10%, buổi đầu dừng sớm hơn 1 lần; C 22–56 ngày: −25%, tuần đầu 2/3 số set; D sau tuần nghỉ có phép; E 57–180 ngày: một nửa mức cũ, 2 set, dừng khi còn 4–5 lần, 2–4 tuần lên dần (mới); F trên 180 ngày: dò mức lại, đã xong giai đoạn học kỹ thuật thì nhắc động tác 4 buổi, chưa xong thì học lại từ đầu (mới); G vắng vì ốm, chấn thương, mổ: hỏi chỗ đau (5.7) và sức khoẻ có thay đổi (0.8) (mới); H app đã tự dùng phép (mới); I về hội sau khi vắng: Đang vắng thì tập lại là tính lại, đã tự rời thì vào lại bằng mã (mới).
- **Vào từ:** 1.1 khi mở app sau một quãng vắng. **Đi tới:** → 1.2; → 5.7; → 0.8; → 2.9.
- **Khoảnh khắc của vía:** Bạn đồng hành không đếm ngày chủ vắng, chỉ đếm ngày chủ đến.
- **Hình cần làm:** Có sẵn: kh_box. Không cần render mới.
- **Phụ thuộc:** 1.1.
- **Ghi chú:** Không bao giờ ghi số ngày vắng, không có biểu tượng chuỗi vỡ. Từ 65 tuổi lùi thêm một dòng của bảng. Trong giai đoạn lên dần không có kỷ lục, không đếm chững. Bộ đếm theo dõi đau dừng trong lúc vắng. Phần vắng trên 56 ngày của 6.6 (bản 1.1) nay nằm ở đây. Luật: 12-system-rules.md R5.7, R6.6, R8.8, R8.9, R17.30, R17.41, R17.44–R17.46 (F14, F54, Q25).

#### 6.5 · Gợi ý tuần giảm tải

- **Ưu tiên / trạng thái:** v1.1 · Chưa thiết kế
- **Mục đích:** Khi nhiều bài cùng chững hoặc mệt kéo dài, đề nghị một tuần tập nhẹ.
- **Nội dung:** Lý do: "2 bài chính chững 2 tuần"; Tuần giảm tải là gì: nửa số set, dừng xa giới hạn hơn; Nút "Tập nhẹ tuần này" và "Chưa cần"; Dòng: tuần giảm tải vẫn tính là tuần đạt và vẫn có mảnh.
- **Trạng thái và biến thể:** Gợi ý; Đang trong tuần giảm tải (nhãn ở 1.3); Người dùng tự báo kiệt sức.
- **Vào từ:** 1.1 hoặc 1.3. **Đi tới:** → 1.3.
- **Khoảnh khắc của vía:** Vía nằm dài trên nắp hộp, thong thả.
- **Hình cần làm:** Cần mới: 1 dáng "nằm thong thả" (3 render).
- **Phụ thuộc:** 1.3.
- **Ghi chú:** Người mới không giảm tải theo lịch, chỉ khi chững. Trong 4–8 tuần thử đầu khó xảy ra, nên để v1.1.

#### 6.6 · Bắt đầu lại sau nghỉ dài

- **Ưu tiên / trạng thái:** v1.1 · Chưa thiết kế
- **Mục đích:** Sau hơn 8 tuần vắng, bắt đầu lại từ 50–60% mức tạ cũ với 2–4 tuần làm quen.
- **Nội dung:** Lời chào như 6.4; Kế hoạch làm quen: tạ khởi điểm, 2–3 set mỗi bài, bao lâu; Hỏi lại nhanh: lịch, phòng tập, vùng đau có đổi không.
- **Trạng thái và biến thể:** Vắng hơn 56 ngày; Người mới: làm lại giai đoạn học kỹ thuật.
- **Vào từ:** 1.1 khi mở app sau hơn 8 tuần. **Đi tới:** → 5.3, 5.4, hoặc → 1.2.
- **Khoảnh khắc của vía:** Găng là vía hiểu chuyện này nhất: "Hôm nay chủ đẩy bao nhiêu, Găng đếm bấy nhiêu.".
- **Hình cần làm:** Dùng lại dáng của 6.4.
- **Phụ thuộc:** 6.4.
- **Ghi chú:** Bộ máy phải xử lý luật này từ MVP (hạ tạ đúng mức); màn giải thích riêng để v1.1.

#### 6.7 · Gợi ý giảm số buổi

- **Ưu tiên / trạng thái:** v1.1 · Chưa thiết kế
- **Mục đích:** Khi hơn nửa số buổi trong 3 tuần là vàng hoặc đỏ, gợi ý xem lại giấc ngủ, ăn uống hoặc bớt số buổi.
- **Nội dung:** Con số: "7 trong 10 buổi gần đây chủ đều mệt"; Ba gợi ý: ngủ, ăn, bớt buổi; Nút "Đổi lịch" → 5.3, nút "Giữ nguyên"; Dòng: giảm N không mất mảnh, không chậm nhịp nhận đồ.
- **Trạng thái và biến thể:** Gợi ý lần đầu; Đã từ chối: không hỏi lại trong 3 tuần.
- **Vào từ:** 1.2 hoặc 1.1. **Đi tới:** → 5.3 hoặc → 1.1.
- **Khoảnh khắc của vía:** Bình là vía hợp nhất: "Kế hoạch sai chứ chủ không sai.".
- **Hình cần làm:** Không cần hình mới.
- **Phụ thuộc:** 1.2, 5.3.
- **Ghi chú:** Bộ máy ngừng giảm tiếp từ MVP; màn gợi ý để v1.1.

#### 6.8 · Hết giai đoạn học kỹ thuật

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 2)
- **Mục đích:** Báo khi người mới xong giai đoạn học kỹ thuật và cách tập đổi thế nào.
- **Nội dung:** Ăn mừng nhẹ, ba con số của giai đoạn đầu; Điều thay đổi theo research/01 mục 4.4: hai bài đầu buổi tăng tạ theo từng buổi khi đủ số lần, khoảng số lần theo mục tiêu (Tăng cơ và Giảm mỡ 6–10, Sức mạnh 5–8, Khoẻ tổng quát 8–12); Nút "Hiểu rồi" và "Học kỹ thuật thêm 2 tuần".
- **Trạng thái và biến thể:** A vừa mở, khi đủ 4 tuần có tập và 8 buổi (từ 65 tuổi, chế độ nhẹ: 8 tuần và 12 buổi); B thêm 2 tuần (sau 8 tuần mà chưa đủ 8 buổi thì giữ tới buổi thứ 8); C về sau, gợi ý 4 buổi Trên, Dưới; D biến thể theo mục tiêu (mới); chưa đủ 8 buổi thì không hiện màn này.
- **Vào từ:** 1.1, khi đủ điều kiện. **Đi tới:** → 1.1; → 5.3.
- **Khoảnh khắc của vía:** Bạn đồng hành dáng tự hào, ánh sáng dịu, không pháo giấy.
- **Hình cần làm:** Có sẵn: dáng tự hào. Không cần render mới.
- **Phụ thuộc:** 1.1.
- **Ghi chú:** Không khen "đã quen động tác" khi chưa đủ 8 buổi. Chữ chờ D16. Luật: 12-system-rules.md R17.3, R17.41 (F38).

#### 6.9 · Mất mạng và đồng bộ

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 4)
- **Mục đích:** Cho thấy app vẫn chạy khi mất mạng, phần nào của hội đang chờ gửi, và buổi về muộn được tính thế nào.
- **Nội dung:** Dải hệ thống dưới thanh trạng thái, biểu tượng đổi theo trạng thái; Danh sách chờ gửi: bài đăng, bình luận, đập tay, việc xoá, việc báo; Thẻ "Vẫn chạy trên máy" lúc mất mạng; Dòng "Buổi tối Chủ nhật gửi trước hết Thứ Hai vẫn tính cho hội."
- **Trạng thái và biến thể:** A mất mạng, 2 mục chờ gửi; B có mạng lại, đang gửi; C gửi lỗi nhiều lần; D vượt hạn mức Firebase; E gửi xong; F buổi về sau khi hội đã chốt tuần: vẫn tính cho chuỗi tuần của chủ (mới).
- **Vào từ:** Chạm dải ở 2.1, 1.6, 2.3. **Đi tới:** → màn trước.
- **Khoảnh khắc của vía:** Bàn tay nỉ nằm chờ trên nắp hộp.
- **Hình cần làm:** Không cần hình mới.
- **Phụ thuộc:** 2.1.
- **Ghi chú:** iOS chỉ đồng bộ khi app đang mở. Luật: 12-system-rules.md R9.10, R10.7, R13.12.

#### 6.10 · Máy mất dữ liệu

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 5)
- **Mục đích:** Khi máy trống dù từng có dữ liệu, hoặc chủ bấm "Đã dùng app rồi?", dẫn về một màn có đủ ba đường: file, dán, Google.
- **Nội dung:** Câu vì sao lấy từ 5.6; Bạn đồng hành ló ra sau hộp trống; Ba đường: Khôi phục từ file, Dán bản sao lưu, Nối lại Google (5.6b); Bắt đầu lại hẳn (xác nhận); Không hiện tên hội khi máy còn trống.
- **Trạng thái và biến thể:** A vừa mở; B không có file, máy cũ đã nối Google; C không có file, chưa nối Google: vào lại hội là thành viên mới, bản cũ thành Đang vắng, người lập hội gỡ bản cũ với lý do "Đã có bản mới" thì chủ lấy lại tên cũ; D bắt đầu lại hẳn; E sau khi đăng nhập Google: Google mang sổ tóm tắt (chuỗi, phép, mốc, món đã có), nhật ký chi tiết cần file, không có file thì gợi ý tạ bắt đầu lại.
- **Vào từ:** Mở app khi máy trống; 0.1 ("Đã dùng app rồi?"). **Đi tới:** → 5.6a, → 5.6b, hoặc → 0.3.
- **Khoảnh khắc của vía:** Hộp trống, bạn đồng hành ló ra từ sau hộp: chưa đi đâu cả.
- **Hình cần làm:** Có sẵn: hộp của 0.1 và mặt Khăn của 5.x. Không cần render mới.
- **Phụ thuộc:** 5.6a.
- **Ghi chú:** App biết máy từng có dữ liệu nhờ dấu riêng của bản cài (thử ở B0). Luật: 12-system-rules.md R13.2, R13.3, R13.7, R13.8, R13.10 (F9).

#### 6.11 · Nhắc sao lưu

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 5)
- **Mục đích:** Nhắc định kỳ xuất file sao lưu, ở chỗ không cản việc tập.
- **Nội dung:** Dải nhỏ trên 1.1, tối đa hai dòng; Nút "Sao lưu" sang 5.6; Nút x là "Để sau".
- **Trạng thái và biến thể:** A quá hạn; B chưa sao lưu lần nào, sau buổi thứ 3 (đếm cả đi bộ); C chạm Để sau: nhắc lại sau 3 ngày; D vừa sao lưu: "Đã tạo file lúc 18:42", tự tắt.
- **Vào từ:** 1.1. **Đi tới:** → 5.6.
- **Khoảnh khắc của vía:** Bạn đồng hành và bong bóng không nhảy khi dải hiện hay ẩn.
- **Hình cần làm:** Không cần hình mới.
- **Phụ thuộc:** 5.6.
- **Ghi chú:** Không nhắc lúc đang tập. Một chỗ một dải: có bản mới thì đi trước. Luật: 12-system-rules.md R13.9, R16.2 (F36, F39).

#### 6.12 · Buổi dở dang

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 3)
- **Mục đích:** Khi mở app mà có buổi chưa xong: tập tiếp trong ngày, báo buổi đã tự kết thúc, hoặc xử lý nháp.
- **Nội dung:** Một tấm trượt trên 1.1; Tên buổi, số bài đã xong; "Tập tiếp" (trong ngày); "Kết thúc tại đây" kèm dòng tính gì (có mảnh chỉ khi buổi có một trong bốn cửa của dừng vì an toàn); "Bỏ buổi này" (xoá mềm, lấy lại 30 ngày); Buổi đã tự kết thúc thì chỉ báo.
- **Trạng thái và biến thể:** A dở trong cùng ngày (cũng mở khi chạm máy sau 20–30 phút treo); B buổi hôm qua đã tự kết thúc 3 tiếng sau set cuối: chỉ báo, nền không có "Tập tiếp"; C đồng hồ nghỉ đang chạy khi app tắt; D nháp chưa xong bài nào: tập tiếp được trong 3 tiếng, giữ 7 ngày để xem; E xác nhận bỏ buổi; F qua tuần mới: tính cho tuần bắt đầu, chỉ báo; G nháp quá 3 tiếng: "Bỏ nháp" hoặc "Bắt đầu buổi mới" (mới).
- **Vào từ:** 1.1 khi mở app. **Đi tới:** → 1.4, → 1.6, hoặc → 1.1.
- **Khoảnh khắc của vía:** Bạn đồng hành vẫn đứng cạnh gương giữ chỗ.
- **Hình cần làm:** Có sẵn: kh_ready. Không cần render mới.
- **Phụ thuộc:** 1.4.
- **Ghi chú:** Không ai vá được tuần đã khép bằng cách tập nốt vào tuần sau. Luật: 12-system-rules.md R1.3, R2.5, R2.6, R2.8–R2.11 (F23, F45, Q6).

#### 6.13 · Bộ trạng thái trống

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 5)
- **Mục đích:** Mẫu chung cho mọi chỗ chưa có dữ liệu.
- **Nội dung:** Khối trống: bạn đồng hành đứng chờ, một câu, một dòng vì sao, nút chính của màn; Cỡ nhỏ: biểu tượng nỉ, một dòng xám.
- **Trạng thái và biến thể:** A lịch sử buổi tập; B bảng tin của hội; C cân nặng; D cỡ nhỏ (5.7, 4.7, 5.8a); khung "tủ trống" đã bỏ vì sau 0.15 tủ luôn có bộ khởi đầu.
- **Vào từ:** Tự hiện. **Đi tới:** → hành động chính của màn đó.
- **Khoảnh khắc của vía:** Bạn đồng hành đứng chờ, bình thản.
- **Hình cần làm:** Có sẵn: k3_shy. Không cần render mới.
- **Phụ thuộc:** không.
- **Ghi chú:** Thiết kế một lần thành mẫu. Luật: F49.

#### 6.14 · Bộ thông báo lỗi

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 5)
- **Mục đích:** Mẫu chung cho lỗi: lỗi ô nhập, thẻ lỗi, dải hệ thống, màn chặn.
- **Nội dung:** Bốn thành phần: lỗi ô nhập, thẻ lỗi, dải hệ thống, màn chặn cho lỗi dữ liệu nặng; Không dùng màu đỏ; Lỗi luôn là của app; Dải "giờ máy lùi" dùng ở 1.1 và 1.6, chỉ khi lùi quá 10 phút.
- **Trạng thái và biến thể:** A bốn thành phần; B lỗi ghi dữ liệu giữa buổi; C máy hết dung lượng; D dữ liệu khác phiên bản; E dải giờ máy lùi quá 10 phút: buổi vẫn vào nhật ký nhưng là Tập thêm, không tính cho tuần nào, không có mảnh (mới).
- **Vào từ:** Tự hiện. **Đi tới:** → thử lại hoặc màn trước.
- **Khoảnh khắc của vía:** Một nét mặt lo cho mọi lỗi.
- **Hình cần làm:** Dùng lại nét mặt lo đã có. Không cần render mới.
- **Phụ thuộc:** không.
- **Ghi chú:** Lỗi ghi dữ liệu là lỗi nặng nhất: báo ngay. Luật: 12-system-rules.md R1.5.

#### 6.15 · Có bản mới

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, không cần sửa (ux-review/SCREEN-CHANGES.md mục 8)
- **Mục đích:** Báo khi app có bản cập nhật và cho tải lại.
- **Nội dung:** Dải nhỏ: "Có bản mới" + nút "Cập nhật"; Không hiện trong lúc đang tập.
- **Trạng thái và biến thể:** Có bản mới; Đang cập nhật; Cập nhật xong: một dòng có gì mới.
- **Vào từ:** Tự hiện ở 1.1 hoặc 5.1. **Đi tới:** → tải lại app.
- **Khoảnh khắc của vía:** Không có vía.
- **Hình cần làm:** Không cần hình mới.
- **Phụ thuộc:** không.
- **Ghi chú:** Service worker phải không bao giờ thay bản giữa buổi tập.

#### 6.16 · Màn chờ mở app

- **Ưu tiên / trạng thái:** MVP · Đã thiết kế, cần sửa theo ux-review/SCREEN-CHANGES.md (Đợt 7)
- **Mục đích:** Hình đầu tiên khi mở app từ màn hình chính, trong lúc tải; đưa người đang dở onboarding về đúng bước.
- **Nội dung:** Nền của app, logo nỉ, chữ Tạ Nhỏ, khẩu hiệu; Tải xong thì Khăn ló ra khỏi hộp một nhịp.
- **Trạng thái và biến thể:** A mở lạnh; B mở lại khi đã dùng; C Android (hệ thống tự vẽ); D biểu tượng trên màn hình chính; E đang dở onboarding: mở đúng bước dở, "Mình làm tiếp nhé." (mới).
- **Vào từ:** Mở app. **Đi tới:** → 1.1, → 0.1, hoặc → bước onboarding đang dở.
- **Khoảnh khắc của vía:** Khăn ló ra khỏi hộp một nhịp.
- **Hình cần làm:** Có sẵn: logo nỉ, kh_box. Không cần render mới.
- **Phụ thuộc:** không.
- **Ghi chú:** Onboarding lưu sau mỗi bước và xong khi bấm "Vào Hôm nay" ở 0.15. Luật: 12-system-rules.md R16.8 (F7).

#### 6.17 · Sang bài thường (ra khỏi chế độ nhẹ)

- **Ưu tiên / trạng thái:** MVP · Chưa thiết kế (mới 2026-12-06, Đợt 2 của ux-review/SCREEN-CHANGES.md)
- **Mục đích:** Hỏi một lần khi người ở chế độ nhẹ đủ điều kiện ra, và nói rõ hai tuần chuyển tiếp.
- **Nội dung:** Màn toàn phần như 6.8: bạn đồng hành dáng tự hào, ánh sáng dịu, không pháo giấy; Hai con số (tuần, buổi); Câu "Chủ muốn sang bài thường không? Vẫn nên hỏi bác sĩ khi tiện."; Nút "Sang bài thường" và "Ở lại chế độ nhẹ".
- **Trạng thái và biến thể:** A đủ mốc (12 tuần và 24 buổi không mở 6.1, không báo triệu chứng); B chọn sang: hai tuần chuyển tiếp, 8–12 lần mỗi set, tạ giữ nguyên, dừng khi còn 3 lần; C ở lại: đổi lúc nào cũng được ở Tôi › Sức khoẻ, không tự hỏi lại; D sau sinh, sau mổ: hỏi đã đi khám lại chưa.
- **Vào từ:** Tự hiện lúc mở app khi đủ mốc; 0.8a C và 6.1 H (sang khung B). **Đi tới:** → 1.1, hoặc → 5.7.
- **Khoảnh khắc của vía:** Bạn đồng hành dáng tự hào.
- **Hình cần làm:** Dùng lại dáng tự hào của 6.8. Không cần render mới.
- **Phụ thuộc:** 5.7, 0.8a.
- **Ghi chú:** Không bao giờ tự hiện cho bệnh tim, tiểu đường, bệnh thận, câu 8 (chỉ ra bằng xác nhận bác sĩ) và người mang bầu. Mọi lần ra khỏi chế độ nhẹ đều qua 2 tuần chuyển tiếp. Chữ chờ D16. Luật: 12-system-rules.md R17.17, R17.23–R17.25.

## 4. Chỗ các tài liệu nguồn chưa khớp nhau

Những điểm dưới đây đã được xử lý trong danh sách màn theo hướng ghi ở cột phải; điểm nào cần người dùng quyết thì có mã quyết định.

| Điểm lệch | Xử lý trong tài liệu này |
|---|---|
| 03-app-patterns xếp bảng nhóm, feed, streak nhóm vào "giai đoạn 2" và nhiều phòng tập vào "sau" | Theo 00-plan mục 8 và các quyết định mới: tất cả thuộc MVP |
| 00-plan và 06 nói về thẻ chia sẻ ra Zalo/Messenger | Đã bỏ. Thành bài đăng trong tổ |
| 00-plan nói chia sẻ hồ sơ phòng bằng file hoặc QR | Đề xuất chia sẻ qua tổ trong app (D7) |
| 00-plan Q4 chốt người que SVG làm hình mẫu | Đã thay bằng bóng trong gương dựng Blender. Khối lượng hình tăng nhiều (D4) |
| Danh mục 36 món của 06 viết trước khi có Ba Vía (quần áo người); bản v2 dùng đồ bỏ quên với mốc khác ("Đủ 8 tuần liền") | Chỉ luật mảnh là đã khoá. Danh mục và mốc cần viết lại (D3) |
| 06 chia ô trang bị theo người (đầu, áo, quần, giày); 07 nói vía cần ô riêng thay cho mũ | Ô trang bị của vía phải định nghĩa lại cùng danh mục (D3) |
| Check-in ở 00-plan có câu "đau chỗ nào" ẩn; bản v2 chưa có | Thêm 1.2a |
| 00-plan có nút "Như mọi khi" bỏ qua mọi câu; bản v2 có thêm bước chọn phòng | Giữ như bản v2: phòng nằm trong thẻ "Như mọi khi" |
| Bản v2 có 4 tab, không có chỗ cho lịch sử và biểu đồ | Đề xuất đặt Tiến độ trong tab Tôi (D5) |
| Thông báo đẩy: kế hoạch để giai đoạn 2; 06 cấm nhắc món đang dở | 0.16 và 5.9 để v1.1; cài lên màn hình chính (0.2) vẫn là MVP |

## 5. Kế hoạch hình (Blender)

### 5.1 Đã có gì

| Nhóm | File (trong `blender/out/via/`) | Ghi chú |
|---|---|---|
| Ba giống đã duyệt | `khan/`, `binh/`, `gang/`: hero, 4 biểu cảm, avatar, 3 màu mỗi giống | Găng dùng mặt C |
| Dáng cho màn hình, chỉ Khăn màu mint | `screens/kh_*`: box, ready, sleepy, stand, cheer, copy, win, win2, 3 biểu cảm | Bình và Găng chưa có các dáng này |
| Cảnh ba vía | `screens/k3_*`: box, ok, ready, shy, sleepy, tired, trio, win | |
| Biểu tượng nỉ | `screens/k3_icon_box`, `k3_icon_balls`, `k3_icon_drop`, `headband` | Tab và giọt vía |
| Bóng trong gương | `screens/mir_0.0` đến `mir_1.0` (squat, 5 khung), `carry_0` đến `carry_2` | 2 trên 15 kiểu chuyển động |
| Đồ mặc thật | `wardrobe.py`: băng đô, băng cổ tay, tất; `wear/`: thử trên Bình, Găng và 4 avatar có đồ | 3 món |

### 5.2 Số render cần thêm: công thức, không phải một con số

Số render phụ thuộc hai quyết định (D2 và D4), nên ghi theo công thức:

- **Thân vía** = 3 giống × số dáng × số màu render sẵn. Số dáng cho MVP khoảng 24 (11 dáng Khăn đã có + 13 dáng mới).
  - Tô màu trên máy từ một ảnh trung tính: 3 × 24 × 1 = **khoảng 72**.
  - Bảng 6 màu render sẵn: 3 × 24 × 6 = **khoảng 430**.
- **Lớp đồ** = số món × 3 giống × số dáng có mặc đồ. Với 12 món và 4 dáng (avatar, đứng trong tủ đồ, ăn mừng, khoe đồ): **144**, cộng 12 render món đứng riêng. Nếu muốn đồ hiện ở mọi dáng thì nhân với 24 thay vì 4, tức khoảng 860.
- **Bóng trong gương** = số chuỗi × 5 khung. 15 kiểu chuyển động: **75** (đã có 8). Cả 90 bài: 450.
- **Đồ vật phụ và biểu tượng**: **45–60**.

Tổng cho MVP theo các đề xuất ở mục 8: thấp nhất khoảng **340 render** (tô màu trên máy), khoảng **700** nếu render sẵn 6 màu. Chưa đo thời gian render mỗi ảnh, nên chưa quy được ra giờ máy; việc đo nằm trong giai đoạn A1.

Điều không làm được: render sẵn mọi tổ hợp đồ. Với 12 món, mỗi vía ở mỗi dáng đã có hàng nghìn tổ hợp. Vì vậy D2 phải chốt trước khi làm hàng loạt.

### 5.3 Thứ tự làm hình

1. A1: một ca thử trọn đường ống trên điện thoại thật.
2. A2: dáng của Bình và Găng cho 6 màn v2 trước, rồi tới dáng của các màn mới theo thứ tự đợt thiết kế.
3. A3: món đồ, bắt đầu từ các món đã xuất hiện trong bản v2 (băng đô len, tất lệch đôi, dép tổ ong, kính bơi, áo mưa giấy).
4. A4: bóng trong gương theo thứ tự các ô của khung Toàn thân A/B (squat, hinge, đẩy ngang, kéo ngang, đẩy dọc, kéo dọc), rồi các kiểu còn lại.

Mỗi lô hình mới đều qua cổng duyệt của người dùng trước khi render hàng loạt, như đã làm với ba giống vía.

## 6. Lộ trình

Công sức tính bằng **buổi làm việc** (một phiên làm việc liền mạch với Claude, có người dùng duyệt ở cuối). Đây là ước lượng thô, không phải hẹn ngày.

| Mã | Giai đoạn | Mục tiêu | Công sức (buổi làm việc) | Cần xong trước |
|---|---|---|---|---|
| G0 | Chốt các quyết định mở | Người dùng trả lời các quyết định chặn việc để thiết kế, hình và spec không phải làm lại. | 1 | — |
| TK1 | Thiết kế đợt 1: trọn một buổi tập | Người dùng đi được trọn một buổi tập trên bản thiết kế, kể cả các ca khó, cùng những màn mà lát cắt code đầu tiên cần (lịch sử, phòng tập, sao lưu). | 5–6 | G0 |
| TK2 | Thiết kế đợt 2: lần đầu mở app | Người mới đi từ mở app đến buổi tập đầu tiên mà không cần ai giải thích. | 3–4 | G0, TK1 |
| TK3 | Thiết kế đợt 3: Nhóm và Tủ đồ | Đủ màn cho tổ và cho phần thưởng ở mức MVP. | 3 | TK1 |
| TK4 | Thiết kế đợt 4: Tiến độ, Tôi, tình huống đặc biệt | Hết toàn bộ màn MVP còn lại; chốt bộ mẫu trống và lỗi. | 3–4 | TK1 |
| A1 | Hình: đường ống avatar và thử nghiệm kỹ thuật | Chứng minh trên điện thoại rằng vía đúng giống, đúng màu, mặc đúng đồ hiện ra được ở mọi màn, theo cách đã chọn ở D2. | 2–3 | G0 |
| A2 | Hình: dáng và biểu cảm cho cả ba giống | Bình và Găng có đủ bộ dáng mà Khăn đã có, cộng các dáng mới của các màn chưa thiết kế. | 4–6 | A1 |
| A3 | Hình: danh mục đồ MVP | Đủ đồ cho 8–10 tuần dùng thử: mỗi món là mesh nỉ gắn rig của cả ba giống. | 5–7 | A1, G0 |
| A4 | Hình: bóng trong gương và đồ vật phụ | Mỗi bài tập trong buổi có hình làm mẫu; các biểu tượng nỉ của onboarding và huy hiệu có đủ. | 5–8 | G0 |
| T1 | Spec kỹ thuật | Một bộ tài liệu đủ để code mà không phải đoán: dữ liệu, luật, lưu trữ, đồng bộ, cài đặt. | 3–4 | G0 |
| T2 | Rà nội dung an toàn và hướng dẫn | Nội dung y tế và kỹ thuật được người có chuyên môn xem trước khi vào app. | 2–3 | — |
| B0 | Khung PWA và thử trên iPhone thật | Trả lời bằng máy thật các câu hỏi về iOS trước khi xây gì lớn. | 1–2 | G0 |
| B1 | Rules engine (chưa có giao diện) | Bộ máy ra bài chạy đúng trên các ca kiểm thử, tách hẳn khỏi giao diện. | 4–5 | T1 |
| B2 | Lát cắt 1: một người tập trọn vòng trên điện thoại | Một người tự dùng được hằng ngày: onboarding → check-in → tập → xong buổi → lịch sử → sao lưu, không cần mạng. | 8–10 | TK1, TK2, B0, B1 |
| B3 | Lát cắt 2: tổ | Cả nhóm thấy nhau: bảng tuần, bảng tin, cho vía, thử thách, streak tổ. | 5–6 | TK3, B2, T1 |
| B4 | Lát cắt 3: vía và tủ đồ đầy đủ | Mỗi người có vía đúng giống, đúng màu, mặc đồ thật ở mọi màn; nhận món và chọn món chạy trọn. | 4–5 | TK3, A2, A3, B2 |
| B5 | Hoàn thiện MVP | Hết các màn MVP còn lại và các ca đặc biệt. | 5–6 | TK4, B3, B4, A4, T2 |
| U1 | Thử với nhóm thật | Cả nhóm dùng thật và các con số thiết kế được chỉnh theo thực tế. | 3–4 | B5 |
| V1 | Bản 1.1 | Các màn đã hoãn, làm theo phản hồi của nhóm. | 8–10 | U1 |

Cộng lại cho tới khi cả nhóm dùng được bản MVP: thiết kế 14–17 buổi, hình 16–24 buổi, spec và rà nội dung 5–7 buổi, code 27–34 buổi, thử nghiệm 3–4 buổi. Tổng khoảng **66–87 buổi làm việc**. Nhiều giai đoạn chạy song song được (xem mục 6.2).

### 6.1 Chi tiết từng giai đoạn

**G0 · Chốt các quyết định mở** (1 buổi)

- Bắt buộc trước khi làm tiếp: D1 (vào tổ), D2 (đường đi của avatar), D3 (danh mục đồ), D4 (bóng trong gương), D14 (có code phần không giao diện song song không)
- Nên trả lời luôn: D5, D6, D7
- Ghi kết quả vào bộ nhớ dự án và cập nhật screens.json

**TK1 · Thiết kế đợt 1: trọn một buổi tập** (5–6 buổi)

- Màn mới (23): 1.2a, 1.2b, 1.3, 1.4a, 1.4b, 1.4c, 1.4d, 1.4e, 1.4f, 1.4g, 1.5, 1.6a, 1.6b, 1.6c, 1.7, 6.1, 6.12, 4.2, 4.3, 5.4, 5.4a, 5.6, 5.6a
- Vá chỗ thiếu của màn v2: 1.1, 1.2, 1.4, 1.6 (các trạng thái ghi ở mục ghi chú của từng màn)
- Mỗi đợt thiết kế: dựng HTML như screens-v2, một tác tử độc lập so mù với ảnh tham khảo, rồi người dùng duyệt

**TK2 · Thiết kế đợt 2: lần đầu mở app** (3–4 buổi)

- Màn mới (18): 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.8a, 0.9, 0.10, 0.11, 0.12, 0.13, 0.14, 0.14a, 0.14b, 0.15
- Lấy nguyên văn PAR-Q+ chính thức trước khi viết chữ cho 0.8
- Thử luồng với một người chưa biết app: bấm giờ, mục tiêu dưới 4 phút

**TK3 · Thiết kế đợt 3: Nhóm và Tủ đồ** (3 buổi)

- Màn mới (11): 2.1a, 2.3, 2.3a, 2.5, 2.6, 2.7, 2.8, 2.9, 6.9, 3.2, 3.3
- Vá chỗ thiếu của màn v2: 2.1, 3.1 (các trạng thái ghi ở mục ghi chú của từng màn)

**TK4 · Thiết kế đợt 4: Tiến độ, Tôi, tình huống đặc biệt** (3–4 buổi)

- Màn mới (21): 4.1, 4.4, 4.5, 4.7, 5.1, 5.2, 5.3, 5.5, 5.7, 5.8, 5.10, 6.2, 6.3, 6.4, 6.8, 6.10, 6.11, 6.13, 6.14, 6.15, 6.16

**A1 · Hình: đường ống avatar và thử nghiệm kỹ thuật** (2–3 buổi)

- Làm thử một ca đầy đủ: Bình màu cam mặc băng đô + tất ở 3 dáng, hiện trên điện thoại thật
- Đo thời gian render một ảnh ở cỡ dùng thật, để quy khối lượng ở mục 5 ra giờ máy
- Chốt quy cách xuất: cỡ ảnh, định dạng (WebP có trong suốt), tên file, dung lượng tối đa của cả app
- Viết trình xuất hàng loạt trên nền render_all.py và wear_run.py

**A2 · Hình: dáng và biểu cảm cho cả ba giống** (4–6 buổi)

- Khoảng 11 dáng Khăn đã có trong blender/out/via/screens cần dựng cho Bình và Găng
- Khoảng 13 dáng mới cho cả ba giống (chào, cầm sổ, nghiêm túc, khoe đồ, lo, lau mồ hôi, đi bộ, ôm vía, giơ bìa, ngồi nắp hộp, giật mình mừng, gãi đầu, chỉ tay)
- Ước lượng: 3 giống × khoảng 24 dáng × số màu render sẵn. Tô màu trên máy: khoảng 72 render. Render sẵn 6 màu: khoảng 430 render
- Mỗi giống qua cổng duyệt của người dùng trước khi render hàng loạt

**A3 · Hình: danh mục đồ MVP** (5–7 buổi)

- Viết lại danh mục cho thế giới Ba Vía (D3). Đề xuất MVP 12 món: 3 món khởi đầu, 6 món lộ trình tuần, 3 món mốc và tổ
- Đã dựng 3 món: băng đô, băng cổ tay, tất. Còn khoảng 9 món
- Mỗi món: điểm neo cho 3 giống, 1 render đứng riêng, render trên người ở 4 dáng (avatar, đứng trong tủ đồ, ăn mừng, khoe đồ)
- Ước lượng: 12 món × 3 giống × 4 dáng = 144 render lớp đồ, cộng 12 render đứng riêng
- Món kín đầu phải thiết kế riêng cho từng giống: để sau MVP

**A4 · Hình: bóng trong gương và đồ vật phụ** (5–8 buổi)

- Bóng trong gương: tối thiểu 15 kiểu chuyển động × 5 khung = 75 khung (đã có squat và carry). Đầy đủ 90 bài × 5 khung = 450 khung
- Đề xuất MVP: 15 chuỗi theo kiểu chuyển động, sau đó thêm biến thể theo dụng cụ cho các bài hay gặp nhất
- Đồ vật phụ khoảng 45–60 render: 4 mục tiêu, 3 mẫu phòng, 8–22 dụng cụ, 3 loại tạ, 8–10 huy hiệu, các cảnh hộp, 6 cảnh thử thách, biểu tượng app, hình cơ thể 4 vùng

**T1 · Spec kỹ thuật** (3–4 buổi)

- Mô hình dữ liệu: hồ sơ, vía, phòng tập, buổi, set, tiến độ từng bài, streak, phép nghỉ, mảnh và món, nhật ký đau. UUID, profileId, updatedAt, xoá mềm, log chỉ ghi thêm
- Rules engine: bảng tham số từ 01-programming mục 10; hàm thuần sinh buổi, tăng tạ (3 thuật toán), vùng check-in, cắt theo thời gian, đếm volume, luật đau, luật nghỉ; danh sách ca kiểm thử
- Lưu trữ trên máy: IndexedDB, ghi sau mỗi set, phiên bản và nâng cấp dữ liệu, định dạng file sao lưu
- Firebase: cấu trúc tổ, bản tóm tắt tuần, sự kiện bảng tin, vía, hồ sơ phòng chia sẻ; security rules; hàng chờ gửi khi mất mạng; danh tính theo D1
- PWA: manifest, service worker (không thay bản giữa buổi), cài trên iOS và Android, Wake Lock, kiểm tra storage.persist()
- Luật thưởng: theo 12-system-rules.md mục 4 (đã thay cách lưu "phần của một món" bằng số mảnh), trần 1 mảnh/ngày và 1 món/tuần, cách bày 3 món

**T2 · Rà nội dung an toàn và hướng dẫn** (2–3 buổi)

- Đối chiếu nguồn cho 72/90 bài chưa kiểm (mới đạt 18/90)
- Vợ người dùng (học vật lý trị liệu) rà bảng đau, màn 6.1 và 6.2
- Lấy bản PAR-Q+ chính thức và dịch
- Kiểm số liệu phòng tập thật của nhóm: thanh đòn, đĩa nhỏ nhất, bước tạ tay

**B0 · Khung PWA và thử trên iPhone thật** (1–2 buổi)

- Một PWA rỗng trên Netlify, cài lên iPhone và Android của nhóm (là code không giao diện: cần D14 đồng ý)
- Thử: dữ liệu IndexedDB có giữ được qua 2 tuần không mở; bản Safari và bản cài có chung dữ liệu không; storage.persist() trả gì; Wake Lock; xuất và nhập file
- Kết quả quyết định thứ tự màn 0.2 và cách mời vào tổ

**B1 · Rules engine (chưa có giao diện)** (4–5 buổi)

- Code các hàm thuần theo spec T1, chạy bằng kiểm thử tự động
- Giả lập 12 tuần cho vài hồ sơ mẫu (người mới 3 buổi, người đã tập 4 buổi, người có đau gối) và đọc kết quả bằng mắt
- Kiểm độ phủ ô bài với từng hồ sơ phòng mẫu

**B2 · Lát cắt 1: một người tập trọn vòng trên điện thoại** (8–10 buổi)

- Màn (36): 0.1, 0.2, 0.5, 0.6, 0.7, 0.8, 0.8a, 0.9, 0.10, 0.11, 0.12, 0.13, 1.1, 1.2, 1.2a, 1.2b, 1.3, 1.4, 1.4a, 1.4b, 1.4c, 1.4d, 1.4e, 1.4f, 1.4g, 1.5, 1.6, 1.7, 6.1, 6.12, 4.2, 4.3, 5.4, 5.4a, 5.6, 5.6a
- Vía ở mức tối thiểu: một giống mặc định, thanh mảnh chạy đúng luật nhưng chưa có màn nhận món
- Vòng thử 1 (thuộc U1) chạy ngay sau giai đoạn này: người dùng và vợ tập thật 2 tuần

**B3 · Lát cắt 2: tổ** (5–6 buổi)

- Màn (13): 0.14, 0.14a, 0.14b, 2.1, 2.1a, 2.3, 2.3a, 2.5, 2.6, 2.7, 2.8, 2.9, 6.9
- Firebase theo spec T1
- Thử mất mạng giữa chừng và hai máy cùng lúc

**B4 · Lát cắt 3: vía và tủ đồ đầy đủ** (4–5 buổi)

- Màn (9): 0.3, 0.4, 0.15, 1.6a, 1.6b, 1.6c, 3.1, 3.2, 3.3
- Ráp toàn bộ hình từ A2 và A3 theo đường ống A1

**B5 · Hoàn thiện MVP** (5–6 buổi)

- Màn (21): 4.1, 4.4, 4.5, 4.7, 5.1, 5.2, 5.3, 5.5, 5.7, 5.8, 5.10, 6.2, 6.3, 6.4, 6.8, 6.10, 6.11, 6.13, 6.14, 6.15, 6.16
- Ráp bóng trong gương từ A4 và nội dung đã rà từ T2
- Soát lại hiệu năng và dung lượng app trên máy yếu nhất của nhóm

**U1 · Thử với nhóm thật** (3–4 buổi)

- Vòng 1: 2 người (người dùng và vợ), 2 tuần, chạy sớm ngay sau B2 chứ không chờ B5
- Vòng 2: cả nhóm, 4 tuần, sau B5: đủ để chạm mốc hết giai đoạn học kỹ thuật và streak 4 tuần
- Theo dõi: check-in mất bao lâu, bao nhiêu lần đổi bài, mức tạ gợi ý có sát không, ai mất dữ liệu trên iPhone, tổ có dùng cho vía không
- Chỉnh các con số còn là giả định: phép nghỉ 4 tuần/1 phép, ngưỡng streak tổ, mốc đồ, mức tạ khởi điểm
- Công sức chỉ tính các buổi sửa sau mỗi vòng, không tính thời gian nhóm dùng thử

**V1 · Bản 1.1** (8–10 buổi)

- Màn v1.1: 0.16, 2.2, 2.4, 2.5a, 3.3a, 3.4, 4.6, 4.8, 4.9, 5.9, 5.11, 6.5, 6.6, 6.7
- Sau đó: 2.10, 2.11, 3.5 (mùa truyện, chọc bạn và thi 1-1, đồ theo mùa)


### 6.2 Cái gì chạy song song được

- Sau G0, ba mạch chạy song song: thiết kế (TK1 rồi TK2, TK3, TK4), hình (A1 rồi A2, A3; A4 riêng) và spec (T1 rồi B1).
- T2 không phụ thuộc gì, làm được ngay. B0 làm được ngay sau G0 nếu D14 được đồng ý.
- B1 (rules engine, không giao diện) chỉ cần spec; có code trước khi duyệt hết thiết kế hay không là quyết định D14.
- Vòng thử đầu tiên với 2 người diễn ra ngay sau B2, không chờ tổ và tủ đồ.

### 6.3 Ba lát cắt code và cái gì chứng minh là xong

| Lát cắt | Chứng minh là xong |
|---|---|
| B2: một người | Người dùng và vợ tập thật 2 tuần chỉ bằng app, không mất set nào, mức tạ gợi ý dùng được, check-in ngày thường dưới 10 giây |
| B3: tổ | Ba điện thoại (ít nhất một iPhone) thấy cùng một bảng tuần; tắt mạng giữa buổi rồi bật lại, bài đăng và vía tự lên |
| B4: vía và tủ đồ | Ba người chọn ba giống, màu khác nhau, mặc đồ khác nhau; cả ba hiện đúng trên bảng tổ của nhau; nhận món cuối tuần chạy trọn |

### 6.4 Rủi ro chính

| Rủi ro | Cách giảm |
|---|---|
| iOS xoá dữ liệu web app | B0 thử trên máy thật; sao lưu và nhắc sao lưu trong MVP; D1 để lấy lại danh tính |
| Khối lượng hình vượt sức | D2 và D4 chốt sớm; A1 đo thời gian render thật trước khi nhận khối lượng |
| Hướng dẫn kỹ thuật mới kiểm 18/90 bài | T2; ưu tiên bài mà phòng của nhóm thật sự dùng |
| Các con số của bộ máy phần lớn là mặc định thiết kế | Để hết trong file cấu hình; vòng thử 4 tuần để chỉnh |
| Thiết kế bị chê "rẻ tiền" lần nữa | Giữ quy trình đã qua được ở bản v2: hệ thống thiết kế chung, mỗi màn một hình nỉ làm tâm, so mù độc lập, duyệt từng đợt nhỏ |
| Giọng của vía trượt thành trách móc | Luật viết: vía không đếm ngày vắng, không nhắc món dở, không bình phẩm cân nặng; rà chữ cùng lúc với rà thiết kế |

## 7. Spec kỹ thuật cần viết (giai đoạn T1)

| Tài liệu | Nội dung chính | Nguồn đã có |
|---|---|---|
| Mô hình dữ liệu | Các bảng trên máy và phần đẩy lên Firebase; quy ước UUID, `profileId`, `updatedAt`, xoá mềm, log chỉ ghi thêm | 00-plan mục 5; 03 mục 9 |
| Rules engine | Tham số, hàm, thứ tự ưu tiên luật, ca kiểm thử | 00-plan mục 3; 01 mục 4–6, 9, 10; exercises.json (90 bài, 15 kiểu chuyển động, 22 loại dụng cụ) |
| Luật động lực | Streak tuần, phép nghỉ, mảnh và món, huy hiệu, thử thách và streak tổ | 12-system-rules.md (thay cho 03 mục 8c và 06 mục 3–4) |
| Lưu trữ và sao lưu | IndexedDB, ghi sau mỗi set, nâng cấp phiên bản, định dạng file sao lưu, phát hiện máy trống | 03 mục 7 (iOS) |
| Đồng bộ tổ | Cấu trúc Firestore, security rules, hàng chờ gửi, hạn mức gói miễn phí, danh tính theo D1 | 03 mục 9 |
| PWA | Manifest, service worker, cài đặt iOS và Android, Wake Lock, cập nhật không cắt ngang buổi tập | 03 mục 4 và 7 |
| Đường ống hình | Quy cách ảnh, tên file, cách ghép lớp đồ, dung lượng | Kết quả A1 |

Những gì chỉ đẩy lên Firebase: bản tóm tắt tuần của mỗi người, sự kiện bảng tin, vía đã cho, hồ sơ vía (giống, tên, màu, đồ đang mặc), hồ sơ phòng tập được chia sẻ. Nhật ký tập chi tiết, cân nặng, câu trả lời sức khoẻ và nhật ký đau chỉ nằm trên máy.

## 8. Quyết định cần người dùng chốt

> **Đã chốt hết D1–D17.** Kết quả nằm ở cột Đã chốt trong `TRACKING.md` và ở 12-system-rules.md mục 18. Các đề xuất dưới đây là bản gốc, chỉ để tham khảo; nhiều mục chốt khác đề xuất (D9, D10, D12, D14). Riêng D15: các con số tạm nằm trong file cấu hình (12-system-rules.md mục 19); món "Tái xuất" và mốc 10/25/50 tuần cộng dồn liệt kê ở D15 đã bỏ.

Xếp theo mức chặn việc: D1–D4 chặn thiết kế và hình; D5–D12 chặn từng màn; D13–D17 là việc cần hỏi hoặc cho phép.

**D1. Vào tổ bằng mã nhóm không tài khoản, hay đăng nhập Google?**

- Mã nhóm, không tài khoản: nhanh, không cần email; mất dữ liệu máy là mất luôn danh tính trong tổ, phải vào lại như người mới
- Đăng nhập Google: thêm một bước lúc đầu; lấy lại được tên, vía, streak sau khi máy mất dữ liệu; security rules chặt hơn
- Mã nhóm + đăng nhập ẩn danh của Firebase, cho nối Google sau trong mục Tôi
- **Đề xuất:** Phương án thứ ba: vào bằng mã cho nhanh, nối Google là tuỳ chọn để giữ danh tính. Lý do chính là rủi ro iOS xoá dữ liệu.

**D2. Vía mặc đồ đến được điện thoại bằng cách nào, và màu vía là bảng cố định hay tự do?**

- Render sẵn theo lớp: thân vía theo giống × dáng × màu, mỗi món là một lớp render 3D riêng có che khuất đúng, ghép trên máy. Số ảnh tính bằng phép cộng
- Render sẵn mọi tổ hợp: không khả thi khi có trên 6 món (số tổ hợp nhân đôi theo mỗi món)
- Dựng 3D thật trên máy (three.js): linh hoạt nhất, nhưng mất chất nỉ của Cycles và nặng với máy yếu
- Màu: bảng cố định 6–8 màu mỗi giống, hoặc màu tự do tô trên máy từ một ảnh render trung tính
- **Đề xuất:** Render sẵn theo lớp + bảng 6 màu cố định mỗi giống. Cần người dùng xác nhận rằng lớp đồ render 3D riêng rồi ghép vẫn đúng yêu cầu "mặc thật, không dán 2D". Thử trong giai đoạn A1 trước khi làm hàng loạt.

**D3. Danh mục đồ và các mốc mở đồ theo thế giới Ba Vía là gì?**

- Giữ danh mục 36 món của tài liệu 06 (quần áo người: áo ba lỗ, quần đùi, giày)
- Viết lại thành đồ bỏ quên vừa thân hình vía (băng đô len, tất lệch đôi, dép tổ ong, kính bơi, áo mưa giấy), giữ nguyên luật mảnh và ba bậc
- Mốc streak: 4/12/26 tuần như tài liệu 06, hay 8 tuần như bản v2
- **Đề xuất:** Viết lại theo đồ bỏ quên, MVP 12 món. Giữ mốc 4/12/26 tuần của tài liệu 06 và sửa chữ trong bản v2.

**D4. Bóng trong gương làm mẫu cho 90 bài bằng cách nào?**

- Mỗi kiểu chuyển động một chuỗi (15 chuỗi, khoảng 75 khung), các bài cùng kiểu dùng chung
- Mỗi bài một chuỗi riêng (90 chuỗi, khoảng 450 khung)
- 15 chuỗi cho MVP, thêm biến thể theo dụng cụ cho khoảng 20 bài hay gặp nhất sau
- Vía bắt chước nằm trong ảnh (phải render theo giống) hay là một hình riêng đặt cạnh gương
- **Đề xuất:** Phương án thứ ba, và vía là hình riêng đặt cạnh gương để ảnh gương dùng chung cho mọi giống.

**D5. Tiến độ (lịch sử, biểu đồ, cân nặng) nằm ở đâu?**

- Trong tab Tôi, giữ 4 tab như bản v2
- Thêm tab thứ năm "Tiến độ"
- **Đề xuất:** Trong tab Tôi. Bốn tab đã được duyệt, và tiến độ không phải việc hằng ngày.

**D6. Có cho đổi giống vía sau khi đã nhận không?**

- Không cho đổi
- Cho đổi tự do; tủ đồ đi theo người
- Cho đổi nhưng có xác nhận, không giới hạn
- **Đề xuất:** Cho đổi có xác nhận. Tài liệu 06 đã quy định tủ đồ đi theo người.

**D7. Chia sẻ hồ sơ phòng tập bằng cách nào sau khi đã bỏ chia sẻ ra ngoài?**

- Qua tổ trong app (Firebase): bạn bấm "Lấy về máy"
- File hoặc mã QR như kế hoạch gốc
- Cả hai
- **Đề xuất:** Qua tổ trong app. File sao lưu vẫn chứa hồ sơ phòng nên không mất gì. Nếu chọn hướng này, bước vào tổ (0.14) nên chuyển lên trước bước tạo phòng (0.10) để người vào sau lấy được phòng ngay lần đầu.

**D8. Một người có được ở nhiều tổ cùng lúc không?**

- Một tổ
- Nhiều tổ
- **Đề xuất:** Một tổ ở MVP. Mô hình dữ liệu vẫn để tổ là danh sách để mở rộng sau.

**D9. Buổi đi bộ 20–30 phút ở ngày vùng đỏ có tính là buổi đạt và cho mảnh không?**

- Có, tính như buổi thường
- Tính cho streak nhưng không cho mảnh
- Không tính
- **Đề xuất:** Có. Nếu không, người mệt sẽ cố tập tạ để khỏi thiệt, ngược với luật chống tập quá sức.

**D10. Bài đăng trong tổ: có lời tự viết và bình luận không?**

- Chỉ thẻ tự sinh + cho vía
- Thêm một dòng lời tự viết
- Thêm bình luận
- **Đề xuất:** MVP chỉ thẻ tự sinh + cho vía. Nhóm đã có chỗ nói chuyện riêng; bình luận kéo theo việc kiểm duyệt và thông báo.

**D11. Ai đặt mục tiêu thử thách tuần của tổ?**

- App tự đặt theo tổng lời hứa của cả tổ (ví dụ 85%)
- Người lập tổ tự đặt
- Tổ bỏ phiếu
- **Đề xuất:** App tự đặt. Con số phần trăm chỉnh sau khi thử với nhóm thật.

**D12. Streak tổ tính tuần đạt khi nào?**

- Mọi người đều đạt mục tiêu riêng
- Từ 80% số người đạt
- Người nghỉ có phép không tính vào mẫu số
- **Đề xuất:** Từ 80% số người đạt, và người nghỉ có phép không tính. Tổ 3 người thì nghĩa là cả ba.

**D13. Trong nhóm có ai kiêng chuyện hồn vía không?**

- Giữ tên "vía"
- Đổi tên gọi ("bóng", "hơi") nhưng giữ nguyên chuyện
- **Đề xuất:** Hỏi cả nhóm trước khi viết chữ cho onboarding. Chỉ cần một người thấy gở là đổi tên gọi.

**D14. Có cho code phần không có giao diện (B0 thử iPhone, B1 rules engine) song song với thiết kế không?**

- Có: tiết kiệm thời gian, không đụng đến giao diện
- Không: chờ duyệt hết thiết kế rồi mới code
- **Đề xuất:** Có. Quy tắc "chưa duyệt thiết kế thì chưa code" vẫn giữ cho mọi thứ có giao diện.

**D15. Các con số còn là giả định của hệ thống động lực**

- Phép nghỉ: tích 1 phép sau 4 tuần đạt, giữ tối đa 2
- Món "Tái xuất" sau 3 tuần vắng
- Mốc 10/25/50 tuần đạt cộng dồn
- **Đề xuất:** Giữ các con số của tài liệu, ghi vào file cấu hình, chỉnh sau vòng thử 4 tuần.

**D16. Ai rà nội dung an toàn và hướng dẫn kỹ thuật?**

- Vợ người dùng rà bảng đau và các màn 6.1, 6.2
- Tự đối chiếu nguồn cho 72 bài còn lại
- Phát hành trước với 18 bài đã kiểm, bài chưa kiểm ghi nhãn
- **Đề xuất:** Vợ người dùng rà phần đau; đối chiếu nguồn ưu tiên các bài mà hồ sơ phòng của nhóm thật sự dùng tới.

**D17. Thông báo đẩy có trong bản đầu không?**

- Không, để v1.1
- Có, chỉ cho "được cho vía"
- **Đề xuất:** Để v1.1. Push cần máy chủ gửi, và trên iOS chỉ chạy khi đã cài lên màn hình chính.


## 9. Giới hạn của tài liệu này

- Danh sách màn dựng từ tài liệu nghiên cứu và bản v2, chưa qua một lần dùng thử nào. Số màn sẽ đổi khi thiết kế thật.
- Số render là phép tính trên giả định (24 dáng, 12 món, 5 khung mỗi chuỗi), chưa đo.
- Công sức theo buổi làm việc là ước lượng thô.
- Hành vi lưu trữ của iOS với web app cài lên màn hình chính chưa được thử trên máy của nhóm; thứ tự màn 0.2 và cách mời vào tổ phụ thuộc phép thử đó.
- Nguyên văn PAR-Q+ và số cấp cứu 115 chưa được đối chiếu nguồn chính thức.
