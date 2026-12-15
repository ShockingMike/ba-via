# 12 — Luật hệ thống của Tạ Nhỏ

Ngày: 2026-12-06. Sửa lần 5: 2026-12-09; lần 6: 2026-12-15 (mục 22). **Từ 2026-12-06 đây là nguồn chuẩn về luật.** `CLAUDE.md` giữ các quyết định chính; tài liệu 06, 08, 11 và các bản mẫu nói khác thì theo tài liệu này.

**Tài liệu này gộp:**
- các quyết định đã chốt trong `CLAUDE.md`;
- bảng D1–D17 trong `TRACKING.md`;
- tài liệu 06, 08, 11;
- quyết định Q1–Q21c của đợt soát UX (`ux-review/TONG-HOP.md` mục 2). Người dùng duyệt "Theo đề xuất hết" ngày 2026-12-06;
- quyết định Q22–Q25 về sức khoẻ, theo `research/02-safety-rules.md` cộng các điểm người dùng chốt ngày 2026-12-06 (mục 17). Nhiều mục còn chờ người rà chuyên môn (D16) xác nhận;
- hai quyết định người dùng chốt ngày 2026-12-08 (L-01 sau sinh và sau mổ, L-04 dấu hiệu sản khoa ở 6.1) và các sửa chữ sau khi dựng Đợt 1 (`blender/out/via/n1203/fix15/RULES-WORDING.md`), ghi ở mục 22, lần 5.

## Cách đọc

- Mỗi luật có một mã `R<mục>.<số>`. Code, màn hình và ca kiểm thử trích mã này.
- Ngoặc vuông cuối luật là nguồn:
  - `[CLAUDE]`: `CLAUDE.md`;
  - `[Dx]`: bảng quyết định;
  - `[Qx]`: quyết định của đợt soát UX;
  - `[Fx]`: lỗi sửa ngay trong TONG-HOP;
  - `[06]`, `[08]`, `[11]`: các tài liệu cùng thư mục;
  - `[mới]`: các quyết định để hở chỗ này, tài liệu này tự chọn. Danh sách ở mục 20, chờ người dùng xem lại.
- **(cấu hình)**: con số tạm theo D15. Con số nằm trong file cấu hình và được chỉnh sau vòng thử 4 tuần. Bảng đủ ở mục 19.
- **(tạm, chờ B0)**: luật phụ thuộc phép thử trên iPhone thật.
- **(đổi 2026-12-06)**: luật khác với luật đã chốt trước đó.

## Thuật ngữ

| Từ | Nghĩa |
|---|---|
| Lời hứa (N) | Số buổi tạ mỗi tuần mà chủ tự chọn, từ 1 tới 6 |
| Buổi tạ | Buổi tập theo bài app ra. Đi bộ không phải buổi tạ |
| Set | Một lần làm liền nhiều lần của một bài rồi nghỉ. Trên màn luôn viết "set", không viết "lượt" hay "hiệp"; "lần lượt", "tới lượt" vẫn dùng như thường (2026-12-10, soát Đợt 2) |
| Xong một bài | Đã ghi đủ số set của bài đó, theo kế hoạch buổi |
| Kế hoạch buổi | Danh sách bài app ra cho buổi, sau khi đã chỉnh theo check-in, thời lượng và đổi bài |
| Buổi trọn | Buổi kết thúc theo đường thường, tức là sau bài cuối của kế hoạch buổi |
| Buổi dừng | Buổi kết thúc trước bài cuối, khi đã xong ít nhất 1 bài |
| Buổi dừng vì an toàn | Buổi dừng mà trong buổi đó chủ đã báo đau ở 1.4b từ mức 3 trở lên (hoặc đau nhói, tê, lan ở mức nào cũng vậy), hoặc app đã bảo dừng bài hay dừng vùng, hoặc buổi kết thúc qua 6.1 (R2.6) |
| Nháp | Buổi đã mở nhưng chưa xong bài nào |
| Buổi tính | Buổi tạ được tính vào lời hứa tuần (R2.1–R2.3) |
| Tập thêm | Buổi tạ không được tính: vượt N trong tuần, hoặc là buổi thứ hai trong ngày. Vẫn ghi vào lịch sử |
| Tuần đạt | Tuần có số buổi tính từ N trở lên |
| Chuỗi riêng | Số tuần đạt liền nhau của một người |
| Người được tính | Thành viên hội phải đủ lời hứa thì hội mới đạt tuần (R9.1) |
| Chuỗi hội | Số tuần liền mà mọi người được tính đều đạt |
| Lịch sử | Dữ liệu luôn được tính lại: buổi, kết quả tuần, chuỗi hiện tại, gợi ý tạ |
| Sổ thưởng | Dữ liệu chỉ ghi thêm, không bao giờ thu hồi: món, mốc, huy hiệu, phép đã cộng, kết quả tuần của hội |
| Sổ tóm tắt | Bản tóm tắt nhỏ đi kèm file sao lưu và Google, dùng khi khôi phục (R13.2) |

---

## 1. Tuần, ngày và giờ

- **R1.1** Một tuần chạy từ 00:00 Thứ Hai tới 23:59 Chủ nhật, theo giờ địa phương. [08, Q16]
- **R1.2** Ngày và tuần của một buổi lấy theo giờ địa phương lúc bắt đầu buổi. App lưu kèm múi giờ. Buổi vắt qua nửa đêm, kể cả đêm Chủ nhật, tính cho ngày và tuần bắt đầu. [CLAUDE, Q6, Q16]
- **R1.3** Tuần của một người khép lại lúc hết Chủ nhật, sau khi mọi buổi bắt đầu trong tuần đó đã kết thúc (kể cả buổi tự kết thúc ở R2.8). Mọi phép tính tuần (chuỗi riêng, phép, hội, thử thách) chạy sau bước này. [Q6]
- **R1.4** App tin giờ trên máy, không dùng giờ máy chủ. [Q16]
- **R1.5** Chặn lùi giờ:
  - App nhớ mốc giờ lớn nhất nó từng thấy: lần mở app, giờ bắt đầu buổi, giờ ghi set.
  - Mốc này so theo giờ UTC, nên người bay sang múi giờ khác không bị coi là lùi giờ.
  - Giờ máy nhỏ hơn mốc đó quá 10 phút **(cấu hình)** thì app báo một dòng. Buổi bắt đầu lúc ấy vẫn vào lịch sử nhưng là Tập thêm: không tính cho tuần nào (kể cả tuần đang chạy), không có mảnh, không góp cho hội.
  
  [Q16; mới: thêm "lần mở app" vào mốc so sánh; lần 4: chặn cả tuần đang chạy (V5) và cho 10 phút sai số đồng hồ]
- **R1.6** Tuần của hội tính theo múi giờ của hội. Múi giờ này đặt lúc lập hội, theo máy người lập (mặc định giờ Việt Nam). Một buổi thuộc tuần nào thì vẫn theo R1.2, tức theo giờ của chính người tập. Lúc chốt tuần của hội: R9.10. [mới]

## 2. Buổi tập

- **R2.1** Buổi được tính khi đã xong ít nhất 1 bài. Chưa xong bài nào là nháp, không tính. [CLAUDE]
- **R2.2** Mỗi ngày tối đa 1 buổi tính. Chỉ buổi tạ đã tính mới chiếm suất trong ngày; đi bộ và nháp không chiếm. Buổi tạ thứ hai trong ngày là Tập thêm: vào lịch sử, không tính vào lời hứa, không có mảnh. [CLAUDE, Q6]
- **R2.3** Mỗi tuần tối đa N buổi tính, với N là lời hứa của tuần đó. Buổi tính xếp theo giờ bắt đầu; từ buổi thứ N+1 là Tập thêm. [Q8, Q14, Q19, 06]
- **R2.4** Buổi trọn có mảnh (R4.2). Buổi rút gọn 3 bài do check-in vẫn là buổi trọn nếu đi hết 3 bài đó. [06, CLAUDE]
- **R2.5** Buổi dừng (bấm "Xong buổi tại đây" ở 1.4g, hoặc tự kết thúc ở R2.8) tính 1 buổi: giữ chuỗi, tính vào lời hứa tuần. Buổi tự bỏ dở thì không có mảnh. Buổi dừng mà trong buổi chỉ báo đau âm ỉ mức 1–2 (không tăng dần) cũng là tự bỏ dở. [CLAUDE; chốt 2026-12-06 (CN2): phần mức 1–2]
- **R2.6** (đổi 2026-12-06) Buổi dừng vì an toàn có mảnh như buổi trọn, và không bao giờ bị coi là tự bỏ dở. Buổi dừng là vì an toàn khi có một trong bốn điều sau trong chính buổi đó:
  - đã báo đau ở 1.4b từ mức 3 trở lên;
  - đã báo đau nhói, buốt, tê hoặc lan, ở mức nào cũng vậy;
  - app đã bảo dừng bài hoặc dừng vùng: đau tăng dần sau mỗi set (R17.26), dấu hiệu sau sinh ở 1.4b (R17.14), hoặc nút "Chỉ dừng chỗ đang đau" của 6.1 nhóm ba (R17.34);
  - buổi kết thúc qua 6.1, kể cả nút "Kết thúc buổi" riêng của nhóm sản khoa (R17.13, R17.34).
  
  Không ai được thưởng vì giấu đau, và cũng không ai lấy được mảnh bằng cách báo "hơi ê" rồi dừng: báo từ mức 3 hay đau tăng dần đều kéo theo hạ tạ hoặc đổi bài ở buổi sau (R17.31), còn mức 1–2 không tăng thì không. [Q1; chốt 2026-12-06 (CN2): ngưỡng mức 3; lần 4 (N1): điều thứ ba; lần 5: tên nút nhóm ba, nút của nhóm sản khoa (L-04)]
- **R2.7** Dừng vì an toàn khi chưa xong bài nào thì vẫn là nháp (R2.1): không tính, không có mảnh. App không coi đó là thất bại và hỏi thăm một câu ở lần mở sau. [mới, theo 08 mục 6.1]
- **R2.8** (đổi 2026-12-06) Tự kết thúc:
  - Buổi đã xong ít nhất 1 bài mà 3 tiếng **(cấu hình)** không ghi set thì tự kết thúc.
  - Buổi tính cho ngày bắt đầu, kể cả khi đã sang ngày mới hay tuần mới.
  - Lần mở app sau, 6.12 chỉ báo lại. Không ai "vá" được tuần đã khép bằng cách tập nốt vào tuần sau.
  
  [Q6]
- **R2.9** (đổi 2026-12-06) Nháp:
  - Chỉ tập tiếp được trong 3 tiếng **(cấu hình)**, tính từ lần ghi set cuối (hoặc từ lúc mở buổi, nếu chưa ghi set nào).
  - Quá hạn thì chỉ còn "Bỏ" hoặc "Bắt đầu buổi mới".
  - Nháp được giữ 7 ngày **(cấu hình)** để xem hoặc bỏ, sau đó tự xoá.
  
  [Q6, CLAUDE]
- **R2.10** Tập tiếp trong ngày:
  - Buổi đã dừng mở lại được bằng "Tập tiếp" tới hết ngày bắt đầu của nó. 1.1 mời "Tập tiếp buổi lúc sáng" thay vì mở buổi mới.
  - Phần tập tiếp gộp vào cùng buổi, không thành buổi mới.
  - Buổi gộp mà đi hết bài cuối thì thành buổi trọn và có mảnh nếu trước đó chưa có. Một buổi không bao giờ có quá 1 mảnh.
  - Chủ chọn "Bắt đầu buổi mới" thay vì "Tập tiếp" thì buổi mới là Tập thêm (R2.2).
  
  [Q6; mới: phần mảnh của buổi gộp]
- **R2.11** Treo máy: sau 20–30 phút **(cấu hình, chọn một số khi code)** không ghi set, app nhả khoá giữ màn hình sáng; lần chạm sau mở 6.12. Số phút của một buổi là thời gian có hoạt động. [F23]
- **R2.12** Đi bộ:
  - Không tính vào lời hứa, không giữ chuỗi, không có mảnh, không góp thử thách, không tính thứ hạng hội, không chiếm suất trong ngày.
  - Vẫn vào lịch sử, vẫn được đếm khi nhắc sao lưu.
  - Người mới chọn 5–6 buổi được gợi ý đổi thành 3–4 buổi tạ, ngày còn lại đi bộ.
  
  [D9, CLAUDE, Q6, F39]
- **R2.13** Với chuỗi và hội, buổi tính nào cũng như nhau: buổi trọn, buổi rút gọn, buổi vùng vàng hay đỏ, buổi dừng (kể cả tự bỏ dở) đều là 1 buổi. Chỉ mảnh là khác nhau (R4.2). [CLAUDE, Q14]

## 3. Lời hứa tuần

- **R3.1** N từ 1 tới 6 buổi tạ mỗi tuần, chọn ở 0.7, sửa ở 5.3. Với lời hứa 1, mỗi món có thanh 0/1, và buổi chạy khung 1 buổi toàn thân 3 bài cốt lõi (`research/01-programming.md:479`). Người ở chế độ nhẹ được gợi ý khoảng 3 buổi, không bị chặn (R17.18). [Q17, Q22]
- **R3.2** Không có ngày tập cố định:
  - Ngày nào tuần chưa đủ N buổi tính cũng là "Vào tập". 1.1 ghi "còn k buổi tuần này".
  - Hôm qua vừa tập thì app gợi ý nghỉ, không chặn.
  - Nhãn "Tập thêm" chỉ dùng cho buổi không tính.
  
  [Q8]
- **R3.3** Đổi N ở 5.3:
  - Có hiệu lực từ 00:00 Thứ Hai tuần sau. Tuần đang chạy vẫn chấm theo N cũ, cả với chuỗi, mục tiêu hội lẫn mảnh.
  - Lưu nhiều lần trước Thứ Hai thì lần lưu cuối thắng.
  - "Huỷ thay đổi" bỏ thay đổi đang chờ và không để lại gì. 5.1 hiện "3 buổi · từ 30/11: 4 buổi".
  
  [CLAUDE, Q9, F37]
- **R3.4** Đổi số phút mặc định có hiệu lực từ tuần sau. Cân nặng chỉ sửa ở 4.5. [CLAUDE]

## 4. Mảnh và món

- **R4.1** Đồ chỉ có một cách lấy là đến tập. Không có tiền thật, tiền ảo, cửa hàng, hộp may rủi hay món hết hạn. Chủ luôn thấy trước món sắp nhận. [06]
- **R4.2** Mỗi buổi tính cho 1 mảnh, trừ buổi tự bỏ dở (R2.5) và buổi trong tuần Nghỉ ốm (R6.9). Buổi dừng vì an toàn có mảnh (R2.6). Tập thêm, nháp và đi bộ không có mảnh.

  Buổi tính tối đa N mỗi tuần, nên mảnh cũng tối đa N mỗi tuần. Mảnh của buổi tự bỏ dở không được bù bằng một buổi vượt lời hứa.

  Mảnh được chốt lúc buổi kết thúc (R12.2). Lịch sử tính lại sau đó (xoá buổi, khôi phục, đổi thứ tự buổi tính) không phát thêm mảnh cho buổi nào, kể cả khi một buổi Tập thêm thành buổi tính. Chỉ R12.5 trả lại mảnh. [CLAUDE, Q1; lần 4 (n5): mảnh chốt lúc kết thúc]
- **R4.3** Mảnh chỉ vào món thường hoặc bản màu đang gom. Món khởi đầu, món mốc, món kỷ lục và băng tay không cần mảnh. [11]
- **R4.4** Số mảnh cần (M) của một món được cố định lúc món bắt đầu gom. M bằng lời hứa có hiệu lực trong tuần món đó bắt đầu, không phải số vừa lưu ở 5.3. "Tuần món bắt đầu" là tuần của mảnh đầu tiên tính cho món đó, kể cả mảnh được giữ trong lúc chủ chưa chọn món (R4.10). Hoãn chọn món sang một tuần có lời hứa thấp hơn vì thế không làm M nhỏ đi. [F1; lần 4 (V7): định nghĩa tuần bắt đầu]
- **R4.5** Thanh đầy thì món vào tủ ngay, và app bày món kế tiếp (R4.11). [CLAUDE]
- **R4.6** (đổi 2026-12-06) Giảm lời hứa:
  - Áp dụng lúc N mới có hiệu lực (00:00 Thứ Hai). Lúc bấm Lưu thì chưa áp.
  - Món đang gom giữ số mảnh đã có. Số mảnh còn thiếu không vượt N mới: M mới = nhỏ hơn trong hai số M cũ và (đã có + N mới).
  - Ví dụ: đang 1/6, hạ xuống 2 thì còn thiếu 2, thanh hiện 1/3.
  
  [Q9]
- **R4.7** Tăng lời hứa: món đang gom giữ nguyên M. Món bắt đầu từ tuần N mới có hiệu lực thì cần N mới. [CLAUDE, Q9, F1]
- **R4.8** Trần cứng: mỗi tuần tối đa 1 lần thanh đầy, tức 1 món thường hoặc 1 bản màu.

  Nếu có mảnh làm đầy thanh lần thứ hai trong cùng tuần, món đó chờ, tới 00:00 Thứ Hai tuần sau mới vào tủ. Món mốc, món kỷ lục và băng tay nằm ngoài trần này. [CLAUDE, F1, 11]

  Món chờ: 1.6 báo ngay lúc thanh đầy rằng món về tủ vào Thứ Hai. 1.6a rồi 1.6b chạy ở lần mở app đầu tiên từ 00:00 Thứ Hai, trong hàng chạy lại của R12.2. (chốt 2026-12-06, theo đề xuất kế hoạch màn)

  Món chờ dùng suất "1 lần thanh đầy" của tuần nó về tủ. Nếu nhiều món cùng chờ, mỗi tuần chỉ một món về; các món còn lại xếp hàng sang các tuần sau. Thanh đầy thêm trong tuần mà suất đã dùng thì món đó cũng vào hàng chờ. [lần 4 (V7)]
- **R4.9** Mảnh không bao giờ mất và không có hạn. Tuần hụt, tuần nghỉ, vắng lâu: mảnh đã có vẫn còn đó. Ngoại lệ duy nhất là xoá buổi (R12.4). [06, CLAUDE]
- **R4.10** Mảnh nhận trong lúc chủ chưa chọn món kế tiếp vẫn được giữ, và cộng vào món ngay khi chọn (vẫn theo R4.8). 1.1 và 3.1 có thẻ "Chọn món kế tiếp". [F4]
- **R4.11** Thứ tự món:
  - Xong 0.15, chủ có 2 món khởi đầu: Băng cổ tay vải, Tất lệch đôi. Bộ khởi đầu chỉ nhận một lần.
  - Món thường đầu tiên luôn là Băng đô len 1996, không chọn.
  - Từ món thứ hai, 1.6b bày 3 món thường chưa có để chủ chọn 1. Còn ít hơn 3 thì bày số còn lại. Còn đúng 1 thì bỏ bước chọn.
  - Thứ tự bày theo danh mục 11, mục 5.
  
  [11, F4, F24]
- **R4.12** Bản màu:
  - Chỉ bắt đầu sau khi gom đủ 6 món thường. Tính theo số món, không theo tuần lịch.
  - Mỗi món thường có 3 bản màu, tên theo màu (tím, xanh lá, hồng…). Mỗi bản màu cần M mảnh như món thường.
  - Bộ khởi đầu, món mốc, món kỷ lục và băng tay không có bản màu.
  
  [CLAUDE, Q11]
- **R4.13** Hết món: đã có đủ 6 món thường và 18 bản màu thì app ngừng phát mảnh và nói thật.
  - 1.6 chỉ còn lời khen và chuỗi tuần.
  - 3.1 ghi "Tủ đã đủ, chờ đợt món mới".
  - 1.6a của bản màu cuối về thẳng 1.1.
  - Buổi trong lúc hết món không sinh mảnh để dành. Có đợt món mới thì phát mảnh lại từ buổi tính kế tiếp.
  
  [Q11]
- **R4.14** Đợt món 2 (4–5 món, ưu tiên quạt nhựa) phải ra trước khi người tập đều nhất của nhóm thử tới tuần 20. Cách bày đợt 2 (món thường mới trước, hay xen với bản màu) sẽ chốt khi làm đợt 2. [CLAUDE, Q11; mới: để mở]
- **R4.15** Tắt tủ đồ (5.8) chỉ là ẩn:
  - Mảnh, món thường, món mốc và băng tay vẫn tích ngầm. Trong lúc ẩn, app tự chọn món kế tiếp theo thứ tự danh mục.
  - Bật lại là thấy đủ.
  - Chuỗi và huy hiệu vẫn chạy như thường.
  
  [Q15; mới: app tự chọn món khi tủ đồ ẩn]
- **R4.16** Đồ được mặc thật lên avatar: mesh 3D gắn rig, render theo lớp, không dán icon. Mỗi bạn đồng hành có 6 màu cố định. [CLAUDE, D2]
- **R4.17** Đổi bạn đồng hành ở 5.5 phải có xác nhận.
  - Tủ đồ, mảnh, chuỗi và phép đi theo người.
  - Màu đang dùng được giữ.
  - Tên mới chỉ là gợi ý; tên chủ tự đặt thì giữ nguyên.
  
  [D6, CLAUDE, F31]

## 5. Chuỗi riêng và mốc

- **R5.1** Chuỗi riêng chỉ đếm tuần đạt. Số nhảy ngay ở buổi tính làm đủ N của tuần, không chờ hết tuần, trừ tuần làm quen (R7.1). [CLAUDE, Q7]
- **R5.2** Khi tuần khép (R1.3), kết quả tuần là một trong các loại sau:

| Kết quả | Khi nào | Chuỗi riêng |
|---|---|---|
| Đạt | Có ít nhất N buổi tính, kể cả trong tuần nghỉ hay Nghỉ ốm | +1 (đã cộng lúc đủ buổi) |
| Nghỉ có phép | Phép do chủ xin hoặc app tự dùng (R6.6), tuần chưa đạt | Đứng yên |
| Nghỉ ốm | R6.8, hoặc tuần "chỉ đi bộ" theo lời app (R17.10); tuần chưa đạt | Đứng yên |
| Làm quen | Tuần làm quen riêng (R7.1), kể cả khi đủ N | Đứng yên |
| Đứng yên do khôi phục | R13.3 | Đứng yên |
| Hụt | Mọi trường hợp còn lại, kể cả "Nghỉ" không phép | Về 0 lúc tuần khép |

- **R5.3** "Nghỉ" không phép (xin ở 6.3 khi đã hết phép, không vì ốm) là một tuần thường có nhãn. Đủ N vẫn đạt; không đủ thì chuỗi về 0 khi tuần khép. Hội thấy nhãn "Nghỉ" và vẫn tính người đó (R9.1). [CLAUDE, Q3, F13]
- **R5.4** Ba mốc chuỗi liền:
  - 4 tuần **(cấu hình)**: Kính bơi lạc bể;
  - 12 tuần **(cấu hình)**: Huy chương "Tiến bộ nhất" 2009;
  - 26 tuần **(cấu hình)**: Vương miện giấy sinh nhật.
  
  Món mốc về ngay khi chạm mốc, không cần mảnh, và về thêm ngoài món thường của tuần đó. [CLAUDE, D3, 11, Q20]
- **R5.5** Mỗi mốc chỉ phát một lần trong đời.
  - Đứt chuỗi rồi chạm lại một mốc đã có: chỉ có một dòng khen ở 1.6, không qua 1.6c, không có quà.
  - "Mốc tiếp theo" (4.1, 4.7) là mốc gần nhất chủ chưa có.
  - Đã có cả ba mốc thì không hiện "Mốc tiếp theo", chỉ hiện chuỗi hiện tại và chuỗi dài nhất.
  
  [Q15, Q20; mới: sau mốc 26]
- **R5.6** Không có mốc cộng dồn kèm món. Mốc 10/25/50 tuần cộng dồn, "Streak nhóm" và món "Tái xuất" đã bỏ. Xem lại sau vòng thử 4 tuần. [Q20, 11]
- **R5.7** Không có biểu tượng chuỗi vỡ. App không đếm ngày vắng, không bao giờ hiện số ngày vắng. Tuần hụt, avatar vẫn mặc nguyên đồ, không buồn. [08, 06]

## 6. Phép nghỉ và ốm

- **R6.1** Cách tích phép:
  - Mỗi người bắt đầu với 1 phép **(cấu hình)**.
  - Cứ 4 tuần đạt **(cấu hình)** thì thêm 1 phép. Tính cộng dồn, không cần liền. Tuần làm quen không được đếm.
  - Giữ tối đa 2 phép **(cấu hình)**. Đang giữ 2 thì bộ đếm dừng (vẫn nhớ số tuần đã đếm) và chạy lại khi còn dưới 2.
  - 1.6 báo một dòng khi vừa được cộng phép.
  
  [CLAUDE, Q10]
- **R6.2** Một phép dùng cho một tuần. Xin ở 6.3, mở từ 1.1, 1.2, 5.1 hoặc 6.2.
  - Chọn "Tuần này", "Tuần sau", hoặc cả hai tuần liền nếu đủ phép.
  - Lý do (ốm, chấn thương, đi xa, bận) chỉ chủ thấy. Hội chỉ thấy nhãn "Nghỉ có phép".
  
  [CLAUDE, Q10, 08]
