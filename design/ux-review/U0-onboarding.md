# U0 · Rà soát logic nhánh 0 (onboarding) và bước sang tuần đầu

Ngày soát: 2026-12-06. Phạm vi: 0.1 → 0.15, và 0.15 → 1.1 → buổi tập đầu tiên. Có đối chiếu sang 1.1, 1.2, 1.3, 1.4, 1.4c, 2.1, 2.3, 2.5, 2.7, 2.9, 5.1–5.8, 5.6a, 6.10, 6.16 để xem lựa chọn ở onboarding có được dùng không.

Nguồn đã đọc: `CLAUDE.md`, `TRACKING.md` (bảng màn, D1–D17), `design/08-screen-plan.md` (mục 0.x, 1.1–1.4), `design/11-wardrobe-catalog.md` mục 5, `research/01-programming.md` mục 9.2, toàn bộ `design/ux-review/text/0.*.txt`, `1.1.txt`, `5.3.txt`, và chú thích trạng thái cùng phần liên quan của các màn 1.x, 2.x, 5.x, 6.x nêu trên. Chưa mở ảnh trong `shots/`: mọi nhận xét dựa trên chữ và JS của prototype.

Cách ghi nguồn: `text/0.7.txt:30` là dòng 30 của file chữ; "khung X" là chú thích `<p class="cap">` của trạng thái đó.

## Tổng số

| Mức | Số lỗi |
|---|---|
| chặn | 2 |
| nặng | 8 |
| vừa | 11 |
| nhẹ | 6 |
| **Tổng** | **27** |

---

## Lỗi mức chặn

### U0-01 · chặn · iPhone: bấm "Để sau" ở 0.2 rồi cài sau thì mất sạch dữ liệu

- **Người và kịch bản:** (a) Người mới dùng iPhone, mở đường link bạn gửi trong Zalo, bấm "Để sau" cho nhanh. (b) Người dùng Safari bấm "Để sau", tập 3 tuần, rồi thấy thẻ "Cài app Tạ Nhỏ" ở tab Tôi và cài. (c) Người đổi máy bấm "Khôi phục dữ liệu" ngay ở 0.1, trước khi cài.
- **Các bước:**
  - (a) 0.1 a → 0.2 khung "iPhone · trình duyệt khác, Zalo, Messenger" → "Để sau" → 0.3 … 0.15 → 1.1, tất cả nằm trong trình duyệt nhúng của Zalo.
  - (b) 0.2 khung "iPhone · Safari" → "Để sau" → … → 5.1 khung "Chưa cài app" → 0.2 → "Mình cài xong rồi" → mở từ biểu tượng → 6.16 → 0.1 b.
  - (c) 0.1 a → "Khôi phục dữ liệu" → 5.6a → khôi phục xong trong Safari → về sau cài từ 5.1.
- **Mong đợi:** dữ liệu đã nhập đi theo người dùng, hoặc app không cho nhập dữ liệu ở chỗ sẽ mất.
- **Thực tế:**
  - Trên iPhone, bản cài ra màn hình chính có kho dữ liệu riêng, không dùng chung với tab Safari hay trình duyệt nhúng. `08-screen-plan.md:201` đã ghi rủi ro này và nói 0.2 "phải đứng trước mọi bước nhập liệu trên iPhone".
  - Nhưng cả ba khung iPhone đều có nút "Để sau" đi thẳng sang 0.3 (`text/0.2.txt:29`, `:43`), và 5.1 mời cài sau bằng đúng câu "dữ liệu không bị mất".
  - Ở kịch bản (b), bản cài mở ra 0.1 b như người mới: mất nhật ký, chuỗi tuần, tủ đồ. Vào lại hội thì là thành viên mới (CLAUDE.md, mục "Luồng Tôi": "Không nối Google thì vào lại hội là thành viên mới").
  - Ở kịch bản (a), dữ liệu nằm trong Zalo; người dùng không có cách nào mở lại app ngoài tìm lại tin nhắn cũ.
  - Ở kịch bản (c), đường khôi phục đứng trước bước cài nên người đổi máy khôi phục vào đúng chỗ sẽ mất.
- **Đề xuất sửa:**
  - Trên iPhone chưa cài: bỏ "Để sau" ở khung Zalo/Messenger/trình duyệt khác (chỉ còn "Chép đường dẫn"). Ở khung Safari, "Để sau" phải nói rõ hậu quả, hoặc bỏ hẳn.
  - Đưa "Khôi phục dữ liệu" ra sau bước cài trên iPhone.
  - Thẻ "Cài app" ở 5.1 trên iPhone phải dẫn qua "Sao lưu trước (5.6) → cài → khôi phục (5.6a)", không dẫn thẳng về 0.2.
  - Kết quả phép thử B0 (dữ liệu Safari có theo sang bản cài không) quyết định mức độ; cho tới khi thử xong phải coi là mất. **CẦN NGƯỜI DÙNG QUYẾT:** có giữ nút "Để sau" trên iPhone không.

### U0-02 · chặn · App không hề hỏi ngày tập, nhưng 1.1 lại có "ngày nghỉ" và "buổi kế: Thứ Sáu"

- **Người và kịch bản:** mọi người dùng, ngay ngày đầu tiên sau 0.15.
- **Các bước:** 0.7 bước 1 → … → 0.15 → 1.1.
- **Mong đợi:** 1.1 biết hôm nay là ngày tập hay ngày nghỉ dựa trên dữ liệu người dùng đã cho.
- **Thực tế:**
  - 0.7 ghi rõ dải tuần chỉ là minh hoạ: "Ví dụ thôi, ngày tập chủ tự chọn" (`text/0.7.txt:30`).
  - 5.3 Sửa lịch tập cũng không có chỗ chọn ngày: ngày lấy từ bảng cứng `WD` (`text/5.3.txt:189`), chỉ đổi được số buổi và số phút.
  - Trong khi đó 1.1 có khung "Vừa mở · ngày tập theo lịch", khung "Ngày nghỉ" với "Hôm nay nghỉ · Buổi kế: Thứ Sáu" (`text/1.1.txt:36`), dải tuần gắn A/B vào T2, T4, T6, và nút đổi thành "Tập thêm hôm nay".
  - Hệ quả: không có dữ liệu nào để quyết định hôm nay 1.1 hiện khung nào. Người hứa 3 buổi nhưng tập T3, T5, T7 sẽ thấy "Hôm nay nghỉ" đúng ngày họ đi tập, và nút "Tập thêm hôm nay" gợi ý sai rằng buổi này là buổi thêm (trong khi "tập thêm" ở khung tuần đủ nghĩa là không có mảnh).
- **Đề xuất sửa:** chọn một trong hai. **CẦN NGƯỜI DÙNG QUYẾT.**
  - A: thêm bước chọn ngày vào 0.7 và 5.3 (chạm các ngày trong dải tuần), khi đó "ngày nghỉ" có nghĩa.
  - B: bỏ khái niệm ngày nghỉ theo lịch. 1.1 chỉ có "còn k buổi tuần này, buổi kế là B"; ngày nào cũng là "Vào tập" cho tới khi đủ N; khung "ngày nghỉ" chỉ hiện khi hôm nay đã tập hoặc tuần đã đủ. Cách này khớp với câu "ngày tập chủ tự chọn" hơn.

