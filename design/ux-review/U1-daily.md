# U1 · Rà soát logic Nhánh 1: vòng lặp hằng ngày (2026-12-06)

Phạm vi: 1.1 → 1.2 → 1.2a/1.2b → 1.3 → 1.4 (1.4a–1.4g) → 1.5 → 1.6 → 1.6a/1.6b/1.6c → 1.7, cộng các màn nhánh 6 mà luồng này chạm vào (6.1, 6.2, 6.3, 6.4, 6.9, 6.12).

Cách trích: "1.6 D" nghĩa là file `design/ux-review/text/1.6.txt`, khung có `id="uD"`, kèm chú thích (`cap`) của khung. `CLAUDE.md:44` là số dòng thật. 06 = `design/06-avatar-wardrobe.md`, 11 = `design/11-wardrobe-catalog.md`, 08 = `design/08-screen-plan.md`.

Ba loại lệch được tách riêng:
- **Bản mẫu trái CLAUDE.md**: lỗi thật.
- **Tài liệu cũ (06/08/11) trái CLAUDE.md**: gom vào một mục đồng bộ tài liệu (U1-27).
- **Tình huống mà quyết định đã chốt chưa phủ tới**: ghi CẦN NGƯỜI DÙNG QUYẾT. Không đề xuất đảo quyết định đã chốt, chỉ nêu tình huống và hệ quả.

Tổng: 28 mục. Chặn 2 · Nặng 6 · Vừa 13 · Nhẹ 7.

---

## A. Mức chặn

### U1-01 · Mức: chặn · Buổi dở qua đêm hoặc qua tuần: không rõ lúc nào buổi được tính, và có thể "vá" tuần đã đóng
- **Người và kịch bản:** Hà (N=3) tập Chủ nhật 29/11, xong 3/6 bài rồi app bị tắt. Tuần đó mới 2/3. Một người khác bắt đầu buổi 23:55 Chủ nhật, ghi 2 set rồi để đó.
- **Các bước:** 1.4 → app tắt → sáng Thứ Hai mở app → 6.12 F → "Kết thúc buổi Chủ nhật" → 1.6. Hoặc: không mở app 8 ngày.
- **Mong đợi:** Buổi đã xong ít nhất 1 bài là buổi được tính (`CLAUDE.md:35`), nên việc tuần 23–29/11 đủ hay hụt phải xác định được lúc tuần đóng, không phụ thuộc người dùng có bấm nút hay không.
- **Thực tế:**
  - 6.12 F: "Kết thúc tại đó: vẫn tính 1 buổi cho lời hứa tuần 23–29/11, đủ 3/3". Buổi chỉ được tính khi người dùng bấm, và bấm vào Thứ Hai, sau khi tuần đã đóng. Không màn nào nói chuỗi tuần lúc 00:00 Thứ Hai là 6 hay 7, chuỗi của hội và thử thách tuần (đã chốt kết quả, có thể đã chạy 2.3a) có tính lại không, mốc 1.6c có nổ muộn không.
  - `CLAUDE.md:50` ghi "Buổi dở giữ 7 ngày"; 6.12 ghi "Nháp giữ 7 ngày (tạm)". Không nói sau 7 ngày buổi đã xong 3 bài bị xoá (mất một buổi lẽ ra được tính, có thể mất chuỗi) hay tự kết thúc.
  - 6.12 D (chưa xong bài nào) cho "Tập tiếp". Không có khung nháp của hôm trước. Bản mẫu không định nghĩa ca này; đây là suy luận theo đường bấm: nếu nháp Chủ nhật được tập nốt vào Thứ Ba và tính cho ngày bắt đầu (luật "tính cho tuần bắt đầu"), người dùng vá được tuần đã hụt: ghi 2 set tối Chủ nhật, tập nốt trong 7 ngày. Cùng cách đó cho hai buổi có mảnh trong một ngày thật (tập nốt nháp hôm qua + buổi hôm nay).
  - 1.4g Y có nút "Để đó, lát quay lại tập nốt" nhưng 6.12 B (hôm sau) "không mời tập tiếp". Người dùng được hứa một đằng, sáng hôm sau chỉ còn Kết thúc hoặc Bỏ.
- **Đề xuất sửa:** Chốt một luật duy nhất, ví dụ: (a) buổi đã xong ít nhất 1 bài tự kết thúc lúc hết ngày bắt đầu và được tính ngay cho ngày đó, tấm 6.12 hôm sau chỉ để báo và cho Bỏ; (b) nháp chưa xong bài nào chỉ tập tiếp được trong cùng ngày, sang ngày thì chỉ còn Bỏ hoặc "Bắt đầu buổi mới"; (c) mọi phép tính tuần (chuỗi cá nhân, hội, thử thách) chạy sau bước (a). Sửa câu ở 1.4g thành "hôm nay quay lại tập nốt". **CẦN NGƯỜI DÙNG QUYẾT** (chọn luật a/b hay giữ "người dùng bấm mới tính" và nói rõ hội tính lại thế nào).

### U1-02 · Mức: chặn · "Buổi thứ hai trong ngày" chưa định nghĩa: buổi đầu là đi bộ, buổi dừng, hay nháp thì sao; và 1.1 không có lối vào buổi thứ hai
- **Người và kịch bản:** (1) Sáng Hà thấy rất tệ, chọn đi bộ; tối khoẻ lại, muốn tập tạ. (2) Sáng tập 1 bài rồi phải đi (1.4g, tính 1 buổi, không mảnh); tối tập đủ một buổi. (3) Ghi 2 set rồi lưu nháp; tối đóng tấm 6.12 rồi bấm "Bắt đầu lại buổi mới" ở 1.1 phía sau. (4) Tập xong buổi sáng, tối muốn tập thêm.
- **Các bước:** (1) 1.2 → 1.2b W → 1.7 → 1.6 F → 1.1 → ? (2) 1.4g Y → 1.5 → 1.6 H → 1.1 → ? (3) 1.4g N → 1.1 → 6.12 D → "Để nháp, về Hôm nay" → 1.1 (nền của 6.12) → "Bắt đầu lại buổi mới" → 1.2 → … → 1.6 ? (4) 1.6 B → 1.1 D → ?
- **Mong đợi:** Với mỗi ca, biết 1.6 hiện khung nào (B "Tính 1 buổi · có mảnh" hay R "Không tính thêm · không có mảnh").
- **Thực tế:**
  - `CLAUDE.md:44`: "Buổi thứ hai trong ngày không tính vào lời hứa tuần, không cho mảnh." `CLAUDE.md:34`: buổi đi bộ không phải buổi được tính. Không chỗ nào nói đi bộ có chiếm chỗ "buổi thứ nhất" không. Nếu có, ca (1) mất buổi tạ thật: người mệt buổi sáng bị phạt vì đã chọn đi bộ, đúng điều D9 muốn tránh theo hướng ngược lại (lần sau họ bỏ đi bộ, hoặc cố tập tạ lúc mệt).
  - Ca (2): 1.6 R ghi "Mỗi ngày chỉ một mảnh", nhưng hôm đó chưa có mảnh nào. 06:101 ghi "tối đa 1 mảnh mỗi ngày" (cho phép mảnh ở buổi tối); `CLAUDE.md:44` thì không cho. Hai luật đá nhau đúng ở ca này.
  - Ca (3): màn 1.1 nằm dưới tấm 6.12 (cả sáu khung, `6.12.txt` dòng 23, 40, 57…) có hai nút "Tập tiếp" (→ 1.4) và "Bắt đầu lại buổi mới" (→ 1.2). Trạng thái 1.1 này không có trong tám khung của 1.1 (1.1 U là "Kết thúc buổi hôm qua" / "Bỏ hoặc xem lại buổi này"). Không nói buổi dở cũ ra sao khi mở buổi mới: nháp bị bỏ? Buổi đã xong 3 bài tự kết thúc (tính, không mảnh) rồi buổi mới thành "buổi thứ hai" không tính?
  - Ca (4): 1.6 R tồn tại, nhưng 1.1 D ("Đã tập xong hôm nay") chỉ có nút "Xem lại buổi tập". Không có đường nào tới buổi thứ hai.