- **R6.3** Hạn xin cho "Tuần này": chỉ nhận khi tuần còn kịp đủ.
  - Còn kịp nghĩa là số ngày còn lại không ít hơn số buổi còn thiếu (N trừ số buổi tính đã có). Hôm nay được đếm là một ngày còn lại nếu hôm nay chưa có buổi tính và giờ máy còn trước 21:00 **(cấu hình)**.
  - Tuần đã đạt thì không xin "Tuần này".
  - Hạn này áp cho cả nghỉ có phép lẫn Nghỉ ốm (R6.8).
  - "Tuần sau" xin lúc nào cũng được, nhưng chỉ cho nghỉ có phép. Nghỉ ốm chỉ khai cho tuần này (R6.8).
  
  [Q3; mới: áp hạn cho cả Nghỉ ốm; lần 4: mốc 21:00 (n9), Nghỉ ốm không đặt trước (n4)]
- **R6.4** (đổi 2026-12-06 so với màn 6.3 đã duyệt) Trong tuần nghỉ có phép:
  - Buổi tập vẫn có mảnh và vẫn góp vào thanh thử thách (tối đa bằng N).
  - Có đủ N buổi tính thì tuần tự thành tuần đạt, phép được trả lại, và người đó quay lại danh sách người được tính của hội ngay tuần đó (R9.2). Đặt phép trước mỗi tuần vì thế không còn là cách được miễn hội.
  - Không có nút "Huỷ nghỉ".
  
  [Q10; người dùng chốt 2026-12-06: phần quay lại danh sách]
- **R6.5** Buổi đã tập trước khi xin nghỉ vẫn được tính cho chủ và vẫn nằm trên thanh thử thách. [Q3]
- **R6.6** Tự dùng phép: app tự dùng 1 phép khi tuần khép mà đủ cả năm điều kiện sau. Chủ được báo ở 6.4 lúc quay lại.
  - Tuần có 0 buổi tính.
  - Tuần đó không phải tuần nghỉ, Nghỉ ốm hay tuần "chỉ đi bộ" (R6.8, R17.10).
  - Tuần đó không phải tuần làm quen.
  - Chuỗi riêng đang lớn hơn 0.
  - Chủ còn phép.
  
  Phép tự dùng chỉ giữ chuỗi riêng. Với hội, tuần đó vẫn là tuần hụt (R9.1). Vắng nhiều tuần thì mỗi tuần dùng 1 phép, tới khi hết phép. [Q10, Q3; mới: chuỗi bằng 0 thì không tự dùng, vì không còn gì để giữ]
- **R6.7** Ốm hay chấn thương khi còn phép thì dùng phép như R6.2.
  - Check-in 1.2 "Đang ốm, có sốt" có hai nút. "Nghỉ hôm nay" về 1.1 và không tốn gì. "Xin nghỉ cả tuần" sang 6.3, chọn sẵn lý do Ốm.
  - "Bác sĩ dặn nghỉ thêm" ở 6.2 sang 6.3, chọn sẵn lý do Chấn thương.
  - "Dặn nghỉ thêm" sau 6.1 không qua 6.3 và không tốn phép. App hiện một tấm xác nhận ngắn: "Khăn giữ chuỗi cho chủ, không tốn phép." Chủ vẫn đang chờ được cho tập, nên mọi tuần tới đó tính theo R17.10 (xem R17.35). (chốt 2026-12-06, theo đề xuất kế hoạch màn; mới: không tốn phép; lần 4: tấm xác nhận thay cho 6.3)
  
  [CLAUDE, F19, F56]
- **R6.8** (đổi 2026-12-06) Nghỉ ốm: ốm hay chấn thương khi đã hết phép.
  - Áp cho tuần chủ khai ốm ở 1.2 ("Đang ốm, có sốt"), hoặc tuần bác sĩ dặn nghỉ (6.2). "Dặn nghỉ thêm" sau 6.1 thì theo R17.10, không theo luật này.
  - Chỉ khai cho tuần đang chạy, không đặt trước cho tuần sau.
  - Chuỗi riêng đứng yên, không tốn phép.
  - Từ lúc khai, buổi tập không có mảnh (R6.9). Mảnh của các buổi trước lúc khai vẫn giữ nguyên (R4.9).
  - Hội thấy nhãn "Nghỉ ốm". Người đó không bị tính vào mục tiêu và chuỗi hội tuần đó.
  - Vẫn theo hạn ở R6.3.
  
  D16 xem câu chữ của khung "Nghỉ ốm". [Q2]
- **R6.9** Buổi tập trong tuần Nghỉ ốm, từ lúc khai, vẫn vào lịch sử và vẫn góp vào thanh thử thách (tối đa N), nhưng không có mảnh. Buổi trước lúc khai giữ mảnh của nó. Có đủ N buổi tính thì tuần vẫn là tuần đạt (chuỗi +1); các buổi sau lúc khai vẫn không có mảnh. Đây là cái giá để khai ốm không thành cách giữ chuỗi miễn phí. (Người dùng xác nhận 2026-12-06: tuần Nghỉ ốm không có mảnh, kể cả cho buổi có tập.) [Q2; mới: phần đủ N; lần 4 (V3): mảnh trước lúc khai được giữ]
- **R6.10** Số tuần Nghỉ ốm liền nhau không giới hạn, nhưng tuần nào cũng phải khai lại. Từ tuần ốm thứ hai liền, app mời xem 6.2 (nên đi khám). Tuần chờ bác sĩ (R17.10) không được đếm là tuần ốm cho lời mời này, vì người đó đã được mời đi khám ở 0.8a hoặc 6.1. [Q2; mới: khai lại mỗi tuần; chốt 2026-12-06, theo đề xuất kế hoạch màn: phần tuần chờ bác sĩ]
- **R6.11** Hết phép mà nghỉ vì lý do khác (đi xa, bận):
  - 6.3 vẫn ghi được "Tuần nghỉ": một nút, ghi ngay. Tấm tóm tắt ghi "Tuần nghỉ", không ghi "Nghỉ có phép".
  - Đây là tuần thường có nhãn "Nghỉ" (R5.3).
  - Bản đầu không có nút "Nhắc khi có phép", vì chưa có thông báo đẩy.
  
  [CLAUDE, F13, D17]

## 7. Tuần đầu và tuần làm quen

- **R7.1** Tuần làm quen riêng là tuần chủ xong onboarding (bấm "Vào Hôm nay" ở 0.15), nếu ngày đó không phải Thứ Hai.
  - Tuần này không tính vào chuỗi riêng, kể cả khi đủ N, và không được đếm vào bộ đếm phép.
  - Buổi vẫn có mảnh và vẫn góp thử thách.
  - 1.1 ghi "Tuần làm quen · tập được buổi nào hay buổi đó". Chuỗi bắt đầu từ Thứ Hai kế tiếp.
  
  [Q7, F7]
- **R7.2** Xong onboarding đúng Thứ Hai thì tuần đầu là tuần thường. [Q7]
- **R7.3** Tuần làm quen với hội là tuần một người vào một hội lần đầu.
  - Tuần đó người này không tính vào mục tiêu thử thách và chuỗi hội.
  - Buổi vẫn góp vào thanh thử thách (tối đa N). Hội thắng thì người này cũng nhận thưởng.
  - Chuỗi riêng không đổi: người đã có chuỗi thì giữ chuỗi, và tuần đó tính như thường cho riêng họ (trừ khi cũng là tuần làm quen riêng ở R7.1).
  
  [Q7, CLAUDE]
- **R7.4** Vào lại đúng hội mình đã rời thì không có tuần làm quen (R8.12). [mới]
- **R7.5** Giai đoạn học kỹ thuật (4 tuần có tập và 8 buổi) là chuyện khác, xem R17.41. [Q25]

## 8. Hội: thành viên

- **R8.1** Vào hội bằng mã, đăng nhập ẩn danh Firebase, không cần tài khoản. Nối Google là tuỳ chọn trong mục Tôi (R13.8). [D1]
- **R8.2** Ở bản đầu, mỗi người chỉ ở một hội. Dữ liệu vẫn để hội là một danh sách, để mở rộng sau. [D8]
- **R8.3** Một hội tối đa 10 người **(cấu hình)**. Hội đầy thì 0.14b có nút "Lập hội mới" và "Tập một mình trước". [08, F30]
- **R8.4** Tên chủ:
  - Dài tối đa 16 ký tự **(cấu hình)**, không trùng với ai trong hội. 0.14b kiểm tra chuyện này.
  - Bạn đồng hành và màu thì được trùng. 0.14b gợi ý nhẹ: "Hội đã có một Khăn Bạc hà, chủ đổi màu không?"
  - Mọi màn phân biệt người bằng tên, không bằng màu.
  - Tên hội (0.14a, 2.7) cũng dài tối đa 16 ký tự **(cấu hình)**. (chốt 2026-12-06, theo đề xuất kế hoạch màn)
  
  [F31, Q21a, F53, F50]
- **R8.5** Lập hoặc vào hội cần có mạng. Đã lập hay vào hội rồi thì onboarding không lùi về bước lập hay vào nữa. [08, F8]
- **R8.6** Người vào giữa tuần không làm đổi mục tiêu của tuần đó. Tuần vào là tuần làm quen với hội (R7.3). [CLAUDE, Q7]
- **R8.7** Đang vắng:
  - Thành viên thành "Đang vắng" từ tuần sau, nếu 2 tuần hội liền **(cấu hình)** họ có 0 buổi tính và không đồng bộ lần nào với hội. App chỉ đồng bộ khi được mở và có mạng.
  - Người Đang vắng không tính vào mục tiêu và chuỗi hội, nhưng vẫn chiếm một chỗ trong hội.
  - Hai tuần trước khi thành Đang vắng vẫn được tính như thường.
  - Nhãn "Nghỉ có phép" và "Nghỉ ốm" hiện thay cho nhãn "Đang vắng".
  
  [Q4]
- **R8.8** Có buổi tính đầu tiên là hết Đang vắng ("tập lại là tính lại").
  - Tuần quay lại, người đó chưa tính vào mục tiêu và chuỗi hội, như người vào giữa tuần; buổi vẫn góp vào thanh.
  - Từ Thứ Hai sau thì tính như thường.
  
  [Q4; mới: luật cho tuần quay lại]
- **R8.9** Vắng 8 tuần liền **(cấu hình)** (0 buổi tính, không đồng bộ) thì tự rời hội. Người đó được báo bằng một dải ở lần mở app sau (R16.2). [Q4; chốt 2026-12-06, theo đề xuất kế hoạch màn: phần dải báo]
- **R8.10** Rời hội (2.7, có xác nhận):
  - Người rời vẫn được tính tới hết tuần đó, cả mục tiêu lẫn chuỗi hội, như chưa rời.
  - Bài cũ vẫn giữ dưới tên họ.
  - Nhật ký trên máy không mất.
  
  [Q3, Q4, 08]
- **R8.11** Mọi cách ra khỏi hội giữa tuần đều theo R8.10:
  - tự rời;
  - bị gỡ (R8.14);
  - tự rời sau 8 tuần vắng;
  - xoá dữ liệu mức 2 (R13.11). Khi đó hội giữ một dòng không tên, "Một thành viên đã rời", tới hết tuần.
  
  Ngoại lệ duy nhất: người lập hội gỡ một bản cũ với lý do "Đã có bản mới" (bản cũ còn lại sau khi máy mất dữ liệu, R13.7). Điều kiện: người lập hội chọn đúng một thành viên vào hội trong 2 tuần **(cấu hình)** gần đây, và người đó xác nhận một chạm "Đây là tôi". Khi đó bản cũ không còn được tính từ đầu tuần gỡ, và tên cũ được trả cho bản mới.

  Chỗ xác nhận: một tấm ở 2.1 (khung Q), chỉ hiện cho đúng người được chọn. Người đó chọn "Không phải tôi" thì bản cũ giữ nguyên, và người lập hội thấy "Lan (mới) nói không phải". Người lập hội vẫn gỡ bản cũ được theo cách thường; khi đó bản cũ được tính tới hết tuần như mọi lần gỡ (R8.10).
  
  [mới: để không ai cứu được chuỗi hội bằng cách gỡ người tối Chủ nhật; lần 4 (V10): ngoại lệ bản cũ; lần 5 (L23): chỗ xác nhận và "Không phải tôi"]
- **R8.12** Vào lại hội:
  - Cùng danh tính (cùng máy chưa mất dữ liệu, hoặc đã nối Google) thì về lại đúng bản cũ của mình, bài cũ nối lại.
  - Vào lại trong cùng tuần đã rời thì coi như chưa rời.
  - Vào lại đúng hội đã rời trong vòng 8 tuần **(cấu hình)** thì coi như chưa từng rời, kể từ 00:00 Thứ Hai của tuần vào lại. Không có tuần làm quen. Người đó được tính vào chuỗi hội ngay tuần đó, và lời hứa được trả lại vào mục tiêu (trả lại chứ không phải tăng mục tiêu). Màn vào hội báo trước "Tuần này chủ vẫn được tính".
  - Danh tính mới (máy mới, chưa nối Google) thì là thành viên mới (R13.7).
  - Giới hạn: sau một lần vào lại hội cũ, trong 8 tuần **(cấu hình)** người đó vẫn rời được, nhưng không vào lại hội đó được nữa. App báo ngày được vào lại. Nhờ vậy không ai đứng ngoài hội những tuần mình hụt rồi chỉ vào lại những tuần đã đủ.
  
  [CLAUDE, Q5; mới: luật vào lại; lần 4 (V2): giới hạn vào lại]
- **R8.13** Quyền người lập hội: đổi tên hội, đổi mã, gỡ thành viên ở 2.5 (có xác nhận), xử lý báo cáo (R10.5). Không ai khác có các quyền này. [CLAUDE, Q4]
- **R8.14** Người bị gỡ được báo bằng một dải ở lần mở app sau (R16.2). Nhật ký trên máy của họ không mất. Họ vào lại được nếu có mã còn dùng được; người lập hội có thể đổi mã. [Q4; mới: báo cho người bị gỡ]
- **R8.15** Chuyển quyền:
  - Người lập hội rời hội, hoặc vắng 3 tuần liền **(cấu hình)** (0 buổi tính, không đồng bộ), thì quyền tự sang người vào sớm nhất còn hoạt động, tức không Đang vắng.
  - Người nhận quyền được báo bằng một dải ở 2.1.
  - Nhãn "lập hội" ở 2.5 đi theo người đang giữ quyền.
  - Người lập hội mất quyền vì vắng thì khi quay lại không tự lấy lại quyền. Bản đầu không có nút trao quyền. (chốt 2026-12-06, theo đề xuất kế hoạch màn)
  
  [CLAUDE, Q4, F35]
- **R8.16** Người cuối cùng rời thì hội đóng và mã hết dùng. 0.14b báo mã đó đã hết dùng. Bản đầu không có nút giải tán hội. [Q4]
- **R8.17** Nhãn trên bảng hội:
  - "Nghỉ có phép" (không ghi lý do);
  - "Nghỉ ốm" (dùng cho cả tuần chờ bác sĩ, R17.10);
  - "Nghỉ" (không phép, vẫn được tính);
  - "Tuần làm quen";
  - "Đang vắng".
  
  Hội không bao giờ thấy chi tiết sức khoẻ: không lý do nghỉ, không nhóm sàng lọc, không chế độ nhẹ, không vùng đau.

  Mỗi người chỉ hiện một nhãn. Có nhiều nhãn cùng lúc thì lấy nhãn nói ít nhất, theo thứ tự: "Tuần làm quen", "Nghỉ có phép", "Nghỉ ốm", "Đang vắng", "Nghỉ". [Q2, Q3, Q4, Q7, CLAUDE; chốt 2026-12-06 (CN1): nhãn của tuần chờ bác sĩ; lần 4 (n10): thứ tự nhãn]

## 9. Hội: tuần, thử thách và chuỗi hội

- **R9.1** Người được tính của một tuần hội là thành viên lúc 00:00 Thứ Hai (giờ hội), cộng người vào lại hội cũ trong tuần đó (R8.12, coi như chưa từng rời), trừ bốn nhóm:
  1. người nghỉ có phép do chính họ xin (người được app tự dùng phép ở R6.6 thì không được miễn);
  2. người Nghỉ ốm, gồm cả người đang ở tuần "chỉ đi bộ" theo lời app (R6.8, R17.10);
  3. người đang ở tuần làm quen với hội (R7.3);
  4. người Đang vắng (R8.7).
  
  Người nghỉ không phép, người được app tự dùng phép và người hụt vẫn được tính. [D12, Q3]
- **R9.2** Ra khỏi danh sách giữa tuần:
  - Người xin nghỉ có phép hoặc Nghỉ ốm cho "Tuần này" đúng hạn (R6.3), hoặc vào trạng thái "chỉ đi bộ" (R17.10), thì ra khỏi danh sách người được tính từ lúc đó.
  - Mục tiêu tính lại và chỉ được giảm, không bao giờ tăng giữa tuần. Có ba ngoại lệ, đều là trả lại phần đã bị bớt chứ không phải tăng mục tiêu:
    - người vào lại hội cũ theo R8.12;
    - người được bỏ ra vì nghỉ có phép, Nghỉ ốm hoặc "chỉ đi bộ" mà vẫn có đủ N buổi tính trong tuần đó. Người này quay lại danh sách người được tính và bảng xếp hạng ngay lúc đủ buổi, và lời hứa được trả lại vào mục tiêu. Thử thách đã xong thì không mở lại (R9.5);
    - người được bỏ ra vì nghỉ có phép, Nghỉ ốm hoặc "chỉ đi bộ" vẫn để lại trong tổng lời hứa đúng số buổi họ đã góp vào thanh trong tuần đó (tối đa bằng lời hứa của họ). Buổi của họ vì thế không kéo hội tới một mục tiêu đã bị hạ.
  
  [Q3, CLAUDE; người dùng chốt 2026-12-06: ngoại lệ thứ hai; mới: áp cả cho Nghỉ ốm; lần 4 (V1): ngoại lệ thứ ba]
- **R9.3** Mục tiêu thử thách tuần:
  - Bằng 80% **(cấu hình)** tổng lời hứa của người được tính (cộng phần để lại ở R9.2), làm tròn xuống, tối thiểu 1. Ví dụ: tổng 19 thì mục tiêu 15; hai người hứa 2 và 2 thì mục tiêu 3.
  - Thẻ ghi số thật, ví dụ "Mục tiêu 15 trên 19 buổi đã hứa".
  - App tự đặt, không ai sửa tay.
  
  [D11, CLAUDE, Q14]
- **R9.4** Góp vào thanh:
  - Mỗi thành viên góp buổi tính của mình, tối đa bằng lời hứa của mình. Kể cả người đang nghỉ, đang Nghỉ ốm, đang ở tuần làm quen, hay vừa hết Đang vắng.
  - Buổi dừng giữa chừng có góp. Tập thêm và đi bộ không góp.
  
  [Q14, Q7, Q10, D9]
- **R9.5** Thanh chạm mục tiêu là thử thách xong ngay (2.3a), và không mở lại dù sau đó có gì thay đổi. [Q3, Q14]
- **R9.6** Hết tuần mà thanh chưa đủ thì ghi "hoãn sang tuần sau". Không có chữ "thua". [08]
- **R9.7** Thử thách và chuỗi hội chỉ chạy khi có ít nhất 2 người **(cấu hình)** được tính.
  - Ít hơn 2: tuần đó không có thử thách, chuỗi hội đứng yên.
  - Mọi người đều được bỏ ra: chuỗi hội cũng đứng yên.
  - Hội chỉ có 1 người: 2.1 mời bạn (2.6).
  
  [Q14, Q3]
- **R9.8** Chuỗi hội (giữ D12):
  - Tuần hội đạt khi mọi người được tính đều đạt lời hứa riêng.
  - Chuỗi lên số ngay khi người cuối cùng đủ buổi, và chỉ đứt khi chốt hẳn tuần (R9.10).
  - Số hiện giữa tuần là số tạm. Nó có thể lùi lại trước khi chốt hẳn, ví dụ khi có người vào lại theo R8.12 hay có người xoá buổi. Chỉ số đã chốt hẳn mới vào sổ thưởng (R9.11).
  - Xem lại luật này sau vòng thử 4 tuần với nhóm thật.
  
  [D12, Q13, D15; lần 4 (n6): số tạm]
- **R9.9** 2.1 không nêu tên người còn thiếu cho chuỗi hội, chỉ ghi kiểu "còn 2 người chưa đủ". 2.3 có dòng "Quạt tính theo tổng buổi; chuỗi của hội tính theo từng người". [Q13, F34]
- **R9.10** Chốt tuần của hội:
  - Tạm chốt lúc 00:00 Thứ Hai (giờ hội).
  - Tới hết Thứ Hai, hội vẫn nhận buổi của tuần trước gửi muộn (tuần của buổi theo R1.2). Trong lúc đó 2.1 ghi "đang chờ [tên] gửi", không ghi "hụt".
  - Hết Thứ Hai thì chốt hẳn, không mở lại.
  - Buổi về sau đó chỉ vào nhật ký riêng: vẫn tính cho chuỗi riêng (R5), không tính cho hội.
  
  [Q16]
- **R9.11** Kết quả tuần của hội đã chốt hẳn thuộc sổ thưởng: không đổi khi có người xoá buổi, khôi phục dữ liệu hay sửa số. [Q15]
- **R9.12** Bảng tuần:
  - Xếp theo phần trăm lời hứa của mỗi người, tối đa 100%. Ai đủ thì đồng hạng.
  - Người nghỉ có phép không vào xếp hạng.
  - Không bao giờ so mức tạ. Không hiện cân nặng, số đo, vùng đau hay sức khoẻ.
  
  [CLAUDE, Q14, 08]
- **R9.13** Thưởng thử thách:
  - Cả hội đều nhận: mọi thành viên lúc thử thách xong, kể cả người nghỉ, người góp 0 buổi, người đang ở tuần làm quen và người Đang vắng.
  - Lần thắng đầu: Băng tay "Hội mình", tự vào tủ ngay khi hội đủ buổi, kèm cảnh quạt 2.3a.
  
  [CLAUDE, F3, Q18]
- **R9.14** Các lần thắng sau:
  - Có cảnh ăn mừng ngắn (nhịp 1), không có món mới.
  - Ai chưa có băng tay (người vào sau) thì nhận ở lần thắng kế tiếp.
  - Bản đầu chỉ có cảnh quạt, không xoay ba cảnh.
  
  [Q18]
- **R9.15** Băng tay "Hội mình" nằm ngoài 12 món và không có bản màu. Người chưa có hội vẫn thấy nó ở 3.1, kèm nút "Lập hoặc vào hội". [CLAUDE, F52]

## 10. Bài đăng, bình luận và báo cáo

- **R10.1** Bài đăng chỉ vào bảng tin của hội, không ra ngoài app. [CLAUDE]
- **R10.2** Bài có thẻ tự sinh, lời tự viết và bình luận. Mỗi buổi tối đa một bài; mốc và món của cùng buổi gộp vào bài đã đăng. [D10, F43]
- **R10.3** Bài kỷ lục không ghi số kg. [CLAUDE]
- **R10.4** Chủ xoá được bài của mình (có Hoàn tác) và bình luận của mình. [D10, F32]
- **R10.5** Báo cáo:
  - Báo được bình luận và dòng tự viết của bài.
  - Báo xong thì nội dung đó ẩn với người báo. Báo nhầm thì có Hoàn tác.
  - Người lập hội thấy dải "Có 1 bình luận bị báo" ở 2.1 và chọn "Giữ lại" hoặc "Gỡ".
  - Nội dung của chính người lập hội bị báo thì chuyển cho người vào sớm nhất còn hoạt động xử lý.
  
  [CLAUDE, Q4]
- **R10.6** Cổ vũ là đập tay (bàn tay nỉ vàng); đập tay rồi rút lại được. [CLAUDE]
- **R10.7** Khi mất mạng, bình luận, đập tay và bài đăng xếp hàng chờ gửi; việc xoá và báo cũng chờ có mạng. [F32, 08]

## 11. Kỷ lục và huy hiệu

- **R11.1** Hai lần tập đầu của một bài là dò mức (R17.37). Mức cuối của lần dò là mốc gốc của bài đó, chưa phải kỷ lục. [Q19, Q25]
- **R11.2** Kỷ lục là vượt mức tốt nhất của chính bài đó, từ lần tập thứ ba trở đi: nặng hơn, hoặc nhiều lần hơn ở cùng mức tạ. Bài tay không thì tính theo số lần hoặc thời gian giữ.
  - Trong giai đoạn lên dần sau khi vắng thì không có kỷ lục (R17.46).
  - Ở chế độ nhẹ, kỷ lục về kg không được ăn mừng (R17.21).
  
  [Q19, Q25, 08]
- **R11.3** Kỷ lục chỉ sinh ra lúc đang tập. Sửa số ở 4.3 không sinh kỷ lục, quà hay bài đăng. Quà kỷ lục và bài đăng chốt ở 1.6, theo số cuối cùng của buổi. [Q15]
- **R11.4** Kỷ lục đầu tiên trong đời được Tạ lon sữa tự đúc, chỉ một lần. Các kỷ lục sau chỉ có lời khen. [CLAUDE, 11]
- **R11.5** Sức nâng 1 lần = kg × (1 + số lần/30), luôn ghi "ước tính". [CLAUDE]
- **R11.6** Huy hiệu chỉ là huy hiệu, không kèm đồ:
  - 10/50/100 buổi giữ lời **(cấu hình)**;
  - 10 tuần giữ lời **(cấu hình)**, cộng dồn, không cần liền;
  - huy hiệu kèm các mốc chuỗi 4/12/26 tuần liền (R5.4);
  - huy hiệu kỷ lục đầu tiên.
  
  [08, Q19]
- **R11.7** Huy hiệu số buổi chỉ đếm buổi tính, tức tối đa N buổi mỗi tuần. Chữ ghi "50 buổi giữ lời". [Q19]
- **R11.8** Huy hiệu đã có thì không bị thu hồi. [Q15]
- **R11.9** Không món hay huy hiệu nào gắn với mức tạ, cân nặng, số đo hay ngoại hình. Cân nặng không có màu tốt hay xấu, không có lời bình, không có quà, và chỉ chủ thấy. [06, CLAUDE]

