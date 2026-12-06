# U2 · Rà logic Nhánh 2 (Hội) và Nhánh 3 (Tủ đồ)

Ngày 2026-12-06. Phạm vi: 2.1, 2.1a, 2.2, 2.3, 2.3a, 2.5, 2.6, 2.7, 2.9, 3.1, 3.2, 3.3. Có đối chiếu 0.14/0.14a/0.14b, 1.6/1.6a/1.6b/1.6c, 5.3, 5.5, 5.6a, 5.8, 6.3, 6.10, 6.13 ở những chỗ chạm vào hội và tủ đồ.

Nguồn: `CLAUDE.md` (luật cao nhất), `TRACKING.md` D1–D17, `design/08-screen-plan.md`, `design/screens.json`, `design/06-avatar-wardrobe.md`, `design/11-wardrobe-catalog.md`, `design/ux-review/text/<mã>.txt` (đọc cả phần JS). Chưa mở ảnh trong `shots/`: mọi nhận xét dựa trên chữ và mã của prototype.

Ký hiệu: "2.1 A" là màn 2.1, khung `uA`. Hội mẫu: Hà (lập hội, hứa 3), Minh (4), Tú (2), Linh (3), Lan (4), Đức (3). Tổng lời hứa 19, mục tiêu 16.

## Tóm tắt

| Mức | Số lỗi | Mã |
|---|---|---|
| chặn | 1 | U2-01 |
| nặng | 8 | U2-02 … U2-09 |
| vừa | 10 | U2-10 … U2-19 |
| nhẹ | 7 | U2-20 … U2-26 |

Năm lỗi nặng nhất: U2-01 (thành viên không gỡ được), U2-03 (nghỉ phép làm đổi mục tiêu giữa tuần), U2-04 (người vào giữa tuần), U2-02 (đường nhận băng tay), U2-05 (báo bình luận không tới đâu).

U2-09 và U2-12 chạm sang nhánh 0 và nhánh 5/6 của người soát khác; ghi ở đây vì hậu quả rơi vào tủ đồ và hội.

Phần luật đã chốt mà prototype làm đúng ở mọi khung đã soát: mục tiêu 80% tổng lời hứa, người nghỉ có phép không tính, cả hội đều nhận thưởng kể cả người 0 buổi và người nghỉ phép, chỉ người lập hội đổi tên và mã, mời bằng bảng chia sẻ chỉ gửi mã, bài kỷ lục không ghi kg, một ô một món, băng tay nằm ngoài 12 món.

---

## A. Các kịch bản đã đi

### A1. Một tuần của cả hội 6 người (theo dõi từng người)

| Lúc | Hà (3) | Minh (4) | Tú (2) | Linh (3) | Lan (4) | Đức (3) | Thẻ thử thách | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| T2 07:32 (2.1 D) | 0 | 0 | 0 | 0 | 0 | 0 | 0/16 | Chuỗi hội 4 tuần. Bảng tin vẫn ghi "Cả hội đủ 3 tuần liền" (U2-20) |
| T4 19:15 (2.1 A, 2.3 A) | 2 | 3 | 1 | 1 | 1 | 0 | 8/16 | Dải ngày 2.3 A: T2 3, T3 1, T4 4. Không khớp với Minh 3 buổi trong 3 ngày (U2-20) |
| *Nhánh rẽ:* T4, Tú xin nghỉ có phép tuần này (6.3 → 2.1 G, 2.3 C) | 2 | 3 | nghỉ | 1 | 1 | 0 | 7/14 | Mục tiêu 16 → 14. Khung mẫu ghi 7, tức là không có buổi của Tú; chưa có luật nói buổi Tú đã tập đi đâu (U2-03, U2-08) |
| T7 sáng, nhánh Tú không nghỉ (2.3 D, 2.3a A) | 3 | 4 | 2 | 3 | 3 | 1 | 16/16 | Quạt quay, cả 6 người nhận băng tay. Lan 3/4, Đức 1/3 nên chuỗi hội vẫn đứt cuối tuần. Không màn nào nói điều này (U2-11) |
| *Nhánh rẽ:* hội đủ tối T7 lúc Hà vắng, Hà mở app sáng CN (2.3a D) | 3 | – | – | – | – | – | 16/16 | "Trong lúc chủ vắng, quạt đã quay… chủ góp 3 buổi" |
| T2 tuần sau | | | | | | | ? | Không có khung nào cho tuần sau khi quạt đã quay (U2-06) |

Các dòng "nhánh rẽ" là khung mẫu riêng của prototype, không nối tiếp dòng trên. Bảng 2.1, thanh 2.3, danh sách 2.3a và 2.5 khớp nhau về lời hứa, số buổi và tổng ở mọi khung (8 = 2+3+1+1+1+0; 16 = 3+4+2+3+3+1; 14 = 3+4+3+4+0; 13 và 25 của hội 10 người). Chỗ lệch nằm ở dải ngày và bảng tin (U2-20).

### A2. Các đường khác đã đi

1. Người mới lập hội một mình: 0.14 → 0.14a → 0.15 → 2.1 F → 2.6 → chia sẻ mã. Xem U2-10.
2. Thảo vào hội chiều Thứ Tư: 0.14b → 2.1 → 2.5 B. Xem U2-04.
3. Thảo vào hội tối Thứ Bảy với lời hứa 3 buổi. Xem U2-04.
4. Đức không bao giờ tập, 4 tuần liền. Xem U2-01.
5. Tú ốm cả tuần, hết phép: 1.2 → 6.3 G → 2.1. Xem U2-03.
6. Chủ nhật 22:00, hội đang 13/16, Đức (0 buổi) xin nghỉ tuần này. Xem U2-03.
7. Hà (lập hội) rời hội: 2.7 A → tấm xác nhận → 2.9 B → vào lại bằng mã. Xem U2-07.
8. Hà là người cuối cùng trong hội rồi rời. Xem U2-07.
9. Lan mất dữ liệu máy, không nối Google: 6.10 → 0.3 → 0.14b. Xem U2-01.
10. Minh (hứa 4) tập 6 buổi trong tuần; Hà tập buổi thứ 4 khi đã đủ 3. Xem U2-08.
11. Linh tập Chủ nhật ở phòng không có mạng, Thứ Hai mới đồng bộ. Xem U2-08.
12. Hà báo bình luận của Minh; Minh báo bình luận của Hà (người lập hội). Xem U2-05.
13. Hà xoá bài của mình, xoá bình luận của mình, đập tay rồi rút lại, đập tay lúc mất mạng. Không lỗi, trừ phần mất mạng ở 2.2 (U2-17).
14. Người mới xong onboarding mở Tủ đồ: 3.1 C → 3.2 → 3.3. Không lỗi.
15. Hà nhận Chìa khoá: 1.6 A → 1.6a A → 1.6b A → 3.1 D/E. Khớp.
16. Hà mặc thử Vương miện chưa có rồi bấm nút chính: 3.3 B. Xem U2-14.
17. Hà thoát app ngay ở 1.6b, chưa chọn món. Xem U2-15.
18. Hà đổi bạn đồng hành sang Bình: 5.5 E → F → G → 3.1 H. Khớp, trừ U2-25.
19. Người khôi phục bằng Google, không có file: 6.10 → 3.1. Xem U2-09.
20. Người tắt Tủ đồ ở 5.8 rồi chạm mốc 4 tuần và hội xong thử thách. Xem U2-16.