- **Đề xuất sửa:** Viết bảng luật: "buổi thứ nhất trong ngày" = buổi tạ đã được tính (đủ hoặc dừng sau ít nhất 1 bài). Đi bộ và nháp không chiếm chỗ. Khi bấm "Bắt đầu lại buổi mới": nháp bị bỏ (xoá mềm); buổi đã xong ít nhất 1 bài thì hỏi "Tập tiếp buổi cũ" thay vì mở buổi mới. Thêm nút phụ "Tập thêm" ở 1.1 D nếu muốn giữ 1.6 R, hoặc bỏ 1.6 R. **CẦN NGƯỜI DÙNG QUYẾT** cho ca (1) và ca (2): buổi tạ sau đi bộ có tính không; buổi đủ sau một buổi dừng cùng ngày có mảnh không.

---

## B. Mức nặng

### U1-03 · Mức: nặng · Dừng vì đau thì mất mảnh, còn cố tập hết thì được: luật đẩy người dùng giấu đau
- **Người và kịch bản:** Người có gối đau, đang ở bài 4/6, mảnh hôm nay là mảnh cuối của món.
- **Các bước:** 1.4 → Báo đau → 1.4b C hoặc X; hoặc 1.4b "Dừng ngay" → 6.1 A → "Kết thúc buổi" → 1.1.
- **Mong đợi:** Chọn cách an toàn không bị thiệt hơn chọn cách liều.
- **Thực tế:**
  - Dừng buổi (1.4g Y, 6.1 E "tính theo luật 1.4g… không có mảnh") thì không có mảnh (`CLAUDE.md:35`, đã chốt).
  - Bản mẫu không định nghĩa "buổi đủ"; theo đường bấm thì: trong cùng buổi đó, "Bỏ bài này hôm nay" (1.4b), bớt set tới còn 1 set mỗi bài (1.4d "Bớt set cuối"), hay "Đổi bài" đều dẫn tới set cuối của bài cuối và nút "Xong buổi" (1.4 E) → buổi đủ, có mảnh. Buổi vùng đỏ 3 bài nửa số set cũng có mảnh (1.2b, 1.6 E). Buổi cắt còn 5 bài vì 45 phút (1.3 C) có mảnh.
  - Nếu đúng như vậy: người làm 5/6 bài rồi dừng vì đau thì không mảnh, người bỏ 5 bài "vì đau" rồi làm 1 set bài cuối thì có mảnh. Người đau thật học được rằng đừng bấm X, đừng bấm "Dừng ngay".
  - Bài để sau mà máy vẫn bận (1.4 Q): không có nút bỏ bài, chỉ còn X → mất mảnh dù đã xong 5/6.
- **Đề xuất sửa:** Không đảo quyết định 2026-11-26. Chỉ cần chốt cho ca an toàn: buổi kết thúc qua 6.1 hoặc qua kết quả 1.4b mức từ 5 trở lên có được coi là buổi đủ (có mảnh) không; và định nghĩa "buổi đủ" (ví dụ: đã xong từ một nửa số bài). **CẦN NGƯỜI DÙNG QUYẾT.**

### U1-04 · Mức: nặng · Đau rất nặng mà âm ỉ chỉ được "đổi bài"; đau ngực ở 1.2a được coi như đau cơ; 1.2a không có lối sang 6.1
- **Người và kịch bản:** (a) Lưng dưới "Rất đau 9–10/10", kiểu âm ỉ. (b) Trước buổi chọn "Chỗ khác" → "Ngực", "Hơi ê 1–2", "Âm ỉ".
- **Các bước:** 1.2 → dòng "Đau hôm nay" → 1.2a P → O → L → T → kết quả. Giữa buổi: 1.4b L → T → C.
- **Mong đợi:** Đau 7–10 hoặc đau ngực phải ra lời khuyên dừng hoặc đi khám, tối thiểu là 6.2; đau ngực ra 6.1.
- **Thực tế:**
  - 1.2a (JS, nhánh kết quả): mọi mức từ 5 tới 10 kiểu âm ỉ đều ra cùng một câu "đổi sang bài không đau cùng kiểu… Không có bài nào nhẹ thì bỏ bài đó hôm nay", nút "Xong" → 1.2 → tập. 1.4b tương tự (`level>=2` → "Đổi bài").
  - 1.2a O có "Ngực" trong danh sách "Chỗ khác". Ngực + 1–2 + âm ỉ → "Tập bình thường. Khăn ghi lại để theo dõi chỗ đó."
  - 6.1 C ghi "Mở trước buổi tập, từ câu hỏi đầu buổi (1.2a)", nhưng 1.2a không có nút "Dừng ngay" và JS chỉ đi 6.2 hoặc 1.2. Đường vòng duy nhất là lưng dưới: 1.2a → 6.2 C → 6.1 D. Đau ngực không có đường nào. Dòng "Đau ngực, chóng mặt, nghe tiếng rắc?" chỉ có ở 1.4b.
- **Đề xuất sửa:** Thêm dòng "Dừng ngay" của 1.4b vào 1.2a. Bỏ "Ngực" khỏi danh sách chỗ đau cơ, hoặc chọn Ngực thì sang 6.1 C. Mức 7–10 bất kể kiểu đau: không tập vùng đó hôm nay và mời xem 6.2. Đưa vào gói vợ người dùng rà (D16).

### U1-05 · Mức: nặng · Trần mảnh theo tuần đếm theo buổi hay theo mảnh? Buổi tính-không-mảnh ăn mất suất mảnh
- **Người và kịch bản:** Hà N=3. Thứ Hai tập đủ (mảnh 1). Thứ Tư dừng sau 3 bài (tính buổi 2, không mảnh). Thứ Sáu tập đủ (buổi 3, mảnh 2). Thứ Bảy tập thêm để lấy mảnh còn thiếu.
- **Các bước:** 1.6 B → 1.6 H → 1.6 A? → 1.1 F → 1.2 → … → 1.6 D.
- **Mong đợi:** Lời trên màn đúng với số mảnh thật.
- **Thực tế:** Thứ Sáu tuần đủ 3/3 buổi nhưng thanh mới 2/3: 1.6 A (đủ tuần + thanh đầy) không áp dụng, không có khung "đủ tuần, thanh chưa đầy". Thứ Bảy: 1.1 F nói "không có thêm mảnh: mỗi tuần một món thôi", 1.6 D nói "Tuần này đủ mảnh rồi", cả hai sai vì tuần này mới có 2 mảnh. 06:104 ghi "Buổi vượt quá N trong tuần: không mảnh" (đếm theo buổi), 11:62 ghi "tối đa 1 món mỗi tuần" (đếm theo món). Theo cách đếm buổi, một lần dừng giữa chừng làm món trễ một tuần và không gỡ lại được, cộng thêm lý do để không dừng (U1-03).
- **Đề xuất sửa:** Chọn trần theo mảnh: mỗi tuần tối đa N mảnh, buổi đủ nào chưa chạm trần đều có mảnh. Sửa chữ 1.1 F và 1.6 D theo số mảnh thật. Thêm khung 1.6 "đủ tuần, thanh chưa đầy". **CẦN NGƯỜI DÙNG QUYẾT** (đếm theo buổi hay theo mảnh).