## 12. Lịch sử và sổ thưởng

- **R12.1** Dữ liệu chia làm hai lớp. [Q15]
  - **Lịch sử luôn được tính lại:** buổi, kết quả tuần, chuỗi hiện tại, số buổi, gợi ý tạ.
  - **Sổ thưởng chỉ ghi thêm,** không thu hồi và không phát lần hai: món (kể cả bản màu và băng tay), mốc, huy hiệu, phép đã cộng, kết quả tuần của hội.
- **R12.2** Phần thưởng được ghi vào sổ ngay lúc buổi kết thúc: lúc bấm Xong buổi, khi kết thúc ở 1.4g hay 6.1, hoặc khi buổi tự kết thúc. Các màn 1.6x chỉ trình chiếu. Màn nào chưa xem thì vào hàng chạy lại, hiện ở lần mở app sau theo thứ tự của R16.2. Món chờ tới Thứ Hai (R4.8) cũng vào hàng này. [F4; chốt 2026-12-06, theo đề xuất kế hoạch màn: hàng chạy lại]
- **R12.3** Xoá buổi là xoá mềm: có Hoàn tác, và lấy lại được trong 30 ngày **(cấu hình)** ở dòng "Buổi đã xoá (n)" của 5.8. Được xoá cả buổi cũ. [CLAUDE, F10]
- **R12.4** Khi xoá một buổi:
  - Kết quả tuần và chuỗi được tính lại.
  - Món đã ghép vẫn giữ nguyên. Chỉ bớt mảnh của món đang gom, và không bớt xuống dưới 0.
  - Màn xác nhận thêm dòng "Huy hiệu và quà đã nhận vẫn giữ".
  
  [CLAUDE, Q15]
- **R12.5** Lấy lại buổi đã xoá thì chuỗi và gợi ý tạ được tính lại. Chỉ trả lại đúng số mảnh đã bớt lúc xoá chính buổi đó (0 hoặc 1). [F10; mới: chặn chuyện xoá rồi lấy lại để sinh mảnh khi thanh đang 0]
- **R12.6** Phép đã cộng không bị lấy lại khi số tuần đạt giảm. [Q15]
- **R12.7** Sửa một buổi cũ thì gợi ý tạ của các bài liên quan được tính lại. [08]

## 13. Dữ liệu: sao lưu, khôi phục, Google, xoá

- **R13.1** Dữ liệu nằm ở đâu: [08, CLAUDE, F55]

| Nơi | Chứa gì |
|---|---|
| Trên máy (IndexedDB) | Mọi thứ: nhật ký chi tiết, kết quả tuần, sổ thưởng, hồ sơ, phòng tập, sức khoẻ, cân nặng, nhật ký đau |
| File sao lưu | Toàn bộ dữ liệu trên máy, kèm sổ tóm tắt. Có cả phần sức khoẻ |
| Hội (Firebase) | Tóm tắt tuần của mỗi người (buổi tính, lời hứa, nhãn); bài đăng, bình luận, đập tay; hồ sơ bạn đồng hành (giống, tên, màu, đồ đang mặc); kết quả tuần của hội |
| Google (nếu đã nối) | Danh tính và sổ tóm tắt |
| Không bao giờ lên hội hay Google | Nhật ký tập chi tiết, cân nặng, câu trả lời sức khoẻ, nhật ký đau |

- **R13.2** Sổ tóm tắt gồm: [Q5; mới: liệt kê cụ thể]
  - kết quả từng tuần đã khép (đạt, hụt, nghỉ có phép, Nghỉ ốm, làm quen, đứng yên);
  - chuỗi hiện tại và chuỗi dài nhất;
  - số phép và bộ đếm phép;
  - lời hứa đang dùng và lời hứa chờ áp dụng;
  - sổ thưởng: món, bản màu, băng tay, mốc, huy hiệu, kỷ lục đầu tiên đã nhận;
  - món đang gom và số mảnh;
  - hồ sơ cơ bản: tên, bạn đồng hành, màu.
  
  Sổ không chứa sức khoẻ. Sổ được ghi vào file lúc xuất file sao lưu, và ghi lên Google mỗi lần đồng bộ (nếu đã nối).
- **R13.3** (đổi 2026-12-06) Khôi phục:
  - Các tuần đã có trong sổ tóm tắt giữ nguyên kết quả, không tính lại lúc khôi phục.
  - Các tuần sau tuần mới nhất trong sổ, tới hôm khôi phục:
    - người đã nối Google và vẫn cùng danh tính trong hội: lấy kết quả tuần mà hội đã ghi cho chính mình;
    - các trường hợp còn lại: tuần đạt nếu dữ liệu đã khôi phục cho thấy đủ N buổi tính; nếu không thì đứng yên. Không bao giờ tính là hụt.
  - Ngoại lệ: nếu máy còn dấu "đã tự xoá" (R13.11 mức 1), các tuần trong quãng trống được tính như thường từ dữ liệu đã khôi phục: thiếu buổi thì hụt. "Đứng yên" chỉ dành cho máy mất dữ liệu không do chủ.
  - Sổ thưởng gộp kiểu hợp: có ở nguồn nào thì giữ.
  - Sau khi khôi phục, chủ sửa hay xoá một buổi thì tuần của buổi đó được tính lại từ các buổi của nó, như R12.4.
  
  [Q5, Q15, CLAUDE; lần 4 (V6): ngoại lệ tự xoá]
- **R13.4** Khi máy đang có dữ liệu, gộp theo bảng sau: [Q5]
  - nhật ký: hợp lại;
  - các số suy ra: tính lại (trừ phần giữ nguyên ở R13.3);
  - lựa chọn (hồ sơ, bạn đồng hành, lịch tập): hỏi chủ một câu;
  - sức khoẻ: lấy bên thận trọng hơn.
- **R13.5** Khoá trùng: mỗi buổi có mã riêng và giờ bắt đầu. Trùng nghĩa là cùng mã. Buổi thiếu mã thì so ngày và giờ bắt đầu. Hai bản khác nhau của cùng một buổi thì giữ bản sửa sau cùng. [F41, CLAUDE]
- **R13.6** Màn xem trước 5.6a hiện số chuỗi chủ sẽ có sau khi khôi phục (theo R13.3), không hiện số cũ. Nút "Khôi phục" đi qua khung kết quả. [Q5, F56]
- **R13.7** Danh tính trong hội:
  - Chưa nối Google thì khôi phục xong, vào lại hội là thành viên mới. Bản cũ tự thành Đang vắng theo R8.7. Người lập hội gỡ được bản cũ với lý do "Đã có bản mới"; khi đó bản cũ thôi được tính từ đầu tuần gỡ (R8.11).
  - Đã nối Google thì về đúng chỗ cũ.
  
  [CLAUDE, Q5, Q4; lần 4 (V10): gỡ bản cũ]
- **R13.8** Nối Google là màn mới, đề xuất mã 5.6b (tạm, phần iOS chờ B0). [D1, Q5]
  - Có các trạng thái: nối, huỷ, lỗi, tài khoản đã gắn với hồ sơ khác (gộp theo R13.4), gỡ nối.
  - Một tài khoản Google chỉ có một máy đang dùng. Đăng nhập trên máy mới thì máy cũ chỉ còn xem được. Nếu máy cũ đang có buổi tập dở, buổi đó được tập xong và gửi như thường, rồi máy cũ mới khoá thành chỉ xem. Máy cũ thấy một màn báo chặn ở lần mở sau (R16.2). (chốt 2026-12-06, theo đề xuất kế hoạch màn)
  - Google không mang nhật ký chi tiết. Khôi phục chỉ bằng Google thì gợi ý tạ phải bắt đầu lại, theo cách của người "Đã tập" (R17.39).
- **R13.9** Sao lưu: [08, CLAUDE, F36, F39, F55]
  - Xuất file JSON ở 5.6.
  - Nhắc 2 tuần hoặc 1 tháng một lần **(cấu hình)**, chủ chọn. Chưa sao lưu lần nào thì nhắc lần đầu sau buổi thứ 3 **(cấu hình)**, đếm mọi buổi kể cả đi bộ.
  - Bấm "Để sau" ở 6.11 thì 3 ngày **(cấu hình)** sau nhắc lại. Không nhắc lúc đang tập.
  - 5.6 ghi "Đã tạo file lúc …", không ghi "đã cất xong". Chủ đóng bảng chia sẻ mà chưa cất file thì có nút thử lại.
  - 5.6 có dòng "File có cả phần sức khoẻ; chủ cất ở chỗ riêng".
- **R13.10** Máy mất dữ liệu (6.10):
  - Một màn có đủ ba đường: file, dán, Google.
  - Màn này không hiện tên hội khi máy còn trống.
  - Dòng "Đã dùng app rồi?" ở 0.1 mở đúng màn này. Trên iPhone, dòng này chỉ hiện sau khi đã cài (R14.4).
  
  [F9; lần 4 (n2): khớp R14.4]
- **R13.11** "Xoá dữ liệu của tôi" ở 5.8 có hai mức, đều phải xác nhận. Ở mức 2, người đó ra khỏi hội theo R8.11. [Q4; lần 4 (V6): dấu tự xoá]
  1. Chỉ xoá trên máy này. App để lại một dấu nhỏ "đã tự xoá, ngày …" trên máy (và trên Google nếu đã nối), để lần khôi phục sau không cho quãng trống "đứng yên" (R13.3).
  2. Xoá trên máy này, trong hội và trên Google, xoá luôn bài và bình luận của người đó.
- **R13.12** Không có mạng thì check-in, sinh buổi, ghi set, tăng tạ và chuỗi riêng vẫn chạy hoàn toàn trên máy. iOS chỉ đồng bộ khi app đang mở. [08]

## 14. Cài app và lưu trữ trên iPhone (tạm, chờ B0)

- **R14.1** App là PWA, chạy trên iPhone và Android, và phải được cài lên màn hình chính trước khi nhập dữ liệu (0.2). Trên máy tính vẫn chặn như 0.2 hiện nay. [CLAUDE, 08, Q12]
- **R14.2** iPhone, trong trình duyệt nhúng (Zalo, Messenger): không có "Để sau", chỉ có "Chép đường dẫn" để mở bằng Safari. [Q12]
- **R14.3** iPhone, trong Safari: vẫn có "Để sau", kèm câu "dữ liệu sẽ không theo sang bản cài". [Q12]
- **R14.4** Trên iPhone, "Khôi phục dữ liệu" chỉ hiện sau khi đã cài. Thẻ "Cài app" ở 5.1 dẫn qua ba bước: Sao lưu → Cài → Khôi phục. Trên Android, 0.1 vẫn hiện dòng lấy lại dữ liệu ngay trong trình duyệt. [Q12; chốt 2026-12-06, theo đề xuất kế hoạch màn: phần Android]
- **R14.5** Trên Android, 0.2 có thêm ba trạng thái: đã cài xong, trình duyệt không cài được, chủ bấm Huỷ ở hộp thoại. [F29]
- **R14.6** App xin quyền lưu trữ bền (`storage.persist()`). B0 kiểm kết quả trả về và cách iOS xoá dữ liệu. [08]
- **R14.7** Có bản mới thì hiện dải "Có bản mới" ở 1.1 hoặc 5.1. Không bao giờ thay bản giữa buổi tập. [08]

## 15. Lời mời

- **R15.1** (đổi 2026-12-06) Ở 2.6, nút chính "Chia sẻ mã" mở bảng chia sẻ của máy. Ở 0.14a (lúc vừa lập hội trong onboarding), nút chính là "Tiếp", còn "Chia sẻ mã" là nút phụ (F8). Lời mời gồm mã mời, tên hội và địa chỉ web của app. Không có nội dung tập nào ra ngoài. [CLAUDE, Q21c, F8; chốt 2026-12-06, theo đề xuất kế hoạch màn: phạm vi màn]
- **R15.2** Mã hết dùng khi người lập hội đổi mã hoặc khi hội đóng.
  - Mã sai hoặc đã đổi: 0.14b báo "Không có hội nào có mã này, hoặc mã đã được đổi".
  - Mất mạng: 2.6 và 2.7 ghi "mã có thể đã đổi".
  
  [F30, Q4]
- **R15.3** Hội đầy (10/10) thì 2.6 không mời thêm được. [08]
- **R15.4** Ngoài lời mời, app không có nút chia sẻ ra ngoài nào khác (R10.1). [CLAUDE]

## 16. Thứ tự màn, nút lùi, số nhập

- **R16.1** Thứ tự màn sau buổi tập:
  1. 1.6.
  2. 1.6c: một màn gộp mọi mốc của buổi.
  3. Quà theo thứ tự: món mốc chuỗi, món kỷ lục đầu tiên, món thường (1.6a).
  4. 1.6b.
  5. 2.3a, nếu buổi này làm hội đủ thử thách.
  6. 1.1.
  
  [CLAUDE, F20]
- **R16.2** Lúc mở app, các màn tự hiện theo thứ tự ưu tiên dưới đây. Mỗi lần mở hiện tối đa một màn chặn và một dải; màn bị dời sẽ hiện ở lần mở sau. [F20; chốt 2026-12-06, theo đề xuất kế hoạch màn: thêm các màn mới]
  - **Màn chặn**, theo thứ tự:
    1. 6.14 (lỗi);
    2. 6.10 (máy mất dữ liệu);
    3. 5.6b khung H (máy này chỉ còn xem, R13.8);
    4. 6.1 E (hỏi thăm sau 6.1; mở từ 1.2a thì là khung EA; người mang bầu thì là khung PE hoặc PX, R17.13);
    5. 6.12 (buổi dở dang);
    6. các màn 1.6x chưa xem, kể cả món chờ tới Thứ Hai (R12.2, R4.8);
    7. 1.2c (chỗ đau hôm qua, R17.29);
    8. 6.4 (quay lại sau khi vắng);
    9. 6.8 (hết học kỹ thuật);
    10. 6.17 (sang bài thường, R17.23);
    11. 2.3a;
    12. 2.1a.
  - **Dải**, theo thứ tự:
    1. giờ máy lùi (R1.5);
    2. bị gỡ hoặc tự rời hội (R8.14, R8.9);
    3. 6.15 (có bản mới);
    4. 6.11 (nhắc sao lưu);
    5. hỏi lại sức khoẻ sau 12 tháng (R17.11).

  Câu hỏi hằng tuần của tuần "chỉ đi bộ" (R17.10) không phải màn tự hiện và không phải dải: nó là một thẻ trong thẻ đi bộ ở 1.1 và một ô trong thẻ chờ ở 5.7, nên không chiếm suất nào ở trên. [lần 5 (L22)]
- **R16.3** 1.5 là một bước riêng: chạm một lần rồi tự sang. Sửa câu trả lời được ở 1.6 hoặc 4.3. [CLAUDE, F44]
- **R16.4** Nút lùi về màn vừa rời. Màn onboarding mở lại từ mục Tôi thì không có thanh tiến độ, nút cuối "Xong" về màn gốc. [F25, F24]
  - 0.8 mở lại ("Trả lời lại"): nhóm không đổi thì "Xong" về màn gốc. Ra toàn Không mà chủ đang chỉ đi bộ hoặc ở chế độ nhẹ do sàng lọc thì HẠ TỪNG BẬC (người dùng chốt 2026-12-10): đang chỉ đi bộ thì sang chế độ nhẹ (0.8a RG); đang ở chế độ nhẹ thì vẫn ở chế độ nhẹ, ra theo R17.23, R17.24. Không ai về thẳng bài thường chỉ vì trả lời lại. Người sang chế độ nhẹ theo cách này (từ chỉ đi bộ) chỉ ra bằng xác nhận bác sĩ (R17.23; người dùng chốt 2026-12-10, L-05). Hạ từng bậc áp cho mọi lần trả lời lại mà kết quả không còn lý do chỉ đi bộ hay chế độ nhẹ nào (toàn Không, hoặc có "Có" nhưng ra nhóm xanh), không chỉ khi toàn Không. Nhóm và câu trả lời app tự nhớ được gộp với câu trả lời mới ở MỌI lần trả lời lại. Trả lời lại thêm một lý do mới (phải hỏi bác sĩ hay phải chỉ đi bộ) thì mở dạng mở lại của lý do mới để chủ được báo, kể cả khi nhóm không đổi; "Xong" về màn gốc chỉ khi các lý do không đổi. (2026-12-10, soát Đợt 2) Nút cuối là "Tiếp" sang một khung báo kết quả ở dạng mở lại (Đợt 2), rồi "Xong" về màn gốc. Lý do chỉ đi bộ khác còn lại vẫn giữ theo R17.7 (bên chặt hơn thắng), vì app nhớ chúng ngoài 8 câu: sau sinh và sau mổ (app dùng số tuần đang đếm, không dùng câu trả lời mới của câu 6, 7), mang bầu (chỉ kết thúc bằng hai nút ở 5.7, R17.13), dấu hiệu sản khoa (R17.13), và sau 6.1 (R17.35: chỉ gỡ bằng "Bác sĩ cho tập" hoặc "Cho tập bình thường"). Khi đó khung báo kết quả nói chủ vẫn đi bộ nhẹ, kèm lý do còn lại và đúng nút xác nhận của lý do đó. (2026-12-10, soát Đợt 2 L-01) Nhóm đổi thì nút cuối là "Tiếp", sang dạng mở lại của biến thể 0.8a tương ứng (RE, RV, RB, RM, RS, RT, RU, RH, RJ), để chủ được báo và được chọn như lúc onboarding; nút cuối của 0.8a mới là "Xong" về màn gốc. [lần 5 (L-03)]
  - Màn xác nhận mở từ câu hỏi hằng tuần ("Rồi" ở 1.1) hoặc từ nút ở 5.7 thì đã chọn sẵn câu trả lời đó, nút Xong bấm được ngay, và có nút lùi về màn vừa rời, để bấm nhầm thì lùi lại được, không phải khai sai (6.1 PR; 6.1 PH cũng có nút lùi). [lần 5 (N-03)]
- **R16.5** Tấm trượt lưu ngay khi bấm xác nhận. Riêng 5.3 có nút Lưu, và 4.3 có nút "Lưu thay đổi". [CLAUDE, TONG-HOP mục 5]
- **R16.6** Kiểm số nhập: [F12, F22]
  - Hỏi lại khi số bằng 0, hoặc lệch quá 2 lần **(cấu hình)** so với lần trước.
  - 1.4c chỉ nhận từ 0,25 tới 50 kg **(cấu hình)**.
  - Ở 4.3, số nhảy quá 2 nấc tạ **(cấu hình)** thì hỏi lại.
  - Gợi ý tạ làm tròn theo bước tạ của phòng. Nếu một nấc nặng hơn 10% **(cấu hình)** thì giữ tạ và bớt số lần đích.
- **R16.7** Chỉ khen những gì app ghi được, và chỉ nhắc bài có trong buổi đó. [CLAUDE, F16]
- **R16.8** Onboarding lưu sau mỗi bước, mở lại đúng bước đang dở, và xong khi chủ bấm "Vào Hôm nay" ở 0.15. [F7]
- **R16.9** Bản đầu chưa có thông báo đẩy (D17). Không bao giờ nhắc món đang dở hay nhắc ngày nghỉ. [D17, 06]
- **R16.10** Dụng cụ: app không đòi mức dụng cụ tối thiểu. 0.11, 0.13 và 0.15 nói thật nhóm động tác nào sẽ không có bài, gợi ý khung toàn thân, và đếm lại số bài sau khi đã trừ vùng đau. [Q21b, F28]

## 17. An toàn và sức khoẻ

Chốt 2026-12-06 theo `research/02-safety-rules.md` (Q22–Q25). Người dùng quyết năm điểm: tuổi từ 18, nhóm đỏ chỉ đi bộ, thang đau chặt, chế độ nhẹ chỉ gợi ý khoảng 3 buổi, và cách ra khỏi chế độ nhẹ. Phần còn lại lấy theo đề xuất của research/02.

Ngày 2026-12-08 người dùng chốt thêm hai điểm (ghi cả ở `CLAUDE.md`): sau sinh và sau mổ dưới 12 tuần, app hỏi số tuần rồi tự đếm (L-01, R17.12, R17.14); người mang bầu báo dấu hiệu sản khoa ở 6.1 thì kết thúc buổi, chỉ đi bộ tới khi bác sĩ sản cho tập lại, rồi về chế độ nhẹ tới hết thai kỳ (L-04, R17.13). Lần 5 thêm luật chung "xác nhận bất cứ lúc nào" và "điều kiện chặt hơn thắng" (R17.10).

- Tạ Nhỏ không phải thiết bị y tế. Mọi câu "đã hỏi bác sĩ" là lời chủ tự khai.
- "(chờ người rà chuyên môn xác nhận)": mục nằm trong danh sách rà của research/02 mục 6. Vẫn code được, nhưng câu chữ hoặc con số có thể đổi sau khi D16 rà.
- Mọi con số trong mục này đều là **(cấu hình)**, trừ tuổi tối thiểu. Bảng đủ ở mục 19.

### Chung

- **R17.1** D16: vợ người dùng rà phần đau và câu hỏi sức khoẻ. Mọi câu chữ ở 0.8, 0.8a, 0.9, 1.2a, 1.4b, 6.1, 6.2 và khung "Nghỉ ốm" phải qua D16 trước khi vào app. [D16, Q2]
- **R17.2** Dừng vì an toàn không bao giờ làm thiệt thưởng (R2.6). [Q1]
- **R17.3** Gợi ý kỹ thuật sau 6.8 chỉ hiện ở set đầu. [CLAUDE]

### Sàng lọc (0.5, 0.8, 0.8a, 0.9)

- **R17.4** Tuổi: 0.5 chỉ nhận người từ 18 tuổi. Dưới 18 thì app báo "Tạ Nhỏ dành cho người từ 18 tuổi" và không cho đi tiếp. Không có nhánh 16–17. [Q23; người dùng chốt 2026-12-06]
- **R17.5** 0.8 có 8 câu do Tạ Nhỏ soạn, dựa theo PAR-Q+ và thuật toán sàng lọc ACSM, nhưng không gọi là PAR-Q+:
  1. bệnh tim;
  2. huyết áp cao;
  3. đau tức ngực, khó thở bất thường, tim đập loạn;
  4. ngất, hoặc chóng mặt tới mức mất thăng bằng, trong 12 tháng qua;
  5. bệnh lâu năm khác, hoặc đang uống thuốc đều;
  6. mổ trong 12 tháng qua;
  7. đang mang bầu, hoặc sinh em bé trong 12 tháng qua (ẩn câu này khi giới tính là Nam);
  8. bác sĩ dặn hạn chế vận động.
  
  Câu "chấn thương" chuyển sang 0.9. Nguyên văn và dòng giải thích của từng câu ở research/02 mục 2.2 A. (chờ người rà chuyên môn xác nhận lời tiếng Việt) [Q23]
- **R17.6** Câu phụ:
  - Câu 2 "Có" thì hỏi "Huyết áp lúc nghỉ gần đây của chủ có từ 160/90 trở lên không?" Trả lời "Có" hoặc "Không biết" thì lên nhóm đỏ.
  - Câu 5 "Có" thì hỏi "Bệnh của chủ đang ổn chứ?", dòng gợi ý dưới câu: "Ổn là uống thuốc đều, bác sĩ không dặn kiêng vận động." Trả lời "Chưa ổn" hoặc "Không chắc" thì lên nhóm đỏ. Câu này kèm ô chọn bệnh: tiểu đường, bệnh thận, khác.
  
  (chờ người rà chuyên môn xác nhận ngưỡng 160/90 và lời câu phụ) [Q23; lần 5: tách câu hỏi và dòng gợi ý]
- **R17.7** Ba nhóm: (chờ người rà chuyên môn xác nhận danh sách nhóm đỏ) [Q23]
  - **Đỏ:** "Có" ở câu 1, 3, 4 hoặc 8; câu phụ ra đỏ; mổ chưa được bác sĩ mổ cho tập (dưới 12 tuần, hoặc loại mổ đặc biệt trong 3–12 tháng, R17.12); mang bầu mà chưa hỏi bác sĩ sản (R17.13); sau sinh còn trong giai đoạn chỉ đi bộ (R17.14).
  - **Vàng:** "Có" ở câu 2 hoặc 5, và câu phụ ra ổn.
  - **Xanh:** trả lời "Không" hết. Tập bài thường, bắt đầu bằng giai đoạn học kỹ thuật (R17.41).
  
  "Giữ": người đang mang bầu, sau sinh chưa qua tuần 12, hoặc mổ dưới 12 tuần chưa qua tuần 12. Người có "giữ" không có lối sang bài thường trước mốc (mang bầu: tới hết thai kỳ), dù ở nhóm nào (R17.9, R17.23, R17.24, R17.35).

  Một người có thể có nhiều lý do cùng lúc. Khi đó điều kiện chặt hơn thắng: còn một lý do chỉ đi bộ là còn chỉ đi bộ (R17.10); nhóm vàng mà có "giữ" thì không có lối sang bài thường trước mốc (R17.9). Mỗi lý do có lối gỡ riêng: lý do đỏ gỡ bằng "Tôi đã hỏi bác sĩ, được tập" (R17.8), mang bầu bằng xác nhận bác sĩ sản (R17.13), sau sinh bằng mốc tuần và xác nhận khám hậu sản hay bác sĩ cho tập (R17.14). (chờ người rà chuyên môn xác nhận) [lần 5 (L-09, N-01)]