---

## Lỗi mức nặng

### U0-03 · nặng · Tuần đầu bị cụt: không có luật cho người xong onboarding giữa tuần

- **Người và kịch bản:** người mới xong onboarding tối Thứ Bảy, hứa 4 buổi, vào hội của bạn đang có chuỗi 3 tuần.
- **Các bước:** 0.7 (N = 4) → 0.14b (vào hội) → 0.15 → 1.1 khung "Tuần đầu tiên".
- **Mong đợi:** tuần đầu có mục tiêu làm được, và việc mình vào không làm hỏng chuỗi của cả hội.
- **Thực tế:**
  - Tuần chạy Thứ Hai → Chủ nhật (5.3: "từ Thứ Hai 30/11"). Mỗi ngày chỉ một buổi được tính (CLAUDE.md: "Buổi thứ hai trong ngày không tính"). Vậy Thứ Bảy còn tối đa 2 buổi: 4/4 là không thể.
  - 1.1 khung "Tuần đầu tiên" (`text/1.1.txt:120`) vẫn hiện "0/3 buổi tuần này" như một tuần đủ. Không tài liệu nào nói tuần đầu tính thế nào (tìm trong CLAUDE.md, 06, 11, 08: không có).
  - 0.15 hứa "Đủ 3 mảnh là băng đô thuộc về Khăn" và danh mục 11 ghi "Tuần 1: Băng đô len 1996": với tuần cụt thì không đúng.
  - Với hội: D12 nói chuỗi của hội chỉ đạt khi tất cả đạt mục tiêu riêng. 2.5 ghi người mới "Chuỗi bắt đầu từ tuần này". Nếu tuần cụt của người mới bị tính, một người bạn vào hôm Thứ Bảy làm đứt chuỗi của cả hội. CLAUDE.md chỉ chốt "Người vào giữa tuần không đổi mục tiêu tuần đó" (mục tiêu thử thách), chưa nói gì về chuỗi hội và xếp hạng phần trăm.
- **Đề xuất sửa:** **CẦN NGƯỜI DÙNG QUYẾT.** Gợi ý: tuần đầu là "tuần làm quen", không tính vào chuỗi cá nhân lẫn chuỗi hội, không xếp hạng; mảnh vẫn được như thường; lời hứa N bắt đầu từ Thứ Hai kế tiếp. 1.1 tuần đầu hiện "Tuần làm quen · tập được buổi nào hay buổi đó" thay cho "0/N". Nếu xong onboarding vào Thứ Hai hoặc còn đủ ngày thì tính như tuần thường.

### U0-04 · nặng · Thoát giữa onboarding rồi mở lại: không có đặc tả

- **Người và kịch bản:** người đang khai ở 0.9 thì có điện thoại, hôm sau mới mở lại; hoặc người iPhone làm đúng hướng dẫn ở 0.2 (bắt buộc phải thoát và mở lại từ biểu tượng).
- **Các bước:** 0.1 → … → 0.9 → thoát → mở app. Hoặc 0.14a (đã tạo hội) → thoát → mở app.
- **Mong đợi:** mở lại đúng bước đang dở, câu đã trả lời còn nguyên.
- **Thực tế:**
  - 6.16 chỉ có hai nhánh: "lần đầu xong thì sang 0.1" và "Mở lại khi đã dùng … vào Hôm nay (1.1)". Không có nhánh "đang dở onboarding".
  - Không màn nào trong 0.x nói câu trả lời được lưu lúc nào (lưu từng bước hay chỉ lưu ở 0.15).
  - Nếu về 0.1: người dùng trả lời lại 15 màn. Nếu vào 1.1: thiếu phòng tập, thiếu lời hứa.
  - Riêng trường hợp đã tạo hội ở 0.14a rồi thoát: hội đã có trên máy chủ, chủ hội chưa có hồ sơ. Mở lại từ đầu thì tạo thêm hội thứ hai (xem U0-07).
- **Đề xuất sửa:** lưu sau mỗi bước; mở lại thì vào đúng bước dở với một dòng "Mình làm tiếp nhé"; thêm nhánh này vào 6.16. Ghi rõ onboarding được coi là xong khi bấm "Vào Hôm nay" ở 0.15.

### U0-05 · nặng · "Chế độ nhẹ" được hứa ở 0.8a nhưng biến mất trong cả vòng tập hằng ngày

- **Người và kịch bản:** người bị huyết áp cao, trả lời "Có" ở câu 1, chọn "Tập ở chế độ nhẹ".
- **Các bước:** 0.8 → 0.8a khung "Đã chọn chế độ nhẹ" → 0.15 khung "chế độ nhẹ đang bật" → 1.1 → 1.2 → 1.3 → 1.4.
- **Mong đợi:** thấy được buổi tập khác đi thế nào: "tạ nhẹ hơn, nghỉ lâu hơn, dừng trước khi mệt" (lời của 0.8a).
- **Thực tế:**
  - Cụm "chế độ nhẹ" chỉ xuất hiện ở bốn file: 0.8a, 0.15, 5.1, 5.7. Không có ở 1.1, 1.2, 1.2b, 1.3, 1.4, 1.4e, 1.4f, 1.6, 6.8.
  - 1.3 có chín khung (hơi mệt, cắt giờ, thiếu máy, bỏ bài vì đau, deload, học kỹ thuật…) nhưng không có khung chế độ nhẹ. Dòng "vì sao khác mọi khi" của 1.3 không có lý do này.
  - Chưa có luật: nhẹ hơn bao nhiêu phần trăm, nghỉ lâu hơn bao nhiêu, có tăng tạ tự động không, có ăn mừng kỷ lục (1.4e) không, check-in "Sung" có đẩy tạ lên không. `research/01-programming.md:652` chỉ nói "cường độ nhẹ đến vừa".
  - Người dùng không kiểm được app có làm đúng lời hứa không: nói một đằng, không thấy làm.
- **Đề xuất sửa:** viết luật chế độ nhẹ (trần cường độ, không gợi ý tăng tạ nhanh, không ăn mừng kỷ lục kg). Thêm một khung ở 1.3 với dòng "Chế độ nhẹ: tạ nhẹ hơn, nghỉ lâu hơn" và một nhãn nhỏ ở 1.1. Luật cụ thể chờ người rà chuyên môn (D16).

### U0-06 · nặng · "Mới mổ, mới chấn thương" (câu 6) không dẫn tới lời khuyên hỏi bác sĩ, và 0.9 không có chỗ để khai