---

## B. Lỗi

### U2-01 · chặn · Không có cách nào gỡ một thành viên; một người "ma" làm chuỗi hội chết vĩnh viễn

- **Người và kịch bản:** (a) Đức vào hội rồi không tập nữa, không xin nghỉ. (b) Lan mất dữ liệu máy, chưa nối Google, vào lại bằng mã.
- **Các bước:** (a) 2.1 A hằng tuần: Đức 0/3. (b) 6.10 "Vào lại hội bằng mã" → 0.14b → 2.5.
- **Mong đợi:** hội vẫn giữ được chuỗi và mục tiêu hợp lý khi một người bỏ hẳn; người vào lại không bị nhân đôi.
- **Thực tế:**
  - D12 (`CLAUDE.md` dòng 45): chuỗi hội chỉ đạt khi tất cả đạt mục tiêu riêng. Đức 0/3 mỗi tuần nên chuỗi hội không bao giờ lên, và 3 buổi của Đức nằm mãi trong tổng lời hứa.
  - 2.5 và 2.7 không có nút gỡ thành viên, không có luật tự coi là nghỉ sau N tuần vắng. Quyền của người lập hội chỉ là đổi tên và đổi mã.
  - 6.10 khung "Không có file, chưa nối Google": "Hội thấy chủ là thành viên mới"; 5.6a "nhập lại mã hội một lần" cũng vậy. Không tài liệu nào nói bản ghi cũ của Lan đi đâu. Nếu không có luật dọn, hội sẽ có hai Lan: bản cũ 0/4 mãi mãi, vẫn nằm trong mục tiêu, chuỗi hội và chiếm một trong 10 chỗ.
  - 6.3 G cho Đức tự xin "Nghỉ" không phép để ra khỏi mục tiêu và chuỗi hội, nhưng việc đó phụ thuộc vào chính Đức (người đã bỏ app) và vào quyết định ở U2-03.
  - Nếu người vắng hẳn hoặc bản ghi cũ là người lập hội thì quyền không chuyển, vì luật chỉ nói chuyển khi người lập hội bấm Rời hội (2.7). Không ai đổi được tên hay mã nữa.
- **Đề xuất sửa:** CẦN NGƯỜI DÙNG QUYẾT, chọn ít nhất một:
  1. Người lập hội gỡ được thành viên ở 2.5 (có xác nhận).
  2. Thành viên 0 buổi 2 tuần liền, không xin nghỉ, tự chuyển sang "Đang vắng": không tính vào mục tiêu và chuỗi hội, giống nghỉ có phép; tập lại là tính lại.
  3. Khi vào lại bằng mã trên máy mới, hỏi "Chủ có phải là Lan cũ không?" để gộp, hoặc cho người lập hội gộp.
  4. Người lập hội vắng N tuần thì quyền tự chuyển cho người vào sớm nhất còn hoạt động.

### U2-02 · nặng · Đường nhận Băng tay "Hội mình" dẫn tới màn không có trạng thái đó, và ba màn nói ba điều khác nhau

- **Người và kịch bản:** cả hội, lúc thử thách vừa đủ.
- **Các bước:** 2.3a A → "Xem quà của cả hội" → 2.3a B → "Nhận băng tay" (`data-go="1.6a"`).
- **Mong đợi:** một chỗ duy nhất trao băng tay, rồi về 2.1 hoặc 3.1.
- **Thực tế:**
  - 1.6a không có khung nào cho băng tay. Phần mô tả 1.6a ghi "Món cả hội cùng nhận để tới màn 2.3a". Hai màn chỉ sang nhau.
  - 1.6a có ba kiểu đi tiếp: món thường sang 1.6b, Tạ lon sữa về 1.1, Kính bơi sang món thường của tuần. Băng tay chưa có kiểu nào: bấm "Đeo luôn" xong thì về 2.1, 3.1 hay 1.1? Người dùng tới 2.3a từ lúc mở app (2.3a D) hay từ 2.3 thì đích có khác nhau không?
  - 2.3 D ghi "Băng tay… Đã về tủ đồ của cả 6 người" ngay khi đủ buổi, 2.3a C cũng vậy. Nhưng 2.3a B lại có "Nhận băng tay" và "Để sau" (`data-back="2.1"`). Bấm "Để sau" thì băng đã có hay chưa? Màn có hiện lại không?
  - 3.1 không có khung nào cho thấy băng tay đã có: cả 8 khung đều ghi "Chưa có · Thử thách hội". Chỉ 3.2 E và 3.3 D/F cho thấy đã có.
- **Đề xuất sửa:** băng tay vào tủ tự động khi hội đủ buổi (đúng như 2.3 D). Ở 2.3a nhịp 2, đổi nút thành "Đeo luôn" và "Cất vào tủ", cả hai về 2.1; bỏ đường sang 1.6a. Thêm khung 3.1 "đã có băng tay". Sửa `exit_vi` của 2.3a trong `screens.json`.

### U2-03 · nặng · Nghỉ phép làm mục tiêu và số buổi của hội đổi giữa tuần; luật "Nghỉ" không phép đá với `CLAUDE.md`

- **Người và kịch bản:** Tú xin nghỉ giữa tuần; Đức xin nghỉ tối Chủ nhật; Tú hết phép vẫn nghỉ.
- **Các bước:** 6.3 A → C (chọn "Tuần này") → D → E → 2.1 G, 2.3 C. Và 6.3 H → "Huỷ nghỉ".
- **Thực tế, bốn chỗ:**
  1. **Mục tiêu đổi giữa tuần.** `CLAUDE.md` dòng 45: "Người vào giữa tuần không đổi mục tiêu tuần đó". Nhưng nghỉ phép giữa tuần thì đổi: 2.1 A ghi 8/16, 2.1 G và 2.3 C (Tú nghỉ) ghi 7/14. Con số 7 là tổng của năm người còn lại, tức là khung mẫu không tính buổi nào của Tú. 6.3 A nói buổi đã tập "chỉ không tính vào lời hứa tuần", không nói có còn góp cho hội hay không (xem U2-08 mục 3). Nếu bỏ, cả hội thấy thanh tụt một buổi giữa tuần mà chỉ có dòng "Tú nghỉ có phép".
  2. **Lách luật tối Chủ nhật.** Hội đang 13/16. Đức (0/3) xin nghỉ "Tuần này" lúc 22:00: tổng lời hứa còn 16, mục tiêu còn 13, thanh thành 13/13. Quạt quay, cả hội nhận thưởng, và Đức không còn làm đứt chuỗi hội. Không khung nào của 6.3 giới hạn ngày được chọn "Tuần này".
  3. **Huỷ nghỉ sau khi đã ăn mừng.** 6.3 H "Huỷ nghỉ": "Tuần này tính lại như thường". Mục tiêu quay lại 16 trong khi quạt đã quay ở mức 14 và băng tay đã phát; thanh sẽ lại thiếu. Không có luật.
  4. **"Nghỉ" không phép.** `CLAUDE.md` dòng 45 chỉ miễn "người nghỉ có phép"; dòng 50: hết phép thì "hội thấy Nghỉ". 6.3 G lại ghi với người chưa có phép: "Hội: thấy nhãn Nghỉ… Không tính chủ vào mục tiêu và chuỗi của hội". Tức là ai cũng tự loại mình khỏi hội mỗi tuần, không giới hạn, chỉ mất chuỗi riêng. 2.1, 2.3, 2.3a và 2.5 không có khung nào cho nhãn "Nghỉ" (chỉ có "Nghỉ có phép").
