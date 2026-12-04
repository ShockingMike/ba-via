# Tạ Nhỏ (app tập gym, tên cũ "Ba Vía"): hướng dẫn cho mọi phiên Claude

Người dùng làm dự án này bằng **nhiều tài khoản Claude khác nhau**. Vì vậy mọi trạng thái và quyết định phải nằm trong file của thư mục này, không nằm trong artifact hay bộ nhớ của riêng một tài khoản.

## Theo dõi tiến độ: `TRACKING.md`
- Đây là nguồn sự thật DUY NHẤT về tiến độ: 96 màn hình theo thứ tự người dùng gặp, 19 giai đoạn lộ trình, 17 quyết định.
- Khi bắt đầu phiên: đọc `TRACKING.md` để biết đang ở đâu.
- Khi xong một việc:
  - sửa cột **Trạng thái** của dòng tương ứng: `Chưa làm` · `Đang thiết kế` · `Đã thiết kế` · `Đang code` · `Xong`;
  - thêm một dòng vào **Nhật ký** (ngày, ai/nick nào, làm gì);
  - chạy `node tools/tracking-summary.js` để tính lại phần Tóm tắt.
- Khi người dùng chốt một quyết định: ghi vào cột **Đã chốt** của bảng Quyết định.
- **Màn nào thiết kế xong PHẢI có ảnh** (người dùng xem lại trên GitHub): chạy `python tools/add-shot.py <mã-màn> <ảnh-chính> [ảnh-biến-thể...]`. Script tạo `shots/<mã>.jpg`, `shots/<mã>-2.jpg`… và trang theo dõi tự hiện ảnh. Copy bản HTML bấm thử vào `prototypes/<mã>.html` (để nick nào cũng mở được trên GitHub Pages; link claude.ai chỉ mở được bằng một nick). Trong TRACKING.md, cột Ghi chú thêm `[ảnh](shots/<mã>.jpg) · [bấm thử](prototypes/<mã>.html)`. Khi báo người dùng, LUÔN đưa link bấm thử `https://shockingmike.github.io/ba-via/prototypes/<mã>.html`.
- **Trải nghiệm app** (https://shockingmike.github.io/ba-via/app.html, nút vàng trên trang theo dõi): tự ghép mọi màn "Đã thiết kế" có `prototypes/<mã>.html`, theo thứ tự TRACKING. Để màn ghép đúng, bản bấm thử phải giữ quy ước: mỗi trạng thái là một `<section class="unit">` có `<p class="cap">`; trạng thái mở đầu có chú thích kiểu "Vừa mở / Chưa chọn"; nút chính ở bước cuối hiện toast `Bản mẫu: sang <mã>.` và nút lùi hiện `Bản mẫu: về <mã>.` (trình chạy bắt toast này để chuyển màn). Mã trình chạy: `tools/app-player.html`.
- Sau khi sửa: commit và `git push` lên repo công khai `github.com/ShockingMike/ba-via`. GitHub Actions tự dựng lại trang theo dõi ở https://shockingmike.github.io/ba-via/. Nếu máy chưa có lệnh `gh`, dùng bản portable ở `tools/gh/bin/gh.exe`.
- Repo là **công khai**: không đẩy email, tên thật, khoá API hay file nặng. `.gitignore` đã chặn Blender, ảnh render và mockup HTML.
- Không đổi thứ tự hay mã màn. Muốn thêm màn mới thì thêm dòng với mã mới và ghi vào Nhật ký.

## Tài liệu chính
- `research/00-plan.md`: kế hoạch sản phẩm. `research/01-programming.md`: luật tập. `research/exercises.json`: 90 bài tập.
- `design/08-screen-plan.md` và `design/screens.json`: chi tiết từng màn (nội dung, trạng thái con, hình cần render), lộ trình, quyết định.
- `design/07-cast-pitches.md` mục C: thế giới Ba Vía (ĐÃ CHỐT). `design/06-avatar-wardrobe.md`: hệ thống tủ đồ.
- `design/screens-v2.html`: 6 màn đã duyệt hướng, kèm bộ quy tắc thiết kế ở đầu CSS. Mọi màn mới phải theo bộ quy tắc này.
- `blender/`: nhân vật nỉ len (Khăn, Bình, Găng đã duyệt, bản chốt ở `blender/via/approved/`), tủ đồ (`blender/via/wardrobe.py`), README trong `blender/via/`.

## Quyết định đã chốt (đừng hỏi lại)
- PWA chạy trên cả iPhone và Android. Mỗi người có profile riêng, check-in hằng ngày, app ra bài, có bài thay thế khi thiếu dụng cụ.
- Mỗi người lưu nhiều phòng tập. Bảng nhóm, streak nhóm và thử thách có ngay từ bản đầu (Firebase).
- **D1:** vào hội bằng **mã hội** (đăng nhập ẩn danh Firebase, không cần tài khoản). Trong mục Tôi có tuỳ chọn **nối Google** để giữ tên, bạn đồng hành, streak khi máy mất dữ liệu (chốt 2026-11-25).
- KHÔNG chia sẻ ra ngoài (không Zalo/Messenger): chỉ đăng vào nhóm trong app.
- **Tên app: "Tạ Nhỏ"** (chốt 2026-11-20, thay "Ba Vía" vì khó hiểu). Khẩu hiệu "Ai cũng bắt đầu từ quả tạ nhỏ." Ba nhân vật (Khăn, Bình, Găng) gọi chung là **bạn đồng hành** (KHÔNG gọi "nhóc tạ"; người dùng chốt 2026-11-20), chọn nhân vật = **chọn bạn đồng hành**, cổ vũ bạn = **đập tay**, nhóm = **"Hội Tạ Nhỏ [tên]"** (gọi tắt là **"hội"** ở mọi màn; KHÔNG dùng "tổ". Các màn cũ v2 và 0.4 còn chữ "tổ", cần sửa lại). KHÔNG dùng chữ "vía" trong app nữa (các tài liệu cũ vẫn gọi là vía, chỉ là tên nội bộ). Chi tiết: `design/09-naming.md`.
- **Logo: hướng C "Ba màu, một quả tạ"** (chốt 2026-11-21): một quả tạ nỉ ghép từ màu của ba bạn đồng hành. File cuối ở `design/logo/final/` (chỉ có trên máy, không đẩy lên repo). Chi tiết: `design/10-logo.md`.
- Thế giới đồ bỏ quên (tài liệu cũ gọi là "Ba Vía"), shader **nỉ/len chọc**. Mặt Găng: phương án C (quai găng làm băng đô).
- **Buổi đi bộ KHÔNG tính** vào số buổi hứa mỗi tuần N: không giữ streak, không được mảnh đồ, không tính thứ hạng nhóm (chốt 2026-11-25). Người mới chọn 5–6 buổi được gợi ý đổi lời hứa thành 3–4 buổi tạ.
- **Buổi dừng giữa chừng** (chốt 2026-11-26): đã xong ít nhất 1 bài thì TÍNH 1 buổi (giữ streak, tính vào lời hứa tuần) nhưng KHÔNG cho mảnh đồ; chưa xong bài nào thì chỉ lưu nháp, không tính.
- Mỗi buổi tập được 1 mảnh đồ, đủ mảnh thành 1 món, tối đa 1 món/tuần.
- **D2:** mỗi món đồ là một lớp render 3D nỉ riêng, có che khuất đúng, xếp chồng lên nhau trên máy. Mỗi bạn đồng hành có **6 màu cố định** (chốt 2026-11-21).
- Đồ thu thập được phải **mặc thật** lên avatar (mesh 3D gắn vào rig), không dùng icon dán đè.
- Asset làm bằng phần mềm trong máy (Blender portable ở `tools/`). Không dùng Higgsfield hay OpenArt cho app này.
- **Thiết kế xong hết rồi mới code** (D14, chốt 2026-11-21): không code phần nào, kể cả rules engine, trước khi các màn bản đầu được thiết kế và duyệt.
- **D3:** tủ đồ là đồ bỏ quên, MVP 12 món, giữ luật mảnh và mốc streak 4/12/26 tuần (chốt 2026-11-25).
- **D3 chi tiết (2026-11-26):** Khăn màu cam đứng cạnh cửa cam vẫn được; mũ lưỡi trai đội lệch sang ngang; Băng đô len 1996 cần N mảnh theo số buổi hứa mỗi tuần (3 chỉ là số của bản mẫu). Lỗi tư thế của Bình và Găng để sửa sau. Bóng gương phải đúng chuyên môn: bài nào sai thì làm lại.
- **Danh mục tủ đồ (2026-11-26, theo đề xuất):** 3 mốc streak theo phương án A: 4 tuần kính bơi, 12 tuần huy chương 2009 (nới khung avatar xuống cho lọt huy chương), 26 tuần vương miện giấy. Kỷ lục đầu tiên được tạ lon sữa. Giữ 12 món; gom đủ 6 món thường rồi mới sang bản đổi màu, không tính theo tuần (người tập đều thì rơi đúng tuần 7; người hụt tuần như Khăn mẫu vẫn nhận món thường ở tuần 7, chốt 2026-12-04), đợt sau thêm 4–5 món (ưu tiên quạt nhựa). Băng tay "Hội mình" nằm ngoài 12 món, dành cho thử thách hội. Giữ 3 bậc thường/hiếm/huyền thoại. Đổi câu chuyện Băng đô sang bản mục 3, không món nào nhắc chuyện bỏ tập.
- **Luồng xong buổi (2026-11-30, duyệt cùng 1.5–1.6c):** chuỗi tuần chỉ đếm tuần đã đủ buổi, nhảy số ngay ở buổi làm đủ tuần. Một buổi vừa chạm mốc vừa đầy thanh: 1.6 → 1.6c → món mốc → món thường → 1.6b → 1.1. Buổi thứ hai trong ngày không tính vào lời hứa tuần, không cho mảnh. 1.5 là bước riêng, một chạm rồi tự sang. Chỉ khen dữ liệu app ghi được (không khen độ sâu squat...).
- **Luồng Hội (2026-11-30):** D7 không chia sẻ phòng tập ở bản đầu (2.8 để sau, giữ thứ tự 0.10 → 0.14). D10 bài đăng có lời tự viết và bình luận (2.2 vào bản đầu, cần xoá/báo bình luận và thông báo). D11 app tự đặt mục tiêu thử thách tuần theo tổng lời hứa. D12 chuỗi tuần của hội chỉ đạt khi tất cả mọi người đạt mục tiêu riêng; người nghỉ có phép không tính vào chuỗi hội lẫn mục tiêu thử thách. Mục tiêu thử thách = 80% tổng lời hứa (tạm). Mời bạn: nút chính "Chia sẻ mã" mở bảng chia sẻ của máy, chỉ gửi mã mời (bài đăng vẫn không ra ngoài). Bài kỷ lục không ghi số kg. Bình luận bị báo: ẩn với người báo, báo cho người lập hội. Biểu tượng đập tay: bàn tay nỉ vàng. Thưởng thử thách: cả hội đều nhận, kể cả người nghỉ phép và người góp 0 buổi. Người lập hội rời thì quyền sang người vào sớm nhất; chỉ người lập hội đổi tên và mã. Người vào giữa tuần không đổi mục tiêu tuần đó. Băng tay "Hội mình": cả ba đeo ở tay; Khăn đeo ở cánh tay ngay dưới vạt mũ trùm, tay phải kéo dài 1,75 để băng cách băng cổ tay (đổi 2026-12-03, duyệt 1,75 ngày 2026-12-04; trước buộc quanh mép mũ). Ở 3.3 chạm Khăn thì Khăn giơ tay phải khoe băng; 2.3a nhịp B và G dùng dáng khoe băng có đèn rọi. Asset duyệt 2026-12-04: chìa khoá tủ số 17 có hình chìa (màu kem), ảnh nhỏ băng tay dạng vòng khép kín, quạt 2.3a cánh gỗ sẫm đầu kem, Khăn ở 2.3 mặc đồ của Hà (kính bơi, dép vàng).
- **Luồng Tủ đồ (2026-11-30, duyệt 3.1–3.3):** tên bản màu theo màu thường (tím, xanh lá, hồng…); Băng tay "Hội mình" của Khăn đeo ở cánh tay, phần lộ ra dưới vạt mũ trùm, như Bình và Găng (đổi 2026-12-03: buộc ở mép mũ trông như nhãn may, ở cỡ điện thoại chỉ còn một chấm đỏ). Tư thế đặc biệt được kéo dài tay hoặc chân nếu cần (Hà giơ tay đón quạt ở 2.3a, đã duyệt). **D5:** Tiến độ nằm trong tab Tôi (giữ 4 tab), 4.1 mở từ 5.1.
- **Cảnh 2.3a (2026-12-02, duyệt hướng v3):** khi bật được quạt, cả hội tản ra các góc phòng, mỗi người một việc theo thứ tự hội (đón gió, squat, hong khăn, ngồi quạt giấy, kéo dây, trà đá, bóng, giãn cơ, cổ vũ, tạ đòn), không xếp hạng; nghỉ có phép nằm thảm nghỉ, 0 buổi xách túi tới cửa. Một render 3D thật, không ghép ảnh, không chồng người. Nhịp 1 không đeo băng tay (để dành cho nhịp 2). Khung G: "Cả 6 người đều nhận, góp ít cũng có." (đổi 2026-12-04 theo góp ý Fable, người dùng duyệt; bản trước gọi tên Tú và Đức) (duyệt 2026-12-03).
- **Luồng Tiến độ (2026-12-01, duyệt 4.1–4.5, 4.7):** xoá buổi là xoá mềm: có Hoàn tác, lấy lại trong 30 ngày. Được xoá buổi cũ; màn xác nhận nói chuỗi tuần ngắn lại, món đã ghép giữ nguyên, chỉ bớt mảnh. Sau báo đau hạ một nấc, 2 buổi không đau chạm đỉnh khoảng số lần mới thử lại mức cũ. Chững từ 3 tuần: giữ tạ thêm 2 buổi rồi đổi số set/số lần (chờ rà chuyên môn). Cân nặng không có màu tốt/xấu, không bình luận, không quà. Sức nâng 1 lần = kg × (1 + lần/30), ghi "ước tính".
- **D6 (2026-12-01):** cho đổi bạn đồng hành sau khi đã chọn, có xác nhận; tủ đồ, mảnh, chuỗi tuần đi theo người. 5.6 Sao lưu dùng lại hình hộp đồ có sẵn.
- **Luồng Tôi và Tình huống đặc biệt (2026-12-01, duyệt 5.1–5.10, 6.1–6.16 theo đề xuất):** phép nghỉ: bắt đầu 1 phép, cứ 4 tuần đủ buổi thêm 1, giữ tối đa 2; hết phép vẫn nghỉ được nhưng chuỗi tuần tính lại, hội thấy "Nghỉ"; ốm hay chấn thương cũng dùng phép (1.2 dẫn sang 6.3). Tấm trượt lưu ngay khi bấm xác nhận; chỉ 5.3 Sửa lịch tập có nút Lưu riêng. Đổi bạn đồng hành giữ màu đang dùng, tên mới chỉ là gợi ý. Đổi số buổi/tuần: món đang gom giữ số mảnh cũ, số mới áp dụng từ món sau; số phút có hiệu lực từ tuần sau; cân nặng chỉ sửa ở 4.5. Khôi phục: buổi trùng (cùng ngày, cùng bài) giữ một, chuỗi tuần tính lại từ lịch sử đã gộp. Buổi dở giữ 7 ngày, buổi vắt qua tuần tính cho tuần bắt đầu. Không nối Google thì vào lại hội là thành viên mới. Gợi ý kỹ thuật sau 6.8 chỉ hiện ở hiệp đầu. Màn chờ Android màu #FFF1CF. 6.11 "Để sau" nhắc lại sau 3 ngày.
- **D4:** bóng trong gương làm 90 chuỗi riêng cho 90 bài, NHƯNG CHƯA LÀM: chỉ bắt tay khi người dùng bảo. Thiết kế màn dùng 1 chuỗi mẫu có sẵn (chốt 2026-11-25).
- **Thanh điều hướng** (chốt 2026-11-26): kiểu C hướng G (Tiimo). Một viên thuốc trắng nổi gồm Hôm nay · Hội · Tủ đồ, tab chọn có biểu tượng tô đậm, chữ đậm và chấm vàng. Quả cầu mặt bạn đồng hành có vòng tiến độ tuần đứng riêng bên phải là tab Tôi. Biểu tượng bộ 2 (quả tạ và mặt trời · đập tay · tủ khoá), có hiệu ứng khi chạm. File ở `design/nav-icons/`, gồm cả `nav-anim.js`.
- Hướng dẫn tập bằng "bóng trong gương" như bản v2: người dùng khen "mượt rồi".

## Cách làm việc người dùng muốn
- **Chia việc theo model (chốt 2026-11-25), mục tiêu là tiết kiệm token Fable mà chất lượng giữ nguyên hoặc tốt hơn:**
  - **Opus dựng** màn hình, viết HTML, chạy Blender, chụp ảnh. Trước khi gửi chấm, Opus phải tự soát hết `design/review-checklist.md`.
  - **Fable chỉ chấm** (so mù với ảnh app thật): một lượt ngắn, trả về điểm và danh sách lỗi. Fable cũng được dùng cho các quyết định sáng tạo lớn (nhân vật, logo, tên, phong cách).
  - Vòng lặp: Opus dựng → Fable chấm → Opus sửa → Fable chấm lại nếu điểm dưới 8/10.
  - Mỗi lỗi mới Fable bắt được thì thêm vào `design/review-checklist.md`, để lần sau Opus tự tránh.
- Không tự khen chất lượng. Trước khi đưa người dùng xem, cho một agent khác so mù với ảnh app thật (Duolingo, Finch, Gentler Streak trong `design/refs/`) rồi sửa.
- Nhân vật hay asset mới: đưa vài phương án để người dùng chọn, không tự chốt.
- Trả lời người dùng bằng tiếng Việt, gọn, dễ đọc.