- **Người và kịch bản:** người mổ ruột thừa cách đây 5 tuần; hoặc người bong gân mắt cá tháng trước.
- **Các bước:** 0.8 câu 6 "Có", các câu khác "Không" → 0.9 khung "Từ câu 6 của 0.8".
- **Mong đợi:** người mới mổ được khuyên hỏi bác sĩ, và chỗ chấn thương được ghi lại để app tránh.
- **Thực tế:**
  - `route()` loại riêng câu 6 khỏi đường sang 0.8a (`text/0.8.txt:89–90`, `INJ=5`): chỉ "Có" ở câu 6 thì đi thẳng 0.9.
  - 0.9 chỉ có bốn vùng: vai, lưng dưới, cổ tay, gối. Vết mổ bụng, mắt cá, khuỷu tay, cổ, hông: không có chỗ chọn.
  - Nút "Không đau chỗ nào" vẫn bấm được và xoá gợi ý "Ở câu 6 chủ nói có chấn thương". Kết quả lưu: "không có vùng đau". App tập như người khoẻ hoàn toàn, mâu thuẫn với câu trả lời ngay trước đó.
  - Nếu câu 6 "Có" kèm một câu khác "Có": đi 0.8a → 0.9, không rõ 0.9 còn giữ lời mời chỉ chỗ đau không.
- **Đề xuất sửa:** tách câu 6 thành hai ý: "mới mổ" đi 0.8a như các câu khác; "chấn thương" đi 0.9. Ở 0.9 thêm lựa chọn "Chỗ khác" (ghi chữ tự do hoặc danh sách ngắn: cổ, khuỷu, hông, mắt cá). Khi vào từ câu 6 mà chọn "Không đau chỗ nào" thì hỏi lại một câu. Chờ người rà chuyên môn (D16) duyệt.

### U0-07 · nặng · Lập hội xong vẫn lùi lại được và lập thêm hội khác

- **Người và kịch bản:** người bấm lung tung; hoặc người lập hội xong muốn sửa tên.
- **Các bước:** 0.14 → 0.14a "Tạo hội" → khung "Tạo xong · có mã mời" → nút lùi → 0.14 → "Vào hội của bạn" → 0.14b → vào hội khác. Hoặc 0.15 → nút lùi ("về bước hội", `text/0.15.txt:92`) → 0.14 → lập hội lần hai.
- **Mong đợi:** mỗi người một hội (D8). Đã ở trong hội thì bước hội không cho lập hay vào nữa.
- **Thực tế:**
  - Nút lùi ở 0.14a luôn "về 0.14" (`text/0.14a.txt:142`), kể cả sau khi hội đã tạo. 0.14 không có trạng thái "đã có hội".
  - Hội đầu tiên thành hội mồ côi trên máy chủ, mã mời có thể đã gửi cho bạn. Bạn vào hội đó sẽ thấy chủ hội không bao giờ tập.
  - Sau khi tạo xong, đường đi tiếp duy nhất là dòng chữ nhỏ "Để sau, sang bước tiếp" (`text/0.14a.txt:31`). Nút chính là "Chia sẻ mã". Người vừa chia sẻ xong phải bấm "Để sau" để đi tiếp: chữ sai nghĩa.
  - Ở 0.14b, sau khi vào hội thành công, nút lùi đưa màn về trạng thái đang gõ mã (`text/0.14b.txt:178`): không rõ là đã rời hội hay chưa.
- **Đề xuất sửa:** sau khi tạo hoặc vào hội thành công, nút lùi biến mất hoặc chỉ về màn "đã có hội" (đổi tên được, không lập mới). Ở 0.14a khung tạo xong: nút chính "Tiếp", "Chia sẻ mã" và "Sao chép" là nút phụ trong thẻ. Lùi từ 0.15 về bước hội thì hiện hội hiện có kèm lối "Rời hội này".

### U0-08 · nặng · Đổi máy, đã nối Google, không có file: không có đường vào

- **Người và kịch bản:** người tập 3 tháng, đã nối Google ở 5.1, mua máy mới, không giữ file sao lưu.
- **Các bước:** máy mới → 6.16 → 0.1 a → "Đã dùng app rồi? Khôi phục dữ liệu" → 5.6a.
- **Mong đợi:** có nút đăng nhập Google để lấy lại tên, bạn đồng hành, chuỗi tuần, hội (đúng lời hứa của D1 và của dòng "Nối Google" ở 5.1).
- **Thực tế:**
  - 5.6a chỉ có "chọn file" và "dán bản đã chép". Không có Google.
  - "Nối lại Google" chỉ có ở 6.10, mà 6.10 chỉ mở "khi app thấy máy trống dù từng có dữ liệu". Máy mới chưa từng có dữ liệu nên không bao giờ vào 6.10.
  - Người dùng buộc phải làm lại onboarding như người mới, rồi bấm "Nối Google" ở 5.1. Lúc đó tài khoản Google đã có một danh tính cũ (tên, chuỗi, hội) và máy có một hồ sơ mới: chưa có luật gộp hay chọn.
  - Thêm: 0.1 khung c "Máy trống nhưng từng có dữ liệu" và 6.10 cùng xử lý một tình huống nhưng khác nội dung (0.1 c chỉ có file; 6.10 có file, dán, Google, bắt đầu lại). Không rõ màn nào thật sự hiện.
  - 5.6a mở từ 0.1 nhưng nút lùi ghi "lùi về 5.6".
- **Đề xuất sửa:** dòng "Đã dùng app rồi?" ở 0.1 dẫn tới 6.10 (đủ ba đường), bỏ khung c của 0.1 hoặc cho nó trỏ sang 6.10. Viết luật khi nối Google trên máy đã có hồ sơ mới: hỏi "dùng hồ sơ cũ trên Google hay giữ hồ sơ trên máy này".

### U0-09 · nặng · Lời hứa tuần được chọn trước câu hỏi sức khoẻ, sau đó không ai xem lại

- **Người và kịch bản:** (a) người mới, bệnh tim, hứa 6 buổi × 90 phút ở 0.7 rồi mới tới 0.8. (b) Người mang bầu chọn "Tôi đã hỏi bác sĩ, được tập".
- **Các bước:** 0.7 (N = 6, 90 phút) → 0.8 câu 1 "Có" → 0.8a "Tập ở chế độ nhẹ" → 0.9 → … → 0.15.
- **Mong đợi:** chế độ nhẹ hoặc câu trả lời "Có" kéo theo việc xem lại lời hứa.
- **Thực tế:**
  - Thứ tự màn là 0.7 rồi mới 0.8. 0.8a không nhắc gì tới số buổi. 0.15 khung chế độ nhẹ vẫn hiện lời hứa cũ.
  - Chuỗi tuần, mảnh đồ, xếp hạng hội đều tính theo N, nên người ở chế độ nhẹ chịu đúng sức ép 6 buổi/tuần. Đây là chỗ luật động lực đẩy ngược luật an toàn.
  - Gợi ý "Mới tập? Thử 4 buổi tạ" ở 0.7 chỉ là gợi ý; người mới vẫn giữ được 6 buổi (`STRENGTH_FOR_NEW=4`, `text/0.7.txt:194`). Điều này đã chốt, nhưng cộng với chế độ nhẹ thì thành rủi ro.
  - Kịch bản (b): "Tôi đã hỏi bác sĩ, được tập" đưa về "bài theo mục tiêu của chủ", tức bài thường. App không có điều chỉnh nào cho người mang bầu (mục tiêu "Giảm mỡ" vẫn chọn được ở 0.6).