- **Hệ quả sức khoẻ:** nếu theo đúng chữ `CLAUDE.md` (chỉ có phép mới miễn), người ốm đã hết phép sẽ làm đứt chuỗi cả hội, tức là bị ép tập lúc ốm. Nếu theo 6.3 G thì không ai bị ép, nhưng luật "tất cả phải đạt" gần như mất nghĩa.
- **Đề xuất sửa:** CẦN NGƯỜI DÙNG QUYẾT:
  - Người "Nghỉ" không phép có được miễn khỏi mục tiêu và chuỗi hội không? Đề xuất: có (vì sức khoẻ), và ghi rõ vào `CLAUDE.md`.
  - Nghỉ "tuần này" xin sau Thứ mấy thì không còn đổi mục tiêu hội? Đề xuất: mục tiêu hội khoá ở mức thấp nhất đã đạt, tức là một khi đã đủ thì không mở lại; và xin nghỉ tuần này từ Thứ Sáu trở đi chỉ cứu chuỗi riêng, không đổi mục tiêu hội.
  - Buổi đã tập trước khi xin nghỉ: giữ trong thanh hay bỏ? Đề xuất: giữ (buổi đã góp là đã góp).
  - Thêm nhãn "Nghỉ" vào 2.1 G, 2.3 C, 2.5 C, 2.3a F.

### U2-04 · nặng · Người vào hội giữa tuần: chỉ 2.5 có khung, luật còn thiếu bốn chỗ

- **Người và kịch bản:** Thảo (hứa 3) vào hội Thứ Tư; một lần khác vào tối Thứ Bảy.
- **Các bước:** 0.14b S → 2.1 → 2.3 → 2.5 B.
- **Mong đợi:** `CLAUDE.md` dòng 45: "Người vào giữa tuần không đổi mục tiêu tuần đó". Mọi màn phải nói cùng một điều về Thảo trong tuần đầu.
- **Thực tế:**
  - 2.5 B hiện 7/10 người và "Thảo · Mới vào · hứa 3 buổi". 2.1, 2.3, 2.3a không có khung 7 người với mục tiêu của 6 người. Dòng "Mục tiêu: 80% tổng lời hứa (19 buổi)" sẽ đứng cạnh một danh sách cộng lại là 22.
  - Chưa có luật: buổi Thảo tập tuần đầu có góp vào 16 không? Thảo có trong bảng xếp hạng không? Thảo có nhận băng tay khi hội đủ tuần đó không ("cả hội đều nhận")?
  - Chưa có luật cho chuỗi hội: vào tối Thứ Bảy với lời hứa 3 thì không thể đủ. Theo D12, Thảo làm đứt chuỗi của cả hội ngay tuần đầu.
  - 2.5 B ghi "Chuỗi bắt đầu từ tuần này". Thảo có thể đã tập một mình 10 tuần (D6 và 2.7: chuỗi tuần đi theo người). Dòng này đúng với người mới tinh, sai với người đã có chuỗi.
  - Buổi Thảo tập trước lúc vào hội trong cùng tuần: có tính cho hội không?
- **Đề xuất sửa:** CẦN NGƯỜI DÙNG QUYẾT. Đề xuất một luật gọn: tuần vào hội là "tuần làm quen": buổi của Thảo vẫn góp vào thanh (chỉ giúp, không hại), Thảo không tính vào mục tiêu và chuỗi hội, vẫn nhận thưởng; từ Thứ Hai tính đủ. 2.5 hiện chuỗi riêng thật của Thảo. Thêm khung 2.1 và 2.3 "có người mới vào".

### U2-05 · nặng · Báo bình luận: người lập hội "được báo" nhưng không có màn nào để thấy hay xử lý

- **Người và kịch bản:** Hà báo bình luận của Lan; Minh báo bình luận của Hà.
- **Các bước:** 2.2 B → ba chấm → tấm "Báo bình luận này?" → chọn lý do → "Gửi báo cáo".
- **Mong đợi:** `CLAUDE.md` dòng 45: "Bình luận bị báo: ẩn với người báo, báo cho người lập hội". Người lập hội phải thấy và làm được gì đó.
- **Thực tế:**
  - Phía người báo đúng luật: chữ đổi thành "Chủ đã báo bình luận này nên nó được ẩn".
  - Không màn nào (2.1, 2.5, 2.7) có chỗ cho người lập hội thấy báo cáo. Trong toàn bộ `text/`, chữ "báo cáo" chỉ xuất hiện ở 2.2.
  - Người lập hội không xoá được bình luận của người khác, không gỡ được thành viên (U2-01). Báo cáo là ngõ cụt.
  - Bình luận của chính người lập hội bị báo: báo cho ai? Trong hội 3 người, người lập hội đoán ngay ai báo, dù tấm ghi "người viết không biết ai báo".
  - Người lập hội tự báo: tự nhận thông báo của mình.
  - Chỉ báo được bình luận. Dòng tự viết trong bài đăng (D10) không báo được.
  - Không hoàn tác được báo cáo bấm nhầm. Số "Bình luận 2" không đổi sau khi một bình luận bị ẩn.
- **Đề xuất sửa:** CẦN NGƯỜI DÙNG QUYẾT quyền của người lập hội. Đề xuất tối thiểu: dải báo ở 2.1 cho người lập hội ("Có 1 bình luận bị báo") → 2.2 với hai nút "Giữ lại" và "Gỡ bình luận". Bình luận của người lập hội bị báo thì chuyển cho người vào sớm nhất. Cho báo cả dòng tự viết của bài. Thêm "Hoàn tác" trên toast sau khi báo.

### U2-06 · nặng · Sau tuần đầu tiên bật được quạt: không có thử thách, phần thưởng hay khung nào cho các tuần sau