- **R17.8** Nhóm đỏ:
  - 0.8a ghi "Chủ nên hỏi bác sĩ trước khi tập tạ", kèm hai nút: "Tôi đã hỏi bác sĩ, được tập" và "Tôi sẽ hỏi. Trong lúc chờ, cho tôi đi bộ".
  - Chưa xác nhận thì chỉ có buổi đi bộ nhẹ (1.7) và bài hướng dẫn kỹ thuật không tạ. Bản đầu chưa có thư viện bài (4.9 để bản 1.1), nên "học động tác" là xem trước các bài của buổi đầu ở 1.3 và mở hướng dẫn 1.4a của từng bài, không ghi set. (chốt 2026-12-06, theo đề xuất kế hoạch màn)
  - "Học động tác không tạ" chỉ dành cho nhóm đỏ (kể cả mổ chưa được bác sĩ mổ cho tập, R17.12). Ba trường hợp chỉ có đi bộ nhẹ, kể cả khi cũng có câu trả lời đỏ (điều chặt hơn thắng): người mang bầu (R17.13), người sau sinh còn trong giai đoạn chỉ đi bộ của R17.14 (sinh thường chưa qua tuần 6 hay chưa xác nhận khám hậu sản, sinh mổ chưa được cho tập; đã khám hậu sản mà còn câu đỏ thì được học động tác, kèm tạm bỏ gập bụng, plank và bài nhảy), và người sau 6.1, cả lúc chờ đi khám lẫn sau "Dặn nghỉ thêm" (R17.35). Màn xác nhận và màn kết quả nói đúng việc chủ làm sau nút: "Chủ vẫn …" khi không đổi, "Từ giờ chủ …" khi đổi. (lần 5, L-17, M-03; người dùng chốt 2026-12-15: sau 6.1 không có học động tác)
  - Đã xác nhận thì vào chế độ nhẹ (R17.17). Chủ xác nhận được bất cứ lúc nào (R17.10): ở 0.8a W, "Tôi sẽ hỏi" ghi "Hỏi xong, chủ báo Khăn ở Tôi › Sức khoẻ."; nút "Tôi đã hỏi bác sĩ, được tập" nằm ở thẻ chờ của 5.7. Khi câu hỏi hằng tuần đã bắt đầu, "Rồi" của câu hỏi chính là nút xác nhận đó, nên nút không lặp lại bên dưới (V-49). Ở 1.1, thẻ đi bộ có nút viền "Đã hỏi bác sĩ rồi?". Cả hai mở 0.8a D. (lần 5, V-31)
  - Đỏ kèm một lý do chỉ đi bộ khác (sinh thường dưới 6 tuần hoặc chưa khám hậu sản, sinh mổ hay mổ chưa được cho tập): xác nhận chỉ gỡ lý do đỏ, chủ vẫn chỉ đi bộ tới khi gỡ hết (R17.10, R17.14). Nút xác nhận khi đó chỉ nói việc đã làm: "Tôi đã hỏi bác sĩ rồi" (0.8a EP, DP). Thẻ Hôm nay (1.1), thẻ chờ ở 5.7 và dòng Sức khoẻ ở 5.1 đổi theo lý do còn lại, ví dụ "Đang chờ mốc khám hậu sản · đi bộ nhẹ". (lần 5, N-01, M-01, M-02, M-04)
  - Chữ chờ theo lý do, dùng chung ở 0.15 W, 1.1, 1.7, 5.1, 5.7 và 0.8a: nhóm đỏ "chờ hỏi bác sĩ"; sau 6.1 nhóm gọi 115 hay nhóm hai "chờ đi khám", sau khi chọn "Dặn nghỉ thêm" ở 6.1 "nghỉ thêm theo lời bác sĩ" (không kèm "Chủ nên đi khám trước khi tập tạ lại"); mang bầu "chờ bác sĩ sản cho tập", sau khi dừng ở nhóm sản khoa "chờ bác sĩ sản cho tập lại"; sau sinh thường "chờ mốc khám hậu sản" (dưới 6 tuần, kèm "Còn {n} tuần nữa tới mốc khám hậu sản.") hay "chờ khám hậu sản" (từ tuần 6); sinh mổ "chờ bác sĩ cho tập"; mổ "chờ bác sĩ mổ cho tập". Không màn nào nói "chờ hỏi bác sĩ" với người không chờ bác sĩ. (lần 5, L-17)
  - Trước khi chủ chọn, 0.8a báo luôn nhãn hội (R17.10). Lúc onboarding, tuần đầu là tuần làm quen (R7.1) và nhãn "Tuần làm quen" thắng (R8.17), nên câu là: "Từ tuần sau, hội thấy chủ có nhãn Nghỉ ốm. Không ai thấy lý do." Dạng mở lại từ 5.7 (0.8a RE, RB, RM, RS) có nhãn ngay tuần này: "Trong lúc chờ, trong hội chủ có nhãn Nghỉ ốm. Không ai thấy lý do." Xong onboarding đúng Thứ Hai thì tuần đầu là tuần thường (R7.2), và dùng câu thứ hai. (lần 5, L-15, M-07)
  - Mọi màn chỉ đi bộ viết "Khăn chỉ xếp buổi đi bộ nhẹ", không viết "chỉ ra". (lần 5, M-07)
  
  (chờ người rà chuyên môn xác nhận việc chỉ cho đi bộ trong lúc chờ, và mọi lời mới của lần 5) [Q23; người dùng chốt 2026-12-06; chốt 2026-12-06 (CN1): câu báo trước; lần 5: các dòng có ghi "lần 5"; mới: câu cho người xong onboarding đúng Thứ Hai]
- **R17.9** Nhóm vàng: 0.8a ghi "Chủ nên hỏi bác sĩ khi tiện. Trong lúc chờ, chủ tập được ở chế độ nhẹ." Người này tập ngay ở chế độ nhẹ. Tiểu đường và bệnh thận đã ổn vẫn ở nhóm vàng. (chờ người rà chuyên môn xác nhận việc tiểu đường, thận được tập trước khi hỏi bác sĩ) [Q23; người dùng chốt 2026-12-06]
  - Nhóm vàng mà có "giữ" (R17.7: đồng thời đang mang bầu, sau sinh chưa qua tuần 12, hoặc mổ dưới 12 tuần) không thấy lối sang bài thường: 0.8a VH (mở lại: RH) không có nút "Tôi đã hỏi bác sĩ, được tập bình thường", và các bài bị bỏ của R17.13, R17.14 vẫn bị bỏ. Chủ ở chế độ nhẹ tới mốc của lý do giữ (R17.23); mang bầu thì tới hết thai kỳ. (chờ người rà chuyên môn xác nhận) [lần 5 (L-09)]
- **R17.10** Tuần "chỉ đi bộ": mọi trạng thái mà app chỉ cho đi bộ được xử lý như tuần Nghỉ ốm (R6.8, R6.9). Gồm:
  - nhóm đỏ chưa xác nhận đã hỏi bác sĩ (R17.8), kể cả mổ chưa được bác sĩ mổ cho tập (R17.12);
  - mang bầu chưa được bác sĩ sản đồng ý (R17.13);
  - mang bầu sau khi dừng ở nhóm sản khoa của 6.1, từ hôm sau, tới khi bác sĩ sản cho tập lại (R17.13);
  - sau sinh còn trong giai đoạn chỉ đi bộ: sinh thường dưới 6 tuần, sinh thường từ tuần 6 chưa xác nhận khám hậu sản, sinh mổ chưa được bác sĩ cho tập (R17.14);
  - sau 6.1 nhóm gọi 115 hoặc nhóm hai, tới khi được cho tập (R17.35).
  
  Điều kiện chặt hơn thắng: người có nhiều lý do (ví dụ câu trả lời đỏ và sinh thường dưới 6 tuần) chỉ đi bộ tới khi gỡ HẾT các lý do. Mỗi lần xác nhận chỉ gỡ lý do của nó, và màn chỉ đi bộ nói lý do còn lại bằng chữ chờ của lý do đó (R17.8). (chờ người rà chuyên môn xác nhận) [lần 5 (N-01, L24)]
  
  Trong những tuần này:
  - chuỗi riêng đứng yên, không tốn phép;
  - không tính vào mục tiêu và chuỗi hội;
  - hội thấy nhãn "Nghỉ ốm" (R8.17), không thấy lý do hay chi tiết sức khoẻ nào. 0.8a và 6.1 báo trước cho chủ điều này (lời ở R17.8);
  - hạn "còn kịp" ở R6.3 áp cho tuần vào trạng thái, tính từ lúc vào. Tuần không còn kịp thì chủ vẫn được tính như thường và không có nhãn. Mọi chỗ báo trước khi đó đổi thành: "Tuần này vẫn tính như thường; từ Thứ Hai Khăn giữ chuỗi cho chủ." Lời này có ở 0.8a, ở 6.1 (khung F, G, S, PG; vẽ ở GL, SL) và ở chip tuần của 1.1 (khung YL) (lần 5, L-05);
  - tuần ra khỏi trạng thái vẫn được che tới hết Chủ nhật. Buổi tạ sau lúc ra có mảnh và góp như thường; đủ N thì tuần thành tuần đạt và người đó quay lại danh sách hội (R9.2);
  - các tuần này không được đếm là "tuần ốm" cho lời mời đi khám ở R6.10.
  
  Câu hỏi hằng tuần: (lần 5, L22, L-20, N-04)
  - Từ tuần "chỉ đi bộ" liền thứ ba, mỗi tuần app hỏi một câu theo trạng thái. Ngoại lệ: sinh thường dưới 6 tuần không bị hỏi; câu hỏi của sau sinh thường bắt đầu từ ngày qua mốc 6 tuần (R17.14), không chờ tuần chỉ đi bộ thứ ba.
  - Câu theo trạng thái:
    - nhóm đỏ, mang bầu chưa hỏi bác sĩ sản, sau 6.1 nhóm gọi 115 hoặc nhóm hai: "Chủ đã đi khám chưa?";
    - sinh thường từ tuần 6 chưa xác nhận khám hậu sản: "Chủ đã khám hậu sản chưa?";
    - sinh mổ chưa được cho tập, và người đã chọn "Dặn nghỉ thêm" ở 6.1 (R17.35): "Bác sĩ cho tập lại chưa?";
    - mang bầu sau khi dừng ở nhóm sản khoa: "Bác sĩ sản cho tập lại chưa?".
  - Câu này là một thẻ trong thẻ đi bộ ở 1.1 và một ô trong thẻ chờ ở 5.7, không phải màn tự hiện (R16.2). Lúc chưa trả lời, chip tuần ghi "chờ chủ trả lời", kèm dòng "Chủ trả lời trong tuần này để Khăn giữ chuỗi nhé." Thẻ nằm đó tới Chủ nhật.
  - "Chưa": Khăn nói "Được, tuần này Khăn vẫn giữ chuỗi cho chủ." rồi thẻ nhường chỗ cho thẻ đi bộ.
  - "Rồi" là nút xác nhận của chính lý do đang được hỏi, và mở đúng màn xác nhận của nó: nhóm đỏ 0.8a D (đỏ kèm lý do khác: DP); mổ chưa được cho tập: nút "Bác sĩ mổ đã cho tập" (còn mở cùng câu trả lời đỏ thì chỉ có một câu hỏi, của câu đỏ); mang bầu 0.8a DB; sinh thường 0.8a DS; sinh mổ 0.8a DC; sau 6.1 là 6.1 H (người có "giữ": HH); mang bầu sau nhóm sản khoa 6.1 PR. Màn xác nhận chọn sẵn câu trả lời và có nút lùi (R16.4).
  - Tuần đã có câu hỏi chỉ được che khi chủ trả lời ("Rồi" hay "Chưa") trong tuần. Tuần chưa có câu hỏi (hai tuần chỉ đi bộ đầu, hay sinh thường dưới 6 tuần) được che như thường, không cần trả lời.
  
  Xác nhận bất cứ lúc nào: chủ không phải chờ câu hỏi hằng tuần. Nút xác nhận của trạng thái bấm được ở mọi tuần: ở thẻ chờ của 5.7, ở nút viền trong thẻ đi bộ của 1.1, và ở màn hỏi thăm sau 6.1 (khung E, PE, PX). Có hai chỗ chưa bấm được: sinh thường dưới 6 tuần (nút "Tôi đã khám hậu sản, được tập" chỉ mở từ tuần 6, R17.14), và chính ngày dừng ở nhóm sản khoa (lối xác nhận mở từ hôm sau, R17.13). (chờ người rà chuyên môn xác nhận) [lần 5 (L-01, L-04, L22)]
  
  [mới: nếu không có luật này, người làm đúng lời app mất chuỗi và kéo đứt chuỗi hội; chốt 2026-12-06 (CN1): nhãn "Nghỉ ốm"; chốt 2026-12-06, theo đề xuất kế hoạch màn: không đếm cho R6.10; lần 4: mọi trạng thái chỉ đi bộ và tuần ra (N3), hỏi lại từ tuần thứ ba (V4); lần 5: các đoạn có ghi "lần 5"; mới: tuần chưa có câu hỏi thì không cần trả lời]
- **R17.11** App không kiểm được ai đã hỏi bác sĩ thật. App ghi ngày chủ xác nhận, và hỏi lại 0.8 sau 12 tháng, hoặc khi chủ báo sức khoẻ thay đổi (kể cả ở 6.4, R17.45). Lời hỏi lại sau 12 tháng là một dải (R16.2); chủ bấm "Để sau" thì 3 ngày **(cấu hình)** sau hỏi lại. [Q23; chốt 2026-12-06, theo đề xuất kế hoạch màn: phần "Để sau"]
- **R17.12** Mới mổ: câu 6 "Có" thì hỏi thêm ba ý: mổ cách đây bao lâu (dưới 12 tuần hay 3–12 tháng); mổ gì (tim; khớp, cột sống, dây chằng; loại khác); bác sĩ mổ đã cho tập lại chưa. Lời bác sĩ mổ luôn thắng luật này, kể cả với sinh mổ dưới 6 tuần (R17.14). (chờ người rà chuyên môn xác nhận các mốc 12 tuần, 12 tháng) [Q23; lần 5 (L-01, L-18, N-06): số tuần, hỏi một lần, tên lựa chọn]
  - "Dưới 12 tuần" mở thêm ô số "Mổ cách đây mấy tuần?". App tự đếm tiếp từ số đó để biết lúc nào hết tuần 12 sau mổ. (người dùng chốt 2026-12-08, L-01) (chờ người rà chuyên môn xác nhận)
  - Sinh mổ dưới 12 tuần chỉ hỏi số tuần MỘT lần: câu 7 ("Sinh cách đây mấy tuần?", R17.14) giữ con số. Câu "Mổ cách đây mấy tuần?" đứng sau câu 7 và bỏ qua với chính ca sinh mổ đó. Người Nam (không có câu 7) thì câu này vẫn ngay sau câu 6. (lần 5, N-06)
  - Câu "bác sĩ đã cho tập lại chưa" của ca sinh mổ cũng chỉ hỏi một lần: ở câu phụ của câu 6 nếu câu 6 là Có, không thì ở câu phụ của câu 7. (lần 5, L-18)
  - Chữ chờ của người mổ chưa được cho tập: "chờ bác sĩ mổ cho tập"; của sinh mổ chưa được cho tập: "chờ bác sĩ cho tập" (R17.14). (lần 5)

| Mổ | Chưa được cho tập | Đã được cho tập |
|---|---|---|
| Dưới 12 tuần, mọi loại | Nhóm đỏ | Chế độ nhẹ tới hết tuần 12 sau mổ, đếm từ số tuần chủ nhập; mời chỉ vùng mổ ở 0.9 (0.8a U) |
| 3–12 tháng: tim, khớp, cột sống, dây chằng | Nhóm đỏ. Hiện dòng "Loại mổ này có lịch tập lại riêng. Chủ theo lịch của bác sĩ hoặc kỹ thuật viên vật lý trị liệu nhé" | Chế độ nhẹ, không có mốc tuần: tới khi chủ xác nhận "được tập bình thường" ở 5.7 (0.8a UJ, mở lại RJ; nút xác nhận là 0.8a C) |
| 3–12 tháng: loại khác | Chưa hỏi bác sĩ mổ: nhóm vàng | Bài thường; ghi vùng mổ ở 0.9 |

- **R17.13** Mang bầu: câu 7 "Có" thì hỏi đang mang bầu hay đã sinh. (chờ người rà chuyên môn xác nhận toàn bộ mục này, nhất là danh sách dấu hiệu dừng còn thiếu và mốc tuần 13) [Q22, Q23; người dùng chốt 2026-12-08 (L-04); lần 5]
  - Đang mang bầu thì 0.8 hỏi thêm "Chủ đang ở tuần thai thứ mấy?". App tự đếm tiếp từ đó để biết lúc nào tới tuần 13. (chốt 2026-12-06, theo đề xuất kế hoạch màn) (chờ người rà chuyên môn xác nhận)
  - Chưa hỏi bác sĩ sản: chỉ đi bộ và tập cơ đáy chậu, tới khi chọn "Bác sĩ đã đồng ý cho tôi tập". Bài cơ đáy chậu chưa có trong `research/exercises.json`: phải thêm kèm nguồn và qua D16. Tới lúc đó, app chỉ nói "đi bộ nhẹ". Không có "học động tác không tạ" (R17.8). (chốt 2026-12-06, theo đề xuất kế hoạch màn; lần 5, L-17)
  - Chủ xác nhận bất cứ lúc nào (R17.10): nút "Bác sĩ đã đồng ý cho tôi tập" ở thẻ chờ của 5.7 (hoặc nút trong thẻ đi bộ ở 1.1) mở 0.8a DB, rồi tấm 0.8a GB khoá cả "Giảm mỡ" và "Sức mạnh" (R17.20). (lần 5, L-02) (chờ người rà chuyên môn xác nhận)
  - Đã hỏi: ở chế độ nhẹ suốt thai kỳ, không có nút ra. Trong thai kỳ không có lối nào về bài thường, và "Cho tập bình thường" không bao giờ hiện, kể cả ở 6.1 (R17.35).
  - Khoá mục tiêu "Giảm mỡ" và "Sức mạnh 3–6 lần" (mục tiêu bị khoá thì đổi theo R17.20). Không theo dõi cân nặng theo kiểu giảm cân.
  - Khi đã sinh, chủ bấm "Tôi đã sinh em bé" ở 5.7. App mở lại phần "đã sinh" của câu 7 (hỏi số tuần, R17.14) rồi chuyển sang R17.14. (chốt 2026-12-06, theo đề xuất kế hoạch màn) (chờ người rà chuyên môn xác nhận)
  - 5.7 có thêm lựa chọn trung tính "Tôi không còn mang bầu", không hỏi lý do. App cảm ơn một câu, rồi làm lại 0.8 như khi sức khoẻ thay đổi (R17.11). Làm lại xong thì bên thận trọng hơn thắng: ra đỏ thì chỉ đi bộ (R17.8); ra vàng hoặc xanh thì ở chế độ nhẹ, ra bằng xác nhận bác sĩ (0.8a C, R17.24). Lời và đường đi riêng cho người mất thai vẫn chờ D16. (lần 4, V9; lần 5, L24) (chờ người rà chuyên môn xác nhận)
  - Bỏ hoặc đổi các bài:
    - bài nằm ngửa từ tuần 13;
    - bài nín thở gồng nặng, bài tới kiệt sức;
    - bài dễ ngã hoặc dễ va vào bụng (nhảy hộp, bước lên bục cao có tạ, tạ đòn kê trên bụng);
    - bài nằm sấp.
  - Cường độ: vẫn nói được cả câu trong lúc tập.
  - Mỗi buổi nhắc: uống nước, tránh nóng, thấy không khoẻ thì dừng.
  - Dấu hiệu phải dừng và gọi bác sĩ sản: ra máu, rỉ nước ối, cơn gò đau đều, cộng các dấu hiệu chung của 6.1. Dòng này hiện ở 1.2 và 6.1, và cả ở những chỗ người đang chỉ đi bộ đi qua mà không qua 1.2: 1.7 (buổi đi bộ), thẻ đi bộ ở 1.1 (khung HB), thẻ chờ ở 5.7, 6.1 PE và PH. (lần 5, L-12)
  - Màn nói thật: "Tạ Nhỏ chưa có chương trình riêng cho bà bầu. Đây là bài nhẹ đã bỏ các động tác nên tránh."
  - Dừng ở nhóm sản khoa của 6.1 (người dùng chốt 2026-12-08, L-04): (chờ người rà chuyên môn xác nhận toàn bộ đoạn này)
    - Nhóm này có nút "Kết thúc buổi" riêng (R17.34). Buổi kết thúc qua 6.1 nên là dừng vì an toàn, có mảnh nếu đã xong ít nhất 1 bài (R2.6). Nút này không kích hoạt R17.35.
    - Ngay trong ngày đó, Hôm nay không mời đi bộ hay tập (1.1 PD). Việc chính là nút "Mở điện thoại để gọi" (mở ứng dụng gọi điện của máy), dòng nhỏ dưới nút: "Tạ Nhỏ không lưu số bác sĩ, chủ chọn số trong máy." Liên kết "Tôi gọi rồi" trả lời bong bóng ("Tốt rồi. Giờ chủ nghỉ ngơi nhé.") và nút chính lặng xuống. Thẻ hôm đó không có nút xác nhận. (App không lưu số bác sĩ; lưu số là tính năng mới chưa quyết, ghi ở `ux-review/SCREEN-CHANGES.md` mục 7.)
    - Từ hôm sau: chỉ đi bộ, theo R17.10 (giữ chuỗi, không tốn phép, hội thấy "Nghỉ ốm"), tới khi chủ xác nhận "Bác sĩ sản cho tập lại". Xác nhận được bất cứ lúc nào: ở 6.1 PE (lần mở app sau), ở nút trong thẻ đi bộ của 1.1 (khung HB) và ở 5.7 (khung IO); hai lối sau mở 6.1 PR, đã chọn sẵn câu trả lời (R16.4). Câu hỏi hằng tuần: "Bác sĩ sản cho tập lại chưa?".
    - Xác nhận xong: về chế độ nhẹ tới hết thai kỳ. Không bao giờ có "Cho tập bình thường".
  - Người mang bầu rời 6.1 bằng "Gọi 115" hay bằng "Kết thúc buổi" của nhóm chóng mặt thì R17.35 vẫn áp (chỉ đi bộ tới khi xác nhận), nhưng lời và lối ra là của riêng chị: lần mở sau là 6.1 PX, hỏi chung "Chủ đi khám chưa?" kèm câu "Chủ nên đi khám trước khi tập tạ lại" của R17.35. Rời bằng nút của nhóm sản khoa thì lần mở sau là 6.1 PE, hỏi về "bác sĩ sản". Không lối nào qua 6.1 E hay H. Cả hai đường: cho tập lại thì về chế độ nhẹ tới hết thai kỳ; không có "Cho tập bình thường". (lần 5, L-04, M-08) (chờ người rà chuyên môn xác nhận)