### U1-06 · Mức: nặng · 1.4b nói ngược luật tăng tạ sau báo đau đã chốt
- **Người và kịch bản:** Gối đau nhẹ 3–4 giữa bài squat.
- **Các bước:** 1.4 → Báo đau → 1.4b B.
- **Mong đợi:** `CLAUDE.md:48`: "Sau báo đau hạ một nấc, 2 buổi không đau chạm đỉnh khoảng số lần mới thử lại mức cũ."
- **Thực tế:** 1.4b B: "Giảm tạ còn 10 kg (bớt khoảng 20%)… Hôm nay không tăng tạ bài này, và lần sau Khăn vẫn tăng tạ như bình thường." Hai câu trái nhau; 6.2 E lại theo luật 2 buổi.
- **Đề xuất sửa:** Đổi câu ở 1.4b theo `CLAUDE.md:48`: "Lần sau Khăn giữ mức nhẹ này; hai buổi không đau thì thử lại mức cũ." Nếu mức 1–2 không kích hoạt luật này thì ghi rõ ngưỡng.

### U1-07 · Mức: nặng · Chuỗi phần thưởng 1.6 → 1.6c → 1.6a → 1.6b không có trạng thái "đang chờ": thoát giữa chừng thì mất khoảnh khắc và món kế tiếp không ai chọn
- **Người và kịch bản:** Người bấm lung tung hoặc bị gọi điện: ở 1.6 A vuốt tắt app; hoặc tới 1.6b thì tắt.
- **Các bước:** 1.6 A → (tắt app) → mở lại → 1.1 ?; hoặc 1.6a A → 1.6b T → (tắt app) → hôm sau tập → 1.6 ?
- **Mong đợi:** Món đã đủ mảnh vẫn về tủ; lần mở sau chạy lại màn nhận món; luôn có một "món đang gom" để mảnh sau rơi vào.
- **Thực tế:** 1.6 A chỉ có một nút đi tiếp "Nhận món"; 1.6a chỉ có "Cất vào tủ / Đeo luôn" (đều → 1.6b); 1.6b không có nút lùi, không có "để sau", nút "Gom món này" bị khoá tới khi chọn. Không màn nào (1.1, 3.1, 6.x) vẽ trạng thái "có món chưa nhận" hay "chưa chọn món kế tiếp". Buổi tới, thẻ mảnh của 1.6 ("Đang gom …") không có gì để hiện. Tương tự, kết thúc qua 6.1 ("bỏ qua 1.5 và các màn ăn mừng") vào đúng buổi làm đủ tuần thứ 4 thì Kính bơi không có màn nào trao.
- **Đề xuất sửa:** Phần thưởng ghi xuống máy ngay khi bấm "Xong buổi" ở 1.4, các màn 1.6x chỉ là trình chiếu. Thêm luật "phần thưởng chưa xem thì chạy lại khi mở app" và một khung 1.1 "Chọn món kế tiếp" (hoặc app tự chọn món đầu danh sách, đổi được ở 3.1).

### U1-08 · Mức: nặng · Sửa số không có chặn, gõ nhầm tạo kỷ lục giả và quà không thu hồi
- **Người và kịch bản:** Người mới gõ "125" thay cho "12,5" ở 1.4d; hoặc bấm − về 0 lần rồi "Xong set".
- **Các bước:** 1.4 M → chạm số → 1.4d C → gõ → "Xong" → 1.4e F → 1.6 → 1.6c R → 1.6a T.
- **Mong đợi:** Số vô lý bị hỏi lại; kỷ lục tính trên số đã chốt cuối buổi.
- **Thực tế:** JS 1.4d nhận mọi chuỗi tới 5 ký tự, kể cả rỗng; 1.4 cho số lần và kg xuống 0 (`Math.max(0, …)`). 1.4e hiện ngay sau set. "Kỷ lục đầu tiên" cho Tạ lon sữa một lần duy nhất (11:65), và 06 luật 10 "Không món nào bị thu hồi". Bài kỷ lục còn đăng lên hội (1.6c "Gửi vào hội"). Sửa lại số sau đó thì kỷ lục và quà ra sao: không nói. Ngoài ra 1.4d chỉ liệt kê set của bài đang tập: sang bài sau rồi thì không sửa được set gõ nhầm của bài trước trong buổi.
- **Đề xuất sửa:** Hỏi lại khi số lệch quá 2 lần so với lần trước hoặc bằng 0. Thẻ 1.4e vẫn hiện tại chỗ, nhưng quà kỷ lục đầu tiên và bài đăng chỉ chốt ở 1.6 theo số cuối cùng. Cho mở 1.4d của bài đã xong từ danh sách bài (1.3 M).

---

## C. Mức vừa

### U1-09 · Mức: vừa · 1.1 thiếu ba trạng thái sau lựa chọn trong ngày, và "Xem lại buổi tập" dẫn nhầm màn
- **Người và kịch bản:** Người vùng đỏ chọn "Nghỉ hôm nay"; người vừa đi bộ xong; người tập xong muốn xem lại.
- **Các bước:** 1.2b R → 1.1 ?; 1.7 → 1.6 F → 1.1 ?; 1.1 D → "Xem lại buổi tập" → 1.3.
- **Mong đợi:** Sau mỗi lựa chọn trong ngày, 1.1 phản ánh đúng lựa chọn đó; "Xem lại" mở chi tiết buổi vừa tập.
- **Thực tế:** 1.1 có tám khung, không khung nào là "hôm nay đã chọn nghỉ" hay "hôm nay đã đi bộ". Về 1.1 A thì nút vẫn là "Vào tập" và Khăn vẫn "giữ chỗ cạnh gương", trái với lời "Mai Khăn xếp lại buổi cho chủ" ở 1.2b. 1.1 D dẫn sang 1.3, nhưng 1.3 không có khung "buổi đã xong" (khung gần nhất là M "mở giữa buổi", nút "Tập tiếp"); màn đúng là 4.3.
- **Đề xuất sửa:** Thêm khung 1.1 "Hôm nay nghỉ theo ý chủ" (vẫn có nút phụ "Đổi ý, vào tập") và "Đã đi bộ hôm nay". Đổi đích của 1.1 D sang 4.3.

### U1-10 · Mức: vừa · "Nghỉ hôm nay" khi ốm dẫn thẳng vào xin nghỉ cả tuần, tốn một phép
- **Người và kịch bản:** Thứ Sáu, đã tập 2/3, hôm nay sốt nhẹ.
- **Các bước:** 1.2 → "Đang ốm, có sốt" → kết quả V → nút "Nghỉ hôm nay" → 6.3 F.
- **Mong đợi:** Nút làm đúng điều nó ghi: nghỉ hôm nay, không tốn phép; xin nghỉ cả tuần là lựa chọn riêng.
- **Thực tế:** Nút ghi "Nghỉ hôm nay" nhưng JS sang 6.3 ("Bản mẫu: sang 6.3"), vào thẳng bước xem lại "Nghỉ tuần này · Dùng 1 phép". 6.3 không có lựa chọn "chỉ nghỉ hôm nay, không dùng phép". Muốn thoát phải bấm lùi nhiều lần về 1.1. Người hết phép còn thấy 6.3 G "chuỗi tính lại từ đầu": có lý do để trả lời "Mệt" thay vì "Đang ốm" rồi vào tập.
- **Đề xuất sửa:** Kết quả ốm có hai nút: chính "Nghỉ hôm nay" (→ 1.1 khung nghỉ theo ý chủ), phụ "Xin nghỉ cả tuần" (→ 6.3).