- **Người và kịch bản:** hội đã xong thử thách tuần 23–29/11, mở 2.1 sáng Thứ Hai.
- **Các bước:** 2.3a → 2.1 → 2.3.
- **Mong đợi:** `08-screen-plan.md` dòng 683: "MVP: 3 thử thách × 2 cảnh" (quạt trần, tấm rèm, cửa kho).
- **Thực tế:**
  - Mọi khung 2.1 và 2.3 chỉ có "Góp buổi bật quạt trần" và một phần thưởng là băng tay. 2.3 E chỉ xử lý "tuần trước chưa đủ".
  - Băng tay là món một lần. Tuần thứ hai đủ buổi thì cả hội nhận gì? Quạt đã quay rồi thì cảnh trước là gì?
  - Người vào hội sau khi băng tay đã phát: không bao giờ có băng tay, trong khi 3.1 vẫn ghi "Cả hội cùng nhận khi xong thử thách tuần".
  - Người đã có băng tay từ hội cũ rồi sang hội mới: 2.3a nói gì với người đó?
- **Đề xuất sửa:** CẦN NGƯỜI DÙNG QUYẾT vòng thử thách sau tuần đầu. Đề xuất: xoay vòng 3 cảnh; tuần đủ đầu tiên của mỗi người (không phải của hội) trao băng tay cho ai chưa có; các tuần sau chỉ có cảnh và một bài mốc của hội, không có món. Thêm khung 2.3 "tuần sau khi đã đủ" và 2.3a "chủ đã có băng tay".

### U2-07 · nặng · Rời hội: thiếu luật cho giữa tuần, cho người cuối cùng, cho bài đã đăng và cho người nhận quyền

- **Người và kịch bản:** Hà (lập hội) rời hội Thứ Năm; Hà là người duy nhất trong hội rồi rời; Lan rời rồi vào lại.
- **Các bước:** 2.7 A → "Rời hội" → tấm xác nhận → 2.9 B → 0.14b.
- **Thực tế:**
  - Tấm xác nhận luôn ghi "quyền đổi tên, đổi mã chuyển cho Minh, người vào hội sớm nhất". Hội 1 người (2.1 F) không có Minh. Hội còn 0 người thì sao: mã còn dùng được không, hội có bị xoá không?
  - Minh không được báo là mình vừa thành người giữ quyền. 2.5 gắn nhãn "lập hội" cho Hà; sau khi chuyển, nhãn này sai nghĩa với Minh.
  - Rời giữa tuần: 2 buổi Hà đã góp và 3 buổi lời hứa của Hà có rút khỏi thanh và mục tiêu không? Nếu rút, thanh tụt như U2-03; nếu giữ, mục tiêu còn 3 buổi không ai tập được.
  - Bài đăng, bình luận và đập tay của người đã rời: còn hay mất? 2.7 chỉ nói "Chủ không còn thấy bảng tin".
  - Vào lại cùng hội trên cùng máy: `CLAUDE.md` dòng 50 "Không nối Google thì vào lại hội là thành viên mới". Người đã nối Google thì vào lại có lấy lại thứ tự "vào sớm nhất" và quyền lập hội không?
  - Băng tay của người rời: giữ (tủ đồ đi theo người), nhưng 3.2 E ghi "Cả 6 người hội Cầu Giấy cùng nhận", là chữ gắn với hội cũ.
  - Rời hội để né làm đứt chuỗi hội rồi vào lại Thứ Hai: được không?
- **Đề xuất sửa:** viết luật vào `CLAUDE.md`: rời giữa tuần thì buổi đã góp giữ lại, lời hứa của người rời rút khỏi mục tiêu và chuỗi hội tuần đó; bài cũ giữ với tên, bình luận giữ; người cuối cùng rời thì hội đóng và mã hết dùng (tấm xác nhận nói rõ); người nhận quyền thấy một dải báo ở 2.1; đổi nhãn "lập hội" thành "giữ nhãn hội" sau khi chuyển quyền. Phần vào lại để né chuỗi: CẦN NGƯỜI DÙNG QUYẾT.

### U2-08 · nặng · Buổi nào được tính vào thanh thử thách và bảng xếp hạng: năm trường hợp chưa có luật

- **Người và kịch bản:** Minh tập 6 buổi (hứa 4); Hà dừng giữa chừng; Tú tập trong tuần nghỉ; Linh đồng bộ muộn; Lan xoá một buổi ở 4.3.
- **Mong đợi:** một câu luật ở 2.3 nói "buổi nào được tính".
- **Thực tế:**
  1. **Buổi vượt lời hứa.** 1.6 khung "Buổi vượt lời hứa" ghi "Tính 1 buổi · không thêm mảnh". Tính vào đâu? Nếu tính vào thanh hội, người đã đủ bị kéo đi tập ngày thứ 5, thứ 6 để cứu hội (ép tập quá sức). Nếu không tính, 2.3 phải nói rõ. Mọi khung mẫu đều có số góp ≤ lời hứa nên không đoán được. Bảng 2.1 xếp theo "% lời hứa": 4/3 hiện 133% hay 100%?
  2. **Buổi dừng giữa chừng** (tính 1 buổi, không mảnh): chắc là tính cho hội, nhưng chưa màn nào nói.
  3. **Buổi tập trong tuần nghỉ** (6.3: "được ghi lại, không tính vào lời hứa"): có góp vào thanh không?
  4. **Đồng bộ muộn.** Linh tập Chủ nhật không có mạng, Thứ Hai mới gửi được. Tuần trước của hội đã chốt 15/16 ("quạt chờ thêm một tuần", 2.3 E). Buổi về muộn làm thành 16/16: có ăn mừng bù không? Bài mốc chuỗi hội đăng "Thứ Hai" có được sửa không?
  5. **Xoá buổi** (4.3, xoá mềm): thanh hội tụt xuống dưới mục tiêu sau khi đã ăn mừng; bài đăng của buổi đó còn hay mất?
- **Đề xuất sửa:** CẦN NGƯỜI DÙNG QUYẾT mục 1. Đề xuất: mỗi người góp tối đa bằng lời hứa của mình (không ai bị ép tập thêm, và % không vượt 100). Mục 2: tính. Mục 3: không tính. Mục 4: tuần của hội chốt lúc 12:00 Thứ Hai; buổi về trước giờ đó vẫn tính, sau đó chỉ vào nhật ký riêng. Mục 5: thử thách đã đủ thì không mở lại; bài đăng của buổi bị xoá cũng gỡ. Thêm một dòng luật vào 2.3.

### U2-09 · nặng · Khôi phục chỉ bằng Google: chuỗi về nhưng tủ đồ trống, các món một lần không bao giờ lấy lại được

- **Người và kịch bản:** Hà mất dữ liệu, đã nối Google, không có file sao lưu.
- **Các bước:** 6.10 → đăng nhập Google → "Chuỗi tuần đã về… Tủ đồ cũng về theo file" → 3.1.
- **Mong đợi:** trạng thái tủ đồ luôn khớp những gì 1.6a/1.6c đã trao.
- **Thực tế:** chuỗi là 7 tuần nhưng tủ đồ không về. Chưa rõ lúc này tủ có bộ khởi đầu hay trống hẳn (khung 6.13 "Tủ đồ khi chưa có món nào" có thể chính là trường hợp này).
  - Kính bơi sẽ hiện "Chưa có · Mốc 4 tuần liền" trong khi chuỗi đã là 7. Mốc 4 không chạm lại nên không bao giờ có. 3.2 D tính tiến độ từ chuỗi ("6/12 tuần") nên Kính bơi sẽ ghi kiểu "7/4 tuần".
  - Tạ lon sữa ("Kỷ lục đầu tiên", một lần duy nhất): nhật ký trống nên buổi sau lại là "kỷ lục đầu tiên"? Hay không bao giờ nữa?
  - Băng tay: mất, và theo U2-06 không có đường lấy lại.
  - Sáu món thường và bản màu: gom lại từ đầu, trong khi hội vẫn thấy Hà 7 tuần liền.