- **Đề xuất sửa:** **CẦN NGƯỜI DÙNG QUYẾT.** Gợi ý: đưa 0.8 lên trước 0.7, hoặc ở 0.8a khi chọn chế độ nhẹ thì đề nghị lời hứa tối đa 3 buổi (người dùng vẫn tự quyết). Với mang bầu và sau sinh: giữ chế độ nhẹ kể cả khi đã hỏi bác sĩ, hoặc ghi rõ app chưa có bài riêng. Chờ người rà chuyên môn (D16).

### U0-10 · nặng · Buổi tập đầu tiên trong đời: 1.3 và 1.4 giả định đã có "lần trước"

- **Người và kịch bản:** người mới hoàn toàn, vừa bấm "Vào Hôm nay" ở 0.15 và vào tập luôn.
- **Các bước:** 0.15 → 1.1 khung "Tuần đầu tiên" → 1.2 khung "Lần đầu, chưa có mọi khi" → 1.3 → 1.4.
- **Mong đợi:** một cách bắt đầu rõ ràng khi chưa có số liệu nào.
- **Thực tế:**
  - 1.2 có khung lần đầu (tốt). 1.3 có khung "Giai đoạn học kỹ thuật" nhưng đã điền sẵn mức tạ (10 kg/tay, 25 kg…). 1.4 có 11 khung nhưng không khung nào dành cho lần đầu: mọi khung ghi set đều có dòng "Lần trước 12,5", "Lần trước 9".
  - Luật mức tạ mở đầu không có trong tài liệu. 0.5 nói giới tính "Chỉ để chọn mức tạ mở đầu" và "Bỏ trống [cân nặng] thì bắt đầu bằng mức tạ nhẹ nhất", nhưng `research/01-programming.md` không có bảng nào tính mức mở đầu từ giới tính, tuổi, cân nặng. Chọn "Không muốn nói" thì dùng mức nào: chưa có.
  - Người chọn "Đã tập" vào thẳng bài theo mục tiêu (0.6: "bài chính 3–6 lần"), nhưng app không biết họ đang nâng bao nhiêu. Gợi ý sai mức ở bài 3–6 lần là rủi ro chấn thương hoặc là vô dụng.
  - Kỷ lục: buổi đầu thì set nào cũng là số cao nhất từng ghi. Danh mục 11 nói kỷ lục đầu tiên "thường rơi vào tuần 2–5", tức buổi đầu không tính kỷ lục, nhưng không màn nào nói luật này. Nếu tính, Tạ lon sữa rơi ngay ngày đầu.
- **Đề xuất sửa:** thêm khung "lần đầu làm bài này" ở 1.4: không có "Lần trước", lời "Chọn mức chủ làm được 10 lần mà còn dư sức", số đầu tiên là mốc gốc, không phải kỷ lục. Viết bảng mức mở đầu (kể cả cho "Không muốn nói" và bỏ trống cân nặng) vào tài liệu luật tập. Với người "Đã tập": hỏi mức đang nâng ở lần đầu gặp mỗi bài chính.

---

## Lỗi mức vừa

### U0-11 · vừa · 0.10 có khung "Lấy phòng của bạn trong hội", trái D7 và không thể xảy ra

- **Người và kịch bản:** người mới ở bước phòng tập.
- **Các bước:** 0.9 → 0.10 bước 2.
- **Mong đợi:** theo CLAUDE.md: "D7 không chia sẻ phòng tập ở bản đầu (2.8 để sau, giữ thứ tự 0.10 → 0.14)".
- **Thực tế:** 0.10 khung "Bước 2 · đã vào hội: lấy phòng của bạn" có nút "Lấy phòng của bạn trong hội · Minh đã nhập Gym Thành Công, có sẵn 14 món dụng cụ" (`text/0.10.txt:87`). Ở onboarding người dùng chưa vào hội (hội là 0.14). Còn 5.4 lại ghi rõ "Không có lấy hay chia sẻ phòng với hội (D7)". Hai màn nói ngược nhau.
- **Đề xuất sửa:** bỏ khung này khỏi 0.10 ở bản đầu.

### U0-12 · vừa · Hai cái tên (tên bạn đồng hành ở 0.4, tên chủ ở 0.5): không rõ tên nào lên bảng hội, và kiểm tra trùng đặt sai chỗ

- **Người và kịch bản:** người đặt tên bạn đồng hành là "Bông", tên mình là "Minh", vào hội đã có một Minh.
- **Các bước:** 0.4 → 0.5 → 0.14b → 2.1, 2.5.
- **Mong đợi:** biết tên nào bạn bè sẽ thấy; trùng tên thì được báo đúng lúc.
- **Thực tế:**
  - 0.4 nói về tên bạn đồng hành: "Tên này hiện trên bảng hội" (`text/0.4.txt:19`). 0.5 hỏi "Tên của chủ trong tổ".
  - 2.1 và 2.5 hiện tên chủ (Hà, Minh, Tú) kèm "Khăn · hứa 3 buổi". Không rõ "Khăn" là loài hay tên riêng. 5.5 ghi: "Tên dùng đúng như 1.x–4.x đang hiện (Khăn)", tức các màn đang dùng tên loài; nếu người dùng đặt "Bông" thì chưa màn nào cho thấy nó hiện ra sao.
  - 0.4 có khung "Trùng tên bạn trong hội", nhưng ở 0.4 người dùng chưa có hội nên khung này không thể xảy ra trong onboarding.
  - Tên thật sự dễ trùng và gây nhầm trên bảng (tên chủ ở 0.5) thì không kiểm tra trùng, không giới hạn độ dài (0.4 giới hạn 16 ký tự, 0.5 không).
- **Đề xuất sửa:** nói rõ ở 0.4 và 0.5 tên nào hiện ở đâu. Chuyển kiểm tra trùng sang 0.14b (lúc vào hội) cho tên chủ. Đặt giới hạn độ dài cho tên chủ. Các màn 1.x–5.x dùng tên riêng của bạn đồng hành, không dùng tên loài.

### U0-13 · vừa · Bạn đồng hành và màu chọn trước khi vào hội, trong khi màn hội giả định mỗi người một cặp riêng

- **Người và kịch bản:** người chọn Khăn màu Bạc hà (mặc định), vào hội đã có một Khăn Bạc hà.
- **Các bước:** 0.3 → 0.4 → 0.14b → 2.3, 2.3a.
- **Mong đợi:** phân biệt được ai với ai trên thanh thử thách và trong cảnh ăn mừng.
- **Thực tế:** 2.3 khung hội 10 người ghi "cặp bạn đồng hành + màu không trùng ai" và dùng màu để tô từng đoạn thanh (`text/2.3.txt:96`). 2.5 ghi "mỗi bạn một màu". Nhưng màu được chọn ở 0.4, trước khi biết hội có ai; 0.14b không kiểm tra và không gợi ý đổi. Khăn Bạc hà là mặc định nên trùng là chuyện thường, không phải hiếm.
- **Đề xuất sửa:** ở 0.14b sau khi xem trước hội, nếu trùng cặp thì gợi ý nhẹ "Hội đã có một Khăn Bạc hà, chủ đổi màu không?" (không bắt buộc). Màn 2.3 và 2.3a phải có cách phân biệt khi trùng (tên viết tắt là đủ). **CẦN NGƯỜI DÙNG QUYẾT:** cho trùng hay không.