### U1-11 · Mức: vừa · 1.1 F hiện "6 tuần liền" sau khi tuần đã đủ
- **Người và kịch bản:** Hà, Thứ Bảy 28/11, đã đủ 3/3.
- **Các bước:** 1.6 A (Thứ Sáu, "6 → 7 tuần liền") → 1.1 F.
- **Mong đợi:** `CLAUDE.md:44`: chuỗi "nhảy số ngay ở buổi làm đủ tuần" → 7.
- **Thực tế:** 1.1 F: "3/3 buổi" nhưng chip vẫn "6 tuần liền". 1.6 D (buổi tập thêm cùng ngày đó) ghi "7 tuần liền". Hai màn kề nhau lệch số.
- **Đề xuất sửa:** 1.1 F ghi "7 tuần liền".

### U1-12 · Mức: vừa · Nhiều mốc trong cùng một buổi: chưa có thứ tự
- **Người và kịch bản:** Người tập 1 buổi/tuần: buổi thứ 10 cũng là "10 tuần giữ lời hứa" (1.6c D và W), và tuần nào thanh cũng đầy. Người N=3: buổi làm đủ tuần 4 có thể trùng kỷ lục đầu tiên.
- **Các bước:** 1.6 → 1.6c ? → 1.6c ? → 1.6a → 1.6a → 1.6b → 1.1.
- **Mong đợi:** Mọi tổ hợp mốc và món trong một buổi có thứ tự màn xác định.
- **Thực tế:** `CLAUDE.md:44` chỉ chốt một ca: "1.6 → 1.6c → món mốc → món thường → 1.6b → 1.1". 1.6c mỗi khung một mốc, không có khung gộp hay luật xếp hàng. 1.6a R luôn nói "tiếp theo là món thường của tuần này", kể cả khi chạm mốc mà thanh chưa đầy (xem U1-05). 1.6 không có khung "có kỷ lục đầu tiên" (khung C là "không phải lần đầu"), nên lời hứa "một món quà hiếm chờ ở cuối buổi" của 1.4e F không có nút nào ở 1.6 dẫn tới 1.6c R.
- **Đề xuất sửa:** Luật: tối đa một màn 1.6c mỗi buổi, gộp các mốc không quà thành dòng phụ; thứ tự quà: mốc chuỗi → kỷ lục đầu tiên → món thường. 1.6a R đi tiếp theo trạng thái thật của thanh. Thêm khung 1.6 cho kỷ lục đầu tiên.

### U1-13 · Mức: vừa · Hết bản màu thì sao: 1.6, 1.6b, 1.1 không có trạng thái "đã có hết"
- **Người và kịch bản:** Người tập đều nhiều tháng.
- **Các bước:** 1.6b A (bản màu) lặp lại → hết.
- **Mong đợi:** Có trạng thái cho lúc không còn gì để gom.
- **Thực tế:** 1.6b có bốn khung: còn từ 3 món thường, còn ít hơn 3, đã chọn, bản màu. Luật 2026-12-04 (sang bản màu sau khi đủ 6 món thường, `CLAUDE.md:43`) được vẽ đúng ở 1.6a C, 1.6b A, 1.6 D. Nhưng không có khung "hết cả bản màu". Theo 3.2 ("gốc + 3 màu", "Bản màu · có 1/4") thì có 6 × 3 = 18 chu kỳ bản màu; con số này là bản nháp, chưa thấy chốt ở 11. Khi hết: thẻ mảnh ở 1.6 hiện gì, 1.1 D "1 mảnh mới" nói gì, 1.6b bày gì. Cũng chưa có khung 1.6b khi chỉ còn đúng 1 món (bắt chọn một ô duy nhất).
- **Đề xuất sửa:** Thêm khung "Tủ đã đủ, chờ đợt món mới": thẻ mảnh thành thẻ lời khen (giống khung K "Tủ đồ đang tắt"), mảnh vẫn đếm để dành cho đợt sau hay không thì **CẦN NGƯỜI DÙNG QUYẾT**. Còn 1 món thì bỏ qua 1.6b, tự gom món đó.

### U1-14 · Mức: vừa · Tuần nghỉ có phép: tập vẫn được nhưng 1.6 không có khung; 1.1 không có lối xin nghỉ và huỷ nghỉ
- **Người và kịch bản:** Người xin nghỉ tuần vì công tác, giữa tuần về sớm và tập một buổi.
- **Các bước:** 1.1 X → "Tập thêm hôm nay" → 1.2 → … → 1.6 ?
- **Mong đợi:** Buổi trong tuần nghỉ có màn kết thúc nói đúng luật; xin nghỉ và huỷ nghỉ mở được từ 1.1 như 6.3 mô tả.
- **Thực tế:** 6.3 ghi "Buổi tập được ghi lại, chỉ không tính vào lời hứa tuần" và "tuần nghỉ không có mảnh". 1.6 có 15 khung, không khung nào cho ca này (dòng "tính gì" phải là "Ghi vào sổ · tuần nghỉ, không tính, không mảnh"). 1.2b vẫn in cứng "Tính 1 buổi · 1 mảnh" cho buổi rút gọn, sai trong tuần nghỉ, khi tuần đã đủ và ở buổi thứ hai trong ngày. 6.3 nói "mở từ thẻ Hôm nay (1.1)" và "Đổi ý thì huỷ ở thẻ Hôm nay", nhưng 1.1 (cả tám khung) chỉ có nút sang 1.2, 1.3, 1.6, 6.12 và dải 6.11; không có lối sang 6.3.
- **Đề xuất sửa:** Thêm khung 1.6 "buổi trong tuần nghỉ". Dòng kết quả ở 1.2b lấy theo trạng thái thật. Thêm ở 1.1 một lối nhỏ "Xin nghỉ tuần này" (khung A, R) và "Huỷ nghỉ" (khung X).

### U1-15 · Mức: vừa · Đi bộ: 1.7 nói mở từ 1.1 ngày nghỉ nhưng 1.1 không có nút; người chỉ đi bộ phải khai "Rất tệ"
- **Người và kịch bản:** Người chỉ đi bộ; người muốn đi dạo ngày nghỉ.
- **Các bước:** 1.1 R → ? → 1.7 B.
- **Mong đợi:** Vào được 1.7 từ 1.1 ngày nghỉ như 1.7 B mô tả, không cần khai sai sức khoẻ.
- **Thực tế:** 1.7 B: "Vừa mở từ 1.1 (ngày nghỉ)", `data-entry="1.1"`. 1.1 R chỉ có "Tập thêm hôm nay" (→ 1.2). Đường duy nhất tới 1.7 là 1.2 → "Rất tệ" hoặc hai đêm thiếu ngủ → 1.2b → "Đi bộ". Người chỉ đi bộ phải khai sai sức khoẻ mỗi ngày, làm sai dữ liệu vùng mà app dùng để chỉnh buổi tập. Luật D9 (không tính, không mảnh) được nói nhất quán ở 1.2b, 1.7, 1.6 F: phần này đúng.
- **Đề xuất sửa:** Thêm nút phụ "Đi bộ" ở 1.1 R (và ở kết quả vùng vàng của 1.2). Người chỉ đi bộ: 1.1 luôn 0/N, đúng luật; nên có một câu gợi ý đổi lời hứa (đã chốt ở `CLAUDE.md:34` cho người mới), chưa thấy ở nhánh 1.