- **Đề xuất sửa:** lưu danh sách món đã có (vài chục byte) cùng với hồ sơ trên Firebase khi đã nối Google, để tủ đồ về cùng tên và chuỗi. Nếu không, khi mở 3.1 sau khôi phục, tự trao lại các món mốc mà chuỗi hiện tại đã vượt qua, và nói rõ một lần.

### U2-10 · vừa · Cách làm tròn mục tiêu chưa ghi ở đâu; hội nhỏ thành 100%; hội một người không có thử thách

- **Người và kịch bản:** hội 2 người hứa 2 và 2; hội 2 người hứa 1 và 2; hội 1 người.
- **Thực tế:**
  - Prototype luôn làm tròn lên: 19 → 16, 17 → 14, 18 → 15, 31 → 25, 11 → 9. `CLAUDE.md` chỉ ghi "80% tổng lời hứa (tạm)".
  - Tổng 4 → 3,2 → 4. Tổng 3 → 2,4 → 3. Thẻ ghi "Mục tiêu: 80% tổng lời hứa" nhưng thực tế là 100%.
  - 2.1 F (hội 1 người) không có thẻ thử thách và ghi "Chuỗi của hội bắt đầu khi ai cũng đủ lời hứa". Người tập một mình trong hội của mình có lên chuỗi hội không, có bao giờ nhận băng tay không? Chưa có luật.
  - Cả hội cùng nghỉ: mục tiêu 0/0, chuỗi hội tính sao?
- **Đề xuất sửa:** CẦN NGƯỜI DÙNG QUYẾT: làm tròn xuống (tối thiểu 1) để hội nhỏ luôn có một buổi dư; thử thách và chuỗi hội chỉ chạy khi có từ 2 người đang tính; tuần cả hội nghỉ thì chuỗi hội đứng yên. Ghi con số thật lên thẻ: "Mục tiêu 16 trên 19 buổi đã hứa".

### U2-11 · vừa · Chuỗi hội: thiếu trạng thái "đang 0" và "vừa đứt"; hai loại chuỗi nhảy số ở hai thời điểm khác nhau

- **Người và kịch bản:** hội 10 tuần tuổi, tuần trước Đức thiếu một buổi.
- **Các bước:** 2.1 sáng Thứ Hai.
- **Thực tế:**
  - 2.1 chỉ có "N tuần liền" (A, D) và "Mới lập" (E, F). Hội cũ có chuỗi 0 không có khung. Theo D12 đây sẽ là trạng thái thường gặp nhất. Dùng "Mới lập" cho hội 10 tuần tuổi là sai.
  - Tuần chuỗi đứt không có bài nào trong bảng tin, không có dòng nào nói vì sao (2.4 để v1.1). Cả hội thấy số 3 biến mất mà không hiểu.
  - 2.3 D và 2.3a: quạt quay với Đức 1/3. Cùng một tuần hội vừa "làm được rồi" vừa đứt chuỗi; không màn nào nói hai thứ này tách nhau.
  - Chuỗi riêng "nhảy số ngay ở buổi làm đủ tuần" (`CLAUDE.md` dòng 44). Chuỗi hội thì 2.1 A giữa tuần là 3, 2.1 D sáng Thứ Hai là 4, bài mốc đăng "Thứ Hai": tức là chốt khi sang tuần. Chưa ghi ở đâu. Nếu người cuối cùng đủ buổi tối Thứ Sáu thì hội có lên số ngay không?
- **Đề xuất sửa:** thêm khung 2.1 "chuỗi hội 0, kỷ lục N tuần", không có biểu tượng vỡ, một dòng trung tính "Tuần trước 5/6 người đủ". Ghi luật: chuỗi hội lên số ngay khi người cuối cùng đủ buổi, giống chuỗi riêng. Ở 2.3 thêm một dòng: "Quạt tính theo tổng buổi; chuỗi của hội tính theo từng người."

### U2-12 · vừa · Từ 2.9 sang lập hội hay vào hội là rơi vào màn onboarding

- **Người và kịch bản:** người tập một mình ba tuần rồi mới lập hội; người vừa rời hội.
- **Các bước:** 2.9 A → "Lập hội mới" (`data-go="0.14a"`) hoặc "Vào hội bằng mã" (`data-go="0.14b"`).
- **Mong đợi:** `screens.json` 0.14a/0.14b: `exit_vi` "→ 0.15 (lần đầu) hoặc → 2.1".
- **Thực tế:** prototype 0.14a và 0.14b chỉ có bản onboarding: thanh "Tiến độ bắt đầu", nút lùi "về 0.14", nút "Để sau, sang bước tiếp", và nút chính "sang 0.15" (Bộ khởi đầu). Người đã có tủ đồ sẽ gặp lại màn nhận bộ khởi đầu.
- **Đề xuất sửa:** thêm biến thể "vào từ 2.9" cho 0.14a và 0.14b: không có thanh tiến độ, lùi về 2.9, xong thì sang 2.1, bỏ "Để sau, sang bước tiếp".

### U2-13 · vừa · Lời mời không có đường dẫn tới app; mã cũ vẫn chia sẻ được lúc mất mạng

- **Người và kịch bản:** Hà mời một người bạn chưa có app; Minh mất mạng sau khi Hà đã đổi mã.
- **Các bước:** 2.6 A → "Chia sẻ mã"; 2.7 E → "Đổi mã" → máy Minh 2.6 F.
- **Thực tế:**
  - Bảng chia sẻ "chỉ gửi mã X7K-DH2 và tên hội" (JS 2.6, 2.7). Bước 1 cho người được mời là "Cài app Tạ Nhỏ trên máy". Đây là PWA, không có trên chợ ứng dụng: người nhận không biết mở ở đâu.
  - 2.6 F và 2.7 G: "Mất mạng · mã đã lưu vẫn chia sẻ được". Nếu Hà vừa đổi mã, Minh gửi đi mã chết. Bạn gõ vào thì 0.14b chỉ báo "Không có hội nào có mã này".
  - 0.14b cho xem trước tên hội và tên bốn thành viên trước khi vào. Ai có mã cũng xem được tên, và không ai gỡ được người lạ đã vào (U2-01). Chấp nhận được với nhóm bạn, nhưng nên biết.
- **Đề xuất sửa:** CẦN NGƯỜI DÙNG QUYẾT: lời mời kèm địa chỉ web của app (vẫn chỉ là lời mời, không phải bài tập). Khi mất mạng, ghi kèm "mã có thể đã đổi, có mạng app sẽ kiểm tra lại".