### U0-14 · vừa · 0.12 Bước tạ: không có "số khác", không xử lý tạ lẻ bước và phòng không có tạ

- **Người và kịch bản:** (a) phòng chung cư có tạ tay 2, 3, 5, 8, 10 kg. (b) Phòng có thanh 7 kg hoặc thanh cong. (c) Đĩa nhỏ nhất 0,5 kg hoặc 10 kg. (d) Tập ở nhà, không tích thanh đòn lẫn tạ tay.
- **Các bước:** 0.11 → 0.12.
- **Mong đợi:** khai được đúng tạ thật, đúng mục đích của màn ("gợi ý tăng tạ đúng với tạ thật").
- **Thực tế:**
  - Mỗi câu chỉ có ba mức cố định và "Chưa biết" (thanh 20/15/10; đĩa 1,25/2,5/5; tạ tay 1/2/2,5). Không có ô nhập số khác, trong khi 1.4c (hỏi lại lúc tập) lại có "một ô nhập số khác" (`text/1.4c.txt:9`). Người biết rõ số của mình ở onboarding buộc phải chọn sai hoặc chọn "Chưa biết".
  - Tạ tay lẻ bước (2, 3, 5, 8, 10) không mô tả được bằng một con số "hơn nhau mấy kg". App sẽ gợi ý quả tạ phòng không có.
  - Kịch bản (d): 0.12 "chỉ hỏi món đã tích ở 0.11". Không tích món nào thì có 0 câu hỏi; không ghi là bỏ qua màn hay hiện gì.
  - Tạ ấm và khung Smith có trong 0.11 nhưng không có câu hỏi ở 0.12 lẫn 1.4c (1.4c chỉ có tạ tay, thanh đòn, máy).
- **Đề xuất sửa:** thêm "Số khác" như 1.4c. Với tạ tay thêm lựa chọn "Tạ lẻ, không đều" để khai danh sách quả tạ (hoặc hỏi ở lần dùng đầu). Ghi rõ: không có món nào cần hỏi thì bỏ qua 0.12. Thêm tạ ấm vào 1.4c.

### U0-15 · vừa · Dụng cụ cá nhân (0.13): hứa "thêm trong Cài đặt" nhưng không màn nào sửa được

- **Người và kịch bản:** người chọn "Không mang gì", hai tuần sau mua dây kháng lực.
- **Các bước:** 0.13 khung "Không mang gì" → … → 5.8, 5.4, 5.4a.
- **Mong đợi:** thêm được dây ở Cài đặt như lời màn 0.13: "Khi nào có, chủ thêm trong Cài đặt" (`text/0.13.txt:21`).
- **Thực tế:** 5.8 Cài đặt chỉ có âm thanh, rung, màn hình sáng, nghỉ giữa set, tủ đồ, kỷ lục. 5.4 và 5.4a chỉ sửa dụng cụ của từng phòng (21 món, không có dây). Không có màn nào sửa đồ cá nhân. Dây kháng lực là thứ app khuyên dùng nhất ("có dây thì ô bài nào cũng có bài thay thế") mà khai sai là kẹt mãi.
- **Thêm:** găng tay và đai lưng được hỏi nhưng không bài nào trong `exercises.json` cần tới và không màn nào dùng lại: dữ liệu hỏi mà không dùng.
- **Đề xuất sửa:** thêm một dòng "Đồ chủ mang theo" ở 5.4 (trên danh sách phòng), mở lại 0.13. Bỏ găng tay và đai lưng khỏi 0.13, hoặc nói rõ chúng dùng để làm gì.

### U0-16 · vừa · Người không có dụng cụ gì: đi qua được, nhưng app hứa quá và khung tuần không đổi theo

- **Người và kịch bản:** người tập ở nhà, bỏ tích hết ở 0.11, chọn "Không mang gì" ở 0.13, hứa 6 buổi (Đẩy, Kéo, Chân × 2).
- **Các bước:** 0.7 (N = 6) → 0.10 "Tập ở nhà" → 0.11 bỏ tích hết → 0.12 → 0.13 "Không mang gì" → 0.15.
- **Mong đợi:** được báo thật là chương trình sẽ thiếu gì.
- **Thực tế:**
  - 0.11 không có mức tối thiểu, nút Tiếp luôn bấm được. Theo `EX` trong `text/0.11.txt`, tay không thì không có bài nào cho kéo lưng từ trên xuống, tay trước, vai giữa. Thẻ báo nói "Một sợi dây kháng lực mang theo là đủ cả" (`text/0.11.txt:152`).
  - 0.13 chọn "Không mang gì" thì Khăn nói "Không sao, Khăn vẫn chọn bài theo đồ của phòng" và đi tiếp. Lời cảnh báo ở 0.11 không được nhắc lại, 0.15 không nói gì.
  - Khung tuần chọn ở 0.7 (trước khi biết dụng cụ) có buổi "Kéo" riêng hai lần mỗi tuần. Tay không thì buổi Kéo chỉ còn một bài (kéo người nằm sấp). 1.3 có khung "mượn kiểu chuyển động khác" cho việc thiếu một máy trong một hôm, không phải cho việc cả buổi không có bài.
  - Con số "bài chủ tập được ở đây" ở 0.11 không tính dây (hỏi sau, ở 0.13) và không trừ bài bị loại vì vùng đau (0.9): số hiện ra không phải số thật.
- **Đề xuất sửa:** ở 0.13, nếu 0.11 còn nhóm động tác trống mà chọn "Không mang gì", nói thật một câu: nhóm nào sẽ không có bài. Nếu dụng cụ không đủ cho khung Đẩy/Kéo/Chân thì gợi ý khung toàn thân. Tính lại số bài ở 0.15 sau khi đã biết dây và vùng đau. **CẦN NGƯỜI DÙNG QUYẾT:** có đặt mức dụng cụ tối thiểu không.

### U0-17 · vừa · Tuổi là ô bắt buộc nhưng không luật nào dùng; chưa có quyết định cho người dưới 18 và người lớn tuổi

- **Người và kịch bản:** em 14 tuổi của một người trong nhóm; bố 68 tuổi của một người trong nhóm.
- **Các bước:** 0.5 → 0.6 → 0.7 → 0.8.
- **Mong đợi:** dữ liệu bắt buộc phải có chỗ dùng; nhóm tuổi nhạy cảm có luật riêng hoặc lời nói rõ.
- **Thực tế:**
  - 0.5 nhận tuổi 13–90 (`text/0.5.txt:97`), nút Tiếp tắt khi bỏ trống tuổi. `08-screen-plan.md:230` nói tuổi dùng "để tính mức tạ khởi điểm và bước tăng tạ", nhưng tài liệu luật tập không có chỗ nào dùng tuổi.
  - 14 tuổi chọn được "Sức mạnh · bài chính 3–6 lần", 6 buổi/tuần. 68 tuổi toàn "Không" ở 0.8 thì nhận chương trình như người 25.
  - Câu "đang mang bầu" (câu 5) hỏi cả người đã chọn Nam ở 0.5.