- **R17.14** Sau sinh: (chờ người rà chuyên môn xác nhận các mốc 6 tuần và 12 tuần, và mọi lời mới của lần 5) [Q22, Q23; người dùng chốt 2026-12-08 (L-01); lần 5 (L-18, N-01, N-04, N-06, N-07, M-01, M-03)]
  - Hỏi và đếm: câu 7 "Đã sinh" hỏi "Sinh thường hay sinh mổ?" và "Sinh cách đây mấy tuần?" (ô số, như tuần thai). App tự đếm tiếp từ số đó tới mốc 6 tuần và 12 tuần. "Đã khám hậu sản chưa?" chỉ hỏi người sinh thường, khi đã từ tuần 6. Sinh mổ không hỏi câu này mà hỏi "Bác sĩ đã cho chủ tập lại chưa?", chỉ một lần (R17.12), vì lời bác sĩ mổ thắng. Số tuần của ca sinh mổ cũng chỉ hỏi một lần, ở câu 7 (R17.12). (người dùng chốt 2026-12-08)
  - Chỉ đi bộ nhẹ và tập cơ đáy chậu trong ba trường hợp dưới. Bài cơ đáy chậu theo cùng điều kiện ở R17.13: chưa có thì app chỉ nói "đi bộ nhẹ". Không có "Học trước động tác", kể cả khi chủ cũng đang chờ hỏi bác sĩ vì câu trả lời đỏ (R17.8).
    - **Sinh thường dưới 6 tuần.** Mọi màn chỉ đi bộ ghi "Còn {n} tuần nữa tới mốc khám hậu sản." Chưa có câu hỏi hằng tuần; nút "Tôi đã khám hậu sản, được tập" ở 5.7 chưa bấm được, dòng nhỏ nói nút mở từ tuần 6.
    - **Sinh thường từ tuần 6, chưa xác nhận khám hậu sản.** Màn chỉ đi bộ không đếm tuần nữa mà ghi "Chủ khám hậu sản xong thì báo Khăn ở Hôm nay hoặc Tôi › Sức khoẻ." (0.8a SW). Câu hỏi hằng tuần "Chủ đã khám hậu sản chưa?" bắt đầu từ ngày qua mốc 6 tuần, đếm từ số tuần chủ nhập ở 0.8 (mẫu: sinh 28/10, mốc 9/12, thẻ đầu ở Hôm nay Thứ Hai 14/12). Tuần chứa mốc có phải trả lời hay không còn để hở (mục 20). Nút "Tôi đã khám hậu sản, được tập" dùng được bất cứ lúc nào từ mốc đó (5.7, 1.1; mở 0.8a DS).
    - **Sinh mổ chưa được bác sĩ cho tập.** Chỉ đi bộ ở mọi tuần, không có mốc 6 tuần và không đếm "còn mấy tuần". Màn ghi tuần sau sinh ("Tuần {n} sau sinh") và chữ chờ "chờ bác sĩ cho tập". Nút "Bác sĩ đã cho tập" dùng được bất cứ lúc nào (5.7 IC, 1.1 YC, 0.8a SC), mở 0.8a DC. Từ tuần chỉ đi bộ liền thứ ba có câu hỏi hằng tuần "Bác sĩ cho tập lại chưa?", "Rồi" cũng mở 0.8a DC.
  - Sau đó: chế độ nhẹ tới ít nhất tuần 12 sau sinh. Trong thời gian này bỏ gập bụng, plank và bài nhảy.
    - Sinh thường: vào chế độ nhẹ khi đã qua tuần 6 VÀ đã xác nhận khám hậu sản.
    - Sinh mổ đã được bác sĩ mổ cho tập: vào chế độ nhẹ ngay, kể cả dưới 6 tuần; "chưa khám hậu sản" không chặn, vì lời bác sĩ mổ thắng (R17.12). (người dùng chốt 2026-12-08)
  - Điều kiện chặt hơn thắng (R17.10): người vừa có câu trả lời đỏ vừa ở một trong ba trường hợp trên chỉ đi bộ tới khi gỡ HẾT các lý do. Xác nhận "Tôi đã hỏi bác sĩ" chỉ gỡ lý do đỏ: dưới 6 tuần sau sinh thường thì vẫn chỉ đi bộ và vẫn hiện "Còn {n} tuần nữa tới mốc khám hậu sản."; chế độ nhẹ chỉ mở khi đã qua tuần 6 và đã xác nhận khám hậu sản (0.8a EP, DP). Nút xác nhận ở hai khung này là "Tôi đã hỏi bác sĩ rồi", và thẻ nói lý do còn lại (R17.8).
  - Són tiểu khi tập, thấy nặng tức vùng chậu, hoặc bụng còn hở rõ sau 8 tuần: dừng bài gây ra, và gặp bác sĩ hoặc kỹ thuật viên vật lý trị liệu.
  - Chỗ báo các dấu hiệu trên: một dòng ở 1.4b (khung S) và ở 6.2 (khung G). Chọn dòng đó thì dừng bài đang tập và mời gặp bác sĩ hoặc kỹ thuật viên vật lý trị liệu. Dòng này hiện cho mọi người sinh trong 12 tháng qua, kể cả khi đã tập bài thường, vì 0.8 không hỏi triệu chứng. Dòng này thuộc màn tập; không đặt nó trên màn đi bộ. (chốt 2026-12-06, theo đề xuất kế hoạch màn; lần 5) (chờ người rà chuyên môn xác nhận)
  - Ra khỏi chế độ nhẹ: theo R17.23 (qua tuần 12, đã khám, và 8 buổi gần nhất không báo dấu hiệu sau sinh). Lúc onboarding, người đã qua tuần 12 và đã khám (sinh mổ: đã được bác sĩ cho tập) thì tập bài thường ngay; dòng dấu hiệu ở trên vẫn hiện tới hết 12 tháng.
- **R17.15** 0.9:
  - Câu hỏi: "Trong 12 tháng qua, chủ có bị chấn thương, hoặc có chỗ nào (xương, khớp, gân, cơ) đau khi vận động không?" (lần 5) (chờ người rà chuyên môn xác nhận)
  - Nút "Chỗ khác": cổ, khuỷu tay, hông, cổ chân, bàn chân, và vết mổ (chỉ hiện khi câu 6 là "Có"). 1.2a dùng chung danh sách này.
  - 0.9 không có "Ngực".
  - Đã khai mổ hoặc chấn thương mà chọn "Không đau chỗ nào" thì app hỏi lại một câu.
  - Vùng đã khai ở 0.9 không bị hỏi lại mỗi ngày. App chỉ hỏi khi vùng đó có báo đau trong 14 ngày gần nhất.
  
  [Q23, Q24]
- **R17.16** Từ 65 tuổi: [Q23]
  - Trả lời "Không" hết thì không sang 0.8a và không tự bật chế độ nhẹ.
  - Mặc định khác người trẻ: học kỹ thuật ít nhất 8 tuần và 12 buổi; 10–15 lần mỗi set; mức thử lấy cột thấp; mỗi buổi có một bài thăng bằng hoặc bài một chân có vịn; bảng vắng lâu lùi thêm một dòng.
  - 0.15 có một dòng, không chặn: "Chủ ngoài 65 rồi, Khăn cho mình bắt đầu chậm hơn một chút. Lâu rồi chủ chưa khám sức khoẻ thì nên khám một lần." Kèm nút nhỏ "Tập ở chế độ nhẹ". Mốc vẫn là từ 65 tuổi; "ngoài 65" chỉ là lời trên màn. (lần 5) (chờ người rà chuyên môn xác nhận)

### Chế độ nhẹ

- **R17.17** Ai vào chế độ nhẹ: [Q22]
  - nhóm vàng: mặc định;
  - nhóm đỏ sau khi xác nhận bác sĩ cho tập, nếu không còn lý do chỉ đi bộ nào khác (R17.10). Bệnh tim và câu 8 ở lại chế độ nhẹ tới khi xác nhận lần hai "bác sĩ cho tập bình thường";
  - mang bầu đã hỏi bác sĩ sản, hoặc được bác sĩ sản cho tập lại sau 6.1: suốt thai kỳ;
  - sinh thường đã qua tuần 6 và đã xác nhận khám hậu sản: tới ít nhất tuần 12 sau sinh;
  - sinh mổ đã được bác sĩ mổ cho tập: vào ngay, kể cả dưới 6 tuần, tới ít nhất tuần 12 sau sinh (R17.14);
  - mổ dưới 12 tuần đã được cho tập: tới hết tuần 12 sau mổ;
  - mổ tim, khớp, cột sống, dây chằng trong 3–12 tháng đã được cho tập: tới khi xác nhận "được tập bình thường" (R17.12);
  - người tự chọn ở 5.8 hoặc 0.15.
  
  Người từ 65 tuổi chỉ được gợi ý, không tự vào. (chờ người rà chuyên môn xác nhận các dòng mới của lần 5) [lần 5 (L-01): sinh thường, sinh mổ, mổ 3–12 tháng]
- **R17.18** Lời hứa: app gợi ý khoảng 3 buổi tạ mỗi tuần, cách ngày, ngày còn lại đi bộ. Đây là gợi ý, không phải trần. Chủ chọn nhiều hơn thì app hỏi lại một lần rồi theo ý chủ; lời hứa vẫn từ 1 tới 6 (R3.1). [Q22; người dùng chốt 2026-12-06]
- **R17.19** Cường độ: (chờ người rà chuyên môn xác nhận ngưỡng "còn ít nhất 4 lần", 10–15 lần, 2–3 phút, 45 phút) [Q22]
  - Mỗi set 10–15 lần.
  - Dừng khi còn làm được ít nhất 4 lần nữa. Không set nào tới kiệt sức.
  - Mỗi bài nhắc: "Thở ra lúc đẩy hoặc kéo. Không nín thở."
  - Số set: 2 tuần đầu 1–2 set, sau đó 2–3 set.
  - Nghỉ giữa set 2–3 phút, không có nút bỏ qua.
  - Phần tạ dài tối đa 45 phút (60 phút nếu tính cả khởi động và thả lỏng). Thời lượng chọn ở 0.7 dài hơn thì app tự cắt và nói rõ.
  - 5 phút đi chậm cuối buổi, bắt buộc với người khai huyết áp cao.
  - Tăng tạ chỉ khi 2 buổi liền mọi set chạm đỉnh số lần và chủ tự chấm "Nhẹ" hoặc "Vừa". Một nấc nặng hơn 10% thì thêm số lần trước.
  - Check-in "Sung" không làm tăng tạ hay thêm set.
- **R17.20** Bài: ưu tiên máy, cáp, tạ tay. Mục tiêu "Sức mạnh 3–6 lần" tạm khoá. (chờ người rà chuyên môn xác nhận danh sách bài bị loại) [Q22]

  Không có các bài:
  - tạ đòn đè lên người khi không có thanh chắn (đẩy ngực tạ đòn, squat gánh tạ);
  - đẩy tạ đòn qua đầu;
  - deadlift từ sàn;
  - bài nhảy;
  - bài gồng giữ lâu phải nín thở.

  Mục tiêu bị khoá: mỗi khi chế độ nhẹ bật lên (ở 0.8a, 0.15, 5.8 hay sau 6.1), hoặc chủ khai mang bầu, mà mục tiêu đang chọn bị khoá (R17.13, R17.20), app hiện tấm 0.8a khung G để chủ tự chọn lại trong các mục tiêu còn lại ("Mục tiêu này đang tạm khoá."). Mang bầu thì là khung GB, khoá cả Giảm mỡ và Sức mạnh ("Hai mục tiêu này đang tạm khoá."). Lời hứa trên 3 buổi thì sau đó là tấm 0.8a K (R17.18). Hết khoá thì app không tự đổi lại; chủ đổi ở 5.2. (chốt 2026-12-06, theo đề xuất kế hoạch màn; lần 5: 0.15, GB, lời tấm) (chờ người rà chuyên môn xác nhận lời tấm)
- **R17.21** Không ăn mừng kỷ lục về kg, không hiện sức nâng 1 lần ước tính. App chỉ khen số buổi, chuỗi tuần và số lần. [Q22]
- **R17.22** Chủ thấy chế độ nhẹ đang chạy:
  - nhãn nhỏ ở 1.1;
  - 1.3 ghi "Chế độ nhẹ: tạ nhẹ hơn, nghỉ lâu hơn, dừng sớm";
  - câu đích ở 1.4 là "dừng khi còn làm nổi 4 lần nữa".
  
  Hội không thấy nhãn chế độ nhẹ. [Q22]
- **R17.23** Ra khỏi chế độ nhẹ: [Q22; người dùng chốt 2026-12-06]
  - Bệnh tim, tiểu đường, bệnh thận, câu 8: chỉ ra khi chủ xác nhận "Tôi đã hỏi bác sĩ, được tập bình thường".
  - Huyết áp cao, bệnh lâu năm khác, thuốc đều, và người từng ở nhóm đỏ vì câu 3, 4 hoặc câu phụ (đã hỏi bác sĩ): ra khi xác nhận bác sĩ cho tập, hoặc khi đủ 12 tuần và 24 buổi không lần nào mở 6.1 và không báo triệu chứng. Khi đủ mốc, app hỏi một lần: "Chủ muốn sang bài thường không? Vẫn nên hỏi bác sĩ khi tiện." (chờ người rà chuyên môn xác nhận việc huyết áp cao tự ra sau 12 tuần)
  - Người sang chế độ nhẹ vì trả lời lại toàn Không lúc đang chỉ đi bộ do câu trả lời đỏ (R16.4, 0.8a RG): chỉ ra khi chủ xác nhận "Tôi đã hỏi bác sĩ, được tập bình thường". Không có lối 12 tuần và 24 buổi, 6.17 không tự hiện cho họ. (người dùng chốt 2026-12-10, soát Đợt 2 L-05)
  - Đã đủ mốc 12 tuần và 24 buổi mà chọn "Ở lại chế độ nhẹ" (6.17 C): sau đó ra bằng nút "Sang bài thường" ở 5.7 (khung EM), không cần khai đã hỏi bác sĩ. (2026-12-10, soát Đợt 2 L-03)
  - Mang bầu: không ra trong thai kỳ.
  - Sau sinh: ra khi qua tuần 12, đã khám và 8 buổi gần nhất không báo dấu hiệu sau sinh (R17.14). "Đã khám" là lần xác nhận khám hậu sản (sinh mổ: lời bác sĩ mổ cho tập) lúc vào chế độ nhẹ; không đòi khám thêm sau tuần 12. Khi đủ mốc, 6.17 D hỏi như 6.17 A. (người dùng chốt 2026-12-10, soát Đợt 2 L-02) (lần 5) (chờ người rà chuyên môn xác nhận)
  - Sau mổ dưới 12 tuần: ra khi qua mốc tuần 12 sau mổ, đã khám, và 8 buổi gần nhất không có triệu chứng. "Đã khám" là lời bác sĩ mổ cho tập lúc vào chế độ nhẹ. (chờ người rà chuyên môn xác nhận)
  - Dòng sau sinh và dòng mổ dưới 12 tuần đã qua mốc tuần 12: lời bác sĩ ("Tôi đã hỏi bác sĩ, được tập bình thường") cho ra ngay, qua 6.17 B (R17.25), không cần đủ 8 buổi. Điều kiện 8 buổi gần nhất chỉ áp khi chưa có bác sĩ nào cho tập bình thường. Trước mốc tuần 12 vẫn không có lối ra, kể cả bằng bác sĩ (dòng "giữ" dưới). (người dùng chốt 2026-12-10, L-48: tin bác sĩ) (chờ người rà chuyên môn xác nhận)
  - Mổ tim, khớp, cột sống, dây chằng trong 3–12 tháng: chỉ ra khi chủ xác nhận "được tập bình thường" (R17.12). (lần 5) (chờ người rà chuyên môn xác nhận)
  - Người có "giữ" (R17.7), kể cả nhóm vàng (R17.9), không có lối ra trước mốc của lý do giữ, kể cả bằng xác nhận bác sĩ. (lần 5, L-09) (chờ người rà chuyên môn xác nhận)
  - Người có nhiều lý do ở chế độ nhẹ thì ra khi đủ điều kiện ra của mọi lý do; điều kiện chặt hơn thắng, như R17.10. (mới, lần 5) (chờ người rà chuyên môn xác nhận)
- **R17.24** Tắt sớm (trước khi đủ điều kiện ở R17.23):
  - Người vào chế độ nhẹ do sàng lọc chỉ tắt sớm được bằng cách xác nhận đã hỏi bác sĩ. App hiện lại tấm 0.8a để xác nhận.
  - Mang bầu thì không tắt được. Người có "giữ" (R17.7: sau sinh hay mới mổ chưa qua tuần 12) cũng không tắt được trước mốc: 5.7 không có nút tắt hay lối sang bài thường cho họ. (lần 5, L-09) (chờ người rà chuyên môn xác nhận)
  - Người tự chọn chế độ nhẹ thì tắt lúc nào cũng được.
  
  [người dùng chốt 2026-12-06; mới: phần người tự chọn; lần 5: người có "giữ"]
- **R17.25** Mọi lần ra khỏi chế độ nhẹ đều qua 2 tuần chuyển tiếp: 8–12 lần mỗi set, tạ giữ nguyên, dừng khi còn làm nổi 3 lần nữa. Người đang tập bài thường mà xác nhận "được tập bình thường" thì ở lại bài thường, không qua 2 tuần này. [Q22; người dùng chốt 2026-12-06; chữ trên màn: soát Đợt 2]

### Đau (1.2a, 1.4b)

- **R17.26** Luật chung:
  - "Vùng đó" là mọi bài dùng tới vùng đau.
  - Đầu tấm 1.2a và 1.4b có dòng màu hổ phách: "Đau ngực, chóng mặt, khó thở, tim đập loạn? **Dừng ngay**".
  - Nút "Ngực" ở 1.2a và 1.4b sang thẳng 6.1, không qua bước chọn mức và kiểu đau.
  - Đau nhói, buốt, tê hoặc lan: dừng vùng đó, ở mọi mức.
  - Đau tăng dần sau mỗi set: xử lý ít nhất như mức 5–6, ở mọi mức. Tăng dần ở mức 7–8 hay 9–10 thì theo hàng của mức đó, vì hàng nghiêm hơn thắng. (lần 5, phán 5a) (chờ người rà chuyên môn xác nhận)
  
  [Q24, F6; người dùng chốt 2026-12-06; lần 5: "ít nhất"]
- **R17.27** Trước buổi (1.2a): (chờ người rà chuyên môn xác nhận mọi ngưỡng) [Q24; người dùng chốt thang 2026-12-06]

| Mức, kiểu | App làm gì |
|---|---|
| Ngực, mọi mức | Sang 6.1 (khung "trước buổi") |
| Nhói, buốt, tê, lan, mọi mức | Không tập vùng đó hôm nay, mời xem 6.2. Vùng khác tập được |
| 1–2, âm ỉ | Tập bình thường, ghi lại. Không kích hoạt luật hạ nấc |
| 3–4, âm ỉ | Tập, nhưng bài dùng vùng đó hạ một nấc, biên độ ngắn hơn, không tăng tạ hôm nay |
| 5–6, âm ỉ | Đổi sang bài cùng kiểu mà làm thử chỉ đau ở mức 0–2. Không có bài như vậy thì bỏ nhóm bài đó hôm nay. Lời ở 1.2a H: "Khăn đổi sang bài tương tự. Chủ làm thử, chỉ hơi ê (0–2) thì tập." (lần 5) |
| 7–8, mọi kiểu | Không tập vùng đó hôm nay, mời xem 6.2. Vùng khác tập được |
| 9–10, mọi kiểu | Hôm nay nghỉ tạ, và nên đi khám. Không tốn phép (R6.7). Có nút phụ "Đi bộ nhẹ, nếu đi không đau": app không đoán vùng nào cản, để chủ tự quyết (chốt 2026-12-06, theo đề xuất kế hoạch màn; lần 5: lời nút) |

- **R17.28** Giữa buổi (1.4b): (chờ người rà chuyên môn xác nhận mọi ngưỡng và mức giảm 20%) [Q24; người dùng chốt thang 2026-12-06]

| Mức, kiểu | Làm ngay | Phần còn lại của buổi |
|---|---|---|
| Ngực; chóng mặt, sắp ngất, khó thở quá mức, tim đập loạn | Sang 6.1 | Kết thúc buổi |
| Nghe "rắc", sưng nhanh, khớp lệch, không chịu được lực | 6.1, nhóm ba (khung N). Báo kèm mức 9–10 thì sang 6.1 NX: nút chính "Kết thúc buổi", hàng 9–10 nghiêm hơn thắng (lần 5, L-11) | Dừng vùng đó; đi khám sớm |
| Nhói, buốt, tê, lan | Dừng bài, không tập vùng đó nữa, mời xem 6.2 | Vùng khác tập được |
| 1–2, âm ỉ, không tăng | Ghi lại, tập tiếp | Bình thường |
| 3–4, âm ỉ | Giảm tạ khoảng 20% (làm tròn xuống nấc gần nhất), xuống chậm 3 giây, biên độ ngắn hơn. Không có lối từ chối giảm tạ; nút lùi vẫn để chủ sửa câu trả lời (lần 5, L-21). Sau một set mà vẫn 3–4 hoặc tăng lên: xử lý như 5–6 | Không tăng tạ bài đó |
| 5–6, hoặc đau tăng dần ở mức 1–6 | Dừng bài. Đổi sang bài cùng kiểu không đau; không có thì bỏ | Các bài sau dùng vùng đó hạ một nấc |
| 7–8, mọi kiểu (kể cả tăng dần) | Dừng bài, không tập vùng đó nữa hôm nay, mời xem 6.2 | Vùng khác tập được |
| 9–10, mọi kiểu (kể cả tăng dần) | Dừng bài; nút chính "Kết thúc buổi"; khuyên đi khám | Buổi tính theo R2.5–R2.7: dừng vì an toàn, có mảnh nếu đã xong ít nhất 1 bài |

- **R17.29** Sáng hôm sau: mọi lần báo đau đã áp một hàng của R17.31, lần mở app kế tiếp hỏi đúng một câu: "[Vùng] hôm qua giờ sao rồi?" (ví dụ "Gối trái hôm qua giờ sao rồi?"). Ba lựa chọn: Hết đau / Như cũ / Đau hơn. "Đã áp một hàng" là báo từ mức 3 trở lên, và cả báo mức 1–2 mà đau tăng dần hoặc nhói, tê, lan. Câu này là tấm 1.2c, tự hiện lúc mở app (R16.2), nhưng chỉ từ ngày hôm sau (theo giờ máy), để chữ "hôm qua" luôn đúng. Chủ chưa trả lời, vì bỏ qua hay vì tấm bị dời, thì 1.2 hỏi ở bước đầu của check-in. (chờ người rà chuyên môn xác nhận) [Q24; chốt 2026-12-06, theo đề xuất kế hoạch màn: chỗ hỏi; lần 4 (n3); lần 5 (L-07): lời, mức 1–2 tăng dần hay nhói, đọc theo hàng đã áp]

  Câu trả lời đọc theo hàng R17.31 đã áp hôm qua, không theo mức thô:
  - Hết đau, hoặc về mức thường ngày: đi tiếp theo hàng đó của R17.31.
  - Như cũ hoặc Đau hơn: bài gốc đang dùng (hàng 3–4) thì buổi kế tiếp vùng đó hạ thêm một nấc và bớt một set. Bài gốc đang được thay (hàng 5–6, đau tăng dần) hay đang khoá (hàng 7–10, nhói, tê, lan) thì giữ bài thay thế, không hạ thêm. "Đau hơn" có thêm lối "Khi nào nên đi khám?" (6.2).
- **R17.30** Vẫn đau sau 14 ngày tập dù đã chỉnh: khuyên đi khám (6.2), khoá bài nặng cho vùng đó. "Ngày tập" là ngày có check-in: bộ đếm 14 ngày chỉ chạy vào ngày có check-in, và dừng khi chủ không tập. Màn ghi "ngày tập", ví dụ "Gối vẫn đau qua 14 ngày tập", "đã theo dõi 3 ngày tập". (chờ người rà chuyên môn xác nhận mốc 14 ngày) [Q24, F14; lần 5: chữ "ngày tập"]
- **R17.31** Từ buổi sau: (chờ người rà chuyên môn xác nhận cách hạ tạ) [CLAUDE, Q24, F2]

| Báo đau hôm đó | Buổi sau bắt đầu ở | Về mức cũ khi | Tăng tạ lại khi |
|---|---|---|---|
| 1–2 | Mức cũ, luật không kích hoạt | — | Bình thường |
| 3–4 | Mức cũ trừ một nấc | 2 buổi liền có bài đó, không đau (không báo, hoặc chỉ 1–2 mà không tăng), mọi set chạm đỉnh số lần | Sau khi đã về mức cũ và qua thêm một buổi không đau |
| 5–6, hoặc đau tăng dần | Giữ bài thay thế. Sáng hôm sau trả lời "Hết đau" thì buổi kế thử lại bài gốc ở mức cũ trừ khoảng 20% (hai nấc) | Như dòng trên, mỗi lần lên một nấc | Như dòng trên |
| 7–10, hoặc nhói, tê, lan | Khoá bài gốc. Mở lại khi chủ chọn "Hết đau" ở 5.7 hoặc "Đã đi khám"; thử lại ở khoảng một nửa mức cũ, 2 set | Mỗi buổi không đau lên một nấc | Khi đã về mức cũ |

  Câu của 1.4b ở mức 3–4: "Giảm tạ còn 10 kg và xuống chậm 3 giây. Lần sau Khăn bắt đầu thấp hơn một nấc; hai buổi không đau thì thử lại mức cũ."
- **R17.32** Đau lại ở mức đã hạ: hạ thêm một nấc hoặc đổi bài, và không đếm tiếp "2 buổi". Buổi nào đang chịu luật đau thì không tính vào bộ đếm chững (R17.42). [Q24]

### Màn 6.1: dấu hiệu nguy hiểm

- **R17.33** Vào 6.1:
  - đau ngực, ở bất kỳ mức nào;
  - chóng mặt, sắp ngất, khó thở quá mức, tim đập loạn, ở bất kỳ mức nào;
  - mọi nút "Dừng ngay".
  
  Không mức đau nào dẫn tới "tập bình thường" cho các dấu hiệu này. [Q24; người dùng chốt 2026-12-06]