### U2-14 · vừa · 3.3 "Mặc phần đã có" làm mất món đang mặc ở cùng ô

- **Người và kịch bản:** Hà đang đeo Kính bơi, mặc thử Vương miện giấy (chưa có).
- **Các bước:** 3.3 A → chạm Vương miện (3.3 B) → "Mặc phần đã có".
- **Mong đợi:** bỏ món chưa có, giữ nguyên phần còn lại, tức là Kính bơi vẫn trên đầu.
- **Thực tế:** JS 3.3: chạm Vương miện thì lọc bỏ món cùng ô (`worn=worn.filter(…slot!==sl)`), tức là Kính bơi ra khỏi bộ. Bấm lưu thì chỉ bỏ món chưa có (`worn.filter(x => pv.indexOf(x)<0)`). Kết quả lưu là `cotay,dep,tat`: đầu trống. Hà chỉ xem thử mà mất Kính bơi khỏi bộ đang mặc, và avatar ở hội đổi theo.
- **Đề xuất sửa:** khi lưu, ô nào đang giữ món chưa có thì trả về món đã lưu trước đó của ô ấy. Áp dụng cả cho bản màu chưa có.

### U2-15 · vừa · Hết món để gom và thoát giữa 1.6b: 3.1 không có trạng thái

- **Người và kịch bản:** Hà thoát app ở 1.6b; người tập đều tới khoảng tuần 25.
- **Thực tế:**
  - 1.6b chỉ có một nút "Gom món này", mờ cho tới khi chọn. Thoát app lúc này thì thẻ "Đang gom" ở 3.1 và thanh mảnh ở 1.6 gom vào đâu? Buổi tập kế tiếp có mảnh không? Không có khung "chưa chọn món".
  - Còn đúng 1 món thường (tuần 6 theo danh mục 11): 1.6b có khung 3 món và 2 món, không có khung 1 món.
  - 6 món thường × 3 bản màu = 18 chu kỳ. Sau đó không còn gì để gom cho tới đợt món mới. 1.6, 1.6b và 3.1 không có khung "hết bản màu": thẻ mảnh hiện gì, buổi tập có còn "+1 mảnh" không?
  - Băng cổ tay và Tất (bộ khởi đầu) có bản màu không? 3.2 chỉ nói "Món thường có hàng bản màu", "Món mốc chỉ có một màu".
- **Đề xuất sửa:** 3.1 thêm thẻ "Chưa chọn món kế tiếp · Chọn ngay" mở lại 1.6b; mảnh nhận trong lúc chưa chọn được giữ và cộng vào món chọn sau. Thêm khung "Đã gom hết đợt này" ở 3.1 và 1.6 (chỉ còn lời khen và chuỗi tuần, như khi tủ đồ tắt). 1.6b một món: bỏ bước chọn, gom thẳng. Ghi rõ bộ khởi đầu có bản màu hay không.

### U2-16 · vừa · Món mốc và món hội khi chạm lần hai hoặc khi Tủ đồ đang tắt

- **Người và kịch bản:** Hà đứt chuỗi ở tuần 9 rồi lại đủ 4 tuần liền; người tắt Tủ đồ ở 5.8.
- **Thực tế:**
  - Chạm mốc 4 tuần lần hai: 1.6c A luôn ghi "Quà mốc Kính bơi lạc bể" và nút "Nhận quà" → 1.6a. Tủ đã có Kính bơi (món mốc chỉ một màu). Không có khung "mốc đã nhận quà".
  - 3.2 D "6/12 tuần · Còn 6 tuần nữa": tính theo chuỗi hiện tại. Sau khi chuỗi đứt, dòng này lùi về "0/12" dù kỷ lục là 9. Nên nói rõ là chuỗi liền.
  - Tủ đồ tắt (3.1 F): "Không gom mảnh. Quà mốc vẫn được giữ." 1.6 khung "Tủ đồ đang tắt" chỉ có lời khen. Chạm mốc 4 tuần lúc tắt: 1.6c có hiện quà không; bật lại thì quà về lúc nào? Kỷ lục đầu tiên lúc tắt: Tạ lon sữa có được giữ không (chỉ có một lần)? Hội xong thử thách lúc tắt: 2.3a nhịp 2 có hiện băng tay không?
  - 3.1 F ẩn món chưa có, kể cả món đang gom 2/3. Bật lại thì 2/3 còn không? (Tài liệu 06 luật 5: tiến độ không bao giờ mất.)
- **Đề xuất sửa:** mốc đã từng nhận quà thì 1.6c chỉ có huy hiệu, nút "Xong". Khi tủ đồ tắt: món mốc, món kỷ lục và băng tay vẫn vào tủ lặng lẽ, không có màn nhận; 2.3a chỉ chạy nhịp 1. Bật lại thì mảnh dở còn nguyên; ghi một câu ở 3.1 F.

### U2-17 · vừa · 2.2 chưa có trạng thái mất mạng; thông báo bình luận mới chỉ tới chủ bài

- **Người và kịch bản:** Hà ở phòng tập không có mạng, mở bài của Minh.
- **Thực tế:**
  - 2.1 I và 2.1a D có mất mạng (đập tay xếp hàng). 2.2 không có khung mất mạng: viết bình luận, xoá bình luận, xoá bài, báo bình luận lúc mất mạng thì xếp hàng hay chặn?
  - Toast sau khi gửi: "Minh sẽ thấy thông báo" hoặc "Cả hội sẽ thấy" (bài mốc). Lan đã bình luận ở bài của Minh thì có được báo khi Hà trả lời không? 2.1 C chỉ có "bình luận bài của chủ".
  - Bản đầu chưa có thông báo đẩy (D17), nên "thông báo" chỉ là dải ở 2.1. Người không mở tab Hội sẽ không biết. Tab Hội không có chấm báo.
  - Xoá bài (2.2 E) mất luôn bình luận của người khác, không có Hoàn tác, trong khi xoá buổi tập (4.3) có.
- **Đề xuất sửa:** thêm khung 2.2 mất mạng: bình luận xếp hàng có dấu đồng hồ như đập tay; xoá và báo chờ mạng. Thêm chấm trên tab Hội khi có bình luận mới. Thêm "Hoàn tác" trên toast xoá bài.

### U2-18 · vừa · Thứ tự các màn tự hiện khi mở app chưa được định

- **Người và kịch bản:** Hà mở app sáng Chủ nhật: hội vừa xong thử thách, có 4 đập tay mới, có buổi dở từ hôm qua.
- **Thực tế:** các màn tự hiện: 2.3a D ("tự hiện khi mở app sau khi hội đủ buổi"), 2.1a E ("lần mở app sau"), 6.12 buổi dở, 6.4 quay lại sau khi vắng, 6.15 có bản mới. Không tài liệu nào xếp thứ tự hay giới hạn số màn chồng nhau. Riêng người tập buổi làm đủ 16/16: 2.3a chen vào đâu trong chuỗi "1.6 → 1.6c → món mốc → món thường → 1.6b → 1.1" (`CLAUDE.md` dòng 44)? 1.6 không có đường sang 2.3a.
- **Đề xuất sửa:** ghi một thứ tự: hệ thống (6.15, 6.10) → buổi dở (6.12) → 2.3a → 2.1a; tối đa hai màn mỗi lần mở, phần còn lại thành dải ở 2.1. Sau buổi tập: 2.3a đứng sau 1.6b, trước 1.1.