- **Đề xuất sửa:** **CẦN NGƯỜI DÙNG QUYẾT:** tuổi tối thiểu (16 hay 18), và người từ 60 hay 65 trở lên có mặc định chế độ nhẹ hoặc lời khuyên hỏi bác sĩ không. Nếu không dùng tuổi cho luật nào thì cho bỏ trống. Ẩn câu 5 khi giới tính là Nam.

### U0-18 · vừa · Các màn onboarding được dùng lại từ mục Tôi nhưng chưa có lối ra

- **Người và kịch bản:** người vào 5.7 bấm "Trả lời lại" câu hỏi sức khoẻ; người vào 5.4 bấm "Thêm phòng"; người ở 2.9 bấm "Lập hội mới"; người ở 5.1 bấm "Cài app".
- **Các bước:** 5.7 → 0.8 → (0.8a) → 0.9 → ?; 5.4 → 0.10 → 0.11 → 0.12 → ?; 2.9 → 0.14a → ?; 5.1 → 0.2 → ?
- **Mong đợi:** xong thì về đúng màn đã mở nó.
- **Thực tế:** mọi nút trong prototype 0.x chỉ đi theo đường onboarding: 0.9 "sang 0.10", 0.12 "sang 0.13 (dụng cụ cá nhân)", 0.14a "Để sau, sang bước tiếp" và "sang 0.15", 0.2 "Để sau → sang 0.3". Thanh tiến độ onboarding (78%, 94%…) vẫn hiện. Người sửa câu trả lời sức khoẻ từ 5.7 sẽ bị đẩy sang khai phòng tập mới. `08-screen-plan.md` có ghi "→ 0.15 (lần đầu) hoặc → 2.1" cho 0.14a/b, nhưng 0.2, 0.8, 0.9, 0.10–0.12 thì không.
- **Đề xuất sửa:** mỗi màn dùng lại có biến thể "mở từ mục Tôi": không có thanh tiến độ, nút cuối là "Xong" và về màn gốc (5.7, 5.4, 2.1, 5.1); 0.14a không có dòng "Để sau".

### U0-19 · vừa · 0.2 trên Android: thiếu trạng thái sau khi bấm "Cài app" và cho trình duyệt không cài được

- **Người và kịch bản:** người Android mở link trong Zalo hoặc Messenger; người dùng Samsung Internet hay Firefox; người bấm "Cài app" rồi bấm Huỷ ở hộp thoại.
- **Các bước:** 0.1 a → 0.2 khung "Android · Chrome" → "Cài app".
- **Mong đợi:** biết làm gì tiếp ở mỗi kết quả.
- **Thực tế:** 0.2 có bốn biến thể: iPhone Safari, Android Chrome, iPhone trình duyệt khác, máy tính. Không có: Android trong trình duyệt nhúng hoặc trình duyệt không có hộp thoại cài (nút "Cài app" bấm không ra gì); đã cài xong (tiếp tục trong tab, hay mở từ biểu tượng?); bấm Huỷ. Trên Android, tab và bản cài dùng chung dữ liệu nên không mất, nhưng người dùng không được bảo là cứ làm tiếp ở đâu.
- **Đề xuất sửa:** thêm ba trạng thái: "Đã cài: mở Tạ Nhỏ từ màn hình chính để làm tiếp" (hoặc tự sang 0.3), "Chưa cài được ở trình duyệt này: mở bằng Chrome" (như khung iPhone trình duyệt khác), và sau khi Huỷ thì giữ nguyên màn với "Để sau".

### U0-20 · vừa · 0.14b: mã đã bị đổi, hội không còn ai, và mất mạng giữa chừng

- **Người và kịch bản:** (a) bạn gửi mã từ tuần trước, chủ hội vừa đổi mã ở 2.7. (b) Mã của một hội mà mọi người đã rời hết. (c) Gõ đủ mã thì mất mạng.
- **Các bước:** 0.14 → 0.14b.
- **Mong đợi:** mỗi trường hợp có lời giải thích đúng và đường đi tiếp.
- **Thực tế:**
  - (a) 2.7 cho đổi mã, "mã cũ hết dùng". Ở 0.14b mã cũ chỉ nhận câu chung "Không có hội nào có mã này. Chủ hỏi lại bạn mã cho chắc nhé." Người dùng sẽ gõ lại nhiều lần vì tưởng gõ sai. Mã không tự hết hạn theo thời gian (không tài liệu nào nói có), nên đây là trường hợp "hết hạn" duy nhất.
  - (b) Không có luật cho hội 0 người: mã còn dùng không, người vào sau có thành chủ hội không ("quyền sang người vào sớm nhất" không áp được khi không còn ai), chuỗi của hội cũ còn không.
  - (c) Khung "Không có mạng" tắt nút "Vào hội" và không có nút bỏ qua. Lối ra duy nhất là nút lùi về 0.14 rồi "Tập một mình trước". Không kẹt, nhưng vòng.
  - Khung mã sai và hội đầy cũng không có nút "Tập một mình trước" tại chỗ. Khung hội đầy gợi ý "tự lập một hội" nhưng không có nút sang 0.14a.
- **Đề xuất sửa:** câu báo mã sai thêm "hoặc mã đã được đổi, hỏi bạn mã mới". Thêm dòng "Tập một mình trước" ở 0.14b như 0.14. Khung hội đầy có nút "Lập hội mới". **CẦN NGƯỜI DÙNG QUYẾT:** hội hết người thì xoá (mã chết) hay giữ cho người vào sau làm chủ.

### U0-21 · vừa · 1.1 tuần đầu và 0.15: dải tuần gắn buổi vào ngày đã qua, nhãn buổi lệch nhau

- **Người và kịch bản:** người xong onboarding chiều Thứ Tư.
- **Các bước:** 0.15 → 1.1 khung "Tuần đầu tiên".
- **Mong đợi:** dải tuần chỉ cho thấy những buổi còn làm được, và khớp với thẻ buổi hôm nay.
- **Thực tế:** khung "Tuần đầu tiên" (`text/1.1.txt:120` trở đi) ghi thẻ "Buổi đầu tiên · Toàn thân A", nhưng dải tuần là "A T2 · T3 · B Nay · T5 · A T6": buổi A nằm ở Thứ Hai đã qua, hôm nay (Thứ Tư) là ô B. Thẻ nói A, dải nói B. Thứ Hai trống trông như một buổi đã bỏ lỡ dù lúc đó chưa cài app. 0.15 cũng hiện "3 buổi: A · B · A" cố định cho mọi ngày bắt đầu.
- **Đề xuất sửa:** tuần đầu xếp dải từ hôm nay trở đi; ngày trước khi bắt đầu để mờ, không gắn buổi. Phụ thuộc quyết định ở U0-02 và U0-03.

---

## Lỗi mức nhẹ

### U0-22 · nhẹ · Thanh tiến độ báo 90% khi còn bảy màn