- **R17.34** Nội dung 6.1: (chờ người rà chuyên môn xác nhận câu chữ, mốc 10 phút và số 115, và mọi lời mới của lần 5) [Q24; người dùng chốt 2026-12-08 (L-04); lần 5]
  - **Nhóm gọi 115:** đau ngực bóp nghẹt, đau lan ra tay, cổ, hàm, kèm vã mồ hôi hoặc khó thở; khó thở nặng, không nói hết câu; ngất.
  - **Nhóm hai** (chóng mặt, sắp ngất, khó thở quá mức, tim đập loạn): "Dừng buổi hôm nay. Ngồi hoặc nằm nghỉ, có người ở cạnh. Kèm đau ngực, ngất, hoặc nghỉ khoảng 10 phút không đỡ: gọi 115. Đỡ rồi cũng nên đi khám trước khi tập lại."
  - **Nhóm ba** (nghe "rắc", sưng nhanh, khớp lệch): dừng vùng đó, đi khám sớm.
  - **Nhóm sản khoa**, chỉ cho người đang mang bầu (khung P): "Ra máu, rỉ nước ối, cơn gò đau đều: dừng và gọi bác sĩ sản." (R17.13) (lần 5, L-04)
  - Một dòng cho phụ nữ: "Mệt lạ, buồn nôn, khó thở bất thường cũng có thể là dấu hiệu tim."
  - Nút "Kết thúc buổi" vẫn lưu mọi thứ đã ghi (R2.6).
  - Mỗi nhóm có một nút riêng, và nút cho app biết chủ thuộc nhóm nào: (chốt 2026-12-06, theo đề xuất kế hoạch màn)
    - "Gọi 115" (nhóm gọi 115) và "Kết thúc buổi" (nhóm hai): kích hoạt R17.35;
    - "Chỉ dừng chỗ đang đau" (nhóm ba): chủ chỉ chỗ đau rồi sang khung N; chỉ dừng vùng đó, không kích hoạt R17.35. Buổi dừng sau đó vẫn là dừng vì an toàn (R2.6) (lần 5: tên nút);
    - "Kết thúc buổi" của nhóm sản khoa: buổi kết thúc qua 6.1, có mảnh (R2.6), không kích hoạt R17.35; sau đó theo R17.13 (lần 5, L-04);
    - "Không có dấu hiệu nào, quay lại": không kích hoạt gì. Nút này không có khi vào từ "Ngực" (xem dưới).
  - Khung N (nhóm ba, giữa buổi): nút chính "Tập tiếp, bỏ bài dùng [vùng]" (ví dụ "Tập tiếp, bỏ bài dùng gối": mọi bài dùng vùng đó rời khỏi buổi), nút phụ "Kết thúc buổi". Vào từ "Nghe rắc" kèm mức 9–10 thì là khung NX: nút chính "Kết thúc buổi", nút phụ "Tập tiếp, bỏ bài dùng gối" (R17.28). Không khung nào của nhóm ba chuyển sang chỉ đi bộ. (lần 5, L-11)
  - Khung "trước buổi" (mở từ 1.2a) không có buổi để kết thúc. Nút của nhóm hai ở khung này là "Hôm nay không tập tạ", và cũng kích hoạt R17.35. (lần 4, N2) Nhóm ba ở khung này sang khung NC: nút chính "Vào tập, bỏ bài dùng gối" (1.3), nút phụ "Hôm nay nghỉ" (về 1.1); không kích hoạt R17.35, không chỉ đi bộ. (lần 5, L-19)
  - Với người mang bầu (khung P): nút "Kết thúc buổi" của nhóm sản khoa và của nhóm chóng mặt cùng một kiểu (nút phụ hai dòng, dòng "Tính 1 buổi · có 1 mảnh" nằm trong nút); chỉ "Gọi 115" nổi. Màu không được lái việc chọn nhóm. Cột dài hơn một màn thì cắt gọn trên một khối trọn vẹn; vệt mờ ở đáy chỉ phủ chữ, không phủ nút. (lần 5, vòng sửa 3)
  - Vào 6.1 từ nút "Ngực" ở 1.2a hoặc 1.4b thì coi như nhóm gọi 115. (chốt 2026-12-06, theo đề xuất kế hoạch màn) Khi đó: (lần 4, N2)
    - "Không có dấu hiệu nào, quay lại" được thay bằng "Tôi bấm nhầm". Bấm vào thì app hỏi lại một câu: "Chủ không đau ngực, chỉ bấm nhầm thôi?" Nút chính "Tôi có đau ngực" (về lại màn 6.1), nút phụ "Đúng, tôi bấm nhầm" (quay về màn trước, không kích hoạt gì) (lần 5, L-08);
    - mọi lối ra khác, kể cả đóng app ở màn này mà không chọn gì, đều kích hoạt R17.35. Đau ngực không bao giờ lặng lẽ tập tiếp.
- **R17.35** Sau một lần vào 6.1 vì đau ngực, chóng mặt, khó thở quá mức, tim đập loạn hoặc ngất:
  - Lần mở app sau, kể cả khi chủ chọn "Ổn rồi", app vẫn nói "Chủ nên đi khám trước khi tập tạ lại". Màn đó là 6.1 E; mở từ 1.2a (chưa có buổi) thì là khung EA; người mang bầu thì là khung PX (R17.13).
  - Chủ chỉ đi bộ nhẹ (R17.10), tới khi chọn "Bác sĩ cho tập" hoặc "Cho tập bình thường" ở dưới. Trong lúc này không có "Học động tác không tạ", kể cả khi chủ cũng có câu trả lời đỏ (R17.8; người dùng chốt 2026-12-15). Chữ chờ: "chờ đi khám". Người có "giữ" (R17.7) và người mang bầu không bao giờ thấy "Cho tập bình thường" (lần 5) (chờ người rà chuyên môn xác nhận). Hội thấy nhãn "Nghỉ ốm" (R8.17, R17.10).
  - "Đã đi khám" ở 6.1 (khung H) có ba lựa chọn: (chốt 2026-12-06, theo đề xuất kế hoạch màn)
    - "Bác sĩ cho tập": vào chế độ nhẹ (R17.8), ra theo dòng thứ hai của R17.23 (cùng nhóm dấu hiệu với câu 3, 4 của 0.8);
    - "Cho tập bình thường": ra ngay, qua 2 tuần chuyển tiếp (R17.25);
    - "Dặn nghỉ thêm": không qua 6.3. App hiện một tấm xác nhận ngắn (khung S): "Khăn giữ chuỗi cho chủ, không tốn phép." Chủ vẫn chỉ đi bộ nhẹ, chữ chờ là "nghỉ thêm theo lời bác sĩ" (R17.8), nên các tuần tới đó tính theo R17.10: không tốn phép, không chọn tuần, không xét lại hạn R6.3, hội thấy "Nghỉ ốm". Tuần vào không còn kịp thì tấm là khung SL: "Từ Thứ Hai, Khăn giữ chuỗi cho chủ, không tốn phép." Sau đó, câu hỏi hằng tuần ở 1.1 là "Bác sĩ cho tập lại chưa?" (khung HS); "Rồi" sang 6.1 H để chọn một trong hai lựa chọn trên. Chủ cũng báo được bất cứ lúc nào bằng nút trong thẻ đi bộ (R17.10). (mới: không tốn phép, để người nghe lời bác sĩ không thiệt hơn người chưa đi khám; lần 4: tấm xác nhận thay cho 6.3; lần 5 (L-20): câu hỏi hằng tuần)
  - Người có "giữ" (sau sinh hay mới mổ chưa qua tuần 12) thấy khung HH thay cho H: chỉ hai lựa chọn, "Bác sĩ cho tập" (dòng phụ ghi thẳng: chế độ nhẹ tới ít nhất tuần 12 sau sinh; người mới mổ: tới hết tuần 12 sau mổ) và "Dặn nghỉ thêm". Không có "Cho tập bình thường", vì chủ chưa ra khỏi chế độ nhẹ được trước mốc (R17.23). (lần 5, L-04 vòng 2, M-09) (chờ người rà chuyên môn xác nhận)
  - Người mang bầu không đi qua H: đường của chị là 6.1 PE hoặc PX rồi PH (hai lựa chọn "Bác sĩ (sản) cho tập lại", "Dặn nghỉ thêm"), theo R17.13. (lần 5) (chờ người rà chuyên môn xác nhận)
  
  [Q24; người dùng chốt 2026-12-06; mới: bỏ ngoại lệ "chóng mặt nhẹ có lý do rõ" của research/02, vì người dùng chốt "đi khám trước khi tập lại" cho cả chóng mặt; người dùng chốt 2026-12-08 (L-04); lần 5]

### Mức tạ mở đầu, học kỹ thuật, chững

- **R17.36** Mức thử là set đầu tiên của mỗi bài, ở lần đầu gặp bài đó. Giới tính và cân nặng chỉ dùng để chọn cột; thiếu thông tin thì lấy cột thấp. (chờ người rà chuyên môn xác nhận mức thử, nhất là 2 kg và 4 kg, và việc không cho cột thấp dùng tạ đòn) [Q25]

| Dụng cụ | Cột thấp: Nữ, "Không muốn nói", bỏ trống cân, dưới 50 kg, từ 65 tuổi, chế độ nhẹ | Cột cao: Nam từ 50 kg |
|---|---|---|
| Tạ tay, bài thân trên | 2 kg mỗi tay (hoặc cặp nhẹ nhất phòng có) | 4 kg mỗi tay |
| Tạ tay, bài chân và hông (ôm một quả) | 4–5 kg | 8 kg |
| Máy, cáp | Nấc thấp nhất | Nấc thứ hai |
| Tạ đòn | 4 tuần đầu không dùng, đổi sang bản tạ tay hoặc máy | Chỉ thanh trống, và chỉ khi thanh từ 15 kg trở xuống hoặc có thanh chắn an toàn |
| Trọng lượng cơ thể | Bản dễ nhất | Bản dễ nhất |

- **R17.37** Hai lần tập đầu của một bài là buổi dò mức. [Q25]
  - Mỗi set làm 10 lần, rồi app hỏi một câu ba lựa chọn:
    - "Nhẹ: còn làm được 5 lần nữa trở lên": set sau lên một nấc;
    - "Vừa: còn 2–4 lần": giữ nguyên;
    - "Nặng: còn 0–1 lần, hoặc động tác bị xấu đi": set sau xuống một nấc.
  - Mỗi bài lên tối đa 2 nấc trong một buổi, và tập tối đa 2 set.
  - Hai lần dò này không để set nào rơi vào "Nặng".
- **R17.38** Từ lần tập thứ ba của bài đó, theo `01-programming.md` (còn 2–3 lần, tăng tạ theo double progression khi mọi set chạm đỉnh khoảng số lần). Khoảng số lần theo `01-programming.md` bảng 2.2: trong giai đoạn học kỹ thuật (R17.41) mọi bài 8–12; sau đó bài chính của Tăng cơ và Giảm mỡ 6–10, của Khoẻ tổng quát 8–12; bài phụ của Tăng cơ 10–20 (bảng 5.2 ghi 12–15, nằm trong khoảng này), của Giảm mỡ và Khoẻ tổng quát 10–15. Sức mạnh (người mới): bài chính 5–8, bài phụ 8–12, như 5.2 và 6.8 D đang hiện; mức 3–6 vẫn khoá theo R17.20. "Bài chính" là ba bài đầu của buổi (ô 3 set); gập hông ở buổi A (2 set, "HINGE nhẹ" theo `01-programming.md` mục 3.4) bản mẫu đang giữ 8–12; chưa màn nào hiện ô này sau 9/11, xếp vào dòng nào sẽ chốt khi gộp dữ liệu mẫu (F16/K1). Chế độ nhẹ theo R17.19 (10–15), 2 tuần chuyển tiếp theo R17.25 (8–12). (2026-12-15, soát Đợt 2: trước đây ghi 8–12 cho mọi bài) Mức cuối của lần dò là mốc gốc của bài (R11.1); kỷ lục chỉ tính từ lần tập thứ ba. [Q25, Q19]
- **R17.39** Người chọn "Đã tập": [Q25]
  - 0.6 hỏi thêm "Lần gần nhất chủ tập đều là khi nào?". Câu trả lời chọn dòng của bảng R17.44 (tính như số ngày trễ):
    - Nghỉ dưới 8 tuần: lần đầu gặp mỗi bài chính, app hỏi "Gần đây chủ làm bài này mấy kg, mấy lần?". Bắt đầu ở mức chủ khai trừ một nấc; buổi đầu dừng khi còn 3 lần.
    - Nghỉ từ 8 tuần tới 180 ngày: mức chủ khai đi qua dòng tương ứng của R17.44 (ví dụ nghỉ 5 tháng thì một nửa mức khai, 2 set).
    - Nghỉ từ 180 ngày tới 2 năm **(cấu hình)**: theo dòng "trên 180 ngày": không dùng mức khai, dò mức lại (R17.36–R17.37), học kỹ thuật rút gọn 4 buổi.
    - Nghỉ hơn 2 năm: coi là người mới, chạy đủ giai đoạn học kỹ thuật (R17.41).
    
    (chốt 2026-12-06, theo đề xuất kế hoạch màn: mốc 2 năm) (chờ người rà chuyên môn xác nhận mốc 2 năm, D16)
  - Chủ không nhớ mức của một bài thì bài đó chạy quy trình dò mức (R17.36–R17.37). Cột chọn theo R17.36 như mọi người, không mặc định cột cao. [lần 4 (V8)]
- **R17.40** Mỗi lần gặp một bài mới về sau (do đổi bài hay đổi phòng), riêng bài đó lại qua R17.36–R17.37 trong 2 lần tập đầu. [Q25]
- **R17.41** Giai đoạn học kỹ thuật: (chờ người rà chuyên môn xác nhận) [Q25]
  - Xong khi đủ cả hai: 4 tuần có tập VÀ 8 buổi tạ. Tuần nghỉ có phép và tuần 0 buổi không được đếm.
  - Chưa đủ thì tự kéo dài, và 6.8 không ăn mừng. Sau 8 tuần lịch mà vẫn chưa đủ 8 buổi: giữ luật học kỹ thuật tới buổi thứ 8, không khen "đã quen động tác".
  - Từ 65 tuổi và người ở chế độ nhẹ: tối thiểu 8 tuần và 12 buổi.
  - 6.8 vẫn có nút "Học kỹ thuật thêm 2 tuần".
  - Đổi trình độ giữa chừng: sang "Đã tập" thì app hỏi lại câu "Lần gần nhất chủ tập đều là khi nào?" của 0.6 và đi theo R17.39 (nghỉ hơn 2 năm thì vẫn ở lại giai đoạn này); sang "Mới tập" thì đếm lại từ đầu. [lần 4 (n8)]
  - "Đã xong R17.41" gồm người đã đủ điều kiện ở dòng đầu, và người "Đã tập" nghỉ chưa quá 2 năm (R17.39), vì họ không qua giai đoạn này. Ai chưa xong mà vắng trên 180 ngày thì đếm lại giai đoạn này từ đầu (R17.44).
- **R17.42** Chững: (chờ người rà chuyên môn xác nhận) [Q24]
  - Định nghĩa: ít nhất 4 lần tập tính được liên tiếp mà không tăng tạ và không tăng tổng số lần, VÀ các lần đó trải qua ít nhất 3 tuần có tập.
  - Một lần tập được tính khi là buổi bình thường. Không tính: buổi vùng đỏ, buổi rút gọn, tuần giảm tải, buổi đang chịu luật đau, buổi đầu sau khi trễ từ 11 ngày trở lên, giai đoạn lên dần (R17.46), và chế độ nhẹ.
  - Đếm theo lần tập bài đó, không theo tuần lịch, nên tuần ốm hay tuần nghỉ không bị tính là chững.
  - Mục tiêu "Giảm mỡ": giữ được tạ là đạt, không gọi là chững.
- **R17.43** Khi chững: giữ tạ thêm 2 buổi, rồi đổi số set hoặc số lần, theo `01-programming.md` mục 5.3 (chờ người rà chuyên môn xác nhận). [CLAUDE]

### Quay lại sau khi vắng

- **R17.44** Bảng vắng lâu. Số ngày trễ tính theo `01-programming.md` mục 5.5. Đây là bảng duy nhất; 6.4 dùng đúng các con số này. (chờ người rà chuyên môn xác nhận các phần trăm) [Q25, F54]

| Trễ lịch | Tạ | Số set | Ghi chú |
|---|---|---|---|
| 0–3 ngày | Như thuật toán | 100% | — |
| 4–10 ngày | Giữ mức buổi trước | 100% | — |
| 11–21 ngày | −10% | 100%; buổi đầu dừng sớm hơn 1 lần | — |
| 22–56 ngày | −25% (làm tròn xuống nấc) | 2/3 số set trong tuần đầu | — |
| 57–180 ngày | Một nửa mức cũ | 2 set mỗi bài; dừng khi còn 4–5 lần | Lên dần trong 2–4 tuần |
| Trên 180 ngày | Coi như người mới: dò mức lại (R17.36–R17.37). Người đã xong R17.41: học kỹ thuật rút gọn còn 4 buổi. Người chưa xong: đếm lại R17.41 từ đầu | 2 set | Mốc "hơn 2 năm thì học kỹ thuật đủ" chỉ áp cho câu hỏi ở 0.6 (R17.39) (chờ người rà chuyên môn xác nhận, D16). Lần 4: điều kiện "đã xong R17.41" (n11) |

- **R17.45** Từ 65 tuổi thì lùi thêm một dòng của bảng R17.44. Vắng vì ốm, chấn thương hoặc mổ thì lần đầu quay lại, 6.4 hỏi hai câu: "Chỗ đau giờ sao rồi?" (dẫn sang 5.7) và "Từ lần trước tới giờ sức khoẻ chủ có gì thay đổi không?". Có thay đổi thì làm lại 0.8. [Q25]
- **R17.46** Trong giai đoạn lên dần sau khi vắng: không có kỷ lục, không đếm chững. Màn nhắc "nghỉ ngắn không làm mất thành quả". [Q25]

## 18. Các quyết định D1–D17

| Mã | Đã chốt | Luật |
|---|---|---|
| D1 | Vào hội bằng mã (đăng nhập ẩn danh); nối Google là tuỳ chọn trong mục Tôi | R8.1, R13.7, R13.8 |
| D2 | Đồ render theo lớp; mỗi bạn đồng hành 6 màu cố định | R4.16 |
| D3 | Đồ bỏ quên, bản đầu 12 món; mốc chuỗi 4/12/26 tuần | R4.11–R4.12, R5.4 |
| D4 | Bóng trong gương: mỗi bài một chuỗi, 90 chuỗi, nhưng CHƯA làm, chỉ bắt đầu khi người dùng bảo | — |
| D5 | Tiến độ nằm trong tab Tôi; 4.1 mở từ 5.1 | — |
| D6 | Cho đổi bạn đồng hành, có xác nhận | R4.17 |
| D7 | Bản đầu không chia sẻ phòng tập: ai cũng tự nhập phòng; 2.8 để sau; giữ thứ tự 0.10 → 0.14 | — |
| D8 | Mỗi người một hội; dữ liệu để hội là danh sách | R8.2 |
| D9 | Đi bộ không tính | R2.12 |
| D10 | Bài đăng có lời tự viết và bình luận; 2.2 vào bản đầu | R10.2–R10.5 |
| D11 | App tự đặt mục tiêu thử thách theo tổng lời hứa | R9.3 |
| D12 | Chuỗi hội đạt khi mọi người được tính đều đạt | R9.1, R9.8 |
| D13 | Hỏi cả nhóm có ai kiêng chuyện hồn vía không, trước khi chốt chữ onboarding; một người thấy gở là đổi tên gọi. Đang chờ người dùng hỏi nhóm. Trong app không dùng chữ "vía" | — |
| D14 | Thiết kế xong hết rồi mới code, kể cả rules engine | — |
| D15 | Các con số tạm nằm trong file cấu hình, chỉnh sau vòng thử 4 tuần. Bản D15 ở 08 mục 8 còn nhắc món "Tái xuất" và mốc 10/25/50 tuần cộng dồn: cả hai đã bỏ (R5.6) | mục 19 |
| D16 | Vợ người dùng rà phần đau và câu hỏi sức khoẻ; đối chiếu nguồn ưu tiên các bài hồ sơ phòng của nhóm dùng tới | R17.6 |
| D17 | Bản đầu chưa có thông báo đẩy; mọi chỗ "nhắc" chỉ hiện trong app khi mở | R6.11, R16.9 |

Hai quyết định chung cũng giữ nguyên: không chia sẻ ra ngoài (R10.1, R15.4), và đồ phải mặc thật lên avatar (R4.16).

## 19. Bảng số cấu hình (D15)

Mọi số dưới đây nằm trong file cấu hình và được chỉnh sau vòng thử 4 tuần.

| Số | Giá trị | Luật |
|---|---|---|
| Sai số đồng hồ trước khi coi là lùi giờ | 10 phút | R1.5 |
| Buổi tự kết thúc sau khi không ghi set | 3 tiếng | R2.8 |
| Nháp còn tập tiếp được | 3 tiếng | R2.9 |
| Giữ nháp để xem hoặc bỏ | 7 ngày | R2.9 |
| Nhả khoá giữ màn hình sáng | 20–30 phút (chọn một số) | R2.11 |
| Mốc chuỗi liền | 4 / 12 / 26 tuần | R5.4 |
| Phép lúc bắt đầu | 1 | R6.1 |
| Số tuần đạt để thêm 1 phép | 4 | R6.1 |
| Phép tối đa | 2 | R6.1 |
| "Hôm nay" còn đếm cho hạn "còn kịp" nếu trước | 21:00 | R6.3 |
| Số người tối đa của hội | 10 | R8.3 |
| Tên chủ dài tối đa | 16 ký tự | R8.4 |
| Tên hội dài tối đa | 16 ký tự | R8.4 |
| Thành Đang vắng sau | 2 tuần | R8.7 |
| Tự rời hội sau | 8 tuần vắng | R8.9 |
| Gỡ bản cũ "Đã có bản mới": bản mới vào hội trong | 2 tuần | R8.11 |
| Vào lại hội cũ không có tuần làm quen | trong 8 tuần | R8.12 |
| Vào lại cùng một hội cũ | tối đa 1 lần mỗi 8 tuần | R8.12 |
| Người lập hội vắng thì chuyển quyền | 3 tuần | R8.15 |
| Mục tiêu thử thách | 80% tổng lời hứa, làm tròn xuống, tối thiểu 1 | R9.3 |
| Số người được tính tối thiểu để có thử thách và chuỗi hội | 2 | R9.7 |
| Huy hiệu số buổi giữ lời | 10 / 50 / 100 | R11.6 |
| Huy hiệu tuần giữ lời | 10 | R11.6 |
| Lấy lại buổi đã xoá | 30 ngày | R12.3 |
| Nhắc sao lưu | 2 tuần hoặc 1 tháng; lần đầu sau buổi thứ 3; "Để sau" 3 ngày | R13.9 |
| Kiểm số nhập | lệch 2 lần; 0,25–50 kg; 2 nấc; 10% | R16.6 |

**Sức khoẻ (mục 17).** Hầu hết các số dưới đây còn chờ người rà chuyên môn xác nhận (D16).

| Số | Giá trị | Luật |
|---|---|---|
| Ngưỡng huyết áp ở câu phụ | 160/90 | R17.6 |
| Hỏi lại sàng lọc | sau 12 tháng; "Để sau" thì hỏi lại sau 3 ngày | R17.11 |
| Mổ | dưới 12 tuần (app đếm từ số tuần chủ nhập); nhóm mổ đặc biệt trong 12 tháng | R17.12 |
| Mang bầu: bỏ bài nằm ngửa | từ tuần 13 | R17.13 |
| Sau sinh | sinh thường chỉ đi bộ dưới 6 tuần (app đếm từ số tuần chủ nhập); chế độ nhẹ tới ít nhất 12 tuần; bụng hở sau 8 tuần thì đi khám; dòng dấu hiệu sau sinh hiện tới 12 tháng sau sinh | R17.14 |
| Mốc tuổi có mặc định riêng | 65 | R17.16 |
| Tuần "chỉ đi bộ" phải trả lời câu hỏi hằng tuần | từ tuần liền thứ 3; sau sinh thường: thẻ hiện từ ngày qua mốc 6 tuần, phải trả lời từ Thứ Hai sau mốc (tuần chứa mốc vẫn được che) | R17.10, R17.14 |
| Chế độ nhẹ: gợi ý lời hứa | khoảng 3 buổi tạ/tuần (không phải trần) | R17.18 |
| Chế độ nhẹ: số lần, số lần dư | 10–15 lần; còn ít nhất 4 lần | R17.19 |
| Chế độ nhẹ: set, nghỉ, thời lượng | 1–2 set trong 2 tuần đầu rồi 2–3; nghỉ 2–3 phút; tạ tối đa 45 phút (60 cả buổi); thả lỏng 5 phút | R17.19 |
| Chế độ nhẹ: tăng tạ | 2 buổi liền chạm đỉnh; nấc quá 10% thì thêm lần trước | R17.19 |
| Ra khỏi chế độ nhẹ | 12 tuần và 24 buổi; sau sinh, sau mổ: tuần 12 và 8 buổi gần nhất | R17.23 |
| Chuyển tiếp khi ra | 2 tuần; 8–12 lần; còn 3 lần | R17.25 |
| Thang đau | 1–2 / 3–4 / 5–6 / 7–8 / 9–10 | R17.27–R17.28 |
| Giảm tạ trong buổi khi đau 3–4 | khoảng 20%; xuống chậm 3 giây | R17.28 |
| Hỏi lại sau khi đau | từ mức 3 (và mức 1–2 khi tăng dần hay nhói, tê, lan); từ ngày hôm sau | R17.29 |
| Khuyên đi khám khi đau kéo dài | 14 ngày tập (ngày có check-in) | R17.30 |
| Hạ tạ lần sau | 3–4: một nấc; 5–6: khoảng 20%; 7–10: một nửa, 2 set; 2 buổi không đau | R17.31 |
| Nghỉ ở 6.1 trước khi gọi 115 | khoảng 10 phút | R17.34 |
| Mức thử | 2 / 4 kg tay; 4–5 / 8 kg chân và hông; nấc máy thấp nhất / thứ hai; mốc 50 kg; thanh trống ≤15 kg; cột thấp không dùng tạ đòn 4 tuần đầu | R17.36 |
| Dò mức | 2 lần tập đầu; 10 lần mỗi set; Nhẹ ≥5, Vừa 2–4, Nặng 0–1 lần dư; tối đa 2 nấc, 2 set | R17.37 |
| Người "Đã tập" | trừ một nấc; buổi đầu còn 3 lần; nghỉ 8 tuần tới 180 ngày thì mức khai qua bảng vắng; 180 ngày tới 2 năm thì dò lại, học kỹ thuật 4 buổi; hơn 2 năm thì là người mới (mốc 2 năm chờ D16) | R17.39 |
| Học kỹ thuật | 4 tuần có tập VÀ 8 buổi; từ 65 tuổi và chế độ nhẹ: 8 tuần và 12 buổi; thêm 2 tuần | R17.41 |
| Chững | ít nhất 4 lần tập tính được VÀ 3 tuần có tập; buổi bị loại khi trễ từ 11 ngày; giữ thêm 2 buổi | R17.42–R17.43 |
| Bảng vắng lâu | 0–3 / 4–10 / 11–21 (−10%) / 22–56 (−25%, 2/3 set) / 57–180 (một nửa, 2 set, còn 4–5 lần, 2–4 tuần) / trên 180 ngày (dò lại; học kỹ thuật 4 buổi nếu đã xong R17.41, chưa xong thì đếm lại từ đầu) | R17.44 |