### U1-16 · Mức: vừa · Kết quả check-in không gộp thông tin đau; chỉ khai được một chỗ đau
- **Người và kịch bản:** Hôm qua báo đau gối; hôm nay "Vẫn như hôm qua", rồi bấm "Như mọi khi". Hoặc khai gối đau nhẹ ở 1.2a rồi quay lại.
- **Các bước:** 1.2 P → "Vẫn như hôm qua" → S → "Như mọi khi" → G.
- **Mong đợi:** Kết quả check-in nói đúng mọi điều chỉnh của hôm nay, kể cả do đau.
- **Thực tế:** JS: bấm "Như mọi khi" gán lại toàn bộ câu trả lời mặc định, kết quả G: "Tập đúng kế hoạch. Bài nào thấy nhẹ, Khăn tăng tạ một nấc." Câu này trái với "Khăn giữ bài nhẹ cho gối" (1.2 P) và "Hôm nay không tăng tạ" (1.2a R). Dòng "Đau hôm nay" trong thẻ luôn là "Không đau"; không có khung 1.2 nào hiện chỗ đau vừa khai. 1.2a chỉ giữ một vùng (`area` là một giá trị): đau gối và vai cùng lúc thì chỉ khai được một.
- **Đề xuất sửa:** Thẻ kết quả 1.2 thêm một dòng về chỗ đau khi có. Dòng "Đau hôm nay" hiện giá trị đã khai. 1.2a cho "Thêm chỗ đau khác" ở bước kết quả.

### U1-17 · Mức: vừa · Thiếu trạng thái "lần đầu" ở 1.4 và 1.6, và buổi rút gọn ở 1.3
- **Người và kịch bản:** Người mới hoàn toàn, buổi đầu tiên; người vùng đỏ chọn buổi rút gọn.
- **Các bước:** 1.1 W → 1.2 N → 1.3 T → 1.4 ? → 1.5 → 1.6 ?; 1.2b S → 1.3 ?
- **Mong đợi:** Người mới và người chọn buổi rút gọn thấy màn đúng với tình huống của mình.
- **Thực tế:**
  - 1.4: mọi khung ghi set đều có "Lần trước …" (11 khung, không khung nào là lần đầu). Không có khung cho bài chưa có lịch sử (mức tạ gợi ý lấy từ đâu, dòng "Lần trước" hiện gì). 1.4a có "Bắt đầu với 10 kg (nam) · 6 kg (nữ)" nhưng 1.4 không dùng.
  - 1.6: mọi khung có chuỗi từ 3 trở lên. Không có khung tuần đầu (chuỗi 0, hoặc 0 → 1) và khung của người hay hụt tuần (chuỗi 0 kéo dài).
  - 1.3 có chín khung, không có "buổi rút gọn" (3 bài chính, ít lượt hơn, tạ nhẹ hơn) dù 1.2b dẫn thẳng sang 1.3 và 1.6 E có "Buổi rút gọn · 3 bài · 25 phút".
  - 1.2 Y nói "Mỗi bài bớt 1 lượt"; 1.3 Y nói "bài 3 lượt còn 2 lượt" (bài 2 lượt giữ nguyên).
- **Đề xuất sửa:** Thêm ba khung trên. Thống nhất câu vùng vàng theo 1.3.

### U1-18 · Mức: vừa · Ngày nghỉ bấm "Tập thêm hôm nay" khi tuần chưa đủ: có tính không, tập bài nào, lịch dời ra sao
- **Người và kịch bản:** Hà, Thứ Năm 26/11 (ngày nghỉ), đang 2/3, buổi kế là Thứ Sáu.
- **Các bước:** 1.1 R → "Tập thêm hôm nay" → 1.2 → 1.3 → … → 1.6.
- **Mong đợi:** Trước khi bấm, người dùng biết buổi này có tính không, là bài nào, và lịch còn lại đổi ra sao.
- **Thực tế:** Chữ "Tập thêm" gợi ý buổi ngoài lề, nhưng theo luật thì đây là buổi thứ 3: được tính, có mảnh, làm đủ tuần, chuỗi lên 7. 1.1 R không nói điều đó, và không nói buổi này là bài nào (A của Thứ Sáu kéo lên?) hay Thứ Sáu còn buổi không. Người dùng tập ba ngày liền Tư–Năm–Sáu mà không có lời nào về ngày hồi phục. Cùng nhãn "Tập thêm hôm nay" được dùng ở 1.1 F (không tính mảnh) và 1.1 X (không tính gì): ba nghĩa, một nhãn.
- **Đề xuất sửa:** Ở 1.1 R khi tuần chưa đủ: "Tập sớm buổi Thứ Sáu" + dòng "tính là buổi 3/3, Thứ Sáu thành ngày nghỉ". Giữ "Tập thêm" cho ca không tính.

### U1-19 · Mức: vừa · Đổi số buổi/tuần làm thanh mảnh lệch: hạ lời hứa thì món đang gom kéo dài nhiều tuần
- **Người và kịch bản:** Người N=6 đuối, nghe gợi ý hạ xuống 3 (6.7); món đang gom 1/6.
- **Các bước:** 5.3 → tuần sau → 1.6 B.
- **Mong đợi:** Đổi lời hứa cho vừa sức không làm chậm món đang gom; không quá 1 món mỗi tuần (`CLAUDE.md:36`).
- **Thực tế:** `CLAUDE.md:50`: "món đang gom giữ số mảnh cũ, số mới áp dụng từ món sau". Với N mới = 3, món cũ cần thêm 5 mảnh, tức gần 2 tuần; hạ từ 6 xuống 1 thì 5 tuần. Việc hạ lời hứa cho vừa sức bị phạt, trong khi 06:103 từng chọn lưu "phần của một món" chính để tránh lệch này. Chiều ngược lại (N=1 lên 6, món cũ cần 1 mảnh): nếu số buổi mới có hiệu lực ngay trong tuần thì có 2 món trong tuần đổi, vượt "tối đa 1 món/tuần" (`CLAUDE.md:36`). 1.6 không có khung nào cho thanh có mẫu số khác N (ví dụ "3/6 mảnh" khi tuần là "2/3 buổi").
- **Đề xuất sửa:** Giữ quyết định, nhưng thêm một câu ở 5.3 và 1.6 nói rõ món đang gom còn mấy mảnh; hoặc quy đổi mảnh cũ theo tỉ lệ khi đổi N. **CẦN NGƯỜI DÙNG QUYẾT** (giữ nguyên hay quy đổi theo tỉ lệ).

### U1-20 · Mức: vừa · 1.4f gợi ý mức tạ phòng không có
- **Người và kịch bản:** Phòng có tạ tay cách nhau 2,5 kg (đang cầm 12,5).
- **Các bước:** 1.4 M → hụt set đầu → 1.4f D.
- **Mong đợi:** Mức tạ app gợi ý là mức phòng có, theo bước tạ đã khai ở 0.12 hoặc 1.4c.
- **Thực tế:** 1.4f D: "Set sau nhẹ hơn chút: 12 kg… mình bớt 0,5 kg." Phòng nhảy 2,5 kg thì không có quả 12 kg. 1.4b B (giảm còn 10 kg) và 6.4 ("làm tròn thành số nấc tạ của bài") thì làm đúng. 1.4c lưu bước tạ chính là để dùng ở đây.
- **Đề xuất sửa:** 1.4f làm tròn theo bước tạ của phòng; nếu một nấc là quá nhiều (trên 10%) thì giữ tạ và bớt số lần đích.