- **Người và kịch bản:** mọi người mới.
- **Các bước:** 0.8 câu 7 → 0.9 → … → 0.14.
- **Thực tế:** giá trị thanh: 0.2 = 15, 0.3 = 30, 0.4 = 45, 0.5 = 60, 0.6 = 66–70, 0.7 = 74–78, 0.8 = 78–90, 0.8a = 91, 0.9 = 94, 0.10 = 95, 0.11 = 96, 0.12 = 97, 0.13 = 98, 0.14 = 99, 0.15 = 100. Từ 90% trở đi còn phần dài nhất (checklist 21 món, 3 câu bước tạ, hội). Người dùng tưởng sắp xong, dễ bỏ ở 0.11.
- **Đề xuất sửa:** chia đều theo số bước thật, hoặc chia ba chặng có tên (Bạn đồng hành · Về chủ · Phòng tập và hội).

### U0-23 · nhẹ · Nút lùi ở 0.9 bỏ qua 0.8a

- **Các bước:** 0.8 → 0.8a → 0.9 → nút lùi.
- **Thực tế:** 0.9 luôn "về 0.8" (`text/0.9.txt:220`), kể cả khi đến từ 0.8a. Muốn đổi lựa chọn chế độ nhẹ phải trả lời lại câu 7. Nút lùi của 0.4 và 0.5 thì không có đích nào trong prototype (không có toast).
- **Đề xuất sửa:** lùi về đúng màn vừa rời. Ghi đích cho nút lùi của 0.4 (về 0.3) và 0.5 (về 0.4).

### U0-24 · nhẹ · Lùi về 0.3 đổi bạn đồng hành sau khi đã đặt tên và màu

- **Các bước:** 0.3 chọn Khăn → 0.4 đặt "Khăn Mây", màu Tím → lùi → 0.3 "Chọn lại" → Bình → 0.4.
- **Thực tế:** không ghi tên và màu cũ giữ hay đổi. 5.5 có luật cho việc này ("giữ màu đang dùng, tên mới chỉ là gợi ý") nhưng 0.4 không nói có dùng cùng luật không. Nếu giữ thì có Bình tên "Khăn Mây".
- **Đề xuất sửa:** dùng luật của 5.5: giữ màu; tên đổi sang gợi ý mới nếu người dùng chưa tự gõ tên.

### U0-25 · nhẹ · Chỉ sai chỗ: "trong Cài đặt"

- **Thực tế:** 0.8a nói hai lần "trong Cài đặt" (trả lời lại câu hỏi, đổi lại chế độ nhẹ). Chỗ thật là Tôi → Sức khoẻ (5.7), không phải 5.8 Cài đặt. 5.8 không có dòng nào về sức khoẻ.
- **Đề xuất sửa:** đổi thành "trong mục Tôi › Sức khoẻ". (Trường hợp 0.13 nặng hơn vì không có màn nào: xem U0-15.)

### U0-26 · nhẹ · Trình độ chỉ có hai nấc, thiếu người tập lâu rồi nghỉ dài; lời hứa "thêm ngày đi bộ" không có chỗ thực hiện

- **Người và kịch bản:** người tập 3 năm, nghỉ 2 năm, nay quay lại; người chọn Giảm mỡ.
- **Thực tế:**
  - 0.6: "Mới tập: chưa tập, hoặc dưới 6 tháng" và "Đã tập: tập đều từ 6 tháng trở lên". Người nghỉ dài không khớp nấc nào; chọn "Đã tập" thì vào thẳng bài nặng với mức tạ app không biết (xem U0-10).
  - 0.6 hứa với mục tiêu Giảm mỡ: "giữ mức tạ, thêm ngày đi bộ" (`text/0.6.txt:106`). 1.7 ghi mở được "từ 1.1 ngày nghỉ", nhưng 1.1 khung "Ngày nghỉ" chỉ có nút "Tập thêm hôm nay" sang 1.2, không có lối sang 1.7.
- **Đề xuất sửa:** thêm một dòng ở thẻ "Đã tập": "Nghỉ lâu rồi? Chọn Mới tập, 4 tuần đầu sẽ nhẹ". Thêm lối "Đi bộ hôm nay" ở 1.1 ngày nghỉ, hoặc bỏ lời hứa đi bộ ở 0.6.

### U0-27 · nhẹ · Vài chỗ nhỏ về số liệu và chữ làm lệch logic

- **Bộ khởi đầu:** 0.15 và danh mục 11 tặng 2 món (Băng cổ tay vải, Tất lệch đôi). `06-avatar-wardrobe.md:114` vẫn ghi "Bộ khởi đầu 4 món, tự chọn màu". Tài liệu 06 cần sửa theo 11.
- **Cân nặng:** 0.5 nhận cân nặng, 5.2 nói "Cân nặng chỉ ghi ở 4.5". Không ghi số ở 0.5 có thành điểm đầu tiên của biểu đồ 4.5 không. Nên có, kèm ngày onboarding.
- **Chữ "tổ":** 0.4 ("Tổ đã có một…") và 0.5 ("Tên của chủ trong tổ") còn dùng "tổ"; CLAUDE.md chỉ mới nêu 0.4.
- **0.1 khung c:** "Chưa dùng bao giờ? Mở hộp" đi thẳng 0.3 (`data-next`), bỏ qua 0.2 kể cả khi chưa cài.
- **0.15:** thẻ tóm tắt không nhắc số phút mỗi buổi đã chọn ở 0.7, trong khi 1.1 hiện ngay "khoảng 50 phút". Người chọn 30 phút nên thấy 30 phút.

---

## Lựa chọn ở onboarding có được dùng về sau không

| Hỏi ở | Dữ liệu | Dùng ở đâu | Kết luận |
|---|---|---|---|
| 0.3 | Bạn đồng hành | 1.x, 2.x (hình đại diện), 3.x, 5.5 | Dùng đủ |
| 0.4 | Tên bạn đồng hành | 5.5; các màn khác đang hiện tên loài | Chưa rõ (U0-12) |
| 0.4 | Màu | 2.3, 2.5, 3.x, 5.5 | Dùng; thiếu xử lý trùng (U0-13) |
| 0.5 | Tên chủ | 2.1, 2.5, 5.1, 5.2, bài đăng | Dùng đủ |
| 0.5 | Giới tính | Mức tạ mở đầu, bước tăng thân trên | Luật chưa viết (U0-10) |
| 0.5 | Tuổi | Không thấy | Hỏi mà không dùng (U0-17) |
| 0.5 | Cân nặng | Mức tạ mở đầu; 4.5 | Luật chưa viết (U0-10, U0-27) |
| 0.6 | Mục tiêu, trình độ | 1.3, 5.2, 5.8, 6.8 | Dùng đủ |
| 0.7 | N buổi, số phút | 1.1, 1.2, 1.6, 2.x, 3.x, 5.3 | Dùng đủ; tuần đầu chưa có luật (U0-03) |
| 0.7 | Ngày tập | 1.1 cần nhưng không hỏi | Thiếu (U0-02) |
| 0.8, 0.8a | Câu trả lời, chế độ nhẹ | 0.15, 5.1, 5.7 | Vòng tập không dùng (U0-05) |
| 0.9 | Vùng đau | 1.3 "Bỏ bài vì chỗ đau", 5.7 | Dùng; chỉ 4 vùng (U0-06) |
| 0.10–0.12 | Phòng, dụng cụ, bước tạ | 1.2, 1.3, 1.4, 1.4c, 5.4, 5.4a | Dùng đủ; thiếu số lẻ (U0-14) |
| 0.13 | Dây kháng lực | Chọn bài thay thế | Dùng; không sửa được (U0-15) |
| 0.13 | Găng tay, đai lưng | Không thấy | Hỏi mà không dùng (U0-15) |
| 0.14 | Hội | 2.x, 1.6 | Dùng đủ |