## 20. Chỗ các quyết định để hở, tài liệu này đã chọn

Những luật ghi `[mới]` ở trên. Người dùng xem lại; muốn khác thì sửa ở đây và ghi lại.

| Luật | Chọn gì | Vì sao |
|---|---|---|
| R1.5 | So giờ máy với mốc lớn nhất từng thấy (cả lần mở app), theo UTC | Chỉ so với buổi mới nhất thì người nghỉ vài ngày vẫn lùi giờ được. Dùng UTC để người đổi múi giờ khi đi xa không bị chặn nhầm |
| R1.6 | Hội chốt tuần theo múi giờ của hội | Q16 không nói 00:00 của ai |
| R2.7 | Dừng vì an toàn khi chưa xong bài nào vẫn là nháp | Nếu tính, người ta có thể "báo đau" ngay đầu buổi mỗi ngày để có buổi và mảnh |
| R2.10 | Buổi gộp đi hết bài thì có mảnh; một buổi tối đa 1 mảnh | Q6 cho tập tiếp nhưng không nói chuyện mảnh |
| R4.14 | Cách bày món của đợt 2 để mở | Chưa có đợt 2 |
| R4.15 | Khi tủ đồ ẩn, app tự chọn món kế tiếp | Q15 nói "bật lại là thấy đủ"; nếu không tự chọn thì mảnh dồn lại mà món không thành |
| R5.5 | Sau mốc 26 không hiện "Mốc tiếp theo" | Hết mốc |
| R6.3 | Hạn "còn kịp" áp cho cả Nghỉ ốm | Nếu không, bấm "Đang ốm" tối Chủ nhật là cứu được chuỗi hội, đúng chỗ lách Q3 muốn chặn |
| R6.6 | Chuỗi riêng bằng 0 thì không tự dùng phép | Phép tự dùng chỉ để giữ chuỗi; chuỗi 0 thì dùng là mất phép oan |
| R6.9 | Tuần Nghỉ ốm đủ N buổi thì vẫn là tuần đạt (phần "không có mảnh, kể cả buổi có tập" người dùng đã xác nhận 2026-12-06) | Q2 chỉ nói giữ chuỗi; người đã tập đủ thì không nên mất tuần đạt |
| R9.2 | Luật "đủ N thì quay lại danh sách hội" áp cho cả Nghỉ ốm, không chỉ nghỉ có phép | Cùng một chỗ lách; người đã đủ N thì không làm đứt chuỗi hội, chỉ trả lại lời hứa vào mục tiêu |
| R17.10 | Mọi tuần "chỉ đi bộ" theo lời app được xử lý như Nghỉ ốm, có hạn "còn kịp" lúc vào; tuần ra được che tới hết Chủ nhật, buổi sau lúc ra có mảnh | Nếu không, người làm đúng lời app mất chuỗi và kéo đứt chuỗi hội. Hạn "còn kịp" để không ai bấm "Dừng ngay" tối Chủ nhật để cứu chuỗi. "Không có mảnh" của Q2 là cho người tự khai ốm; người vừa được cho tập thì tập như thường |
| R17.24 | Người tự chọn chế độ nhẹ tắt lúc nào cũng được | Luật "chỉ tắt sớm khi đã hỏi bác sĩ" dành cho người vào do sàng lọc; bắt người tự chọn đi hỏi bác sĩ thì vô lý |
| R17.35 | Sau 6.1 vì chóng mặt cũng phải đi khám trước khi tập lại; bỏ ngoại lệ "chóng mặt nhẹ có lý do rõ thì tập nhẹ 2 buổi" của research/02 | Người dùng chốt "đi khám trước khi tập lại" cho cả chóng mặt |
| R6.7, R6.8, R17.35 | "Dặn nghỉ thêm" sau 6.1 không tốn phép; thay vì mở 6.3 (như L9), app hiện một tấm xác nhận ngắn, các tuần tới đó tính theo R17.10 | Nếu tốn phép thì người đã đi khám và được dặn nghỉ lại thiệt hơn người chưa đi khám. Đi qua 6.3 thì 6.3 xét lại hạn R6.3 và hỏi chọn tuần, đá R17.10 (RULES-CHECK, lựa chọn a) |
| R17.10 | Tuần chờ bác sĩ mà không còn kịp thì không có nhãn "Nghỉ ốm", người đó vẫn được tính | Cho khớp hạn ở R6.3: nhãn chỉ đi cùng tuần thật sự được miễn |
| R6.10 | Mỗi tuần ốm phải khai lại | Q2 không giới hạn số tuần; khai lại mỗi tuần để app biết còn ốm |
| R7.4, R8.12, R9.1 | Vào lại hội cũ trong 8 tuần thì coi như chưa từng rời, kể từ Thứ Hai của tuần vào lại: được tính vào chuỗi hội, lời hứa trả lại vào mục tiêu | Nếu không, cứ rời tối Chủ nhật rồi vào lại sáng Thứ Hai là tuần nào cũng được miễn hội và kéo mục tiêu xuống. Chỗ còn hở: rời hẳn khỏi hội cả một tuần thì tuần đó không bị tính, vì lúc đó người ấy không phải thành viên. Lần 4 (V2): sau một lần vào lại, 8 tuần không vào lại được nữa, nên không ai đứng ngoài những tuần hụt rồi chỉ vào lại tuần đã đủ |
| R8.8 | Tuần quay lại sau Đang vắng thì chưa tính cho hội | Như người vào giữa tuần; mục tiêu không tăng giữa tuần |
| R8.11 | Bị gỡ hay xoá dữ liệu giữa tuần cũng tính tới hết tuần | Nếu không, người lập hội gỡ người đang thiếu tối Chủ nhật là cứu được chuỗi |
| R8.14 | Người bị gỡ được báo; vào lại được bằng mã còn dùng | Q4 không nói |
| R12.5 | Lấy lại buổi chỉ trả đúng số mảnh đã bớt | Nếu không, thanh đang 0 thì xoá rồi lấy lại buổi cũ là sinh mảnh |
| R13.2 | Nội dung sổ tóm tắt; lưu kết quả từng tuần | Q5 chỉ nêu ví dụ. Lưu kết quả từng tuần thì Q5 (giữ nguyên tuần cũ) và Q15 (xoá buổi thì tính lại) không đá nhau |
| R6.3 | "Hôm nay" chỉ còn đếm cho hạn "còn kịp" nếu trước 21:00 | Chặn kiểu xin nghỉ hay khai ốm lúc 23:59 Chủ nhật khi chỉ còn thiếu 1 buổi (RULES-CHECK n9). Muốn bỏ thì đặt mốc này là 24:00 |
| R8.17 | Một người một nhãn; lấy nhãn nói ít nhất | Người mới vào hội mà đang chờ bác sĩ thì hiện "Tuần làm quen", không lộ chuyện sức khoẻ |
| R17.13 | "Tôi không còn mang bầu" đi qua sàng lọc lại; bên thận trọng hơn thắng: ra đỏ thì chỉ đi bộ, ra vàng hoặc xanh thì ở chế độ nhẹ, ra bằng xác nhận bác sĩ (lần 5, L24) | Không có đường nào đúng cho người mất thai; lời và đường đi để D16 soạn |
| R17.8 | Xong onboarding đúng Thứ Hai thì câu báo nhãn là "Trong lúc chờ, trong hội chủ có nhãn Nghỉ ốm…", không phải "Từ tuần sau…" (lần 5) | Tuần đầu khi đó là tuần thường (R7.2), nhãn "Nghỉ ốm" có ngay tuần này; câu "Từ tuần sau" sẽ sai |
| R17.10 | Tuần chưa có câu hỏi hằng tuần (hai tuần chỉ đi bộ đầu, sinh thường dưới 6 tuần) được che mà không cần trả lời (lần 5) | Đọc theo chữ cũ "chỉ được che khi đã trả lời", người sinh thường ở tuần 3–5 sẽ mất che dù không có câu nào để trả lời |
| R17.23 | Người có nhiều lý do ở chế độ nhẹ thì ra khi đủ điều kiện ra của mọi lý do (lần 5) | Cùng ý "điều kiện chặt hơn thắng" (N-01, L24). Nếu không, người bệnh tim vừa sinh sẽ ra ở tuần 12 theo dòng sau sinh |

**Chỗ hở còn lại, chấp nhận vì nhóm bạn tin nhau** (người dùng đã nhận ở CN2 và Q2, hoặc không có luật đơn giản nào chặn được):

| Chỗ | Còn lách thế nào | Giá phải trả | Vì sao chấp nhận |
|---|---|---|---|
| Báo đau mức 3 hoặc "nhói" rồi dừng (R2.6) | Xong 1 bài, báo mức 3 hay "nhói" rồi dừng vẫn có mảnh | Buổi sau hạ tạ hoặc khoá bài (R17.31) | Chấp nhận, nhóm bạn tin nhau (CN2) |
| Khai ốm mỗi tuần khi hết phép (R6.8–R6.10) | Giữ chuỗi vô hạn | Không có mảnh từ lúc khai; hội thấy "Nghỉ ốm"; khai lại mỗi tuần; từ tuần thứ hai được mời đi khám | Chấp nhận, nhóm bạn tin nhau (Q2) |
| Bấm "Dừng ngay" giả để vào tuần "chỉ đi bộ" (R17.10) | Được che như Nghỉ ốm mà không cần hết phép | Không tập tạ được cho tới khi tự xác nhận đã khám; từ tuần thứ ba phải trả lời mỗi tuần; hội thấy "Nghỉ ốm" | Cùng loại với chỗ hở Q2 đã nhận; cấm cách này thì người làm đúng lời app bị phạt |
| Đặt phép trước để hạ mục tiêu thử thách (R9.2) | Những người còn lại đủ mục tiêu đã hạ trước khi người đặt phép tập buổi nào | Tối đa 80% lời hứa của người đặt phép; chỉ ảnh hưởng thử thách, không ảnh hưởng chuỗi hội; sau lần thắng đầu thử thách chỉ có cảnh ăn mừng | Chặn hẳn thì phải hoãn mọi lần thắng tới cuối tuần, kể cả khi nghỉ thật |
| Xoá dữ liệu trang web trong cài đặt trình duyệt rồi khôi phục (R13.3) | Trông giống máy mất dữ liệu nên quãng trống "đứng yên" | Mất toàn bộ nhật ký từ lần sao lưu trước; chưa nối Google thì vào lại hội là thành viên mới | App không phân biệt được với lúc iOS tự xoá; dấu "đã tự xoá" chỉ chặn nút xoá trong app |
| Người lập hội mất quyền vì vắng không lấy lại được (R8.15) | — | Người lập hội cũ phải nhờ người đang giữ quyền | Người dùng đã nhận L12 ("bản đầu không có nút trao quyền"). Thêm nút trả quyền ở 2.5 thì để bản sau (RULES-CHECK n7) |

**Chỗ hở của lần 5, bản dựng Đợt 1 đang làm thận trọng** (người dùng xem lại; chưa thành luật):

| Chỗ | Bản dựng đang làm | Còn hở |
|---|---|---|
| Trả lời lại 0.8 ra toàn Không (R16.4, R17.11) | ĐÃ CHỐT 2026-12-10: hạ từng bậc (xem R16.4). Khung báo kết quả vẽ ở Đợt 2 | Không còn hở |
| Ngày bắt đầu câu hỏi tuần của sau sinh thường (R17.10, R17.14) | ĐÃ CHỐT 2026-12-10 (Claude, theo hướng nhẹ cho chủ): thẻ hiện từ ngày qua mốc 6 tuần; tuần chứa mốc vẫn được che dù chưa trả lời; từ Thứ Hai sau mốc phải trả lời mới được che. Mẫu 1.1 HP (Thứ Hai 14/12) khớp | Không còn hở |
| Dòng Sức khoẻ ở 5.1 khi chỉ đi bộ (R17.8, L-17) | Khung 5.1 I chỉ vẽ lời của nhóm đỏ ("Đang chờ hỏi bác sĩ · đi bộ nhẹ"); lời của mang bầu, sau sinh, sau nhóm sản khoa chỉ ghi trong chú thích | Lời đã có trong luật (chữ chờ ở R17.8); chỉ thiếu khung vẽ. Vẽ ở Đợt 3, cùng việc 5.1 I còn mời "Xin nghỉ có phép" (SCREEN-CHANGES) |


## 21. Ví dụ kiểm tra

| # | Kịch bản | Kết quả theo luật mới | Luật |
|---|---|---|---|
| 1 | **Lật lời hứa** (U4-01). Em hứa 4, đang gom Dép 2/4. Thứ Hai tuần 5 Em lưu lời hứa 2, rồi tuần 5 tập 4 buổi | Tuần 5 vẫn chấm theo 4. Dép đủ ở buổi thứ 2. Mũ bắt đầu trong tuần 5 nên cần 4 mảnh, cuối tuần được 2/4. Thứ Hai tuần 6, lời hứa 2 có hiệu lực: Mũ cần min(4, 2+2) = 4, vẫn còn thiếu 2. Mỗi tuần chỉ 1 món. Lật 2↔6 suốt 10 tuần cũng chỉ được tối đa 10 món, bằng người hứa 2 thật thà (trước đây là 18) | R3.3, R4.4, R4.6, R4.8 |
| 2 | **Xin nghỉ phút chót** (U4-04). Hội có tổng lời hứa 20, mục tiêu 16. 22:00 Chủ nhật, thanh mới 13; Đức mới 0/3 bấm "Nghỉ tuần này", hoặc khai "Đang ốm". Cũng lúc đó, Lan 2/3 thử xin nghỉ | Đã quá 21:00 nên hôm nay không còn được đếm: còn 0 ngày. Đức thiếu 3, Lan thiếu 1, cả hai đều không còn kịp nên app không nhận. Cả hai vẫn được tính, mục tiêu vẫn 16, thử thách hoãn, chuỗi hội đứt lúc chốt hẳn. Chọn "Nghỉ" không phép thì chỉ là nhãn, vẫn được tính | R6.3, R5.3, R9.1, R9.3, R9.10 |
| 3 | **Rời rồi vào lại** (U4-04). Tối Chủ nhật tuần 9, Bảo mới 1/3, rời hội; sáng Thứ Hai vào lại bằng mã | Tuần 9: Bảo vẫn được tính tới hết tuần, nên hội hụt. Tuần 10: vào lại hội cũ trong 8 tuần nên coi như chưa từng rời. Không có tuần làm quen; Bảo được tính vào chuỗi hội, và lời hứa 3 của anh trả lại vào mục tiêu. Không né được tuần nào, mục tiêu cũng không bị kéo xuống | R8.10, R8.12, R9.1 |
| 4 | **Gỡ người tối Chủ nhật.** Lan (người lập hội) gỡ Đức đang 0/3 lúc 22:00 Chủ nhật | Đức vẫn được tính tới hết tuần, nên chuỗi hội vẫn đứt. Gỡ người không cứu được chuỗi | R8.11, R8.13 |
| 5 | **Xin nghỉ rồi tập đủ** (U4-05). Chi xin nghỉ có phép Thứ Hai vì ốm, Thứ Năm khoẻ lại, tập Thứ Năm, Bảy, Chủ nhật (hứa 3) | Không có nút "Huỷ nghỉ". Cả 3 buổi có mảnh và góp vào thanh. Đủ 3 nên tuần thành tuần đạt, chuỗi +1, phép trả lại. Chi không bị ép dồn buổi | R6.4, R9.4 |
| 6 | **Dừng vì đau** (Q1, CN2). Hà hứa 3, đang bài 4/6 thì gối đau, báo đau mức 4 ở 1.4b rồi dừng. Hôm khác, Hà báo "hơi ê" mức 2 rồi dừng | Lần đầu: dừng vì an toàn, tính 1 buổi, có mảnh; lần sau bài đó hạ một nấc. Lần báo mức 2 rồi dừng: tính là tự bỏ dở, tính 1 buổi, không có mảnh, và không kéo theo hạ tạ. Tự bỏ dở thì buổi thứ 4 trong tuần là Tập thêm, không bù mảnh | R2.5, R2.6, R17.31, R4.2 |
| 7 | **Ốm khi hết phép** (Q2). Hà đã hết phép, Thứ Ba sốt 39 độ, tuần đang 0/3. Hà khai ở 1.2 rồi bấm "Xin nghỉ cả tuần" | Còn 6 ngày, thiếu 3 buổi: kịp, nên thành Nghỉ ốm. Chuỗi 7 tuần đứng yên, không tốn phép. Hội thấy "Nghỉ ốm" và mục tiêu giảm. Tuần sau vẫn ốm thì Hà khai lại, và app mời xem 6.2 | R6.8, R6.3, R9.2, R6.10 |
| 8 | **Buổi qua đêm** (Q6). Tối Chủ nhật Hà mở buổi lúc 23:10, xong 3/6 bài thì app tắt lúc 23:40. Sáng Thứ Hai mở lại | Buổi tự kết thúc lúc 02:40 (3 tiếng không ghi set), tính cho Chủ nhật, là buổi dừng nên không có mảnh. Sáng Thứ Hai app chỉ báo lại, không tập nốt vào tuần cũ được. Nếu Hà chưa xong bài nào thì đó là nháp, quá 3 tiếng chỉ còn "Bỏ" hoặc buổi mới (tính cho Thứ Hai) | R2.8, R2.9, R1.2, R1.3 |
| 9 | **Vào hội tối Thứ Bảy** (Q7). Thảo xong onboarding và vào hội tối Thứ Bảy, hứa 3 | Tuần này là tuần làm quen riêng và tuần làm quen với hội. Không tính vào chuỗi riêng, mục tiêu hay chuỗi hội. Buổi Chủ nhật vẫn có mảnh (Băng đô 1/3) và góp vào thanh. Chuỗi bắt đầu từ Thứ Hai | R7.1, R7.3, R9.4 |
| 10 | **Giảm lời hứa** (Q9). Minh hứa 6, đang gom món 1/6, mệt nên hạ xuống 2 | Thứ Hai sau, món cần min(6, 1+2) = 3, thanh hiện 1/3. Hai buổi tuần đó là đủ món, không chậm đi | R4.6, R3.3 |
| 11 | **Làm tròn mục tiêu** (Q14). Hội có tổng lời hứa 19; hội 2 người hứa 2 và 2; hội chỉ có 1 người. An hứa 6 tập buổi thứ 7 | Mục tiêu lần lượt là 15 và 3; hội 1 người không có thử thách. Buổi thứ 7 của An là Tập thêm, không góp | R9.3, R9.7, R9.4, R2.3 |
| 12 | **Buổi về muộn** (Q16). Minh tập buổi thứ 3 tối Chủ nhật ở phòng không có mạng | Mở app trong ngày Thứ Hai: hội nhận, trong lúc chờ 2.1 ghi "đang chờ Minh gửi". Mở từ Thứ Ba: hội đã chốt hẳn, buổi không tính cho hội, nhưng tuần của Minh vẫn đạt và chuỗi riêng vẫn lên | R9.10, R5.1 |
| 13 | **Lùi giờ máy** (Q16). Thứ Ba, Đức chỉnh ngày về Chủ nhật tuần trước để ghi một buổi | Giờ máy nhỏ hơn mốc lớn nhất app từng thấy (lần mở app sáng Thứ Ba), nên app báo một dòng. Buổi vào lịch sử nhưng không tính vào tuần đã khép | R1.5 |
| 14 | **Khôi phục từ file cũ** (Q5). Hà sao lưu ngày 13/11 (chuỗi 4 tuần tới tuần 2–8/11), tập đủ các tuần sau đó. Ngày 25/11 iPhone xoá dữ liệu; Hà chỉ có file, chưa nối Google | Tuần tới 8/11 giữ nguyên từ sổ tóm tắt. Tuần 9–15/11 đạt nếu file đã có đủ 3 buổi tính, không thì đứng yên. Tuần 16–22/11 đứng yên. Chuỗi còn 5 (còn 4 nếu tuần 9–15/11 chưa đủ trong file), không về 0 như luật cũ. Hà vào lại hội là thành viên mới, phải chọn tên khác vì tên cũ còn dính bản cũ. Bản cũ vẫn được tính thêm 2–3 tuần (tới khi đủ 2 tuần 0 buổi rồi mới thành Đang vắng), nên có thể làm đứt chuỗi hội dù không ai có lỗi. Cách gỡ: người lập hội gỡ bản cũ với lý do "Đã có bản mới", chọn Hà mới, Hà xác nhận "Đây là tôi". Bản cũ thôi được tính từ đầu tuần gỡ, và Hà lấy lại tên cũ. Nếu Hà đã tự xoá dữ liệu bằng nút trong app thì quãng trống không "đứng yên" mà tính như thường | R13.3, R13.7, R13.11, R8.7, R8.11 |
| 15 | **Sổ thưởng** (Q15). Bảo có Kính bơi ở tuần 8, đứt chuỗi tuần 9, tuần 13 lại đủ 4 tuần liền. Thanh của Hà đang 0/3; Hà xoá một buổi cũ rồi lấy lại | Bảo không nhận Kính bơi lần hai, chỉ có một dòng khen; "Mốc tiếp theo" là 12 tuần. Hà: lúc xoá không bớt được mảnh nào vì thanh đang 0, nên lúc lấy lại cũng không được thêm mảnh | R5.5, R12.4, R12.5 |
| 16 | **Đặt phép trước mỗi tuần.** Hội 5 người, tổng lời hứa 19. Tối Chủ nhật nào An (hứa 3, còn 1 phép) cũng đặt phép cho tuần sau, rồi tuần đó vẫn tập như thường | 00:00 Thứ Hai, An được bỏ ra: mục tiêu là 80% của 16, tức 12. Mỗi buổi An tập vừa lên thanh vừa được để lại trong tổng lời hứa: sau buổi 1 tổng là 17 (mục tiêu 13), sau buổi 2 là 18 (mục tiêu 14). Thứ Năm An đủ 3/3: phép được trả lại, An quay lại danh sách, tổng về 19 (mục tiêu 15). Buổi của An không bao giờ kéo hội tới một mục tiêu đã hạ, và An không làm đứt chuỗi hội. Chỗ còn hở: nếu bốn người kia góp đủ 12 trước khi An tập buổi nào, thử thách khoá ở 12 (R9.5), tức hội được bớt tối đa 3 buổi. Chỗ này chỉ chạm tới thử thách, không chạm chuỗi hội, và đã ghi ở mục 20. Tuần nào An chỉ tập được 1 buổi thì mất 1 phép, chuỗi đứng yên, và được miễn hội đúng tuần đó: đó là cách dùng phép bình thường | R6.4, R9.1, R9.2, R9.3, R9.5 |
| 17 | **Sau sinh thường, app đếm tuần** (L-01). Mai sinh thường ngày 28/10, hứa 3. Thứ Tư 11/11 Mai làm onboarding, nhập "Sinh cách đây 2 tuần". Thứ Năm 10/12 Mai đi khám hậu sản | 11/11: chỉ đi bộ nhẹ, không có học động tác; màn ghi "Còn 4 tuần nữa tới mốc khám hậu sản." Tuần 11/11 là tuần làm quen (nhãn "Tuần làm quen"); từ Thứ Hai 16/11 là tuần chỉ đi bộ: chuỗi đứng yên, không tốn phép, hội thấy "Nghỉ ốm". Trước mốc 6 tuần không có câu hỏi hằng tuần, và các tuần đó được che mà không cần trả lời. 25/11: "Còn 2 tuần nữa". Thứ Tư 9/12 qua mốc 6 tuần: màn thôi đếm, ghi "Chủ khám hậu sản xong thì báo Khăn ở Hôm nay hoặc Tôi › Sức khoẻ."; nút "Tôi đã khám hậu sản, được tập" ở 5.7 bấm được; câu hỏi tuần "Chủ đã khám hậu sản chưa?" bắt đầu sau mốc (thẻ đầu ở Hôm nay Thứ Hai 14/12). 10/12 Mai bấm nút đó, không chờ câu hỏi tuần: chế độ nhẹ tới ít nhất tuần 12 (Thứ Tư 20/1/2027). Tuần 7–13/12 vẫn được che tới Chủ nhật; buổi tạ từ 10/12 có mảnh, đủ 3 buổi thì tuần đạt. Ra khỏi chế độ nhẹ khi qua 20/1, đã khám và 8 buổi gần nhất không báo dấu hiệu sau sinh, rồi 2 tuần chuyển tiếp. Dòng "Són tiểu, nặng tức vùng chậu?" ở 1.4b hiện tới hết 12 tháng sau sinh. Nếu Mai sinh mổ và bác sĩ mổ đã cho tập: chế độ nhẹ ngay từ 11/11 | R17.14, R17.10, R17.17, R17.23, R7.1 |
| 18 | **Dấu hiệu sản khoa ở 6.1** (L-04). Lan mang bầu tuần 20, bác sĩ sản đã cho tập (chế độ nhẹ), hứa 3, chuỗi 5 tuần. Thứ Ba 1/12 lúc 17:20, đang bài 3/6, Lan bấm "Dừng ngay" rồi "Kết thúc buổi" của nhóm "Ra máu, rỉ nước ối, cơn gò đau đều". Thứ Sáu 4/12 bác sĩ sản cho tập lại | Buổi kết thúc qua 6.1: tính 1 buổi, có mảnh; không kích hoạt R17.35. Chiều đó Hôm nay (1.1 PD) không mời đi bộ hay tập: nút chính "Mở điện thoại để gọi"; Lan bấm "Tôi gọi rồi" thì nút lặng xuống. Từ Thứ Tư 2/12 Lan chỉ đi bộ. Còn Thứ Tư tới Chủ nhật, thiếu 2 buổi: còn kịp, nên tuần này được che: chuỗi đứng yên, không tốn phép, hội thấy "Nghỉ ốm". Lần mở app sau là 6.1 PE ("Chủ gặp bác sĩ sản chưa?"); Lan chọn "Chưa gặp bác sĩ sản". 4/12 Lan bấm "Bác sĩ sản cho tập lại" ở 5.7: 6.1 PR mở với lựa chọn đó chọn sẵn, Lan bấm Xong. Lan về chế độ nhẹ tới hết thai kỳ; tuần này vẫn được che tới Chủ nhật. Thứ Bảy và Chủ nhật Lan tập, mỗi buổi có mảnh: đủ 3 buổi, tuần đạt, chuỗi lên 6, Lan quay lại danh sách hội. Không lúc nào có "Cho tập bình thường". Nếu Lan rời 6.1 bằng "Gọi 115": R17.35 áp, lần mở sau là 6.1 PX ("Chủ đi khám chưa?"), cũng không có "Cho tập bình thường" | R17.13, R17.34, R17.35, R17.10, R2.6, R9.2, R16.4 |
| 19 | **Điều kiện chặt hơn thắng** (N-01). Hà làm onboarding Thứ Tư 25/11: Có ở câu 3 (đau, tức ngực) và "Đã sinh · sinh thường · 4 tuần" (sinh 28/10) | 0.8a EP: nút "Tôi đã hỏi bác sĩ rồi" và lối chỉ đi bộ nhẹ, không có học động tác. Hà bấm "Tôi đã hỏi bác sĩ rồi": lý do đỏ được gỡ, nhưng Hà vẫn chỉ đi bộ. Thẻ Hôm nay ghi "Còn 2 tuần nữa tới mốc khám hậu sản."; dòng Sức khoẻ ở 5.1 là "Đang chờ mốc khám hậu sản · đi bộ nhẹ". Bản dựng trước vòng sửa 2 (0.8a E) từng cho Hà vào chế độ nhẹ có tạ ngay ở tuần 4. Qua mốc 6 tuần (9/12) mà chưa báo khám hậu sản: vẫn chỉ đi bộ; câu hỏi tuần của Hà là "Chủ đã khám hậu sản chưa?". Hà bấm "Tôi đã khám hậu sản, được tập": hết lý do, vào chế độ nhẹ tới ít nhất tuần 12. Ra khỏi chế độ nhẹ khi đủ điều kiện ra của cả dòng câu 3 lẫn dòng sau sinh của R17.23. Nếu Hà chọn "Tôi sẽ hỏi" rồi khám hậu sản trước, thì còn lý do đỏ: vẫn chỉ đi bộ tới khi bấm "Tôi đã hỏi bác sĩ, được tập" | R17.7, R17.8, R17.10, R17.14, R17.23 |