### U1-21 · Mức: vừa · Buổi tập không có giới hạn thời gian treo; Wake Lock giữ màn sáng cả đêm; số phút của buổi tạm dừng tính thế nào
- **Người và kịch bản:** Người quên bấm, để máy ở màn nghỉ rồi về nhà.
- **Các bước:** 1.4 R → (không làm gì) …
- **Mong đợi:** Buổi bị bỏ quên tự dừng sau một lúc; số phút và ngày của buổi có luật rõ.
- **Thực tế:** 1.4 "Màn hình luôn sáng khi đang tập (Wake Lock)". Không có ngưỡng "lâu không ghi set" để nhả Wake Lock và hỏi lại. 1.7 thì có ("quá 2 giờ thì hỏi lại số phút thật"). 1.6 in "52 phút" và đăng lên hội; buổi tạm dừng 2 tiếng rồi tập tiếp (6.12 A) ra bao nhiêu phút: không nói. Không màn nào nêu buổi bắt đầu 23:30, xong 00:20 tính cho ngày nào (chỉ có luật cho tuần, `CLAUDE.md:50`).
- **Đề xuất sửa:** Sau 20–30 phút không ghi set: nhả Wake Lock, lần chạm sau mở 6.12 A. Số phút = tổng thời gian có hoạt động. Ghi rõ buổi tính cho ngày bắt đầu.

---

## D. Mức nhẹ

### U1-22 · Mức: nhẹ · Một buổi có thể sinh 3–4 bài đăng
- **Người và kịch bản:** Hà, buổi làm đủ tuần 4, thanh đầy.
- **Các bước:** 1.6 P "Gửi vào hội" → 1.6c A "Gửi vào hội" → 1.6a R "Gửi vào hội" → 1.6a (món thường) "Gửi vào hội".
- **Mong đợi:** Một buổi tập là một bài trên bảng tin của hội.
- **Thực tế:** Mỗi màn có nút gửi riêng và lời xác nhận riêng ("Đã gửi mốc vào hội", "Đã gửi vào hội. Cả hội sẽ thấy món mới").
- **Đề xuất sửa:** Một buổi một bài; lần bấm sau gộp mốc và món vào bài đã đăng.

### U1-23 · Mức: nhẹ · 1.5 tự sang 1.6 sau 0,9 giây, chạm nhầm không sửa được
- **Người và kịch bản:** Người chạm nhầm "Quá sức" khi định chạm "Vừa".
- **Các bước:** 1.5 A → chạm → 1.5 Q → tự sang 1.6.
- **Mong đợi:** Sửa được câu trả lời, vì nó quyết định lần sau có tăng tạ không.
- **Thực tế:** Chọn xong là ẩn "Bỏ qua" và chuyển màn sau 900 ms (JS 1.5); "Lần sau không tăng tạ". 1.6 không có nút lùi.
- **Đề xuất sửa:** Cho sửa ở 4.3, hoặc 1.6 có dòng nhỏ "Buổi này: Quá sức · sửa".

### U1-24 · Mức: nhẹ · Bản mẫu thiếu hoặc lệch vài đường nối
- **Người và kịch bản:** Người bấm thử mọi nút trên bản bấm thử.
- **Các bước:** 1.4 → chạm con số; 1.4 → danh sách bài; 1.4b → "Chỗ khác" → "Nhói, buốt"; 6.12 B → đóng tấm.
- **Mong đợi:** Mỗi đường mà mô tả màn nhắc tới đều bấm được, và hai màn tả cùng một trạng thái thì giống nhau.
- **Thực tế:**
  - 1.4 → 1.4d: không phần tử nào trong 1.4 dẫn sang 1.4d (chỉ có `data-sheet` 1.4a, 1.4b, 1.4g).
  - 1.4 → 1.3 M (danh sách bài giữa buổi): không có nút; nút lùi của 1.3 M ghi "về 1.2" thay vì 1.4.
  - 1.4b: "Chỗ khác" + "Nhói, buốt" làm JS lỗi (`NAME[area].toLowerCase()` với vùng không có tên), không ra kết quả. 1.4b cũng không có bước danh sách "Chỗ khác" như 1.2a.
  - 6.12 B và F: tấm nói "không mời tập tiếp", nhưng màn 1.1 phía sau tấm vẫn có nút chính "Tập tiếp" (→ 1.4) và "Bắt đầu lại buổi mới". 1.1 U (cùng trạng thái) thì là "Kết thúc buổi hôm qua".
  - 1.1 U và 6.12 B → 1.6 bỏ qua 1.5; 1.4g → 1.5 → 1.6 thì không. 1.6 H in "Nay" trên hàng ngày cho buổi của hôm qua.
- **Đề xuất sửa:** Nối các đường trên; nền của 6.12 dùng đúng khung 1.1 tương ứng (A/C/D: "Tập tiếp"; B/F: như 1.1 U).

### U1-25 · Mức: nhẹ · 1.4c: đóng tấm bằng chạm nền không rõ là "bỏ qua" hay "chưa hỏi"
- **Người và kịch bản:** Người lần đầu dùng tạ tay ở phòng, chạm ra ngoài tấm; hoặc gõ số lạ vào "Số khác".
- **Các bước:** 1.4 nghỉ → 1.4c D → chạm nền, hoặc gõ 0 / 500 → "Lưu".
- **Mong đợi:** Biết app sẽ dùng bước tạ nào và có hỏi lại không; số vô lý bị chặn.
- **Thực tế:** Chạm nền, "Chưa biết" và "Lưu" đều về 1.4 (JS 1.4c). Ô "Số khác" nhận mọi số. Thanh đòn có câu thứ hai (đĩa nhỏ nhất) được nhắc trong khung B nhưng chưa vẽ.
- **Đề xuất sửa:** Chạm nền = "Chưa biết" (có dòng báo như khung S); chặn số ngoài khoảng 0,25–50 kg; vẽ câu đĩa nhỏ nhất.

### U1-26 · Mức: nhẹ · Người hứa 1 buổi/tuần mà thật ra tập 3 buổi: không có gợi ý nâng lời hứa
- **Người và kịch bản:** Người hứa 1 buổi, tuần nào cũng tập 3.
- **Các bước:** 1.6 A (buổi 1) → 1.1 F sáu ngày còn lại → 1.6 D hai lần mỗi tuần.
- **Mong đợi:** App nhận ra lời hứa đang thấp hơn thói quen thật và mời chỉnh.
- **Thực tế:** 1.1 F và 1.6 D lặp lại "không có thêm mảnh". Có 6.7 gợi ý giảm số buổi; nhánh 1 không có chiều tăng.
- **Đề xuất sửa:** Sau 2–3 tuần liền vượt lời hứa, 1.6 D thêm một dòng mời nâng lời hứa (không ép).

### U1-27 · Mức: nhẹ · Tài liệu cũ còn trái CLAUDE.md (đồng bộ tài liệu)
- **Người và kịch bản:** Người code đọc 06/08/11 để viết rules engine.
- **Các bước:** Đọc 08 mục 1.2b, 1.7, 1.1, 1.4, 1.6a; 06 mục 3.1.
- **Mong đợi:** Tài liệu đặc tả nói cùng luật với CLAUDE.md.
- **Thực tế:**
  - 08 mục 1.2b: "buổi nào ghi được cũng tính là đến tập" và "QUYẾT ĐỊNH MỞ (D9)"; 08 mục 1.7: "có tính buổi đạt hay không theo D9"; 06:100: đi bộ vùng đỏ "cũng nên tính". Trái `CLAUDE.md:34`.
  - 06:101–103: mảnh = 1/N theo N lúc tập, lưu "phần của một món". Trái `CLAUDE.md:50`.
  - 08 mục 1.1: buổi dở dang có nút "Tập tiếp"; bản mẫu 1.1 U mặc định "Kết thúc buổi hôm qua".
  - 08 mục 1.4 (ghi chú) gọi kỷ lục tại chỗ là "1.4f"; 08 mục 1.6a ghi nút "Giữ nguyên", bản mẫu là "Đeo luôn".
  - 08 và 06 còn dùng "vía", "tổ", "streak".