### U2-19 · vừa · 2.3a thiếu góc nhìn của chính người 0 buổi và người đang nghỉ

- **Người và kịch bản:** Đức (0 buổi) và Tú (nghỉ có phép) mở app sau khi hội xong.
- **Thực tế:** 2.3a F/G vẽ Đức và Tú trong cảnh, nhưng người xem vẫn là Hà. 2.3a D ghi "chủ góp 3 buổi". Với Đức, dòng này là "chủ góp 0 buổi"? Với Tú là gì? Đây là hai người dễ thấy ngại nhất, và luật "góp 0 buổi vẫn nhận" được chốt là vì họ.
- **Đề xuất sửa:** thêm hai khung: người 0 buổi (không ghi con số, ví dụ "Cả hội để phần chủ một chiếc") và người đang nghỉ ("Chủ cứ nghỉ, băng tay đã ở trong tủ").

### U2-20 · nhẹ · Số liệu mẫu lệch nhau giữa các khung

- 2.3 A dải ngày: T3 = 1. Minh 3/4 buổi vào tối Thứ Tư thì phải tập cả T2, T3, T4 (mỗi ngày tính một buổi); Tú có bài "Hôm qua" (T3). Vậy T3 ít nhất là 2. Script kiểm tra tổng nhưng không kiểm tra theo ngày.
- 2.1 A: bài "Linh và Găng nhận Kính bơi lạc bể · Hôm qua · Mốc 4 tuần liền". Mốc chỉ chạm ở buổi làm đủ tuần, nhưng Linh mới 1/3 tuần này.
- 2.1 D (đầu tuần, chuỗi hội 4): bảng tin vẫn là bài "Cả hội đủ 3 tuần liền! Thứ Hai" và "Hà vừa xong".
- 3.1 A: Hà 6 tuần liền nhưng mới có 5 món thường và đang gom món thứ 6. Sáu tuần đủ buổi là 18 mảnh, tức 6 món. `CLAUDE.md` dòng 43 đã nhận là "Khăn mẫu hụt tuần", nhưng "hụt tuần" và "6 tuần liền" không đi cùng nhau được nếu không có 3 buổi dừng giữa chừng. Nên ghi câu chuyện của dữ liệu mẫu vào một chỗ.
- **Đề xuất sửa:** sửa dữ liệu mẫu; thêm kiểm tra theo ngày vào script dựng.

### U2-21 · nhẹ · Chạm vào chỗ chưa có trong bản đầu

- 2.5: cả 35 dòng thành viên có `data-todo="2.5a (Hồ sơ bạn tập, bản 1.1)"`. Ở bản đầu, dòng phải không bấm được, hoặc mở một tấm nhỏ.
- 3.1 F nút "Bật lại": toast "Cài đặt (tab Tôi) chưa có bản thiết kế". 5.8 đã có; đổi thành sang 5.8.
- 6.13 khung "Tủ đồ khi chưa có món nào": đường thường không tới được, vì 0.15 luôn cho 2 món (3.1 C). Nếu khung này dành cho khôi phục bằng Google (U2-09) thì cần ghi rõ.
- 2.1 F (hội 1 người) không có nút "Mời bạn" ở đầu màn như các khung khác, chỉ có thẻ mời bên dưới. Không lỗi, ghi lại cho đủ.

### U2-22 · nhẹ · 2.7 đổi tên hội có hai cách lưu; chưa có kiểm tra tên

- 2.7 A: chạm "Sửa", gõ, rời ô là lưu ngay (JS: `blur` → "Đã lưu tên mới. Cả hội thấy ngay."), không có nút Huỷ. 2.7 C lại vẽ hai nút "Huỷ" và "Lưu tên". Hai khung của cùng một việc theo hai cách; theo cách A thì gõ nhầm rồi chạm ra ngoài là cả hội thấy tên sai.
- Tên trống, tên quá dài (0.14a giới hạn 16), tên trùng: 2.7 không có khung lỗi, trong khi 6.14 có mẫu lỗi ô nhập.
- **Đề xuất sửa:** chỉ giữ cách của 2.7 C (Huỷ / Lưu tên); thêm lỗi tên trống.

### U2-23 · nhẹ · Tên ô của Băng tay và các món ở tay dễ gây hiểu nhầm

- 3.2 E gọi ô của Băng tay là "Ô tay". 3.3 có bốn món trong nhóm Tay với ba chỗ gắn: "cổ tay" (Băng cổ tay), "cánh tay" (Băng tay), "cầm tay" (Cốc, Tạ). 3.1 xếp Băng cổ tay, Cốc, Tạ vào "Tay 3/3 món" còn Băng tay ở mục riêng.
- Người dùng không đoán được món nào thay món nào cho tới khi chạm. 3.2 A có câu rất tốt cho ô đầu ("Đội mũ thì Kính bơi về tủ, đầu chỉ vừa một món"); Cốc và Tạ chưa có câu tương tự.
- 1.6a "Đeo luôn" / "Cầm luôn" thay món cùng ô mà không nói (nhận Tạ lon sữa khi đang cầm Cốc).
- 3.1 "Cổ và bụng" gộp hai ô khác nhau: Chìa khoá và Túi đeo cùng lúc được, Chìa khoá và Huy chương thì không.
- **Đề xuất sửa:** 3.2 E ghi "Ô cánh tay"; thêm câu "cùng chỗ cầm" cho Cốc và Tạ ở 3.2; ở 1.6a thêm một dòng nhỏ khi món mới thay món đang mặc.

### U2-24 · nhẹ · Băng tay với người chưa có hội

- 3.1 hiện "Băng tay Hội mình · Chưa có · Thử thách hội" cho cả người tập một mình. Chạm thì sang 3.2, không có đường sang 2.9 để lập hội. Món nhìn thấy mà không có lối đi tới.
- **Đề xuất sửa:** ở 3.2 của Băng tay, khi chưa có hội, nút chính là "Lập hoặc vào hội" (sang 2.9).

### U2-25 · nhẹ · D6 đổi bạn đồng hành: tấm xác nhận chưa tính Băng tay và bản màu; 2.3 G giả định mỗi người một cặp màu riêng

- 5.5 F: "Bình mặc được cả 9 món", liệt kê 4 món đang mặc và 5 món trong tủ. Khi chủ đã có Băng tay và bản màu, tấm này cần đếm cả hai (ví dụ "9 món, 1 băng tay, 2 bản màu"), nếu không người dùng sẽ lo mất.
- 5.5: "Màu Bạc hà · cả hội thấy màu này". 2.3 G: "cặp bạn đồng hành + màu không trùng ai". Hội 10 người chọn tự do trong 18 cặp thì trùng là chuyện thường; hai đoạn thanh sẽ cùng màu. Tên viết tắt dưới thanh đã đỡ một phần ("Hà", "Mi", "Tú"…), nhưng hai người tên "Hà" và "Hải" thì trùng cả tên viết tắt.
- Đổi bạn đồng hành không tạo bài trong bảng tin: cả hội thấy avatar Hà đổi từ Khăn sang Bình mà không biết vì sao. Chấp nhận được, ghi lại cho đủ.
- **Đề xuất sửa:** 5.5 F đếm đủ; 2.3 không dựa vào màu để phân biệt người.