## Kịch bản đã đi qua mà không thấy lỗi

1. **Người mới, đã cài app, đi thẳng một mạch:** 0.1 b → 0.3 → 0.4 → 0.5 → 0.6 → 0.7 → 0.8 (toàn Không) → 0.9 → 0.10 → 0.11 → 0.12 → 0.13 → 0.14 → 0.14a → 0.15. Màn nào cũng có đường đi tiếp, nút chính tắt đúng khi chưa chọn.
2. **0.3:** vuốt, chạm chấm, chọn, "Chọn lại" đều chạy; đã chọn thì không vuốt nhầm sang bạn khác.
3. **0.4:** để trống tên (lấy tên gợi ý), tên quá 16 ký tự (tắt nút Tiếp, có lời báo), tên toàn dấu cách (coi như trống).
4. **0.5:** bỏ trống cân nặng, tuổi ngoài khoảng, gõ chữ vào ô số, dấu phẩy thập phân: đều có lời báo và không cho đi tiếp sai.
5. **0.6:** lùi từ bước 2 về bước 1, đổi mục tiêu rồi quay lại: thẻ trình độ cập nhật đúng theo mục tiêu mới.
6. **0.7:** chặn dưới 2 và trên 6; người mới bấm lên 5–6 có gợi ý 4 buổi và nói rõ đi bộ không tính (khớp CLAUDE.md); chọn 2 buổi có lời trấn an; khung tuần theo N khớp với 5.3.
7. **0.8:** tự sang câu sau, lùi về sửa câu trước được, câu 1–5 và 7 dẫn 0.8a đúng như chú thích.
8. **0.8a:** không chặn người dùng (đúng quyết định), bắt chọn một trong hai lối mới đi tiếp, nhắc lại đúng các câu đã trả lời Có.
9. **0.9:** chọn nhiều vùng, bỏ chọn, "Không đau chỗ nào" xoá các vùng, chọn lưng dưới tự lật mặt sau và có số báo ở tab kia.
10. **0.11:** tích và bỏ tích cập nhật số bài ngay; máy kéo xô được tính thay cho ròng rọc; nhóm thiếu bài được gọi tên bằng lời thường.
11. **0.12:** "Chưa biết" ở cả ba câu vẫn đi tiếp được và nối sang 1.4c.
12. **0.14 mất mạng:** hai lựa chọn hội bị khoá, nút chính thành "Tập một mình trước", không kẹt.
13. **0.14a lỗi mạng:** giữ tên hội, có "Thử lại" và có lối bỏ qua.
14. **0.14b:** mã chưa đủ 6 ký tự, mã sai, hội đủ 10 người: nút vào hội tắt đúng, có lời báo; mã tự viết hoa và bỏ ký tự lạ.
15. **Bỏ qua hội:** 0.14 "Tập một mình trước" → 0.15 khung "Tập một mình" → 1.1; tab Hội mở 2.9 với đủ hai đường lập và vào; 1.6 có khung "Chưa có hội".
16. **Hội một người:** 2.1 có khung "Hội mới có 1 người" với lời mời bạn.
17. **Số mảnh món đầu:** 0.15 "0/3 mảnh" khớp 3.1 khung "Mới có bộ khởi đầu" và danh mục 11 (Băng đô len 1996 cần N mảnh).
18. **Sửa lại sau onboarding:** tên, giới tính, tuổi, mục tiêu, trình độ (5.2); N và số phút (5.3); phòng và bước tạ (5.4a); bạn đồng hành, tên, màu (5.5); câu trả lời sức khoẻ và vùng đau (5.7) đều có màn sửa.

## Câu hỏi còn mở

1. Phép thử B0 trên iPhone thật: dữ liệu nhập trong Safari có theo sang bản cài không? Câu trả lời quyết định mức của U0-01 và vị trí của nút "Khôi phục dữ liệu".
2. Onboarding lưu từng bước hay chỉ lưu ở 0.15? Đăng nhập ẩn danh Firebase xảy ra lúc nào (mở app, hay lúc lập hoặc vào hội)?
3. Người không vào hội có danh tính Firebase không? Nếu không thì "Nối Google" ở 5.1 giữ được gì cho họ?
4. Phép nghỉ "bắt đầu 1 phép": có dùng được ngay tuần đầu không, và tuần đầu cụt có cần phép không?
5. Giai đoạn học kỹ thuật 4 tuần tính từ ngày bắt đầu hay từ tuần đủ đầu tiên? (6.8 nói "đầu tuần tập thứ 5".)
6. Người tập tay không: kỷ lục tính bằng gì, và Tạ lon sữa (kỷ lục đầu tiên) có tới được không?
7. Người vào hội giữa tuần: buổi của họ có cộng vào thử thách tuần đó không (mục tiêu thì đã chốt là không đổi)?
8. Khi 0.9 có vùng đau khai từ đầu, 1.2 có mở sẵn 1.2a mỗi ngày không ("có vùng đau đang theo dõi"), hay chỉ khi có báo đau hôm trước?
9. Máy tính: 0.2 chặn hẳn (chỉ có "Chép đường dẫn"). Có ai trong nhóm cần dùng trên máy tính hoặc máy tính bảng không?
10. Bảy câu hỏi ở 0.8 là bản nháp chờ rà (D16). Khi rà, cần hỏi luôn ba điểm: câu 6 có sang 0.8a không, mang bầu có giữ chế độ nhẹ không, và chế độ nhẹ cụ thể là gì.

## Các mục CẦN NGƯỜI DÙNG QUYẾT

- **U0-01:** có giữ nút "Để sau" ở 0.2 trên iPhone không.
- **U0-02:** thêm bước chọn ngày tập, hay bỏ khái niệm "ngày nghỉ theo lịch" ở 1.1.
- **U0-03:** tuần đầu cụt tính thế nào cho chuỗi cá nhân, chuỗi hội và xếp hạng.
- **U0-09:** đưa câu hỏi sức khoẻ lên trước lời hứa tuần, hoặc giới hạn lời hứa khi ở chế độ nhẹ; cách xử lý người mang bầu.
- **U0-13:** cho phép hai người trong hội trùng cả bạn đồng hành lẫn màu không.
- **U0-16:** có đặt mức dụng cụ tối thiểu, hoặc tự đổi khung tuần khi thiếu dụng cụ không.
- **U0-17:** tuổi tối thiểu, và luật cho người lớn tuổi.
- **U0-20:** hội không còn ai thì xoá hay giữ.