- **Đề xuất sửa:** Sửa 08/06/11 theo CLAUDE.md trước khi viết spec kỹ thuật.

### U1-28 · Mức: nhẹ · Số liệu mẫu lệch giữa các màn (bảng ở mục E)
- **Người và kịch bản:** Hà, buổi Toàn thân B Thứ Tư 25/11, đi từ 1.1 tới 1.6.
- **Các bước:** 1.1 A → 1.3 G → 1.4 → 1.4c → 1.4e → 1.6 B/C; 1.1 U so với 6.12 B.
- **Mong đợi:** Cùng một buổi thì tên bài, số set, mức tạ giống nhau ở mọi màn.
- **Thực tế:** Bài và số set của 1.4/1.6 không khớp danh sách 1.3 (15 set ở 1.3, 17 set ở 1.6; 1.4 bài 1 là squat, 1.3 bài 1 là gập hông). Kỷ lục "nặng hơn lần trước 2,5 kg" trong khi 1.4 ghi lần trước cùng 12,5 kg. 1.1 U đặt buổi dở vào Thứ Ba (ngày nghỉ), 6.12 B đặt vào Thứ Tư. Đây là dữ liệu mẫu, không phải luật.
- **Đề xuất sửa:** Dùng một bộ dữ liệu mẫu chung cho nhánh 1 (như data4x, data6x của nhánh 4 và 6).

---

## E. Chuỗi số từ 1.1 tới 1.6c

### Hà + Khăn, N = 3, tuần 23–29/11 (người tập đều, bộ dữ liệu chính của bản mẫu)

| Bước | Buổi tuần | Chuỗi | Mảnh / món | Phút · bài · set | Khớp? |
|---|---|---|---|---|---|
| 1.1 A (Thứ Tư, trước tập) | 1/3 | 6 | chưa hiện | Toàn thân B · 6 bài · ~50 phút | gốc |
| 1.2 S → G | — | — | — | 60 phút có sẵn | khớp |
| 1.3 G | — | — | — | B · 6 bài · ~50 phút · 15 set (3+3+3+2+2+2) | khớp 1.1 |
| 1.4 M… | — | — | — | Bài 1/6 là Squat ôm tạ; 1.3 ghi bài 1 là Gập hông với tạ tay | **lệch** (U1-28) |
| 1.4c | — | — | — | "Bài 2/6 Đẩy tạ trên ghế dốc 8 kg/tay"; 1.3: bài 5, 7 kg/tay | **lệch** |
| 1.4e K / 1.6 C | — | — | — | "12,5 kg × 12, nặng nhất", "nặng hơn lần trước 2,5 kg"; 1.4 ghi lần trước 12,5 | **lệch** |
| 1.5 | — | — | — | — | khớp |
| 1.6 B | 2/3 | 6 | Chìa khoá tủ số 17 · 2/3 · +1 | B · 52 phút · 6 bài · 17 set; "Squat thêm 2 lần" (B không có squat ở 1.3) | buổi, chuỗi, mảnh khớp; set và bài **lệch** |
| 1.1 D | 2/3 | 6 | "Mảnh thứ 2", "1 mảnh mới" | 6 bài · 52 phút | khớp 1.6 B |
| 1.1 R (Thứ Năm) | 2/3 | 6 | — | buổi kế Thứ Sáu, A | khớp |
| 1.6 A (Thứ Sáu) | 3/3 | 6 → 7 | Chìa khoá · 3/3 · "Đủ mảnh rồi!" | A · 52 phút · 6 bài · 17 set | khớp luật `CLAUDE.md:44` |
| 1.6a A | — | — | Chìa khoá · Thường · Đủ 3 mảnh | — | khớp |
| 1.6b A | — | — | "Đủ 6 món thường rồi": bày 3 bản màu | — | khớp luật 2026-12-04 |
| 1.1 F (Thứ Bảy) | 3/3 | **6** | "mỗi tuần một món thôi" | — | **lệch**: phải là 7 (U1-11) |
| 1.6 D (tập thêm Thứ Bảy) | 4 buổi | 7 | Dép tổ ong hồng · 0/3 · không thêm mảnh | A · 48 phút | khớp 1.6b A |

Kết luận: buổi, mảnh, món và chuỗi khớp suốt chuỗi, trừ chip chuỗi ở 1.1 F. Phút khớp. Tên bài và số set lệch ở 1.4 và 1.6.

### Người dừng giữa chừng (cùng tuần)

| Bước | Số liệu | Khớp? |
|---|---|---|
| 1.4g Y | bài 3/6 · "Đã ghi 7 set · xong 2/6 bài" | khớp 6.12 C (2/6, 7 set) |
| 1.5 S | "Dừng ở bài 4/6" | khớp 1.6 H, lệch 1.4g Y (hai ví dụ khác nhau) |
| 1.6 H | "Xong 3/6 bài · Dừng ở bài 4 · 31 phút · 9 set" · 6 tuần · 1/3 mảnh · "Tính 1 buổi · không có mảnh" | khớp 6.12 A (3/6, 9 set) và `CLAUDE.md:35` |
| 6.12 A/B/F | "vẫn tính 1 buổi… không được mảnh đồ" | khớp 1.4g |

### Tuần thứ 4 (mốc + thanh đầy)

| Bước | Số liệu | Khớp? |
|---|---|---|
| 1.6 P | 3 → 4 tuần liền · Túi bao tử 3/3 · nút "Xem mốc" | khớp |
| 1.6c A | 4 tuần liền · quà Kính bơi lạc bể (Hiếm) · "Nhận quà" | khớp 11:64 |
| 1.6a R | Kính bơi · "Quà mốc 4 tuần liền" · tiếp: "món thường của tuần này, rồi chọn món kế tiếp" | khớp `CLAUDE.md:44`; chưa có khung 1.6a cho Túi bao tử |
| 1.6b F ("tuần 5") | còn Cốc trà đá, Chìa khoá | khớp: 4 món thường đã có sau tuần 4 |

### Kỷ lục đầu tiên
1.4e F ("12,5 kg × 12 · một món quà hiếm chờ ở cuối buổi") → 1.6 (thiếu khung, U1-12) → 1.6c R (cùng số 12,5 × 12) → 1.6a T (Tạ lon sữa, "Cầm luôn" → 1.1, không qua 1.6b: đúng vì nằm ngoài lộ trình).

### Đi bộ
1.2b W ("Không tính vào lời hứa tuần") → 1.7 ("Ghi vào sổ · không tính lời hứa tuần") → 1.6 F ("Đi bộ · 25 phút · Không tính vào lời hứa tuần · Đi bộ không có mảnh · 6 tuần liền · 1/3 mảnh giữ nguyên"). Khớp D9 ở cả ba màn.

---

## F. Các đường đã đi (23 đường)