### U2-26 · nhẹ · Nút lùi cố định một đích dù vào từ màn khác

- 2.6: nút lùi và "Để sau" luôn `data-back="2.1"`, dù vào từ 2.5 hay 2.7 (`screens.json`: "→ màn trước").
- 3.2: lùi luôn về 3.1, dù vào từ 1.6a. 3.3: nút X luôn về 3.1, dù vào từ 3.2 (người dùng mất chỗ đang xem).
- 2.2: lùi luôn về 2.1, dù vào từ 2.1a E ("Xem bài") lúc mở app. Chấp nhận được.
- 3.3 X "Thoát, không lưu" không hỏi lại khi đã đổi nhiều món.
- **Đề xuất sửa:** lùi về màn trước thật sự; 3.3 hỏi một câu khi bộ đã khác bộ đang mặc.

---

## C. Kịch bản đã đi mà không thấy lỗi

- **Mục tiêu 80%:** khớp ở mọi khung (19→16, 17→14 khi Tú nghỉ, 18→15, 11→9, 31→25); 2.1 và 2.3 ghi cùng một con số.
- **Ai được tính:** người nghỉ có phép bị loại khỏi mục tiêu, xếp hạng và chuỗi hội ở cả 2.1 G, 2.3 C, 2.5 C, 2.3a F. Người 0 buổi vẫn ở trong mục tiêu, ghi "Chưa tập", không có số hạng.
- **Thưởng cả hội:** 2.3a F/G: Tú (nghỉ có phép) và Đức (0 buổi) vẫn có tên và vẫn nhận; "Cả 6 người đều nhận, góp ít cũng có" đúng chữ đã chốt.
- **Quyền người lập hội:** 2.7 A (Hà) sửa tên, đổi mã; 2.7 B (Minh) chỉ xem, có dòng giải thích. Đổi mã: người trong hội không bị ảnh hưởng.
- **Mời bạn:** 2.6 và 2.7 mở bảng chia sẻ của máy, gửi mã và tên hội (0.14a thêm một câu mời). `CLAUDE.md` ghi "chỉ gửi mã mời": lệch nhỏ, không có nội dung tập nào ra ngoài. Hội đủ 10 người: 2.6 C và 2.5 D bỏ nút mời, 0.14b có khung "hội đã đủ".
- **Bài đăng và bình luận:** bài có dòng tự viết; xoá bình luận của mình (có xác nhận); báo bình luận người khác (ẩn với người báo); xoá bài của mình (buổi tập vẫn trong nhật ký); bài kỷ lục không ghi kg; 200 ký tự.
- **Đập tay:** bấm, rút lại, mất mạng xếp hàng, không tự đập tay bài mình, phía người nhận (2.1a E), danh sách ai đã đập tay khớp con số ở 2.1 và 2.2.
- **Đồng hạng** (2.1 H): Hà và Lan cùng hạng 2, người sau là hạng 4.
- **Đổi lời hứa giữa tuần** (5.3): có hiệu lực từ Thứ Hai, nên không lách được mục tiêu hội hay % xếp hạng trong tuần.
- **Tủ đồ, đếm món:** 3.1 A 9/12 và "đang mặc 4" khớp danh sách; 3.1 C 2/12; 3.1 D 10/12 sau Chìa khoá; Băng tay không tính vào 12.
- **Khớp 1.6a/1.6b/1.6c:** Chìa khoá 2/3 (1.6 B, 3.1 A, 3.2 C) → 3/3 (1.6 A) → 1.6a A → 1.6b A chọn Dép hồng → 3.1 D/E "Đang gom Dép tổ ong hồng 0/3". Băng đô tím (1.6a C) khớp 3.2 F và 3.3 G. Huy chương "6/12 tuần" khớp chuỗi 6. Thứ tự bày món ở 1.6b khớp danh mục 11 mục 5.
- **Bản màu:** chỉ mở sau 6 món thường; trước đó chạm màu chưa có thì báo; bản chưa có chỉ mặc thử, nút chính "Xem cách có"; món mốc một màu.
- **Mặc thử và mặc thật:** món chưa có có nhãn "Chưa có", không lưu được; món cùng ô thay nhau, khác ô đeo cùng lúc (Băng cổ tay + Tạ; Cốc thay Tạ); nút "Mặc bộ này" mờ khi chưa đổi gì.
- **Món chưa thể có nhưng vẫn thấy:** Vương miện (26 tuần), Huy chương (12 tuần), Tạ lon sữa (kỷ lục đầu), Băng tay: đều có một dòng cách lấy, không có tỉ lệ rơi.
- **D6:** 5.5 F giữ tủ đồ, mảnh, chuỗi, màu; 3.1 H/I cùng dữ liệu trên Bình và Găng.
- **Mất mạng:** 2.1 I, 2.3 F, 2.5 E, 2.6 F, 2.7 G, 2.9 C đều có dải "số liệu lúc 18:42"; việc cần mạng (đổi tên, đổi mã, rời hội, lập, vào) báo chờ mạng.

## D. Câu hỏi còn mở

1. Người lập hội có quyền gỡ thành viên và gỡ bình luận không? (U2-01, U2-05)
2. "Nghỉ" không phép có được miễn khỏi mục tiêu và chuỗi hội không? `CLAUDE.md` và 6.3 G đang nói khác nhau. (U2-03)
3. Xin nghỉ "tuần này" muộn tới đâu thì còn đổi được mục tiêu hội? (U2-03)
4. Tuần đầu của người mới vào: có góp buổi, có tính vào chuỗi hội, có nhận thưởng không? (U2-04)
5. Sau tuần đầu bật được quạt thì thử thách và phần thưởng là gì? Người vào sau có đường nào lấy băng tay không? (U2-06)
6. Buổi vượt lời hứa có góp vào thanh thử thách không? (U2-08)
7. Tuần của hội chốt lúc nào, và buổi đồng bộ muộn xử lý ra sao? (U2-08)
8. Làm tròn mục tiêu lên hay xuống? Hội một người có thử thách và chuỗi hội không? (U2-10)
9. Chuỗi hội lên số ngay khi người cuối đủ buổi, hay sáng Thứ Hai? (U2-11)
10. Lời mời có kèm địa chỉ web của app không? (U2-13)
11. Có lưu danh sách món đã có lên Firebase khi nối Google không? (U2-09)
12. Bộ khởi đầu có bản màu không? Hết cả 18 bản màu thì thẻ mảnh hiện gì? (U2-15)
13. Người rời hội rồi vào lại (đã nối Google) có lấy lại thứ tự và quyền lập hội không? (U2-07)