## 22. Các lần sửa (lần 3 và lần 4: 2026-12-06; lần 5: 2026-12-09)

### Lần 3: CN1, CN2, L1–L21

Người dùng chốt CN1, CN2 và nhận đề xuất tạm của kế hoạch màn cho L1–L21 (`ux-review/SCREEN-CHANGES.md` mục 6, 7). Người rà đọc lại các luật dưới đây để tìm chỗ đá nhau.

| Nguồn | Nội dung | Luật đã sửa |
|---|---|---|
| CN1 (L3) | Tuần chờ bác sĩ: hội thấy "Nghỉ ốm"; 0.8a báo trước; không bao giờ lộ chi tiết sức khoẻ | R8.17, R17.8, R17.10, R17.35 |
| CN2 (L13) | Dừng sau báo đau chỉ có mảnh khi từ mức 3, hoặc nhói, tê, lan, hoặc qua 6.1; báo 1–2 rồi dừng là tự bỏ dở | Thuật ngữ "Buổi dừng vì an toàn", R2.5, R2.6, mục 21 dòng 6 |
| L1 | Thứ tự màn tự hiện có thêm các màn và dải mới | R16.2, R8.9, R8.14, R12.2, R13.8 |
| L2 | Câu hỏi sáng hôm sau là tấm 1.2c lúc mở app; bỏ qua thì 1.2 hỏi lại | R17.29 |
| L4 | Mục tiêu bị khoá thì chủ chọn lại ở 0.8a G | R17.20, R17.13 |
| L5 | Học động tác qua 1.3 và 1.4a; bài cơ đáy chậu chờ thêm vào exercises.json qua D16 | R17.8, R17.13, R17.14 |
| L6 | Hỏi tuần thai, app tự đếm (chờ người rà chuyên môn xác nhận) | R17.13 |
| L7 | Nút "Tôi đã sinh em bé" ở 5.7 (chờ người rà chuyên môn xác nhận) | R17.13 |
| L8 | Dòng báo dấu hiệu sau sinh ở 1.4b và 6.2 (chờ người rà chuyên môn xác nhận) | R17.14 |
| L9 | Ba lựa chọn sau "Đã đi khám" ở 6.1; "Dặn nghỉ thêm" chọn sẵn Ốm, không tốn phép (tính theo R17.10) | R17.35, R6.7, R6.8, R17.10 |
| L10 | Hỏi lại sức khoẻ sau 12 tháng: "Để sau" thì 3 ngày | R17.11, mục 19 |
| L11 | Mốc 2 năm giữa "bảng vắng lâu" và "người mới" ở 0.6 | R17.39, R17.44, mục 19 |
| L12 | Người lập hội mất quyền vì vắng thì không tự lấy lại | R8.15 |
| L14 | "Chia sẻ mã" là nút chính ở 2.6, nút phụ ở 0.14a | R15.1 |
| L15 | Món chờ tới Thứ Hai chạy trong hàng chạy lại | R4.8, R12.2 |
| L16 | Đau 9–10: nút "Đi bộ nhẹ, nếu chỗ đau không cản" | R17.27 |
| L17 | Máy cũ tập xong buổi dở rồi mới thành chỉ xem | R13.8 |
| L18 | Tên hội tối đa 16 ký tự | R8.4, mục 19 |
| L19 | Tuần chờ bác sĩ không đếm cho lời mời đi khám của R6.10 | R6.10, R17.10 |
| L20 | Mỗi nhóm ở 6.1 có nút riêng; chỉ nhóm 115 và nhóm hai kích hoạt R17.35 | R17.34 |
| L21 | "Khôi phục chỉ sau khi cài" chỉ áp cho iPhone | R14.4 |

### Lần 4: sửa theo `ux-review/RULES-CHECK.md`

Fable soát lần 3 và đưa ra 25 mục: 0 chặn, 3 nặng, 11 vừa, 11 nhẹ. Người dùng cho sửa hết, miễn không đảo quyết định đã chốt.

| Mục | Sửa gì | Luật đã sửa |
|---|---|---|
| N1 | Cửa thứ tư của "dừng vì an toàn": app đã bảo dừng bài hay dừng vùng (đau tăng dần, dấu hiệu sau sinh, "Dừng chỗ này") | Thuật ngữ, R2.5, R2.6, R17.34 |
| N2 | Vào 6.1 từ "Ngực": "quay lại" thành "Tôi bấm nhầm" có hỏi lại; mọi lối ra khác, kể cả đóng app, kích hoạt R17.35; khung "trước buổi" có nút "Hôm nay không tập tạ" | R17.34 |
| N3 | R17.10 che mọi trạng thái "chỉ đi bộ" do app đặt (đỏ chưa xác nhận, mang bầu chưa được cho tập, sau sinh, sau 6.1), và cả tuần ra khỏi trạng thái | R17.10, R9.1, R9.2, R5.2, R6.6 |
| a (L9) | "Dặn nghỉ thêm" sau 6.1: tấm xác nhận ngắn thay cho 6.3, không chọn tuần, không xét lại R6.3 | R6.7, R17.35, mục 20 |
| b (L11) | Bản học kỹ thuật rút gọn 4 buổi chỉ cho người đã xong R17.41; mốc 2 năm chờ D16 | R17.39, R17.41, R17.44, mục 19 |
| V1 | Người được miễn vẫn để lại trong tổng lời hứa số buổi họ đã góp | R9.2, R9.3; mục 21 ví dụ 16 |
| V2 | Vào lại cùng một hội cũ tối đa 1 lần mỗi 8 tuần | R8.12, mục 19, mục 20 |
| V3 | Nghỉ ốm: mảnh trước lúc khai được giữ | R6.8, R6.9 |
| V4 | Từ tuần "chỉ đi bộ" liền thứ ba, mỗi tuần phải trả lời "đã đi khám chưa" | R17.10, mục 19, mục 20 |
| V5 | Buổi bắt đầu lúc giờ máy lùi quá 10 phút là Tập thêm, kể cả trong tuần đang chạy | R1.5, mục 19 |
| V6 | Nút "Xoá dữ liệu" mức 1 để lại dấu "đã tự xoá"; khôi phục sau đó không cho quãng trống đứng yên | R13.11, R13.3, mục 20 |
| V7 | "Tuần món bắt đầu" là tuần của mảnh đầu tiên; món chờ dùng suất của tuần nó về; các món chờ xếp hàng | R4.4, R4.8 |
| V8 | Mức tạ người "Đã tập" đi qua bảng vắng lâu theo câu trả lời ở 0.6; không nhớ thì chọn cột theo R17.36 | R17.39 |
| V9 | 5.7 có "Tôi không còn mang bầu" (chờ D16) | R17.13 |
| V10 | Gỡ bản cũ với lý do "Đã có bản mới" (bản mới xác nhận) thì bản cũ thôi tính từ đầu tuần gỡ | R8.11, R13.7, mục 19; mục 21 ví dụ 14 |
| V11 | Nghỉ ốm ở R9.1, R5.2, R6.6 và CLAUDE.md gồm cả tuần "chỉ đi bộ" | R9.1, R5.2, R6.6 |
| n1 | Ví dụ 2 nêu tổng lời hứa 20 | mục 21 ví dụ 2 |
| n2 | Dòng "Đã dùng app rồi?" trên iPhone chỉ hiện sau khi cài | R13.10 |
| n3 | 1.2c chỉ hỏi từ ngày hôm sau; chưa trả lời (bỏ qua hay bị dời) thì 1.2 hỏi | R17.29 |
| n4 | Nghỉ ốm chỉ khai cho tuần này | R6.3, R6.8 |
| n5 | Mảnh chốt lúc buổi kết thúc; tính lại không phát thêm | R4.2 |
| n6 | Số chuỗi hội giữa tuần là số tạm | R9.8 |
| n7 | Không sửa: giữ L12; ghi vào chỗ hở chấp nhận | mục 20 |
| n8 | Đổi sang "Đã tập" thì hỏi lại câu 0.6 | R17.41 |
| n9 | "Hôm nay" chỉ đếm cho hạn "còn kịp" nếu trước 21:00 | R6.3, mục 19, mục 20; mục 21 ví dụ 2 |
| n10 | Thứ tự nhãn: nhãn nói ít nhất thắng | R8.17, mục 20 |
| n11 | Như mục b | R17.44 |
| Chỗ hở chấp nhận | Báo đau mức 3/nhói (CN2), khai ốm mỗi tuần (Q2), "Dừng ngay" giả, phần còn lại của V1, xoá dữ liệu trình duyệt (V6), n7 | mục 20 |

### Lần 5 (2026-12-09): sau khi dựng Đợt 1

Nguồn: hai quyết định người dùng ngày 2026-12-08 (L-01, L-04; ghi ở `CLAUDE.md` và `TRACKING.md`), `blender/out/via/n1203/fix15/RULES-WORDING.md` (phần đầu, vòng sửa 2, vòng sửa 3), và ba chỗ hở L22–L24 của `ux-review/SCREEN-CHANGES.md` mục 7, kèm các sửa đổi RULES-WORDING đã áp lên chúng. Mọi lời sức khoẻ mới đều chờ người rà chuyên môn (D16).

Về mã: L-01…L-21, N-01…N-09, M-01…M-10 và V-xx là mục Fable tìm khi soát bản dựng Đợt 1 (fix15: `review/FABLE-logic.md`, `review2/FABLE-recheck.md`, `review3/FABLE-recheck2.md`). Chúng khác L1–L21 của lần 3 (chỗ hở của kế hoạch màn) và N1–N3, V1–V11, n1–n11 của lần 4 (RULES-CHECK). L22–L24 là ba chỗ hở của lần 4 ở SCREEN-CHANGES mục 7. "Phán 5a", "vòng sửa 3" là phán quyết của điều phối ghi trong RULES-WORDING.

| Nguồn | Sửa gì | Luật đã sửa |
|---|---|---|
| L-01 (người dùng chốt 2026-12-08), L-18, N-04, N-06, N-07 | Sau sinh và mổ dưới 12 tuần: hỏi số tuần, app tự đếm. Sinh mổ chỉ hỏi số tuần và "bác sĩ cho tập chưa" một lần. Ba trường hợp chỉ đi bộ sau sinh, mỗi trường hợp một lời. Câu hỏi tuần của sau sinh thường từ mốc 6 tuần. Sinh mổ đã được bác sĩ mổ cho tập vào chế độ nhẹ ngay. Dòng dấu hiệu sau sinh hiện 12 tháng, chỉ trên màn tập | R17.12, R17.14, R17.17, R17.23, mục 19 |
| L-04 (người dùng chốt 2026-12-08), N-02, M-08, vòng sửa 3 (1.1 PD) | Nhóm sản khoa ở 6.1 có "Kết thúc buổi" riêng, có mảnh, không kích hoạt R17.35. Ngày dừng: "Mở điện thoại để gọi", "Tôi gọi rồi". Từ hôm sau chỉ đi bộ tới khi bác sĩ sản cho tập lại, rồi chế độ nhẹ tới hết thai kỳ. Lần mở sau là PE (nhóm sản khoa) hoặc PX (115, chóng mặt). Không bao giờ có "Cho tập bình thường" | R17.13, R17.34, R17.35, R2.6, R16.2 |
| L22, L-20, N-03, V-31 | Câu hỏi hằng tuần theo trạng thái; là thẻ ở 1.1 và ô ở 5.7, không phải màn tự hiện. "Rồi" mở đúng màn xác nhận, chọn sẵn, có nút lùi. Xác nhận bất cứ lúc nào. Sau "Dặn nghỉ thêm": "Bác sĩ cho tập lại chưa?" | R17.10, R16.2, R16.4, R17.8, R17.35 |
| L23 | "Đây là tôi" ở tấm 2.1 Q; "Không phải tôi" thì bản cũ giữ nguyên, gỡ thường theo R8.10 | R8.11 |
| L24, N-01, M-01, M-02, M-04 | Điều kiện chặt hơn thắng: chỉ đi bộ tới khi gỡ hết lý do; mỗi xác nhận gỡ một lý do; nút "Tôi đã hỏi bác sĩ rồi"; thẻ nói lý do còn lại. "Tôi không còn mang bầu": bên thận trọng hơn thắng | R17.7, R17.8, R17.10, R17.13, R17.14, R17.23 |
| L-09 | "Giữ" (mang bầu, sau sinh hay mổ chưa qua tuần 12): không có lối sang bài thường trước mốc (0.8a VH, RH; 5.7; 6.1 HH) | R17.7, R17.9, R17.23, R17.24, R17.35 |
| L-02 | Mang bầu xác nhận bác sĩ sản qua 0.8a DB rồi GB (khoá cả hai mục tiêu) | R17.13, R17.20 |
| L-12 | Dòng dấu hiệu sản khoa ở cả 1.7, 1.1 HB, 5.7, 6.1 PE, PH | R17.13 |
| L-15, M-07 | Lời báo nhãn lúc onboarding "Từ tuần sau, hội thấy chủ có nhãn Nghỉ ốm. Không ai thấy lý do."; "Khăn chỉ xếp buổi đi bộ nhẹ" | R17.8 |
| L-17, M-03 | Chữ chờ theo lý do; "học động tác không tạ" chỉ cho nhóm đỏ | R17.8, R17.13, R17.14 |
| L-05 | "Tuần này vẫn tính như thường; từ Thứ Hai Khăn giữ chuỗi cho chủ." ở 0.8a, 6.1 (GL, SL) và 1.1 (YL) | R17.10 |
| L-03 | Trả lời lại 0.8 mà nhóm đổi: "Tiếp" sang dạng mở lại của 0.8a | R16.4 |
| L-07 | Câu sáng hôm sau: "[Vùng] hôm qua giờ sao rồi?", Hết đau / Như cũ / Đau hơn; hỏi cả mức 1–2 tăng dần hay nhói; đọc theo hàng đã áp | R17.29, R17.31, mục 19 |
| L-08 | 6.1 R: "Tôi có đau ngực" / "Đúng, tôi bấm nhầm" | R17.34 |
| L-11 | "Nghe rắc" kèm mức 9–10: 6.1 NX, nút chính "Kết thúc buổi" | R17.28, R17.34 |
| L-19 | Nhóm ba trước buổi: 6.1 NC. Lần mở sau khi 6.1 mở từ 1.2a: EA | R17.34, R17.35, R16.2 |
| L-21 | Không có lối từ chối giảm tạ ở mức 3–4 | R17.28 |
| Phán 5a | Đau tăng dần xử lý "ít nhất như mức 5–6"; ở 7–8, 9–10 thì theo hàng đó | R17.26, R17.28 |
| Vòng sửa 3 (6.1 P) | Hai nút "Kết thúc buổi" cùng kiểu, chỉ "Gọi 115" nổi; vệt mờ không phủ nút | R17.34 |
| M-09 | Khung HH ghi thẳng "tới ít nhất tuần 12" | R17.35 |
| Sửa chữ (phần đầu) | Câu phụ của câu 5 tách câu hỏi và dòng gợi ý; "Khớp, cột sống, dây chằng"; "kỹ thuật viên vật lý trị liệu"; câu 0.9; lời 0.15 cho người từ 65 tuổi; lời 1.2a H và nút "Đi bộ nhẹ, nếu đi không đau"; "ngày tập"; "Chỉ dừng chỗ đang đau", "Tập tiếp, bỏ bài dùng gối" | R17.6, R17.12, R17.15, R17.16, R17.27, R17.30, R17.34, R2.6 |
| Mới (lần 5) | Lời báo nhãn khi xong onboarding đúng Thứ Hai; tuần chưa có câu hỏi hằng tuần không cần trả lời; nhiều lý do ở chế độ nhẹ thì ra khi đủ mọi điều kiện | R17.8, R17.10, R17.23, mục 20 |
| Chỗ hở làm thận trọng | Trả lời lại 0.8 ra toàn Không; ngày bắt đầu câu hỏi tuần của sau sinh thường; dòng Sức khoẻ của 5.1 I | mục 20 |
| Ví dụ | Sau sinh thường, dấu hiệu sản khoa, điều kiện chặt hơn thắng | mục 21 ví dụ 17–19 |

**Chỗ đá nhau đã gỡ** (quyết định mới hơn thắng: người dùng 2026-12-08, rồi vòng sửa 3, vòng sửa 2, phần đầu, L22–L24, rồi sổ luật cũ):

1. Lời báo nhãn: L-15 (phần đầu) viết "Từ tuần sau, trong lúc chờ, trong hội chủ có nhãn Nghỉ ốm…"; M-07 (vòng 3) thay bằng "Từ tuần sau, hội thấy chủ có nhãn Nghỉ ốm. Không ai thấy lý do." Câu cũ của R17.8 (CN1) nay chỉ dùng cho dạng mở lại và cho người xong onboarding đúng Thứ Hai.
2. Người mang bầu rời 6.1: vòng 2 cho mọi lối ra đi PE rồi PG/PH; vòng 3 (M-08) tách: nhóm sản khoa sang PE, "Gọi 115" và nhóm chóng mặt sang PX, R17.35 vẫn áp. Ghi theo vòng 3.
3. Ngày dừng ở nhóm sản khoa: vòng 2 (N-02) cho việc chính là "Gọi bác sĩ sản"; vòng 3 đổi thành "Mở điện thoại để gọi" kèm "Tôi gọi rồi", và bỏ nút xác nhận trong thẻ ngày đó. Vì vậy "xác nhận bất cứ lúc nào" của phần đầu chỉ chạy từ hôm sau.
4. "Rồi" của câu hỏi hằng tuần: L22 và kế hoạch lần 4 gửi sang "6.1 H, 0.8a C, 0.8a B hoặc S". Nhưng 0.8a C là lối ra bài thường (6.17), còn B, S là khung onboarding. Ghi theo bản dựng: 0.8a D (DP), DB, DS, DC; 6.1 H (HH); 6.1 PR.
5. Câu hỏi hằng tuần: lần 4 hỏi "từ tuần chỉ đi bộ liền thứ ba" và chỉ che tuần khi đã trả lời; phần đầu cho sau sinh hỏi từ tuần 6. Sau sinh thường là ngoại lệ; tuần chưa có câu hỏi được che không cần trả lời (mới, mục 20), để người sinh thường tuần 3–5 không mất che.
6. Tên nút xác nhận của nhóm đỏ: phần đầu ghi "Tôi đã hỏi bác sĩ, được tập"; M-04 (vòng 3) ghi "Tôi đã hỏi bác sĩ rồi". Cả hai đúng: nút sau chỉ ở 0.8a EP, DP, khi còn lý do chỉ đi bộ khác.
7. R17.10 cũ coi mỗi trạng thái chỉ đi bộ là một; N-01 (vòng 2): đỏ kèm sau sinh dưới 6 tuần từng vào chế độ nhẹ có tạ khi xác nhận ở 0.8a E. Nay điều kiện chặt hơn thắng, trái với L-01 thì L-01 thắng.
8. R17.14 cũ cho "chưa khám hậu sản" chặn mọi người sau sinh; quyết định 2026-12-08: sinh mổ đã được bác sĩ mổ cho tập vào chế độ nhẹ ngay, "chưa khám" không chặn (lời bác sĩ mổ thắng, R17.12).
9. R17.29 cũ: "Hết / Như cũ / Đau hơn", "hạ thêm một nấc và bớt một set, hoặc giữ bài thay thế" không nói khi nào dùng vế nào. L-07: đọc theo hàng R17.31 đã áp hôm qua.
10. R17.35 cũ: "Lần sau chủ quay lại khung H"; tấm S của lần 4 ghi "Khi bác sĩ cho tập, chủ vào lại đây chọn". L-20: chỗ thật là câu hỏi hằng tuần 1.1 HS "Bác sĩ cho tập lại chưa?".
11. R17.13 cũ (lần 4, V9): sau "Tôi không còn mang bầu" thì luôn ở chế độ nhẹ. L24: ra đỏ thì chỉ đi bộ.
12. Chỗ hở "mổ tim, khớp 3–12 tháng đã được cho tập đi qua 0.8a U (lời U viết cho dưới 12 tuần)" mà phần đầu của RULES-WORDING còn ghi: đã đóng trong cùng vòng bằng khung 0.8a UJ (mở lại RJ), chính dòng R17.12 của phần đầu đã trỏ tới UJ. Không ghi ở mục 20.
13. "Dừng chỗ này" (R2.6, R17.34) đổi thành "Chỉ dừng chỗ đang đau"; "Không, quay lại" (R17.34) đổi thành "Tôi có đau ngực". Các dòng lần 3 và lần 4 ở trên giữ chữ cũ vì là bản ghi lịch sử.

### Lần 6 (2026-12-15): sau khi dựng Đợt 2 (gọn)

Người dùng chốt "Chốt gọn Đợt 2": phần y tế bản đầu không đi sâu hơn. Lần này chỉ ghi các phán đã có; từ đây mô hình sức khoẻ đóng băng, phần chuyên môn để D16. Chi tiết: `blender/out/via/n1203/fix16/RULES-WORDING.md` và `REANSWER-MODEL.md`.

| Mục | Sửa gì | Luật |
|---|---|---|
| Phụ lục mục 34 (người dùng chốt 2026-12-15) | Sau 6.1 chỉ đi bộ nhẹ, không có học động tác, cả lúc chờ đi khám lẫn sau "Dặn nghỉ thêm", kể cả khi có câu đỏ. R17.35 bỏ câu "Chủ thành nhóm đỏ" | R17.8, R17.35 |
| Phụ lục mục 30 (L-58) | Sau "Dặn nghỉ thêm": chữ chờ "nghỉ thêm theo lời bác sĩ", không kèm "Chủ nên đi khám trước khi tập tạ lại" | R17.8, R17.35 |
| Phụ lục mục 33 (L-61) | Màn xác nhận và màn kết quả nói đúng việc chủ làm sau nút: "Chủ vẫn …" khi không đổi, "Từ giờ chủ …" khi đổi | R17.8 |
| V-49, P14 | 0.8a W không gọi tên nút xác nhận; "Rồi" của câu hỏi hằng tuần là nút xác nhận của chính lý do đang hỏi, nút không lặp lại; thêm lối của mổ | R17.8, R17.10 |
| L-48 (người dùng chốt 2026-12-10) | Dòng sau sinh, mổ dưới 12 tuần đã qua mốc: lời bác sĩ cho ra ngay qua 6.17 B, không cần 8 buổi | R17.23 |
| L-05 | 0.8a RG không phải "như đã xác nhận bác sĩ": người sang chế độ nhẹ theo cách này chỉ ra bằng xác nhận bác sĩ | R16.4 |
| Điều phối 2026-12-10 | Sinh mổ không hỏi "Đã khám hậu sản chưa?"; "đã khám" của sau mổ là lời bác sĩ mổ cho tập lúc vào | R17.14, R17.23 |
| Chữ trên màn | "dừng khi còn làm nổi 3 lần nữa"; người đang bài thường xác nhận "được tập bình thường" không qua 2 tuần chuyển tiếp (O-19); thuật ngữ "set" thay "lượt", "hiệp" | R17.25, R17.3, R17.26, Thuật ngữ |