Đã đi và **không thấy lỗi logic** (ngoài các mục đã ghi mã):
1. **Hà, ngày tập bình thường, một chạm:** 1.1 A → 1.2 S → G → 1.3 G → 1.4 (W, M, R, L, E) → 1.5 V → 1.6 B → 1.1 D. Có đường tiến và lùi ở mọi bước (1.2 lùi về 1.1; 1.3 về 1.2; 1.5 về 1.4).
2. **Trả lời từng câu, vùng vàng:** 1.2 "Hôm nay khác" → Mệt hoặc ngủ ít → Y → 1.3 Y. Luật vùng trong JS: mệt = vàng, ngủ ít = vàng, rất tệ = đỏ, hai đêm ngủ ít nâng một bậc. Không có đường kẹt.
3. **Vùng đỏ → buổi rút gọn:** 1.2b S → 1.3 → … → 1.6 E. Tính buổi và có mảnh, khớp 06 luật 5 (thiếu khung 1.3: U1-17).
4. **Vùng đỏ → đi bộ:** 1.2b W → 1.7 A → C → F → 1.6 F. Khớp D9. 1.7 xử lý đủ: dưới 1 phút, dưới 20 phút, khoá máy, quên bấm Xong, thoát không lưu, nhập tay.
5. **Đau trước buổi, nhẹ:** 1.2 → 1.2a K → L → T → R → 1.2 → 1.3 P. Ngưỡng 3–4 và từ 5 khớp 08.
6. **Đau nhói, tê, lan trước buổi:** 1.2a X → 6.2 C; lối ra "Về hỏi thăm, hôm nay không tập chỗ này" → 1.2.
7. **Đau giữa buổi:** 1.4 → 1.4b A/B/C/X → 1.4 hoặc 6.2 B; "Dừng ngay" → 6.1 A → 1.1; hôm sau 6.1 E hỏi thăm; 1.2 P hỏi lại chỗ đau hôm qua.
8. **Dừng giữa chừng, đã xong ít nhất 1 bài:** 1.4 → X → 1.4g Y → 1.5 S → 1.6 H. Khớp `CLAUDE.md:35`.
9. **Dừng khi chưa xong bài nào:** 1.4g N → 1.1 → 6.12 D → "Tập tiếp" (nút trong tấm) → 1.4. Không tính, khớp.
10. **Tập tiếp trong ngày:** 6.12 A, C → 1.4 đúng bài, đúng set; set đã ghi không mất (1.4d "Mỗi set lưu ngay vào máy").
11. **Lần đầu dùng dụng cụ:** 1.4 nghỉ → 1.4c D/B/M/S → 1.4. Hỏi lúc nghỉ, có "Chưa biết" với giá trị tạm.
12. **Sửa số:** 1.4d C, O, N (sửa set đang tập, set cũ, ghi chú ghim; bớt set có hoàn tác).
13. **Kỷ lục thường:** 1.4e K, R không chặn đồng hồ nghỉ → 1.6 C.
14. **App tự chỉnh:** 1.4f D, U, K; từ chối được.
15. **Mất mạng ở phòng tập:** 1.1 W → … → 1.6 J ("buổi tập đã lưu trên máy", "Gửi khi có mạng") → 6.9 A–E. Check-in, ghi set, chuỗi, mảnh chạy trên máy.
16. **Tập nhiều hơn lời hứa / tuần đã đủ:** 1.1 F → 1.2 → … → 1.6 D. Nói rõ trước và sau buổi là không có mảnh.
17. **Người 1 buổi/tuần:** mỗi buổi là 1.6 A → 1.6a → 1.6b; Băng đô cần N mảnh (1.6a H vẽ N = 4). Người 6 buổi/tuần: buổi thứ hai trong ngày không tính nên không dồn buổi được.
18. **Tuần 4, mốc + thanh đầy:** 1.6 P → 1.6c A → 1.6a R → (món thường) → 1.6b → 1.1. Đúng thứ tự `CLAUDE.md:44`.
19. **Đủ 6 món thường → bản màu:** 1.6 A → 1.6a A → 1.6b A → 1.6 D → 1.6a C. Đúng quyết định 2026-12-04 (theo số món, không theo tuần).
20. **Quay lại sau khi vắng:** 6.4 A–D → 1.1 B → 1.2. Chuỗi mới, mảnh giữ nguyên.
21. **Chưa có hội / tủ đồ tắt / Bình / Găng:** 1.6 I, K, N, O.
22. **Bấm lùi và thoát giữa chừng ở 1.2, 1.2a, 1.2b, 1.3, 1.4a, 1.4b, 1.4c, 1.4d, 1.7:** đều có lối về, không mất dữ liệu đã ghi.
23. **Buổi vắt qua tuần:** 6.12 F tính cho tuần bắt đầu, khớp `CLAUDE.md:50` (phần chưa định nghĩa: U1-01).

### Đối chiếu 15 yêu cầu của đề bài
| Yêu cầu | Kết quả |
|---|---|
| Đau trước và trong buổi; vùng đỏ; chọn đi bộ | Đường 3–7; U1-03, U1-04, U1-06, U1-16 |
| Dừng giữa chừng (1.4g) và tập tiếp | Đường 8–10; U1-01, U1-02 |
| Buổi để qua đêm hoặc qua tuần | Đường 23; U1-01 |
| Hỏi bước tạ lần đầu (1.4c) | Đường 11; U1-25 |
| Sửa số (1.4d); kỷ lục (1.4e); tự chỉnh (1.4f) | Đường 12–14; U1-08, U1-20 |
| Mất mạng rồi đồng bộ sau | Đường 15; câu hỏi mở 4 |
| Tập hai lần một ngày | U1-02 |
| Tập nhiều hơn lời hứa | Đường 16; U1-05, U1-26 |
| Buổi vào ngày nghỉ | U1-18 |
| Tập khi tuần đã đủ | Đường 16; U1-11 |
| Cái gì tính là buổi; khi nào có mảnh, chuỗi, món; D9 | Mục E; U1-02, U1-03, U1-05, U1-14, U1-19 |
| Màn thưởng: món đủ, chạm mốc, chọn món kế | Đường 18; U1-07, U1-12 |
| Đã có đủ món thường (bản màu, 2026-12-04) | Đường 19; U1-13 |
| Chuỗi số 1.1 → 1.6c cho từng người | Mục E; U1-11, U1-28 |
| Ít nhất 12 người hoặc đường | 23 đường ở trên |

---

## G. Câu hỏi còn mở
1. **Số bản màu mỗi món** là bao nhiêu? 3.2 vẽ "gốc + 3 màu" và ghi là bản nháp; 11 không ghi con số. Cần để biết lúc nào hết món (U1-13).
2. **"Xong 1 bài"** là ghi đủ mọi set của bài (06:100) hay chỉ cần 1 set? Sau khi "Bớt set cuối" ở 1.4d thì "đủ set" là 1 set. Bài bị bỏ vì đau có tính là xong không?
3. **Người mới bắt đầu giữa tuần** (Thứ Sáu, N = 3): tuần đầu không thể đủ. Chuỗi tuần và chuỗi của hội tính tuần đó thế nào? (liên quan nhánh 0 và 2)
4. **Buổi tập lúc mất mạng vào Chủ nhật, đồng bộ Thứ Ba:** thử thách và chuỗi của hội tuần trước đã chốt, có tính lại không? (nhánh 2)
5. **Buổi vượt lời hứa** (1.6 D "Tính 1 buổi") có cộng vào thử thách tuần của hội không? Nếu có, một người có thể gánh cho cả hội.
6. **Quà kỷ lục đầu tiên** có trao không nếu buổi đó dừng giữa chừng, là buổi thứ hai trong ngày, hoặc nằm trong tuần nghỉ?
7. **Người dùng chỉnh đồng hồ máy** (lùi ngày để vá tuần): bản đầu có cần chặn không, hay chấp nhận vì là nhóm bạn quen nhau (06 mục 4, "lỗ hổng đã biết")?
8. **1.2 "Như mọi khi"** lấy từ đâu: câu trả lời của buổi gần nhất, hay giá trị cố định từ onboarding? Bản mẫu luôn là Gym Thành Công, bình thường, hơn 6 tiếng, 60 phút.
9. **Sau khi thêm phòng mới giữa check-in** (1.2 → 5.4a): quay về câu nào của 1.2? (nhánh 5)
