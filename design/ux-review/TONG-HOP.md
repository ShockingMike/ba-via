# Tổng hợp rà soát logic UX (2026-12-06)

Gộp từ năm file `U0-onboarding.md`, `U1-daily.md`, `U2-group-wardrobe.md`, `U3-progress-me-system.md`, `U4-systems-sim.md` (148 lỗi), đối chiếu `CLAUDE.md` (luật cao nhất), bảng D1–D17 trong `TRACKING.md`, tài liệu 06, 08, 11, `research/01-programming.md` và chữ của prototype trong `text/`. Số dòng ghi dạng `CLAUDE.md:35`.

**Đã kiểm lại với nguồn** (chỗ đáng ngờ hoặc người soát nói khác nhau):
- 0.7 và 5.3 chỉ cho 2–6 buổi (`text/0.7.txt:251`, `text/5.3.txt`, nút trừ tắt khi `n<=2`).
- 3.3 làm mất món cùng ô khi bấm "Mặc phần đã có" (`text/3.3.txt:285`, `:295`).
- 1.4b, mức đau nhẹ: "lần sau Khăn vẫn tăng tạ như bình thường" (`text/1.4b.txt:254`). Mức từ 5 trở lên kiểu âm ỉ chỉ ra "Đổi bài" (`:253`).
- 1.2a có "Ngực" trong danh sách chỗ đau cơ. Người khai ốm ở 1.2 bị đưa sang 6.3 (`text/1.2.txt:360`).
- 1.1 không có đường sang 1.7 hay 6.3. Nút "Xem lại buổi tập" ở 1.1 D mở 1.3. 1.1 F (tuần đã đủ) ghi "6 tuần liền".
- 0.1 "Khôi phục dữ liệu" mở 5.6a (không có Google). 0.10 có khung "Lấy phòng của bạn trong hội".
- 2.3a "Nhận băng tay" mở 1.6a (`data-go="1.6a"`), trong khi 1.6a không có trạng thái băng tay.
- 4.3 hứa "Lấy lại được trong 30 ngày ở Cài đặt". 5.8 không có chỗ nào như vậy.
- 6.3 G ghi "Không tính chủ vào mục tiêu và chuỗi của hội" cho người nghỉ không phép.
- 5.3 ghi "Từ món sau: mỗi món N mảnh" và "tuần này vẫn N buổi" (`text/5.3.txt:207`, `:211`).
- 6.8 giới thiệu "Tạ lên theo từng buổi". Kiểu tăng này 4.4 đã dùng từ buổi đầu. Thay đổi thật sau giai đoạn học kỹ thuật nằm ở `research/01-programming.md:334–335`.
- `research/01` không có bảng mức tạ mở đầu và không dùng tuổi ở đâu.
- `11-wardrobe-catalog.md:62` giới hạn "tối đa 1 món mỗi tuần". `06-avatar-wardrobe.md:104` giới hạn theo buổi.

---

## 1. Tóm tắt

**Cách đếm**
- 148 lỗi gốc: chặn 9 · nặng 39 · vừa 67 · nhẹ 33.
- Sau khi gộp trùng còn **83 vấn đề**:
  - 27 vấn đề cần quyết định: Q1–Q25, trong đó Q21 có ba lựa chọn nhỏ;
  - 56 lỗi sửa được ngay: F1–F56.
- Loại hẳn 2 lỗi gốc. Loại một phần hoặc viết lại 13 lỗi gốc (mục 5).
- Một vấn đề gộp từ nhiều lỗi gốc thì lấy mức cao nhất mà người soát đã cho.
- Mục gốc nhiều ý thì tách ra: phần chính giữ mức gốc, phần phụ chấm lại theo chuẩn của BRIEF. Đó là các mục U0-27, U1-24, U1-27, U2-07, U2-08, U2-20, U2-21, U3-38, U4-19, U4-23, U4-24.
- Một lỗi gốc có thể nằm ở cả một Q lẫn một F.
- Các câu hỏi còn mở ở cuối mỗi file U (khoảng 58 câu): câu nào là lựa chọn sản phẩm thì gộp vào một Q, ghi dạng "câu mở U1 số 2", tức câu số 2 trong danh sách câu hỏi còn mở của file U1. Câu nào là chuyện kỹ thuật chưa biết thì để ở mục 6, bước 2, không hỏi người dùng.

| Mức | Cần quyết định (Q) | Sửa ngay (F) | Cộng |
|---|---|---|---|
| chặn | 6 | 1 | 7 |
| nặng | 14 | 13 | 27 |
| vừa | 6 | 27 | 33 |
| nhẹ | 1 | 15 | 16 |
| **Cộng** | **27** | **56** | **83** |

**Tám gốc rễ sinh ra phần lớn lỗi**
1. **Luật tuần và buổi chưa định nghĩa hết.** Chưa rõ:
   - buổi nào được tính, buổi bỏ dở qua đêm, "buổi thứ hai trong ngày";
   - tuần đầu không trọn, ngày tập, giờ trên máy.

   Liên quan: Q6, Q7, Q8, Q16, Q17, F20, F23.
2. **Luật mảnh và món vỡ ở các ca biên.** Dừng vì đau thì mất mảnh. Trần mảnh tính theo buổi. Đổi lời hứa giữa tuần ra 2–3 món một tuần. Gom hết món thì kẹt. Tắt tủ đồ thì mất mảnh. Liên quan: Q1, Q9, Q11, Q15, F1, F4.
3. **Phép nghỉ, ốm và miễn trừ hội mở đường lách luật.**
   - 6.3 G miễn cho cả người nghỉ không phép.
   - Xin nghỉ tối Chủ nhật để cứu chuỗi hội.
   - Xin nghỉ rồi huỷ thì phép thành bảo hiểm miễn phí.
   - Người ốm khi đã hết phép bị đẩy đi tập.

   Liên quan: Q2, Q3, Q10.
4. **Hội không có vòng đời thành viên.**
   - Không gỡ được người, không có trạng thái "vắng", người lập hội bỏ app thì kẹt quyền.
   - Rời giữa tuần và hội 0 người chưa có luật.
   - Báo bình luận không tới đâu.
   - Thưởng hội chỉ có một lần.

   Liên quan: Q4, Q13, Q14, Q18.
5. **Khôi phục và danh tính.**
   - Chuỗi có hai nguồn, file sao lưu luôn cũ hơn thực tế.
   - Google không mang theo tủ đồ.
   - Khôi phục sinh ra "thành viên ma".
   - Chưa có màn Nối Google. iPhone mất dữ liệu nếu bấm "Để sau" ở bước cài.

   Liên quan: Q5, Q12, F9.
6. **Không tách "sổ thưởng" khỏi "lịch sử".** Xoá buổi, sửa số, gộp dữ liệu hay chạm lại mốc đều chưa biết có thu hồi hay phát lại quà. Liên quan: Q15, Q19.
7. **Bản mẫu thiếu trạng thái và lối đi.**
   - Nút lùi viết cứng; màn onboarding dùng lại mà không có lối ra.
   - Thiếu khung lần đầu, khung số 0, khung hết món.
   - 1.1 thiếu lối vào nghỉ phép và đi bộ.
   - Số liệu mẫu lệch giữa các màn.

   Liên quan: F5, F11, F16, F24, F25, F45.
8. **Tài liệu cũ chưa theo CLAUDE.md, phần sức khoẻ còn là bản nháp chờ D16.** Liên quan: F42, Q22–Q25.

**Việc cần làm tiếp**
- Người dùng trả lời Q1–Q21. Riêng Q5 và Q12 cần kết quả phép thử B0 trên iPhone thật.
- Soạn Q22–Q25 thành gói cho người rà sức khoẻ (D16).
- Trong lúc chờ, sửa được ngay F1–F56 (thứ tự ở mục 6).

---

## 2. Quyết định cần người dùng

Mã Q xếp theo tác động: trước hết là an toàn sức khoẻ và chỗ lách luật, sau đó là chỗ kẹt và mất dữ liệu, cuối cùng là lựa chọn nhỏ. Bảng dưới là bản rút gọn. Chi tiết từng Q nằm ở các nhóm A–H bên dưới.

| Mã | Câu hỏi | Đề xuất | Trái luật đã chốt? | Ai quyết | Mức |
|---|---|---|---|---|---|
| Q1 | Dừng buổi vì đau có được mảnh không? | C: dừng sau khi báo đau (1.4b) hoặc qua 6.1 vẫn có mảnh; tự bỏ dở thì không | **Có**: CLAUDE.md:35 | Người dùng | nặng |
| Q2 | Ốm hay chấn thương khi đã hết phép thì chuỗi ra sao? | B: hết phép thì tuần ốm (khai ở 1.2) hoặc tuần bác sĩ dặn nghỉ (6.2) vẫn giữ chuỗi, không có mảnh | **Có**: CLAUDE.md:50 | Người dùng | nặng |
| Q3 | Ai được bỏ ra khỏi mục tiêu và chuỗi của hội trong một tuần? | A: chỉ người nghỉ có phép, nghỉ ốm, đang ở tuần làm quen, đang vắng. Nghỉ không phép vẫn tính. Xin nghỉ "tuần này" chỉ khi còn kịp | Không: kéo 6.3 G về đúng CLAUDE.md:45, :50 | Người dùng | nặng |
| Q4 | Người bỏ app thì hội làm gì; người lập hội được quyền gì? | C: 2 tuần vắng thì tự thành "Đang vắng", người lập hội gỡ được thành viên và xử lý báo cáo, có nút xoá dữ liệu | Mở rộng CLAUDE.md:45 | Người dùng | chặn |
| Q5 | Khôi phục: chuỗi, tủ đồ, chỗ trong hội lấy từ đâu? | B: "sổ tóm tắt" đi kèm file và Google; các tuần trước ngày sao lưu không tính lại | **Có, một phần**: CLAUDE.md:50 | Người dùng (sau B0) | chặn |
| Q6 | Buổi bỏ dở qua đêm, và "buổi thứ hai trong ngày" là buổi nào? | A: buổi đã xong từ 1 bài tự kết thúc sau 3 tiếng không ghi set, tính cho ngày bắt đầu. Đi bộ và nháp không chiếm suất trong ngày. Buổi đã dừng thì mời "Tập tiếp" | **Có, nhỏ**: CLAUDE.md:50 "Buổi dở giữ 7 ngày" | Người dùng | chặn |
| Q7 | Tuần đầu, và người vào hội giữa tuần, tính thế nào? | A: "tuần làm quen" không tính vào chuỗi và mục tiêu; vẫn có mảnh, vẫn góp cho hội | Không | Người dùng | nặng |
| Q8 | Có hỏi ngày tập cố định không? | B: không; ngày nào tuần chưa đủ buổi cũng là "Vào tập" | Không | Người dùng | chặn |
| Q9 | Giảm lời hứa khi đang gom dở một món thì sao? | B: số mảnh còn thiếu không vượt lời hứa mới | **Có**: CLAUDE.md:50 | Người dùng | nặng |
| Q10 | Phép nghỉ: tích thế nào, có tự dùng không, tập trong tuần nghỉ và huỷ nghỉ ra sao? | B: tích cộng dồn; tuần 0 buổi tự dùng phép (chỉ giữ chuỗi riêng); tuần nghỉ vẫn có mảnh, tập đủ N buổi thì thành tuần đạt; bỏ nút "Huỷ nghỉ" | Không (đổi màn 6.3 đã duyệt) | Người dùng | nặng |
| Q11 | Gom hết món thì sao? | B: ngừng phát mảnh và nói thật; ra đợt món 2 trước tuần 20 | Không | Người dùng | chặn |
| Q12 | iPhone: có giữ nút "Để sau" ở bước cài không? | A: bỏ ở Zalo và Messenger, cảnh báo ở Safari, khôi phục sau khi cài | Không | Người dùng (sau B0) | chặn |
| Q13 | Chuỗi hội có giữ luật "tất cả đều đạt" (D12) không? | A: giữ D12, không nêu tên người còn thiếu, chuỗi lên số ngay khi người cuối cùng đủ | Không (B và C thì có: CLAUDE.md:45) | Người dùng | vừa |
| Q14 | Thử thách tuần: buổi nào được góp, làm tròn thế nào, hội nhỏ ra sao? | A: mỗi người góp tối đa bằng lời hứa; làm tròn xuống, tối thiểu 1; hội phải có từ 2 người | Không | Người dùng | nặng |
| Q15 | Thứ đã nhận có bị lấy lại hay nhận lần hai không? | A: sổ thưởng chỉ ghi thêm; mỗi mốc phát một lần; sửa số không sinh quà; tắt tủ đồ chỉ là ẩn | Không (khớp CLAUDE.md:48) | Người dùng | nặng |
| Q16 | Tuần của hội chốt lúc nào; tin giờ trên máy tới đâu? | A: tạm chốt 00:00 Thứ Hai, nhận buổi về muộn tới hết Thứ Hai rồi chốt hẳn; tin giờ máy nhưng chặn lùi giờ | Không | Người dùng | vừa |
| Q17 | Lời hứa tối thiểu là 1 hay 2 buổi? | B: cho phép 1 buổi | Không (08 ghi 2–6) | Người dùng | nặng |
| Q18 | Thắng thử thách từ lần thứ hai trở đi thì được gì? | A: cảnh quạt lặp lại, không có món mới; ai chưa có băng tay thì nhận ở lần thắng kế tiếp | Không | Người dùng | nặng |
| Q19 | Kỷ lục đầu tiên và huy hiệu số buổi đếm thế nào? | A: lần đầu làm một bài là mốc gốc; huy hiệu chỉ đếm buổi giữ lời | Không | Người dùng | nhẹ |
| Q20 | Mốc 12 và 26 tuần chỉ tính chuỗi liền? | A: giữ như đã chốt, xem lại sau vòng thử | Không (B thì có: CLAUDE.md:43) | Người dùng | vừa |
| Q21a | Hai người trong hội được trùng cả bạn đồng hành lẫn màu không? | A: cho trùng, phân biệt bằng tên | Không | Người dùng | vừa |
| Q21b | Có đòi mức dụng cụ tối thiểu không? | A: không chặn, nói thật nhóm động tác nào không có bài | Không | Người dùng | vừa |
| Q21c | Lời mời có kèm địa chỉ web của app không? | A: có | **Có**: CLAUDE.md:45 "chỉ gửi mã mời" | Người dùng | vừa |
| Q22 | Chế độ nhẹ cụ thể là gì; lời hứa của người có vấn đề sức khoẻ? | A | Không | **D16** (người dùng quyết phần lời hứa) | nặng |
| Q23 | Sàng lọc: người mới mổ, vùng đau ngoài bốn vùng, mang bầu, tuổi | A | Không | **D16** (người dùng quyết tuổi tối thiểu) | nặng |
| Q24 | Ngưỡng đau 7–10, đau ngực, cách đếm "chững" | A | Không (CLAUDE.md:48 ghi "chờ rà chuyên môn") | **D16** | nặng |
| Q25 | Mức tạ mở đầu, giai đoạn học kỹ thuật, quay lại sau khi vắng lâu | A | Không | **D16** | nặng |

**Chỗ người soát đề xuất ngược nhau, và cách đã chọn**

| Chủ đề | Người soát nói gì | Đã chọn |
|---|---|---|
| Nghỉ không phép | U2-03 miễn khỏi hội. U4-04 vẫn tính. U3-03 nêu cả hai | Theo U4-04 và U3-03 (a): vẫn tính. Người ốm đã được bảo vệ ở Q2 (Q3) |
| Tuần hội chốt lúc nào, buổi về muộn | U2-08: 12:00 Thứ Hai. U3-20: tính lại trong 7 ngày. U4-07: chốt cứng cuối Chủ nhật. U2-11: chuỗi hội lên số ngay | Nhận buổi về muộn tới hết Thứ Hai rồi chốt hẳn (Q16). Chuỗi hội lên số ngay khi người cuối cùng đủ (Q13) |
| Làm tròn mục tiêu thử thách | U2-10: làm tròn xuống. U4-20: làm tròn lên (như bản mẫu) | Theo U2-10: làm tròn xuống, tối thiểu 1 (Q14) |
| Buổi tập trong tuần nghỉ | U2-03: giữ buổi tập trước khi xin. U2-08 mục 3: không tính. U4-05: vẫn có mảnh | Theo U4-05: có mảnh, có góp cho hội, đủ N thì thành tuần đạt (Q10) |
| Mảnh khi đổi lời hứa | U1-19: giữ hoặc quy đổi. U3-11: ba cách. U4-01: chốt cứng. U4-15: quy đổi theo tỉ lệ | Chốt cứng 1 món/tuần là lỗi sửa ngay (F1). Khi giảm lời hứa thì số mảnh còn thiếu không vượt lời hứa mới (Q9, theo U3-11 b) |

---

### Nhóm A. An toàn: đau và ốm

#### Q1. Dừng buổi vì đau có được mảnh không?
- **Hỏi:** Buổi dừng giữa chừng (đã xong ít nhất 1 bài) được tính 1 buổi nhưng không có mảnh. Vậy người nghe lời app mà dừng vì đau thì thiệt hơn người giấu đau tập nốt. Lại chưa rõ: tuần có một buổi dừng thì buổi tập thêm có bù được mảnh không? 1.6 D đang nói "Tuần này đủ mảnh rồi" dù tuần đó mới có N−1 mảnh.
- **Ví dụ:** Hà hứa 3 buổi. Đang ở bài 4/6 thì gối đau, Hà bấm "Báo đau" rồi dừng. Tuần đó Hà đủ 3 buổi nhưng thiếu 1 mảnh, món về trễ một tuần. Nếu Hà giấu đau, tập nốt 2 bài, thì có mảnh.

| Phương án | Nội dung |
|---|---|
| A | Giữ nguyên: dừng là không có mảnh, không bù. Chỉ sửa chữ ở 1.1 F và 1.6 D thành "đủ buổi rồi". |
| B | Giữ nguyên với buổi dừng, nhưng cho bù: mỗi tuần tối đa N mảnh; tuần có buổi dừng thì một buổi tập trọn vượt lời hứa được mảnh bù. |
| **C (đề xuất)** | Dừng vì an toàn vẫn có mảnh: buổi kết thúc sau khi báo đau ở 1.4b, hoặc qua 6.1, được mảnh như buổi thường. Tự bỏ dở thì giữ luật cũ, không có mảnh. |
| D | Xong từ một nửa số bài là có mảnh, bất kể lý do dừng. |

- **Vì sao chọn C:** không ai được thưởng vì giấu đau. Đây là ngoại lệ hẹp nhất. Khó lách, vì báo đau kéo theo hạ tạ ở các buổi sau (CLAUDE.md:48).
- **Giải quyết:** U1-03, U4-03, U1-05, U4-14 (và câu mở U1 số 2, U3 số 9, U4 số 1).
- **Trái luật đã chốt:** **CÓ** với C và D: CLAUDE.md:35 ("đã xong ít nhất 1 bài thì TÍNH 1 buổi … nhưng KHÔNG cho mảnh đồ"). C chỉ thêm một ngoại lệ cho ca an toàn. B không trái CLAUDE.md, chỉ trái chữ của 1.6 D đã duyệt.
- **Ai quyết:** người dùng.

#### Q2. Ốm hay chấn thương mà đã hết phép thì chuỗi ra sao?
- **Hỏi:**
  - Luật hiện tại: ốm hay chấn thương cũng dùng phép; hết phép vẫn nghỉ được nhưng chuỗi tuần tính lại từ đầu.
  - Mỗi người giữ tối đa 2 phép, mỗi phép một tuần, trong khi chấn thương hay kéo dài 3–6 tuần.
  - Có sẵn đường lách hại sức khoẻ: vào phòng tập làm 1 bài là vẫn được tính 1 buổi.
- **Ví dụ:** Hà đã dùng phép cho chuyến công tác. Hai tuần sau Hà sốt 39 độ. 1.2 khuyên nghỉ và nói "xin nghỉ có phép thì chuỗi vẫn giữ", nhưng Hà không còn phép nên chuỗi 7 tuần về 0. Hà có lý do để đi tập lúc đang sốt.

| Phương án | Nội dung |
|---|---|
| A | Giữ luật. Thêm khung 6.3 "ốm, hết phép" nói thật "sức khoẻ trước, chuỗi sẽ tính lại"; sửa câu ở 1.2. |
| **B (đề xuất)** | Ngoại lệ hẹp: còn phép thì vẫn dùng phép như cũ. Hết phép thì tuần ốm (khai "Đang ốm, có sốt" ở 1.2) hoặc tuần bác sĩ dặn nghỉ (6.2 D) vẫn giữ chuỗi nhưng không có mảnh. Hội thấy nhãn "Nghỉ ốm", người đó không bị tính vào mục tiêu và chuỗi hội. Từ tuần ốm thứ hai liền, app mời xem 6.2 (nên đi khám). |
| C | Ốm và chấn thương không bao giờ tốn phép; phép chỉ dùng cho đi xa, bận việc. |
| D | Cho "vay" phép (số phép âm), trả dần bằng các tuần đủ buổi sau đó. |

- **Vì sao chọn B:** người ốm được bảo vệ đúng lúc cần. Thay đổi ít nhất so với luật đã chốt. Khó lách, vì tuần ốm không có mảnh và cả hội thấy nhãn.
- **Giải quyết:** U3-05, U1-10 (phần hết phép), U3-12 (phần chấn thương dài).
- **Trái luật đã chốt:** **CÓ** với B, C và D: CLAUDE.md:50 ("ốm hay chấn thương cũng dùng phép", "hết phép vẫn nghỉ được nhưng chuỗi tuần tính lại"). B là ngoại lệ hẹp nhất.
- **Ai quyết:** người dùng. D16 xem câu chữ của khung "Nghỉ ốm".

### Nhóm B. Luật tuần, buổi và mảnh

#### Q6. Buổi bỏ dở qua đêm, và "buổi thứ hai trong ngày" là buổi nào?
- **Hỏi:**
  - Buổi bỏ dở chỉ được tính khi người dùng bấm "Kết thúc", và nháp được giữ 7 ngày. Nhờ vậy có thể "vá" tuần đã hụt: ghi 2 set tối Chủ nhật, rồi tập nốt vào tuần sau.
  - CLAUDE.md:44 nói buổi thứ hai trong ngày không tính, không có mảnh. Nhưng chưa nói ba ca: đi bộ buổi sáng có chiếm suất trong ngày không; sáng dừng sau 1 bài rồi tối tập đủ thì sao; nháp còn mở thì sao.
  - 1.1 D không có nút nào cho buổi thứ hai.
- **Ví dụ:** Hà tập 3/6 bài tối Chủ nhật thì app tắt. Sáng Thứ Hai Hà mới bấm "Kết thúc buổi Chủ nhật". Tuần trước thành 3/3 và chuỗi nhảy lên, sau khi hội đã chốt tuần đó là hụt.

| Phương án | Nội dung |
|---|---|
| **A (đề xuất)** | Buổi đã xong ít nhất 1 bài thì tự kết thúc sau 3 tiếng không ghi set, và tính cho ngày bắt đầu, kể cả khi đã sang ngày mới. Người tập từ 23:40 tới 00:30 vẫn tập trọn, buổi tính cho ngày hôm trước (khớp CLAUDE.md:50 "buổi vắt qua tuần tính cho tuần bắt đầu"). Lần mở app sau, app chỉ báo lại. Nháp 0 bài chỉ tập tiếp được trong 3 tiếng đó; quá thì chỉ còn "Bỏ" hoặc "Bắt đầu buổi mới". Mọi phép tính tuần (chuỗi riêng, hội, thử thách) chạy sau bước này. Chỉ buổi tạ đã tính mới chiếm suất trong ngày; đi bộ và nháp thì không. Buổi đã dừng trong ngày thì 1.1 mời "Tập tiếp buổi lúc sáng" (gộp vào cùng buổi) thay vì mở buổi mới. Buổi mới thật sự trong ngày vẫn theo CLAUDE.md:44. |
| B | Giữ như bây giờ: người dùng bấm mới tính, trong vòng 7 ngày. Tuần cũ và hội được tính lại khi bấm (cần thêm luật tính lại cho hội, xem Q16). |
| C | Như A, nhưng buổi tối tập đủ sau buổi sáng đã dừng được "nâng" thành buổi chính, có mảnh. |

- **Vì sao chọn A:** không vá được tuần đã đóng. Hội không phải tính lại. Người mệt chọn đi bộ buổi sáng không mất buổi tạ buổi tối (đúng ý D9). Người dừng vì bận vẫn tập nốt được trong ngày.
- **Giải quyết:** U1-01, U1-02, U3-29, U1-21 (phần ngày của buổi).
- **Trái luật đã chốt:** **CÓ, nhỏ** với A: "Buổi dở giữ 7 ngày" (CLAUDE.md:50) chỉ còn đúng với nháp 0 bài (giữ để xem hoặc bỏ). Phần buổi thứ hai giữ đúng CLAUDE.md:44. C trái CLAUDE.md:44.
- **Ai quyết:** người dùng.

#### Q7. Tuần đầu, và người vào hội giữa tuần, tính thế nào?
- **Hỏi:**
  - Tuần chạy từ Thứ Hai tới Chủ nhật, mỗi ngày tính tối đa một buổi. Người bắt đầu cuối tuần chắc chắn hụt tuần đầu, và theo D12 thì làm đứt chuỗi cả hội ngay hôm vào.
  - Chưa có luật: buổi của người mới tuần đó có góp vào thử thách không, người mới có nhận thưởng hội không.
  - 2.5 ghi "Chuỗi bắt đầu từ tuần này" cả với người đã tập một mình 10 tuần.
- **Ví dụ:** Thảo xong onboarding và vào hội tối Thứ Bảy, hứa 3 buổi. Tuần chỉ còn 2 ngày.

| Phương án | Nội dung |
|---|---|
| **A (đề xuất)** | "Tuần làm quen": tuần bắt đầu dùng app (nếu không bắt đầu từ Thứ Hai) và tuần vào hội không tính vào chuỗi riêng, chuỗi hội và mục tiêu. Buổi vẫn có mảnh, vẫn góp vào thanh thử thách; người mới vẫn nhận thưởng hội. Người đã có chuỗi riêng thì giữ chuỗi, chỉ được miễn chuỗi hội tuần đó. 1.1 ghi "Tuần làm quen · tập được buổi nào hay buổi đó". |
| B | Mục tiêu tuần đầu bằng số ngày còn lại (không quá N), tính như tuần thường. |
| C | Tính như tuần thường (giữ bản mẫu). |

- **Vì sao chọn A:** một luật cho cả hai ca. Người mới không thành "người làm đứt chuỗi". Khớp luật "người vào giữa tuần không đổi mục tiêu tuần đó". Buổi của người mới chỉ giúp hội, không hại.
- **Giải quyết:** U0-03, U2-04, U4-06 (và câu mở U0 số 4, U0 số 7, U1 số 3, U2 số 4, U4 số 4).
- **Trái luật đã chốt:** Không. Khớp CLAUDE.md:45.
- **Ai quyết:** người dùng.

#### Q8. Có hỏi ngày tập cố định không?
- **Hỏi:** App không hỏi người dùng tập vào ngày nào: 0.7 ghi "Ví dụ thôi, ngày tập chủ tự chọn", 5.3 không có chỗ chọn ngày. Vậy mà 1.1 có khung "Hôm nay nghỉ · Buổi kế: Thứ Sáu" và nút "Tập thêm hôm nay". Cùng một nhãn "Tập thêm" đang mang ba nghĩa: có tính buổi, có tính nhưng không mảnh, không tính gì.
- **Ví dụ:** Minh hứa 3 buổi, hay tập Thứ Ba, Năm, Bảy. Đúng sáng Thứ Ba app nói "Hôm nay nghỉ". Nút "Tập thêm" làm Minh tưởng buổi này không có mảnh.

| Phương án | Nội dung |
|---|---|
| A | Thêm bước chọn ngày ở 0.7 và 5.3; "ngày nghỉ" lấy theo lịch đã chọn. |
| **B (đề xuất)** | Không có ngày cố định. Ngày nào tuần chưa đủ buổi cũng là "Vào tập", 1.1 hiện "còn k buổi tuần này". Hôm qua vừa tập thì app gợi ý nghỉ, không chặn. Nhãn "Tập thêm" chỉ dùng cho buổi không tính. |

- **Vì sao chọn B:** bớt một bước, khớp chữ của 0.7, người có lịch thất thường không bị app nói sai, vẫn có lời nhắc hồi phục.
- **Giải quyết:** U0-02, U0-21, U1-18.
- **Trái luật đã chốt:** Không.
- **Ai quyết:** người dùng.

#### Q9. Giảm lời hứa khi đang gom dở một món thì sao?
- **Hỏi:**
  - CLAUDE.md:50: đổi số buổi mỗi tuần thì món đang gom giữ số mảnh cũ, số mới áp dụng từ món sau.
  - Hệ quả: người hạ lời hứa cho vừa sức, đúng như app khuyên, lại nhận món chậm hẳn. Trong khi đó 5.3 nói "Bớt buổi thì không mất gì đâu".
  - Lời hứa mới chỉ có hiệu lực từ Thứ Hai tuần sau.

  (Lỗi đổi lời hứa giữa tuần ra 2–3 món một tuần là lỗi sửa ngay, xem F1.)
- **Ví dụ:** Minh hứa 6, mệt nên hạ xuống 2. Món đang gom mới 1/6, còn thiếu 5 mảnh. Mỗi tuần giờ chỉ có 2 mảnh, nên món đó mất 3 tuần thay vì 1.

| Phương án | Nội dung |
|---|---|
| A | Giữ luật, nhưng 5.3 nói thật: "Chìa khoá còn thiếu 5 mảnh, với 2 buổi/tuần là khoảng 3 tuần." |
| **B (đề xuất)** | Giữ số mảnh đã có. Khi GIẢM lời hứa thì số mảnh còn thiếu không vượt lời hứa mới (1/6 hạ xuống 2 thì chỉ còn thiếu 2). Khi tăng thì giữ như luật. Lời hứa mới vẫn có hiệu lực từ Thứ Hai tuần sau. |
| C | Quay về cách lưu "phần của một món" (tài liệu 06): đổi kiểu gì cũng không nhanh hơn, không chậm hơn. |
| D | Như B, thêm: đổi lời hứa trước buổi đầu tiên của tuần thì áp dụng ngay tuần đó, mỗi tuần đổi tối đa một lần. |

- **Vì sao chọn B:** người giảm tải vì mệt không bị phạt. Không lách được nhờ chốt cứng 1 món/tuần (F1). Chỉ đổi ca giảm lời hứa.
- **Giải quyết:** U1-19, U3-11, U4-15, U4-16.
- **Trái luật đã chốt:** **CÓ** với B, C và D: CLAUDE.md:50 ("món đang gom giữ số mảnh cũ"). B chỉ đổi ca giảm lời hứa. D còn đổi cách 5.3 đã duyệt (luôn áp dụng từ Thứ Hai).
- **Ai quyết:** người dùng.

#### Q11. Gom hết món thì sao?
- **Hỏi:**
  - 6 món thường, mỗi món 3 bản màu, tức 18 lượt gom. Người tập đều hết sạch vào khoảng tuần 24–25, người khác khoảng tuần 27–29 (mô phỏng U4).
  - Lúc đó 1.6b không còn món để bày, nút "Gom món này" không bao giờ sáng, nên màn bị kẹt. Mỗi buổi vẫn sinh 1 mảnh mà không có chỗ vào.
  - Chưa rõ 2 món của bộ khởi đầu có bản màu không.
- **Ví dụ:** An hứa 6, tuần 25 nhận bản màu thứ 18 rồi bị kẹt ở 1.6b.

| Phương án | Nội dung |
|---|---|
| A | Mảnh để dành cho đợt món sau, tối đa đủ một món; có đợt mới thì nhận dần, mỗi tuần một món. |
| **B (đề xuất)** | Ngừng phát mảnh. 1.6 chỉ còn lời khen và chuỗi tuần; 3.1 ghi "Tủ đã đủ, chờ đợt món mới"; 1.6a của bản màu cuối về thẳng 1.1. Đồng thời lên lịch đợt món 2 (đã chốt "đợt sau thêm 4–5 món") trước tuần 20. Bộ khởi đầu không có bản màu. Ghi "mỗi món thường 3 bản màu" vào tài liệu 11. |
| C | Ra đợt món 2 trước khi ai hết món, không cần trạng thái "hết". |

- **Vì sao chọn B:** nói thật và đơn giản. Đợt 2 tới trước khi đa số hết món nên gần như không ai thiệt. Không tạo kho mảnh để rồi "xả" nhiều món một lúc.
- **Giải quyết:** U4-02, U1-13, U2-15 (phần hết bản màu, bộ khởi đầu) (và câu mở U1 số 1, U2 số 12, U4 số 8).
- **Trái luật đã chốt:** Không.
- **Ai quyết:** người dùng.

#### Q17. Lời hứa tối thiểu là 1 hay 2 buổi mỗi tuần?
- **Hỏi:** 0.7 và 5.3 chỉ cho chọn 2–6 buổi. Người chỉ tập được 1 buổi mỗi tuần (một kiểu người có trong BRIEF) buộc phải hứa 2, rồi tuần nào cũng hụt: chuỗi luôn bằng 0, không bao giờ có Kính bơi, không tích được phép. Vì D12, chuỗi của cả hội cũng luôn bằng 0. Cách duy nhất để không kéo hội là tuần nào cũng bấm "Nghỉ".
- **Ví dụ:** Chi chỉ đi tập được sáng Thứ Bảy.

| Phương án | Nội dung |
|---|---|
| A | Giữ tối thiểu 2; ghi vào CLAUDE.md; 0.7 giải thích khi bấm trừ ở mức 2. |
| **B (đề xuất)** | Cho phép 1 buổi: mỗi buổi là một món (thanh 0/1). Buổi tập theo luật có sẵn ở `research/01-programming.md:479`: "Tuần chỉ tập được 1 buổi: chạy 1 buổi full body với 3 bài cốt lõi". |
| C | Cho phép 1 buổi, nhưng mỗi món cần ít nhất 2 mảnh (người hứa 1 nhận món hai tuần một lần). |

- **Vì sao chọn B:** người này có thật trong nhóm. Tập 1 buổi mỗi tuần vẫn giữ được khối cơ (`research/01-programming.md:479`, đã đọc lại). Coi họ là "hụt" mãi và để họ làm đứt chuỗi hội là không công bằng. Luật "ai cũng nhận món nhanh như nhau" vẫn giữ.
- **Giải quyết:** U4-09, câu mở U4 số 10 (các ví dụ "1 buổi/tuần" ở U1-12, U1-19, U3-15, U3-24 xem mục 5).
- **Trái luật đã chốt:** Không. CLAUDE.md chưa chốt mức tối thiểu; con số 2–6 chỉ nằm ở 08 mục 0.7.
- **Ai quyết:** người dùng. Cách tập cho tuần chỉ có 1 buổi đã có luật ở `research/01-programming.md:479`.

### Nhóm C. Phép nghỉ

#### Q10. Phép nghỉ: tích thế nào, có tự dùng không, tập trong tuần nghỉ và huỷ nghỉ ra sao?
- **Hỏi:** Câu "bắt đầu 1 phép, cứ 4 tuần đủ buổi thêm 1, giữ tối đa 2" (CLAUDE.md:50) chưa đủ để code:
  - 4 tuần đó tính cộng dồn hay phải liền nhau? Đang giữ 2 phép thì tuần đủ buổi có bị mất suất không?
  - Phép chỉ có tác dụng khi chủ tự vào xin trong tuần đó. Người ốm nặng hay đi xa quên mở app thì mất chuỗi dù đang giữ 2 phép. Mô phỏng: An mất 6 phép trong 28 tuần vì luôn đủ 2.
  - Buổi tập trong tuần nghỉ "không tính, không có mảnh". Huỷ nghỉ thì phải "đủ 3 buổi từ nay tới Chủ nhật". Người khôn thì xin nghỉ mỗi Thứ Hai, đủ buổi thì huỷ: phép thành bảo hiểm miễn phí.
- **Ví dụ:** Chi xin nghỉ hôm Thứ Hai vì ốm, Thứ Năm khoẻ lại. Hoặc Chi phải dồn 3 buổi vào 4 ngày, hoặc Chi giữ tuần nghỉ và tập mà không có mảnh.

| Phương án | Nội dung |
|---|---|
| A | Giữ cách của bản mẫu, chỉ viết rõ: tích cộng dồn; buổi trong tuần nghỉ không tính, không có mảnh; huỷ nghỉ thì mọi buổi trong tuần được tính lại. |
| **B (đề xuất)** | Tích cộng dồn; đủ 2 phép thì bộ đếm dừng, chạy lại khi còn dưới 2. Tuần kết thúc với 0 buổi mà còn phép thì app tự dùng phép và báo khi quay lại (6.4). Phép tự dùng chỉ giữ chuỗi riêng, không bỏ người đó ra khỏi mục tiêu hay chuỗi hội tuần đó (xem Q3); muốn được bỏ ra khỏi hội thì phải xin trước. Buổi trong tuần nghỉ vẫn có mảnh và vẫn góp cho hội; tập đủ N buổi thì tuần tự thành tuần đạt và phép được trả lại, nên bỏ nút "Huỷ nghỉ". Xin được 2 tuần liền nếu đủ phép. 1.6 báo một dòng khi vừa được cộng phép. |
| C | Như B, nhưng tự dùng phép cho mọi tuần hụt, kể cả tuần có tập (giống "đóng băng chuỗi" của Duolingo). |

- **Vì sao chọn B:**
  - Người ốm hay đi xa không mất chuỗi chỉ vì quên mở app.
  - Không ai bị ép dồn buổi sau khi khỏi bệnh.
  - Hết trò xin rồi huỷ.
  - Đơn giản hơn vì bỏ được một nút.
  - Khác C: tuần có tập mà vẫn hụt thì không tự cứu, nên phép vẫn là thứ dùng khi phải nghỉ.
- **Giải quyết:** U4-05, U4-11, U4-12 (mục 1, 2, 4), U3-14, U3-15, U3-04 (phần luật), U2-08 (mục 3), U1-14 (phần buổi trong tuần nghỉ), U4-19 (mục 2, 6) (và câu mở U3 số 6, U4 số 3, U4 số 11).
- **Trái luật đã chốt:** Không trái chữ CLAUDE.md:50, chỉ làm rõ và thêm luật tự dùng. Đổi hành vi của màn 6.3 đã duyệt ("tuần nghỉ không có mảnh", nút "Huỷ nghỉ"). C đổi bản chất của phép.
- **Ai quyết:** người dùng.

### Nhóm D. Hội

#### Q3. Ai được bỏ ra khỏi mục tiêu và chuỗi của hội trong một tuần?
- **Hỏi:**
  - D12: chuỗi hội chỉ lên khi tất cả đạt, người nghỉ CÓ PHÉP không bị tính (CLAUDE.md:45). Hết phép thì "hội thấy Nghỉ" (CLAUDE.md:50).
  - Màn 6.3 G lại cho người nghỉ không phép cũng ra khỏi mục tiêu và chuỗi hội, và cho xin nghỉ "tuần này" tới tận tối Chủ nhật.
  - Chiều ngược lại: người xin nghỉ giữa tuần bị rút luôn số buổi đã tập khỏi thanh (8/16 thành 7/14), và thanh tụt giữa tuần.
- **Ví dụ:** Tối Chủ nhật hội đang 13/16, Đức mới 0/3 bấm "Nghỉ tuần này". Mục tiêu tụt xuống 13, cả hội "thắng", Đức không làm đứt chuỗi. Đức không mất gì, vì chuỗi riêng của Đức đằng nào cũng đứt.

| Phương án | Nội dung |
|---|---|
| **A (đề xuất)** | Đúng chữ luật đã chốt, thêm vài chốt chặn. Chỉ bốn nhóm được bỏ ra: người nghỉ có phép, người nghỉ ốm (Q2), người đang ở tuần làm quen (Q7), người "Đang vắng" (Q4). Nghỉ không phép vẫn tính như tuần hụt, hội thấy nhãn "Nghỉ". Xin nghỉ "tuần này" chỉ nhận khi tuần còn kịp đủ (số ngày còn lại không ít hơn số buổi còn thiếu). Buổi đã tập trước khi xin vẫn nằm trên thanh. Mục tiêu chỉ giảm, không tăng. Thử thách đã đủ thì không mở lại. Người rời hội giữa tuần vẫn được tính tới hết tuần đó, để không ai rời rồi vào lại để né. Phép do app tự dùng sau khi tuần đã kết thúc (Q10) chỉ giữ chuỗi riêng; với hội, tuần đó vẫn là tuần hụt. |
| B | Theo 6.3 G: ai bấm "Nghỉ" cũng được bỏ ra, nhưng tối đa 1 tuần không phép mỗi 8 tuần. |
| C | Theo 6.3 G, không giới hạn. |

- **Vì sao chọn A:** công bằng với người tập thật. Không cứu được chuỗi hội bằng một cú bấm tối Chủ nhật. Người ốm đã được bảo vệ ở Q2, nên không ai bị ép tập.
- **Giải quyết:** U2-03, U3-03, U4-04, U4-20 (phần mục tiêu đổi giữa tuần), U2-07 (phần rời giữa tuần, vào lại để né), U3-20 (phần xin nghỉ giữa tuần), U2-10 (phần cả hội cùng nghỉ: khi mọi người đều được bỏ ra thì chuỗi hội đứng yên) (và câu mở U2 số 2, U2 số 3, U3 số 4, U4 số 2, U4 số 5).
- **Trái luật đã chốt:** Không với A, vì A đúng chữ CLAUDE.md:45 và :50; màn 6.3 G phải sửa theo. B và C **có**: mở rộng phần miễn trừ của D12 (CLAUDE.md:45).
- **Ai quyết:** người dùng.

#### Q4. Người bỏ app thì hội làm gì; người lập hội được quyền gì?
- **Hỏi:**
  - Không ai gỡ được một thành viên. Người bỏ app nằm mãi trong hội với 0 buổi: theo D12 chuỗi hội không bao giờ lên lại, và người đó chiếm một trong 10 chỗ.
  - Khôi phục máy mà chưa nối Google thì vào lại thành thành viên mới, nên "bản cũ" của chính người đó cũng thành người bỏ app.
  - Người lập hội bỏ app thì không ai đổi được tên và mã hội.
  - Bình luận bị báo "báo cho người lập hội", nhưng không màn nào cho người lập hội thấy.
  - Chưa có luật cho người cuối cùng rời hội, cho bài cũ của người đã rời, và chưa có cách nào xoá dữ liệu của mình.
- **Ví dụ:** Lan đổi máy, chưa nối Google, vào lại bằng mã. Hội có hai Lan, Lan cũ đứng 0/4 mãi mãi.

| Phương án | Nội dung |
|---|---|
| A | Chỉ thêm quyền: người lập hội gỡ được thành viên ở 2.5, có xác nhận. |
| B | Chỉ thêm luật tự động. Thành viên 0 buổi và không mở app 2 tuần liền thành "Đang vắng": không tính vào mục tiêu, chuỗi hội; tập lại là tính lại. Vắng 8 tuần thì tự rời hội. Người lập hội vắng 3 tuần thì quyền tự chuyển cho người vào sớm nhất còn hoạt động. |
| **C (đề xuất)** | Cả A và B, cộng thêm: (1) người lập hội thấy dải "Có 1 bình luận bị báo" ở 2.1 và chọn "Giữ lại" hoặc "Gỡ"; bình luận của chính người lập hội bị báo thì chuyển cho người vào sớm nhất; (2) người cuối cùng rời thì hội đóng, mã hết dùng; (3) người rời hội thì bài cũ vẫn giữ dưới tên họ; (4) thêm "Xoá dữ liệu của tôi" ở 5.8 với hai mức: chỉ máy này, hoặc cả hội và Google (mức này xoá luôn bài và bình luận của người đó). |
| D | Không thêm gì; chấp nhận hội có thể kẹt. |

- **Vì sao chọn C:** hội nhỏ cần lối thoát khi có người bỏ đi. Luật tự động giúp khỏi phải "đuổi" bạn bè. Người lập hội có đúng mức quyền tối thiểu để xử lý báo cáo, đúng như D10 đã hứa.
- **Giải quyết:** U2-01, U3-01 (phần hội), U3-12 (phần hội), U2-05, U2-07 (phần người cuối cùng, chuyển quyền khi vắng, bài cũ), U0-20 (phần hội 0 người), U3-10 (và câu mở U2 số 1, U2 số 13, U3 số 5).
- **Trái luật đã chốt:** Không trái chữ, nhưng **mở rộng** CLAUDE.md:45 ở ba chỗ:
  - D12 chỉ miễn người nghỉ có phép; C thêm "Đang vắng".
  - Người lập hội chỉ được đổi tên và mã; C thêm quyền gỡ thành viên và xử lý báo cáo.
  - Quyền chỉ chuyển khi người lập hội rời; C thêm trường hợp người lập hội vắng.
- **Ai quyết:** người dùng.

#### Q13. Chuỗi hội có giữ luật "tất cả đều đạt" (D12) không?
- **Hỏi:**
  - Thử thách tuần cần 80% tổng lời hứa, còn chuỗi hội cần 100% số người. Mô phỏng 5 người trong 12 tuần: thử thách đạt 10/12 tuần, nhưng chuỗi hội chưa bao giờ vượt 2.
  - Cùng một tuần, quạt quay ("cả hội làm được rồi") mà chuỗi hội vẫn đứt vì một người. 2.1 nêu tên người đang thiếu ngay dưới câu "Cả hội đạt tuần khi ai cũng đủ lời hứa".
  - Chưa rõ chuỗi hội lên số lúc nào; chuỗi riêng thì "nhảy ngay" khi đủ buổi.
- **Ví dụ:** 2.3 D: quạt quay sáng Thứ Bảy với 16/16 buổi, trong khi Lan mới 3/4 và Đức 1/3. Nếu hai người không tập nốt, chuỗi hội vẫn đứt.

| Phương án | Nội dung |
|---|---|
| **A (đề xuất)** | Giữ D12, kèm các lưới an toàn ở Q2, Q3, Q4, Q7, Q17 để bớt các lần đứt "oan". 2.1 không nêu tên người còn thiếu, chỉ ghi "còn 2 người chưa đủ". Chuỗi hội lên số ngay khi người cuối cùng đủ buổi, chỉ đứt khi chốt tuần. Xem lại sau 4 tuần thử với nhóm thật (D15). |
| B | Chuỗi hội là số tuần liền cả hội đạt thử thách: một con số, một câu chuyện. |
| C | Chuỗi hội đạt khi từ 80% số người đạt (đề xuất cũ của Fable). |

- **Vì sao chọn A:** đây là luật người dùng đã chốt, và chưa có dữ liệu thật để đổi. Cần nói thẳng: các lưới ở Q2–Q7 chỉ bớt những lần đứt "oan" (ốm, người mới, người bỏ app). Trong mô phỏng, phần lớn tuần chuỗi hội về 0 là do một người hụt thật (Em ở các tuần 1, 2, 3, 4, 7, 10), nên chuỗi hội nhiều khả năng vẫn thấp. Không nêu tên thì người đó bớt bị dồn ép. Nếu sau vòng thử 4 tuần chuỗi hội vẫn gần 0, chọn lại giữa B và C.
- **Giải quyết:** U4-10, U2-11 (phần lúc lên số) (và câu mở U2 số 9, U4 số 6).
- **Trái luật đã chốt:** Không với A. B và C **có**: CLAUDE.md:45, D12 "Tất cả mọi người trong hội đạt mục tiêu riêng".
- **Ai quyết:** người dùng.

#### Q14. Thử thách tuần: buổi nào được góp, làm tròn thế nào, hội nhỏ ra sao?
- **Hỏi:**
  - Buổi vượt lời hứa có được góp vào thanh và vào % xếp hạng không?
  - Bản mẫu luôn làm tròn lên, nên hội nhỏ phải đạt 100%. Ví dụ hội 2 người hứa 2 và 2: 80% của 4 là 3,2, làm tròn lên thành 4.
  - Hội 1 người tự thắng là có món "cả hội".
- **Ví dụ:** An hứa 6, đã báo đau và dừng một buổi. Chủ nhật An tập buổi thứ 7. Nếu buổi này được góp, nó quyết định cả hội thắng hay thua, nên người vừa đau có lý do để tập thêm.

| Phương án | Nội dung |
|---|---|
| **A (đề xuất)** | Mỗi người góp tối đa bằng lời hứa của mình; % tối đa là 100%, ai đủ thì đồng hạng. Buổi dừng giữa chừng có được góp. Mục tiêu = 80% tổng lời hứa, làm tròn XUỐNG, tối thiểu 1. Thử thách và chuỗi hội chỉ chạy khi có từ 2 người đang được tính. Thẻ ghi số thật: "Mục tiêu 15 trên 19 buổi đã hứa" (80% của 19 là 15,2, làm tròn xuống thành 15; bản mẫu đang ghi 16, nên các số mẫu ở 2.1 và 2.3 phải sửa theo). |
| B | Mọi buổi được tính đều góp, không có trần; làm tròn lên như bản mẫu. |
| C | Như A, nhưng làm tròn lên. |

- **Vì sao chọn A:** không ai bị kéo đi tập thêm để cứu hội. Bảng hội không thành cuộc đua khối lượng (tài liệu 06, luật 13). Hội nhỏ vẫn còn dư một buổi. Tỉ lệ 80% vẫn chỉnh được sau khi thử với nhóm thật (D11, D15).
- **Giải quyết:** U2-08 (mục 1, 2), U4-08, U2-10, U4-20 (phần làm tròn), U4-17 (phần hội 1 người), U4-19 (mục 5) (và câu mở U1 số 5, U2 số 6, U2 số 8).
- **Trái luật đã chốt:** Không. CLAUDE.md:45 ghi "80% tổng lời hứa (tạm)", không nói làm tròn thế nào.
- **Ai quyết:** người dùng.

#### Q16. Tuần của hội chốt lúc nào; tin giờ trên máy tới đâu?
- **Hỏi:**
  - Chuỗi riêng tính trên máy, còn hội phải chốt kết quả tuần. Trên iPhone, app chỉ gửi dữ liệu khi đang mở. Buổi về muộn có đổi kết quả tuần đã chốt, và có được ăn mừng bù không?
  - Người chỉnh lùi ngày giờ điện thoại để ghi bù vào tuần đã hụt thì sao?
  - Người bay sang múi giờ khác thì tuần tính theo giờ nào?
- **Ví dụ:** Minh tập buổi thứ 3 tối Chủ nhật ở phòng không có mạng, Thứ Ba mới mở app. Hội đã chốt 15/16, "quạt chờ thêm một tuần".

| Phương án | Nội dung |
|---|---|
| **A (đề xuất)** | Kết quả tuần của hội tạm chốt lúc 00:00 Thứ Hai. Tới hết Thứ Hai vẫn nhận buổi của tuần trước gửi muộn; 2.1 hiện "đang chờ Minh gửi" thay vì "hụt". Sau đó chốt hẳn, không mở lại; buổi về sau chỉ vào nhật ký riêng. Ngày và tuần của một buổi theo giờ địa phương lúc bắt đầu, lưu kèm múi giờ. Giờ máy lùi về trước buổi mới nhất đã ghi thì app báo một dòng và không cho tính vào tuần đã chốt. Tin nhau, không dùng giờ máy chủ. |
| B | Chờ tối đa 7 ngày; dữ liệu về thì tính lại và ăn mừng bù. |
| C | Chốt cứng lúc 00:00 Thứ Hai; buổi về muộn không tính cho hội. |
| D | Như A, nhưng dùng giờ máy chủ khi có mạng để chặn lách. |

- **Vì sao chọn A:** một ngày đệm là đủ cho người quên mở app sau buổi tối Chủ nhật. Hội không phải tính lại một kết quả đã ăn mừng. Chống lách vừa đủ cho một nhóm bạn.
- **Giải quyết:** U3-19, U3-20, U2-08 (mục 4) (và câu mở U1 số 4, U1 số 7, U2 số 7, U3 số 1, U3 số 2, U4 số 7).
- **Trái luật đã chốt:** Không.
- **Ai quyết:** người dùng.

#### Q18. Thắng thử thách từ lần thứ hai trở đi thì được gì?
- **Hỏi:**
  - Bản đầu chỉ có một phần thưởng hội: Băng tay "Hội mình", phát ở lần thắng đầu. Mô phỏng: hội thắng ngay tuần 1, sau đó thắng thêm 9 tuần mà không có luật thưởng nào.
  - Người vào hội sau lần thắng đầu thì không bao giờ có băng tay.
  - Tài liệu 08 có ghi "MVP: 3 thử thách × 2 cảnh" (quạt trần, tấm rèm, cửa kho), nhưng mới làm cảnh quạt.
- **Ví dụ:** Dũng vào hội tuần 3. 3.1 của Dũng ghi "Chưa có · Thử thách hội" mãi mãi.

| Phương án | Nội dung |
|---|---|
| **A (đề xuất)** | Bản đầu chỉ có cảnh quạt. Các lần thắng sau chạy cảnh ăn mừng ngắn (nhịp 1), không có món. Ai chưa có băng tay (người vào sau) thì nhận ở lần thắng kế tiếp. Thêm khung 2.3 "tuần sau khi đã thắng" và khung 2.3a "chủ đã có băng tay". |
| B | Xoay vòng 3 cảnh như tài liệu 08 (thêm 2 cảnh render: tấm rèm, cửa kho), không có món. |
| C | Mỗi lần thắng thêm một bản màu băng tay. |

- **Vì sao chọn A:** ít việc render nhất cho bản đầu, ai rồi cũng có băng tay, không phải vẽ thêm món.
- **Giải quyết:** U2-06, U4-17 (và câu mở U2 số 5, U4 số 9).
- **Trái luật đã chốt:** Không.
- **Ai quyết:** người dùng.

### Nhóm E. Phần thưởng

#### Q15. Thứ đã nhận có bị lấy lại, hay nhận lần hai không?
- **Hỏi:** Lịch sử có thể đổi sau khi quà đã phát: xoá buổi cũ, sửa số ở 4.3, gộp dữ liệu khi khôi phục, chuỗi đứt rồi chạm lại mốc, tắt tủ đồ. Bốn ví dụ:
  1. Bảo đứt chuỗi ở tuần 9, tới tuần 13 lại đủ 4 tuần liền. 1.6c có trao Kính bơi lần hai không? 4.1 vẫn ghi "Mốc tiếp theo: 4 tuần liền".
  2. Hà xoá buổi 9/10, đúng buổi có kỷ lục đầu tiên. Tạ lon sữa, huy hiệu "Buổi thứ 10" và phép đã cộng nhờ tuần đó thì sao?
  3. Gõ nhầm 125 thay cho 12,5 kg thì thành kỷ lục giả, và Tạ lon sữa đã trao thì không lấy lại được.
  4. Tắt tủ đồ 3 tuần thì 9 buổi đó không có mảnh, mất hẳn.

| Phương án | Nội dung |
|---|---|
| **A (đề xuất)** | Tách "lịch sử" và "sổ thưởng".<br>• **Lịch sử** luôn tính lại: buổi, chuỗi hiện tại, số buổi, gợi ý tạ.<br>• **Sổ thưởng** chỉ ghi thêm, không thu hồi: món, mốc, huy hiệu, phép đã cộng, kết quả tuần của hội, băng tay. Mỗi mốc chỉ phát một lần trong đời. "Mốc tiếp theo" là mốc chưa có gần nhất.<br>• Kỷ lục chỉ sinh ra lúc đang tập. Sửa số ở 4.3 không sinh kỷ lục, quà hay bài đăng. Quà kỷ lục và bài đăng chốt ở 1.6 theo số cuối cùng.<br>• Xoá buổi chỉ bớt mảnh của món đang gom, không xuống dưới 0.<br>• Tắt tủ đồ chỉ là ẩn: mảnh, quà mốc, băng tay vẫn tích ngầm, bật lại là thấy đủ. |
| B | Mọi thứ tính lại theo lịch sử, kể cả thu hồi món và huy hiệu. |
| C | Như A, trừ phần tủ đồ: tắt tủ đồ thì không gom mảnh, như 1.6 khung "Tủ đồ đang tắt"; 5.8 phải cảnh báo lúc tắt. |

- **Vì sao chọn A:** khớp luật đã chốt "món đã ghép giữ nguyên, chỉ bớt mảnh". Không ai mất đồ vì một cú bấm. Không lách được, vì sửa số không sinh quà.
- **Giải quyết:** U4-07, U3-27, U3-28 (phần quà), U1-08 (phần quà), U4-13, U3-26, U2-16, U3-25, U4-21, U2-08 (mục 5), U4-25 (phần sửa số) (và câu mở U1 số 6, U3 số 10).
- **Trái luật đã chốt:** Không, khớp CLAUDE.md:48. A đổi chữ của 1.6 khung "Tủ đồ đang tắt" và của 5.8 đã duyệt.
- **Ai quyết:** người dùng.

#### Q19. Kỷ lục đầu tiên và huy hiệu số buổi đếm thế nào?
- **Hỏi:**
  - Chưa có định nghĩa "kỷ lục". Nếu buổi đầu của mỗi bài cũng tính, Tạ lon sữa (món hiếm) rơi ngay tuần 1 cho mọi người, trong khi danh mục 11 ước "tuần 2–5".
  - Huy hiệu "Buổi thứ 50" ở 4.7 ghi "Tập đủ 50 buổi tạ · 20/50", trong khi 4.2 đếm 21 buổi tạ.
  - Đếm mọi buổi thì người tập 7 ngày mỗi tuần lên huy hiệu nhanh gấp ba người hứa 2.
  - Người tập tay không thì kỷ lục tính bằng gì?
- **Ví dụ:** An lần đầu làm squat 12,5 kg × 10. Lần thứ hai làm × 11: đó đã là "kỷ lục đầu tiên" chưa?

| Phương án | Nội dung |
|---|---|
| **A (đề xuất)** | Lần đầu làm một bài là mốc gốc, chưa phải kỷ lục. Kỷ lục là vượt mốc của chính bài đó ở các buổi sau. Bài tay không thì tính theo số lần hoặc thời gian giữ. Huy hiệu số buổi chỉ đếm buổi được tính vào lời hứa (tối đa N mỗi tuần), chữ ghi "50 buổi giữ lời". |
| B | Như A, nhưng kỷ lục đầu tiên chỉ tính sau giai đoạn học kỹ thuật (từ tuần 5), để Tạ lon sữa thật sự hiếm. |
| C | Đếm mọi buổi tạ (giữ như hiện tại), chỉ sửa chữ cho khớp số. |

- **Vì sao chọn A:** rõ ràng, khớp tinh thần "không đua khối lượng", người mới vẫn có quà sớm.
- **Giải quyết:** U4-25, U3-35, U4-26, U0-10 (phần kỷ lục ngày đầu) (và câu mở U0 số 6).
- **Trái luật đã chốt:** Không.
- **Ai quyết:** người dùng.

#### Q20. Mốc 12 và 26 tuần chỉ tính chuỗi liền?
- **Hỏi:** Danh mục chốt 3 mốc chuỗi liền 4/12/26 tuần (CLAUDE.md:43). Người hay hụt gần như không bao giờ tới được Huy chương và Vương miện. Tài liệu 06 cũ từng có đường cộng dồn "để người từng đứt chuỗi vẫn tới được món huyền thoại", nhưng danh mục 11 đã bỏ.
- **Ví dụ:** Bảo đạt 9/12 tuần, chuỗi dài nhất chỉ 4 tuần.

| Phương án | Nội dung |
|---|---|
| **A (đề xuất)** | Giữ như đã chốt. Các lưới ở Q2 và Q10 (ốm, tự dùng phép) đã làm chuỗi dài bền hơn. Xem lại sau vòng thử 4 tuần. |
| B | Thêm đường cộng dồn với con số lớn hơn: 20 tuần đạt cộng dồn cũng mở Huy chương, 40 tuần mở Vương miện. |

- **Vì sao chọn A:** giữ D3 đã chốt; hai món huyền thoại vốn dành cho người tập đều.
- **Giải quyết:** U4-18.
- **Trái luật đã chốt:** Không với A. B **có**: CLAUDE.md:43 ("3 mốc streak theo phương án A").
- **Ai quyết:** người dùng.

### Nhóm F. Dữ liệu và cài đặt

#### Q5. Khôi phục: chuỗi, tủ đồ và chỗ trong hội lấy từ đâu?
- **Hỏi:**
  - CLAUDE.md:50: khôi phục thì chuỗi "tính lại từ lịch sử đã gộp"; không nối Google thì vào lại hội là thành viên mới.
  - File sao lưu luôn cũ hơn thực tế (nhắc 2 tuần hoặc 1 tháng một lần). Tính lại từ lịch sử thì gần như lần nào cũng gặp một tuần "hụt" và chuỗi về 0.
  - Người chỉ nối Google, không có file, thì lấy lại được chuỗi nhưng tủ đồ trống. Kính bơi và Tạ lon sữa là món một lần, không bao giờ lấy lại được.
  - Chưa có luật cho hai máy cùng một tài khoản Google, và cho việc gộp hồ sơ, bạn đồng hành, phép, mảnh.
- **Ví dụ:** Hà sao lưu ngày 13/11, ngày 25/11 iPhone tự xoá dữ liệu. Khôi phục xong, tuần 16–22/11 không có buổi nào trong file nên chuỗi 6 tuần về 0, dù Hà đã tập đủ. Màn xem trước 5.6a B lại vẫn ghi "6 tuần liền".

| Phương án | Nội dung |
|---|---|
| A | Giữ luật, chỉ sửa chữ cho thật: 5.6a B hiện số chuỗi sẽ có sau khi khôi phục; 6.10 nói rõ tủ đồ không về theo Google. |
| **B (đề xuất)** | File và Google cùng mang một "sổ tóm tắt" nhỏ: chuỗi tính tới ngày sao lưu, số phép, các mốc đã nhận, danh sách món đã có.<br>• Khôi phục thì giữ nguyên các tuần trước ngày sao lưu.<br>• Các tuần từ ngày sao lưu tới ngày khôi phục: người đã nối Google (cùng danh tính trong hội) thì lấy theo kết quả tuần hội đã ghi cho chính mình; người chỉ có file (vào lại là thành viên mới, hội không còn nối được với bản cũ) thì chuỗi đứng yên, không tính hụt.<br>• Vẫn giữ "không nối Google = thành viên mới"; bản cũ tự thành "Đang vắng" (Q4).<br>• Một tài khoản Google chỉ có một máy đang dùng; đăng nhập máy mới thì máy cũ chỉ còn xem.<br>• Dữ liệu gộp theo một bảng: nhật ký thì hợp lại, số suy ra thì tính lại, lựa chọn (hồ sơ, bạn đồng hành, lịch) thì hỏi một câu, sức khoẻ thì lấy bên thận trọng hơn. |
| C | Như B, và file mang thêm "mã nhận lại chỗ": khôi phục từ file cũng về đúng chỗ cũ trong hội, không thành người mới. |

- **Vì sao chọn B:** không ai mất chuỗi vì lỗi của máy. Vẫn đơn giản, chỉ thêm một sổ nhỏ. Không lách được, vì sổ chỉ ghi những gì đã có.
- **Giải quyết:** U3-02, U2-09, U3-01 (phần khôi phục), U3-07, U0-08 (phần hồ sơ cũ trên Google gặp hồ sơ mới trên máy), U3-08 (phần hai máy) (và câu mở U2 số 11, U3 số 3).
- **Trái luật đã chốt:** **CÓ, một phần.**
  - B đổi "chuỗi tuần tính lại từ lịch sử đã gộp" (CLAUDE.md:50) cho các tuần trước ngày sao lưu và cho quãng trống.
  - C đổi thêm "Không nối Google thì vào lại hội là thành viên mới" (CLAUDE.md:50).
- **Ai quyết:** người dùng. Phần hành vi của iOS cần phép thử B0 xác nhận.

#### Q12. iPhone: có giữ nút "Để sau" ở bước cài app không?
- **Hỏi:**
  - Trên iPhone, bản cài ra màn hình chính có kho dữ liệu riêng, không chung với Safari hay với trình duyệt trong Zalo.
  - Bấm "Để sau" rồi dùng app trong trình duyệt thì khi cài thật sẽ mất hết.
  - Dòng "Khôi phục dữ liệu" ở 0.1 cũng đứng trước bước cài.
- **Ví dụ:** Lan mở link bạn gửi trong Zalo, bấm "Để sau", tập 3 tuần ngay trong Zalo. Khi cài app thật, app mở ra như người mới: mất nhật ký, chuỗi, tủ đồ, và vào lại hội là thành viên mới.

| Phương án | Nội dung |
|---|---|
| **A (đề xuất, dùng cho tới khi có kết quả B0)** | Trong trình duyệt nhúng (Zalo, Messenger) bỏ "Để sau", chỉ còn "Chép đường dẫn". Ở Safari, "Để sau" nói rõ "dữ liệu sẽ không theo sang bản cài". "Khôi phục dữ liệu" chỉ hiện sau khi đã cài. Thẻ "Cài app" ở 5.1 dẫn qua Sao lưu → Cài → Khôi phục. Máy tính vẫn chặn như 0.2 hiện nay. |
| B | Bỏ hẳn "Để sau" khi iPhone chưa cài. |
| C | Giữ nguyên. Chỉ hợp lý nếu B0 chứng minh dữ liệu Safari theo sang bản cài. |

- **Vì sao chọn A:** an toàn dữ liệu là mặc định, mà người chỉ muốn xem thử vẫn xem được.
- **Giải quyết:** U0-01 (và câu mở U0 số 1, U0 số 9).
- **Trái luật đã chốt:** Không.
- **Ai quyết:** người dùng, sau phép thử B0.

### Nhóm G. Ba lựa chọn nhỏ

#### Q21. Ba lựa chọn nhỏ

| Mã | Câu hỏi và ví dụ | Phương án | Đề xuất và lý do | Giải quyết | Trái luật? |
|---|---|---|---|---|---|
| Q21a | Hai người trong hội được trùng cả bạn đồng hành lẫn màu không? Khăn Bạc hà là mặc định, nên hội 6 người rất dễ có hai Khăn Bạc hà, mà 2.3 lại tô thanh theo màu từng người. | A: cho trùng; 0.14b gợi ý nhẹ "Hội đã có một Khăn Bạc hà, chủ đổi màu không?"; mọi màn phân biệt người bằng tên. B: cấm trùng, bắt đổi màu khi vào hội. | **A.** Không chặn ai vào hội; ai muốn khác thì vẫn còn 18 cặp để chọn. | U0-13 | Không |
| Q21b | Có đòi mức dụng cụ tối thiểu không? Người tập ở nhà không tích món nào ở 0.11, chọn "Không mang gì" ở 0.13: buổi Kéo hầu như không có bài. | A: không chặn, nói thật nhóm động tác nào không có bài và gợi ý khung toàn thân (F28). B: bắt có ít nhất một dây kháng lực hoặc một cặp tạ tay. | **A.** Đơn giản, không chặn người mới, vẫn nói thật. | U0-16 | Không |
| Q21c | Lời mời có kèm địa chỉ web của app không? Bảng chia sẻ chỉ gửi "X7K-DH2" và tên hội. App là PWA, không có trên chợ ứng dụng, nên người nhận không biết mở ở đâu. | A: kèm địa chỉ web của app; vẫn không có nội dung tập nào ra ngoài. B: chỉ gửi mã như đã chốt. | **A.** Không có địa chỉ thì người được mời bị kẹt ngay từ bước đầu. Địa chỉ app không phải bài đăng. | U2-13 (câu mở U2 số 10) | **Có** với A: CLAUDE.md:45 "chỉ gửi mã mời". Đây là ngoại lệ hẹp. |

### Nhóm H. Cần người rà sức khoẻ (D16)

Bốn quyết định này cần chuyên môn, nên gửi cho người rà (D16) chứ không hỏi người dùng. Mỗi mục ghi rõ phần nào người dùng vẫn phải chọn.

#### Q22. Chế độ nhẹ cụ thể là gì; lời hứa của người có vấn đề sức khoẻ? (D16, người dùng quyết phần lời hứa)
- **Hỏi:**
  - 0.8a hứa "tạ nhẹ hơn, nghỉ lâu hơn, dừng trước khi mệt", nhưng chưa có luật nào cho chế độ nhẹ, và không màn nào trong vòng tập hằng ngày (1.1–1.6) cho thấy nó đang chạy.
  - Lời hứa tuần chọn ở 0.7, trước câu hỏi sức khoẻ ở 0.8. Người ở chế độ nhẹ vẫn chịu đủ sức ép của chuỗi, mảnh và xếp hạng.
  - Người mang bầu chọn "Tôi đã hỏi bác sĩ, được tập" thì vào bài thường.
- **Ví dụ:** Người bị huyết áp cao hứa 6 buổi × 90 phút ở 0.7, trả lời "Có" ở câu 1, chọn chế độ nhẹ. 0.15 vẫn hiện lời hứa 6 buổi.

| Phương án | Nội dung |
|---|---|
| **A (đề xuất)** | D16 viết luật chế độ nhẹ: trần cường độ, không tự tăng tạ nhanh, không ăn mừng kỷ lục về kg. Khi bật chế độ nhẹ, app đề nghị lời hứa tối đa 3 buổi; người dùng vẫn tự quyết. Người mang bầu và sau sinh giữ chế độ nhẹ kể cả khi đã hỏi bác sĩ. |
| B | Đưa 0.8 lên trước 0.7, để lời hứa được chọn sau khi đã biết sức khoẻ. |
| C | Chỉ viết luật chế độ nhẹ, không đụng tới lời hứa. |

- **Giải quyết:** U0-05, U0-09.
- **Trái luật đã chốt:** Không. B đổi thứ tự màn đã duyệt, không trái CLAUDE.md.

#### Q23. Sàng lọc: người mới mổ, vùng đau ngoài bốn vùng, mang bầu, tuổi (D16, người dùng quyết tuổi tối thiểu)
- **Hỏi:**
  - Câu 6 "mới mổ, mới chấn thương" bị loại khỏi đường sang 0.8a (`text/0.8.txt:89–90`).
  - 0.9 chỉ có vai, lưng dưới, cổ tay, gối. Chọn "Không đau chỗ nào" là app coi như khoẻ hoàn toàn.
  - Tuổi là ô bắt buộc (13–90) nhưng không luật nào dùng tới.
  - Câu "đang mang bầu" hỏi cả người chọn Nam.
- **Ví dụ:** Người mổ ruột thừa 5 tuần trước đi thẳng vào bài thường. Em 14 tuổi chọn được "Sức mạnh, 6 buổi". Ông 68 tuổi trả lời toàn "Không" thì nhận chương trình như người 25 tuổi.

| Phương án | Nội dung |
|---|---|
| **A (đề xuất)** | Tách câu 6: "mới mổ" sang 0.8a, "chấn thương" sang 0.9. 0.9 thêm "Chỗ khác" (cổ, khuỷu, hông, mắt cá). Vào từ câu 6 mà chọn "Không đau chỗ nào" thì hỏi lại một câu. Tuổi tối thiểu 16. Từ 65 tuổi thì gợi ý chế độ nhẹ và hỏi bác sĩ, không chặn. Ẩn câu 5 khi giới tính là Nam. |
| B | Như A, nhưng tuổi tối thiểu 18. |
| C | Bỏ ô tuổi, vì không luật nào dùng. |

- **Giải quyết:** U0-06, U0-17 (và câu mở U0 số 10).
- **Trái luật đã chốt:** Không.

#### Q24. Ngưỡng đau và dấu hiệu nguy hiểm (D16)
- **Hỏi:**
  - Ở 1.2a và 1.4b, đau âm ỉ từ mức 5 tới mức 10 đều chỉ ra "đổi sang bài không đau cùng kiểu" rồi tập tiếp.
  - "Ngực · hơi ê · âm ỉ" ra kết quả "Tập bình thường".
  - "Chững từ 3 tuần" (CLAUDE.md:48) đang đếm cả tuần nghỉ ốm, nên người vừa ốm dậy bị coi là chững.
  - Chưa rõ người khai vùng đau ở 0.9 có bị hỏi 1.2a mỗi ngày không.
- **Ví dụ:** Lưng dưới "Rất đau 9–10/10", kiểu âm ỉ: app vẫn cho tập, chỉ đổi bài.

| Phương án | Nội dung |
|---|---|
| **A (đề xuất)** | Mức 7–10, bất kể kiểu đau: không tập vùng đó hôm nay và mời xem 6.2. Đau ngực luôn sang 6.1 (nối màn ở F6). Đếm "chững" theo số buổi có bài đó (ví dụ 6 buổi), bỏ tuần nghỉ. Vùng khai ở 0.9 chỉ được hỏi lại khi gần đây có báo đau. |
| B | Mức 5–10 đều dừng vùng đó hôm nay. |
| C | Giữ như bản mẫu. |

- **Giải quyết:** U1-04 (phần ngưỡng), U3-32 (và câu mở U0 số 8).
- **Trái luật đã chốt:** Không. CLAUDE.md:48 tự ghi "chờ rà chuyên môn".

#### Q25. Mức tạ mở đầu, giai đoạn học kỹ thuật, quay lại sau khi vắng lâu (D16)
- **Hỏi:**
  1. **Mức tạ mở đầu.** Chưa có bảng mức tạ mở đầu theo giới tính và cân nặng, dù 0.5 nói hỏi để "chọn mức tạ mở đầu"; cũng chưa có mức cho "Không muốn nói" hay khi bỏ trống cân. Người chọn "Đã tập" vào thẳng bài 3–6 lần mà app không biết họ đang nâng bao nhiêu.
  2. **Giai đoạn học kỹ thuật.** 4 tuần được tính theo tuần lịch: người hứa 2 mà mỗi tuần chỉ tới 1 buổi thì "xong" sau 4 buổi và được khen "đã quen động tác". Người đổi trình độ giữa chừng thì sao?
  3. **Vắng lâu.** Vắng hơn 56 ngày thì bộ máy hạ tạ 50–60%, nhưng màn 6.6 để tới v1.1. 6.4 C ghi ba con số khác nhau.
- **Ví dụ:** Người tập 3 năm, nghỉ 2 năm, chọn "Đã tập" vì thấy đúng hơn "Mới tập". App gợi ý bài nặng với mức tạ đoán.

| Phương án | Nội dung |
|---|---|
| **A (đề xuất)** | D16 cùng `research/01` viết bảng mức mở đầu, kể cả cho "Không muốn nói" và khi bỏ trống cân. Người "Đã tập" được hỏi mức đang nâng ở lần đầu gặp mỗi bài chính. Giai đoạn học kỹ thuật kết thúc khi đủ 4 tuần VÀ ít nhất 8 buổi; chưa đủ thì tự kéo dài, tối đa 8 tuần như `research/01`. 6.4 có khung "vắng lâu": tạ về khoảng một nửa, 2 set. Mọi con số để trong file cấu hình (D15). |
| B | Giữ tính theo tuần lịch, chỉ viết bảng mức mở đầu. |

- **Giải quyết:** U0-10 (phần mức mở đầu), U0-26 (phần người nghỉ lâu), U3-23 (phần chuyên môn), U3-24, U3-12 (phần con số), U3-33 (phần con số) (và câu mở U0 số 5, U3 số 7).
- **Trái luật đã chốt:** Không.

---

## 3. Lỗi sửa được ngay

Không cần người dùng chọn: lỗi bản mẫu, trạng thái còn thiếu, hoặc tài liệu lệch CLAUDE.md. Mục nào cần D16 duyệt lời thì có ghi chú. Mục nào chạm tới một Q thì chỉ sửa phần không phụ thuộc vào Q đó.

| Mã | Mức | Lỗi | Màn | Sửa | Nguồn |
|---|---|---|---|---|---|
| F1 | chặn | Đổi lời hứa giữa tuần ra 2–3 món một tuần, vỡ trần "tối đa 1 món/tuần" (CLAUDE.md:36). Đổi lời hứa qua lại có thể ra 18 món sau 40 buổi | 5.3, luật hệ thống | Món bắt đầu trong tuần nào thì cần số mảnh theo lời hứa đang có hiệu lực tuần đó. Chốt cứng tối đa một lần "thanh đầy" mỗi tuần. Sửa chữ 5.3 "Từ món sau" thành "Món bắt đầu từ Thứ Hai 30/11: mỗi món N mảnh" | U4-01 |
| F2 | nặng | 1.4b, mức đau nhẹ: "lần sau Khăn vẫn tăng tạ như bình thường", trái CLAUDE.md:48 | 1.4b | Đổi thành "Lần sau Khăn giữ mức nhẹ này; hai buổi không đau thì thử lại mức cũ" | U1-06 |
| F3 | nặng | Nhận băng tay: 2.3a B "Nhận băng tay" mở 1.6a nhưng 1.6a không có trạng thái này. 2.3 D nói "đã về tủ" mà vẫn có nút "Để sau". 3.1 không có khung "đã có băng tay" | 2.3, 2.3a, 3.1, screens.json | Băng tay tự vào tủ khi hội đủ buổi. 2.3a B đổi thành "Đeo luôn" và "Cất vào tủ", cả hai về 2.1. Thêm khung 3.1 "đã có băng tay". Sửa `exit_vi` | U2-02 |
| F4 | nặng | Chuỗi màn thưởng 1.6 → 1.6c → 1.6a → 1.6b không có trạng thái "đang chờ": thoát giữa chừng là mất khoảnh khắc và không có món kế tiếp. Buổi kết thúc qua 6.1 đúng hôm chạm mốc thì không ai trao quà | 1.1, 1.6, 1.6a, 1.6b, 3.1 | Ghi phần thưởng ngay khi bấm "Xong buổi" (hoặc khi kết thúc qua 1.4g, 6.1); các màn 1.6x chỉ trình chiếu, chưa xem thì chạy lại ở lần mở sau. Thẻ "Chọn món kế tiếp" ở 1.1 và 3.1; mảnh nhận trong lúc chưa chọn vẫn giữ. Còn đúng 1 món thì bỏ bước chọn | U1-07, U2-15 |
| F5 | nặng | 1.1 thiếu lối vào: xin nghỉ và huỷ nghỉ (6.3 nói "mở từ thẻ Hôm nay"), đi bộ (1.7 nói "mở từ 1.1 ngày nghỉ"). Thiếu khung "hôm nay nghỉ theo ý chủ" và "đã đi bộ hôm nay". 1.1 D "Xem lại buổi tập" mở 1.3 thay vì 4.3 | 1.1, 1.2 (kết quả vùng vàng), 5.1, 6.3 H | Thẻ tuần nghỉ bấm được, mở 6.3 H. Thêm dòng "Xin nghỉ tuần này" và nút phụ "Đi bộ". Thêm hai khung trên. 1.1 D mở 4.3. Dòng phép ở 5.1 khi đang nghỉ ghi "đang nghỉ · xem hoặc huỷ" | U1-09, U1-14, U1-15, U3-06, U0-26 |
| F6 | nặng | 1.2a không có đường "Dừng ngay" sang 6.1, dù 6.1 C ghi là mở từ 1.2a. "Ngực" bị coi như đau cơ | 1.2a, 1.4b | Thêm dòng "Đau ngực, chóng mặt, nghe tiếng rắc? Dừng ngay" như 1.4b. Chọn "Ngực" thì sang 6.1 C. D16 duyệt lời | U1-04 |
| F7 | nặng | Thoát giữa onboarding rồi mở lại: không có đặc tả | 0.x, 6.16 | Lưu sau mỗi bước, mở lại đúng bước dở ("Mình làm tiếp nhé"). 6.16 thêm nhánh "đang dở onboarding". Onboarding xong khi bấm "Vào Hôm nay" ở 0.15 | U0-04 |
| F8 | nặng | Lập hội xong vẫn lùi về 0.14 để lập thêm hoặc vào hội khác. Hội cũ thành hội mồ côi, mã có thể đã gửi đi | 0.14, 0.14a, 0.14b, 0.15 | Sau khi tạo hoặc vào hội thì không còn lùi về chỗ lập, vào. 0.14a khung xong có nút chính "Tiếp"; "Chia sẻ mã" là nút phụ. 0.15 lùi về thì hiện hội đang có | U0-07 |
| F9 | nặng | Máy mới, đã nối Google, không có file: 0.1 "Khôi phục dữ liệu" mở 5.6a, không có lối Google. 0.1 khung c và 6.10 làm cùng một việc. 6.10 C hiện tên hội khi máy còn trống. 5.6a luôn lùi về 5.6 | 0.1, 5.6a, 6.10 | Dòng "Đã dùng app rồi?" mở màn có đủ ba đường: file, dán, Google. Bỏ 0.1 khung c, giữ 6.10. 6.10 C bỏ tên hội. 5.6a lùi về màn đã mở nó | U0-08, U3-17, U0-27 |
| F10 | nặng | 4.3 và 6.12 hứa "lấy lại trong 30 ngày ở Cài đặt", nhưng 5.8 không có chỗ đó | 5.8 (hoặc cuối 4.2) | Thêm dòng "Buổi đã xoá (n)" mở danh sách có nút Lấy lại; nói rõ lấy lại thì chuỗi, mảnh, gợi ý tạ được tính lại | U3-09 |
| F11 | nặng | Thiếu trạng thái lần đầu: 1.4 khung nào cũng có "Lần trước …". 1.6 không có khung chuỗi 0, tuần đầu, chuỗi 0 → 1, người hụt kéo dài. 1.3 không có khung buổi rút gọn. Chữ vùng vàng 1.2 Y và 1.3 Y lệch nhau | 1.2, 1.3, 1.4, 1.6 | Khung 1.4 "lần đầu làm bài này": không có dòng "Lần trước", số đầu tiên là mốc gốc. Ba khung 1.6. Một khung 1.3. Thống nhất chữ theo 1.3 | U1-17, U0-10, U4-19 |
| F12 | nặng | Không chặn số vô lý: 1.4d nhận ô rỗng, số 0, "125" thay cho "12,5"; 1.4c "Số khác" nhận mọi số. Không sửa được set của bài đã xong trong buổi. 4.3 không thêm, xoá set được | 1.4, 1.4c, 1.4d, 4.3 | Hỏi lại khi số lệch quá 2 lần so với lần trước, hoặc bằng 0. 1.4c chỉ nhận 0,25–50 kg. 4.3 nhảy quá 2 nấc tạ thì hỏi lại. Mở 1.4d từ danh sách bài. 4.3 cho thêm và xoá set | U1-08, U1-25, U3-28 |
| F13 | nặng | 6.3 G (hết phép): nút chính ghi "Nhắc chủ khi có phép" nhưng bấm xong lại ghi tuần nghỉ; tấm tóm tắt ghi "Nghỉ có phép" dù không có phép. Bản đầu không có thông báo đẩy (D17) nên "nhắc" không làm được | 6.3 | Một nút "Nghỉ tuần sau", ghi ngay. Một dòng nói chuỗi sẽ ra sao. Tấm tóm tắt ghi "Tuần nghỉ". Luật chi tiết theo Q10 | U3-04, U3-38 |
| F14 | nặng | Vắng hơn 56 ngày không có trạng thái nào ở bản đầu, dù bộ máy đã hạ tạ 50–60%. Vùng đau đang theo dõi thành "vẫn đau sau 96 ngày" và đẩy sang 6.2 | 6.4, 5.7 | Thêm khung 6.4 "vắng lâu" ngay ở bản đầu, kèm câu hỏi về chỗ đau (sang 5.7). Bộ đếm theo dõi đau dừng khi không có buổi tập. Con số theo Q25 | U3-12 (câu mở U3 số 12) |
| F15 | vừa | 3.3 "Mặc phần đã có" làm mất món đang mặc ở cùng ô: chạm Vương miện (chưa có) thì Kính bơi bị gỡ, lưu xong đầu trống (`text/3.3.txt:285`, `:295`) | 3.3 | Khi lưu, ô nào đang giữ món chưa có thì trả lại món đã lưu trước đó của ô ấy. Áp dụng cả cho bản màu chưa có | U2-14 |
| F16 | vừa | Số liệu mẫu lệch giữa các màn. 1.6 ghi 17 set, 4.3 ghi 15. 1.6 khen "Squat thêm 2 lần" cho buổi Toàn thân B không có squat, trái luật "chỉ khen dữ liệu app ghi được" (CLAUDE.md:44). Kỷ lục 1.6 C "không phải lần đầu" lại trùng kỷ lục đầu tiên ngày 9/10. Còn lệch: bài 1, 2 giữa 1.3 và 1.4; ngày giữa 1.1 U và 6.12 B; dải ngày 2.3 A; bài Kính bơi của Linh ở 2.1 A; bảng tin cũ ở 2.1 D; thanh 3/3 ở 1.6 P | 1.3, 1.4, 1.6, 1.1, 6.12, 2.1, 2.3 | Dùng một bộ dữ liệu mẫu chung (data4x) cho nhánh 1 và 2. Thêm kiểm tra theo từng ngày vào script dựng. Lời khen chỉ nhắc bài có trong buổi | U1-28, U3-41, U4-23, U2-20 |
| F17 | vừa | 1.1 F (tuần đã đủ 3/3) vẫn ghi "6 tuần liền", trong khi 1.6 A vừa nhảy 6 → 7 | 1.1 | Đổi thành 7 (CLAUDE.md:44) | U1-11, U4-22, U3-38 |
| F18 | vừa | 0.10 có khung "Lấy phòng của bạn trong hội", trái D7. Ở onboarding người dùng cũng chưa vào hội | 0.10 | Bỏ khung này ở bản đầu | U0-11 |
| F19 | vừa | Người ốm bấm "Nghỉ hôm nay" ở 1.2 thì bị đưa thẳng vào xin nghỉ cả tuần (6.3 F, tốn 1 phép) | 1.2 | Hai nút: "Nghỉ hôm nay" (về 1.1, không tốn gì) và "Xin nghỉ cả tuần" (sang 6.3) | U1-10, U3-13 |
| F20 | vừa | Chưa có thứ tự cho các màn tự hiện. Lúc mở app: 6.14, 6.10, 6.1 E, 6.12, 6.4, 6.8, 2.3a, 2.1a, 6.15, 6.11. Sau buổi: chạm nhiều mốc trong một buổi; 1.6 không có khung "có kỷ lục đầu tiên" | Luật hệ thống, 1.6, 1.6c | Lúc mở app: theo thứ tự trên, tối đa một màn chặn và một dải; màn bị dời thì hiện ở lần mở sau. Sau buổi: một màn 1.6c gộp mọi mốc; quà theo thứ tự mốc chuỗi → kỷ lục đầu tiên → món thường → 1.6b → 2.3a → 1.1. Đây là mở rộng thứ tự ở CLAUDE.md:44, không đổi phần đã chốt | U1-12, U2-18, U3-21, U4-19 |
| F21 | vừa | Kết quả check-in bỏ quên chỗ đau: "Như mọi khi" xoá đau vừa khai, dòng "Đau hôm nay" luôn ghi "Không đau". 1.2a chỉ khai được một vùng | 1.2, 1.2a | Thẻ kết quả thêm dòng về chỗ đau. "Như mọi khi" lấy câu trả lời của buổi gần nhất. 1.2a cho "Thêm chỗ đau khác" | U1-16 (câu mở U1 số 8) |
| F22 | vừa | 1.4f gợi ý 12 kg ở phòng có tạ cách nhau 2,5 kg | 1.4f | Làm tròn theo bước tạ của phòng. Nếu một nấc nhiều hơn 10% thì giữ tạ, bớt số lần đích | U1-20 |
| F23 | vừa | Buổi bị bỏ quên không bao giờ tự dừng: Wake Lock giữ màn hình sáng cả đêm. Số phút của buổi tạm dừng chưa có luật. Buổi vắt qua nửa đêm tính cho ngày nào chưa rõ | 1.4, 6.12 | Sau 20–30 phút không ghi set thì nhả Wake Lock; lần chạm sau mở 6.12 A. Số phút = thời gian có hoạt động. Buổi tính cho ngày bắt đầu | U1-21 |
| F24 | vừa | Màn onboarding dùng lại từ mục Tôi hoặc từ 2.9 (0.2, 0.8–0.12, 0.14a, 0.14b) vẫn có thanh tiến độ, vẫn đi tiếp theo đường onboarding, và đưa người đã có tủ đồ tới 0.15 nhận lại bộ khởi đầu | 0.2, 0.8, 0.8a, 0.9, 0.10–0.12, 0.14a, 0.14b | Thêm biến thể "mở từ mục Tôi": không có thanh tiến độ, nút cuối "Xong" về màn gốc (5.7, 5.4, 2.1, 5.1), bỏ "Để sau, sang bước tiếp" | U0-18, U2-12 |
| F25 | vừa | Nút lùi viết cứng một đích, dù màn có nhiều lối vào | 0.4, 0.5, 0.9, 1.3 M, 2.6, 3.2, 3.3, 4.4, 4.5, 4.7, 5.3, 5.6, 5.6a, 6.3 H | Một luật chung: nút lùi về màn vừa rời. 3.3 X hỏi lại khi bộ đồ đã khác bộ đang mặc | U0-23, U2-26, U3-40 (câu mở U1 số 9) |
| F26 | vừa | 0.12 không có "Số khác" (trong khi 1.4c có), không khai được tạ tay lẻ bước, không nói gì khi không có món nào cần hỏi. Tạ ấm và khung Smith không có câu hỏi. Chạm ra ngoài tấm 1.4c thì không rõ nghĩa | 0.12, 1.4c | Thêm "Số khác" và "Tạ lẻ, không đều". Không có món cần hỏi thì bỏ qua 0.12. Thêm tạ ấm và Smith. 1.4c: chạm nền nghĩa là "Chưa biết"; vẽ câu hỏi đĩa nhỏ nhất | U0-14, U1-25 |
| F27 | vừa | 0.13 hứa "thêm trong Cài đặt" nhưng không màn nào sửa được đồ cá nhân. Găng tay và đai lưng được hỏi nhưng không dùng ở đâu | 0.13, 5.4 | Thêm dòng "Đồ chủ mang theo" ở 5.4, mở lại 0.13. Bỏ câu hỏi găng tay, đai lưng, hoặc nói rõ dùng để làm gì | U0-15 |
| F28 | vừa | Người không có dụng cụ đi qua được, nhưng app nói quá: "một sợi dây là đủ" mà không nhắc lại. Số bài ở 0.11 chưa trừ vùng đau và chưa tính dây | 0.11, 0.13, 0.15 | Nói thật nhóm động tác nào sẽ không có bài. Gợi ý khung toàn thân. Tính lại số bài ở 0.15. Có đặt mức tối thiểu hay không theo Q21b | U0-16 |
| F29 | vừa | 0.2 trên Android thiếu ba trạng thái: đã cài xong, trình duyệt không cài được, bấm Huỷ ở hộp thoại | 0.2 | Thêm ba trạng thái | U0-19 |
| F30 | vừa | 0.14b: mã đã bị đổi chỉ nhận câu chung "Không có hội nào có mã này". Không có "Tập một mình trước" tại chỗ. Hội đầy không có nút lập hội. Lúc mất mạng, 2.6 và 2.7 vẫn cho gửi mã có thể đã cũ | 0.14b, 2.6, 2.7 | Câu báo thêm "hoặc mã đã được đổi". Thêm "Tập một mình trước" và "Lập hội mới". Lúc mất mạng ghi "mã có thể đã đổi" | U0-20, U2-13 |
| F31 | vừa | Hai cái tên: 0.4 nói tên bạn đồng hành "hiện trên bảng hội", nhưng bảng hiện tên chủ. Kiểm tra trùng tên đặt ở 0.4, lúc chưa có hội. Tên chủ không giới hạn độ dài. Nhánh 4 và 6 viết cứng "Khăn". Đổi bạn đồng hành (5.5 F) hoặc lùi về 0.3 thì tên tự đặt bị thay | 0.3, 0.4, 0.5, 0.14b, 4.x, 5.5, 6.x | Nói rõ tên nào hiện ở đâu. Kiểm tra trùng tên chủ ở 0.14b. Giới hạn 16 ký tự. Mọi câu dùng tên hiện tại của bạn đồng hành. Tên tự đặt được giữ, chỉ tên gợi ý mới đổi (đúng "tên mới chỉ là gợi ý", CLAUDE.md:50) | U0-12, U0-24, U3-34 |
| F32 | vừa | 2.2 không có khung mất mạng. Tab Hội không có chấm báo. Xoá bài không có Hoàn tác. Người đã bình luận không được báo khi có trả lời | 2.1, 2.2 | Bình luận lúc mất mạng xếp hàng (có dấu đồng hồ); xoá và báo chờ mạng. Thêm chấm báo trên tab Hội. Thêm Hoàn tác khi xoá bài. Báo cho người đã bình luận | U2-17 |
| F33 | vừa | 2.3a chưa có góc nhìn của chính người góp 0 buổi và người đang nghỉ, hai người dễ thấy ngại nhất | 2.3a | Thêm hai khung, không ghi con số ("Cả hội để phần chủ một chiếc"; "Chủ cứ nghỉ, băng tay đã ở trong tủ") | U2-19 |
| F34 | vừa | Chuỗi hội không có trạng thái "đang 0" (hội 10 tuần tuổi dùng nhầm khung "Mới lập"). Tuần chuỗi đứt không có lời giải thích. Không màn nào nói quạt và chuỗi hội là hai thứ khác nhau | 2.1, 2.3 | Khung 2.1 "chuỗi hội 0, kỷ lục N tuần", trung tính, không có biểu tượng vỡ. 2.3 thêm dòng "Quạt tính theo tổng buổi; chuỗi của hội tính theo từng người". Lúc nào lên số theo Q13 | U2-11 |
| F35 | vừa | Chuyển quyền hội: người nhận quyền không được báo. Nhãn "lập hội" ở 2.5 thành sai. Tấm xác nhận rời hội luôn nhắc "Minh", kể cả khi hội chỉ có 1 người (phần phụ của U2-07) | 2.1, 2.5, 2.7 | Dải báo ở 2.1 cho người nhận quyền. Nhãn đổi theo người đang giữ quyền. Tấm xác nhận theo số người thật | U2-07 |
| F36 | vừa | 5.6 ghi "Đã cất xong", nhưng trình duyệt không cho app biết file đã thật sự được cất chưa | 5.6, 6.11 | Ghi "Đã tạo file lúc …". Thêm khung "Chủ đóng bảng chia sẻ rồi: file chưa được cất" kèm nút thử lại. Kiểm ở B0 | U3-18 |
| F37 | vừa | 5.3 sau khi Lưu không có trạng thái "đang chờ áp dụng", không huỷ được thay đổi, không hỏi khi lùi lúc chưa lưu | 5.3, 5.1 | Khung "Đã lưu, áp dụng từ Thứ Hai 30/11" có nút "Huỷ thay đổi". 5.1 ghi "3 buổi · từ 30/11: 4 buổi". Hỏi lại khi lùi lúc chưa lưu | U3-22 |
| F38 | vừa | 6.8 mô tả sai thay đổi sau giai đoạn học kỹ thuật. "Tạ lên theo từng buổi" như 6.8 tả thì đã chạy từ buổi đầu (4.4). Thay đổi thật theo `research/01:334–335` là: bài 1–2 chuyển sang tăng theo buổi, và khoảng số lần đổi theo mục tiêu. Chú thích và thân màn nói khác nhau. 5.2 E không nói đổi trình độ thì ảnh hưởng gì | 6.8, 5.2 | Viết lại 6.8 A, B theo `research/01`. Thêm biến thể theo mục tiêu. Thêm một dòng ở 5.2 E. Kiểm lại khung 1.4 "chỉ nhắc ở set đầu". D16 duyệt lời | U3-23 (câu mở U3 số 13) |
| F39 | vừa | Người chỉ đi bộ: 4.1 hiện "Tuần đầu" mãi mãi, ô lịch sử ghi "Chưa có buổi nào". Thẻ đi bộ ở 4.2 mở 4.3, nhưng 4.3 không có khung cho buổi đi bộ | 4.1, 4.2, 4.3, 6.11 | Khung 4.1 "có đi bộ, chưa có buổi tạ". Ô lịch sử đếm cả đi bộ. Khung đi bộ ở 4.3. Nhắc sao lưu đếm mọi buổi | U3-30, U3-38 |
| F40 | vừa | 4.1 có ô "Từng bài tập · 9 bài" nhưng chỉ mở thẳng 4.4 của một bài, không có danh sách để chọn | 4.1, 4.4 | Thêm danh sách ngắn (tên bài, mức tạ gần nhất), hoặc tấm chọn bài ở đầu 4.4 | U3-39 |
| F41 | vừa | Khoá trùng khi gộp: 5.6a ghi "cùng ngày, cùng buổi", CLAUDE.md ghi "cùng ngày, cùng bài". Ngày 20/11 có hai buổi Toàn thân A thật, nên một buổi sẽ bị nuốt | 5.6a, luật hệ thống | Mỗi buổi có mã riêng và giờ bắt đầu; trùng nghĩa là cùng mã. Chỉ khi thiếu mã mới so ngày và giờ bắt đầu. Hai bản khác nhau thì giữ bản sửa sau cùng. Đây là làm rõ CLAUDE.md:50, không đổi ý luật | U3-16, U3-38 |
| F42 | nhẹ | Tài liệu cũ còn trái CLAUDE.md:<br>• Đi bộ "nên tính" (06:100; 08 mục 1.2b, 1.7).<br>• "Phần của một món" (06:103; 08 mục 0.7, 5.3, T1).<br>• Bộ khởi đầu 4 món (06:114; danh mục 11 chỉ có 2).<br>• Mốc cộng dồn 10/25/50 tuần, "Streak nhóm", món "Tái xuất" (06 mục 3.2; 08 mục 6.4).<br>• "80% tổ" (08 mục 2.4).<br>• "Streak dừng lại" (08 mục 6.3; CLAUDE.md nói "tính lại").<br>• "Tuần đạt" thay vì "tuần liền" (08 mục 4.7).<br>• Lấy lại dữ liệu từ tổ (08 mục 6.10).<br>• Tên màn cũ ("1.4f", "Giữ nguyên").<br>• Chữ "vía", "tổ", "streak" | 06, 08, 11 | Ghi "Đã thay bằng …" ở đầu từng mục, trước khi viết spec kỹ thuật | U1-27, U4-24, U4-12, U0-27 (câu mở U3 số 8: bỏ món "Tái xuất") |
| F43 | nhẹ | Một buổi có thể sinh 3–4 bài đăng (1.6, 1.6c, 1.6a, món thường) | 1.6, 1.6a, 1.6c | Một buổi một bài; lần bấm sau thì gộp mốc và món vào bài đã đăng | U1-22 |
| F44 | nhẹ | 1.5 tự sang màn sau 0,9 giây, chạm nhầm thì không sửa được, mà câu trả lời quyết định lần sau có tăng tạ không | 1.5, 1.6, 4.3 | Dòng nhỏ "Buổi này: Quá sức · sửa" ở 1.6, hoặc sửa ở 4.3 | U1-23 |
| F45 | nhẹ | Bản mẫu nhánh 1 thiếu đường nối:<br>• Không có đường từ 1.4 sang 1.4d, và từ 1.4 sang 1.3 M; 1.3 M lùi về 1.2.<br>• 1.4b "Chỗ khác" + "Nhói, buốt" làm JS lỗi; thiếu danh sách "Chỗ khác".<br>• Nền 6.12 B và F vẫn có nút "Tập tiếp".<br>• 1.1 U và 6.12 B bỏ qua 1.5.<br>• 1.6 H in "Nay" cho buổi hôm qua | 1.1, 1.3, 1.4, 1.4b, 1.6, 6.12 | Nối đủ các đường. Nền của 6.12 dùng đúng khung 1.1 tương ứng | U1-24 |
| F46 | nhẹ | Thanh tiến độ onboarding đã báo 90% khi còn bảy màn, đúng đoạn dài nhất | 0.2–0.15 | Chia theo số bước thật, hoặc chia ba chặng có tên | U0-22 |
| F47 | nhẹ | 0.8a nói "trong Cài đặt", nhưng chỗ thật là Tôi › Sức khoẻ (5.7) | 0.8a | Đổi chữ | U0-25 |
| F48 | nhẹ | Lặt vặt nhánh 0:<br>• 0.4 và 0.5 còn chữ "tổ".<br>• 0.15 không nhắc số phút đã chọn.<br>• Cân nặng ở 0.5 không thành điểm đầu của 4.5; một ngày ghi hai lần thì không rõ; 5.2 khi chưa có số.<br>• Thẻ "Đã tập" không có lời cho người nghỉ lâu | 0.4, 0.5, 0.6, 0.15, 4.5, 5.2 | Sửa chữ. Số cân ở 0.5 là điểm đầu của 4.5, mỗi ngày một điểm. Thêm dòng "Nghỉ lâu rồi? Chọn Mới tập" | U0-27, U3-31, U0-26 |
| F49 | nhẹ | Chạm vào chỗ chưa có trong bản đầu: dòng thành viên ở 2.5 mở 2.5a (bản 1.1). Nút "Bật lại" ở 3.1 F báo "chưa có thiết kế" dù 5.8 đã có. Khung "tủ trống" ở 6.13 không bao giờ tới được | 2.5, 3.1, 6.13 | Dòng 2.5 không bấm được, hoặc mở một tấm nhỏ. "Bật lại" mở 5.8. Ghi rõ khi nào dùng khung "tủ trống" | U2-21 |
| F50 | nhẹ | 2.7 đổi tên hội có hai cách lưu (rời ô là lưu ngay, hoặc có nút Lưu). Không có lỗi cho tên trống hay tên quá dài | 2.7 | Chỉ giữ cách Huỷ / Lưu tên. Thêm lỗi tên trống và tên dài | U2-22 |
| F51 | nhẹ | Tên ô ở tay dễ nhầm ("Ô tay", "Cổ và bụng"). Chưa có câu "cùng chỗ cầm" cho Cốc và Tạ. 1.6a thay món đang mặc mà không nói gì | 3.1, 3.2, 1.6a | Đổi thành "Ô cánh tay". Thêm câu "cùng chỗ cầm". 1.6a báo một dòng khi thay món | U2-23 |
| F52 | nhẹ | Người chưa có hội vẫn thấy Băng tay ở 3.1 nhưng không có lối tới 2.9 | 3.2 | Khi chưa có hội, nút chính là "Lập hoặc vào hội" | U2-24 |
| F53 | nhẹ | Tấm 5.5 F không đếm băng tay và bản màu. 2.3 phân biệt người bằng màu, mà hội rất dễ có người trùng màu | 5.5, 2.3 | Đếm đủ ở 5.5 F. 2.3 phân biệt bằng tên viết tắt | U2-25 |
| F54 | nhẹ | 6.4 C ghi ba con số khác nhau: chú thích "một phần tư", màn "một phần ba", số thật −30% | 6.4 | Chốt một con số trong file cấu hình (D15) rồi sửa chữ cho khớp. Giá trị theo Q25 | U3-33 |
| F55 | nhẹ | File sao lưu chứa câu trả lời sức khoẻ và nhật ký đau, trong khi 5.6 khuyên "dán vào Ghi chú, gửi cho chính mình" | 5.6 | Thêm một dòng nhắc "File có cả phần sức khoẻ; chủ cất ở chỗ riêng" | U3-37 |
| F56 | nhẹ | Lặt vặt nhánh 5 và 6: 5.1 F, G đổi màu khiến người xem tưởng đổi bạn đồng hành là đổi màu. 6.2 D sang 6.3 mà không chọn sẵn lý do "Chấn thương". Nút "Khôi phục" ở 5.6a B, C bỏ qua khung kết quả F, G, H | 5.1, 6.2, 6.3, 5.6a | Thêm chú thích; thêm khung 6.3 vào từ 6.2; nút "Khôi phục" đi qua khung kết quả | U3-38 |

---

## 4. Lỗi chờ quyết định

Các lỗi dưới đây chỉ sửa được khi Q tương ứng đã có câu trả lời. Cột cuối là các màn sẽ phải sửa.

| Q | Lỗi gốc chờ | Màn sửa sau khi chốt |
|---|---|---|
| Q1 | U1-03, U4-03, U1-05, U4-14 | 1.6 H, 1.6 D ("Tuần này đủ mảnh rồi" sai khi tuần mới có N−1 mảnh), 1.1 F, 1.4g Y, 6.1 E, 4.2 (chip), 4.3 (dòng "tính gì") |
| Q2 | U3-05, U1-10 (phần hết phép), U3-12 (phần chấn thương dài) | 6.3 (khung ốm hết phép), 1.2 (câu "xin nghỉ có phép thì chuỗi vẫn giữ"), 6.2 D, 2.1, 2.5 (nhãn "Nghỉ ốm") |
| Q3 | U2-03, U3-03, U4-04, U4-20, U2-07, U3-20, U2-10 | 6.3 G, 6.3 C (hạn xin nghỉ tuần này), 2.1 G, 2.3 C, 2.5 C, 2.3a F (nhãn "Nghỉ"), tấm rời hội ở 2.7 |
| Q4 | U2-01, U3-01, U3-12, U2-05, U2-07, U0-20, U3-10 | 2.5 (gỡ thành viên, "Đang vắng"), 2.1 (dải báo cáo, dải chuyển quyền), 2.2 (Giữ lại / Gỡ; báo được dòng tự viết; Hoàn tác báo nhầm), 2.7 (hội đóng), 0.14b (mã của hội đã đóng), màn mới "Xoá dữ liệu" (ở 5.8) |
| Q5 | U3-02, U2-09, U3-01, U3-07, U0-08, U3-08 | 5.6a B (số sau khôi phục), 5.6a F, G, H (bảng gộp), 6.10 E, màn mới "Nối Google" (mã đề xuất 5.6b: nối, huỷ, lỗi, tài khoản đã gắn hồ sơ khác, gỡ nối, máy thứ hai) |
| Q6 | U1-01, U1-02, U3-29, U1-21 | 6.12 B, D, F, 1.1 U, 1.1 D (nút "Tập tiếp buổi lúc sáng" hoặc "Tập thêm"), 1.4g Y (câu "lát quay lại tập nốt"), 1.6 R |
| Q7 | U0-03, U2-04, U4-06, U0-21 | 1.1 W ("Tuần làm quen"), 0.15, 1.6 (khung tuần làm quen), 2.1 và 2.3 (khung có người mới vào), 2.5 B (chuỗi riêng thật) |
| Q8 | U0-02, U0-21, U1-18 | 0.7, 5.3, 1.1 A, R, F, X (nhãn "Vào tập" và "Tập thêm", dải tuần) |
| Q9 | U1-19, U3-11, U4-15, U4-16 | 5.3 B, C (câu "không mất gì"), 1.6 (thanh khi số mảnh cần khác N) |
| Q10 | U4-05, U4-11, U4-12, U3-14, U3-15, U3-04, U2-08 (mục 3), U1-14, U4-19 (mục 2, 6) | 6.3 A, C, H, G, 1.6 (khung "buổi trong tuần nghỉ", dòng "vừa được cộng phép"), 1.2b (dòng kết quả lấy theo trạng thái thật), 6.4 D (đã tự dùng phép), 5.1 (dòng phép) |
| Q11 | U4-02, U1-13, U2-15, U4-19 (mục 4) | 1.6 (thẻ mảnh), 1.6a → 1.1, 1.6b, 3.1 ("Tủ đã đủ"), 4.1 ("Mốc tiếp theo" sau mốc 26), 1.1 D, danh mục 11 (ghi 3 bản màu) |
| Q12 | U0-01 | 0.2 (ba khung iPhone), 0.1 (chỗ đặt "Khôi phục"), 5.1 (thẻ "Cài app") |
| Q13 | U4-10, U2-11 | 2.1 (không nêu tên, lúc lên số), 2.3 |
| Q14 | U2-08 (mục 1, 2), U4-08, U2-10, U4-20, U4-17, U4-19 (mục 5) | 2.1 (% tối đa 100, khung có người vượt lời hứa, hội 1 người), 2.3 (dòng luật "buổi nào được góp", số mục tiêu thật) |
| Q15 | U4-07, U3-27, U3-28, U1-08, U4-13, U3-26, U2-16, U3-25, U4-21, U2-08 (mục 5) | 4.3 (tấm xoá thêm dòng "Huy hiệu và quà đã nhận vẫn giữ"), 4.1 C ("Mốc tiếp theo"), 4.7 (khung sau khi lỡ tuần), 1.6c (mốc đã nhận), 3.2 D (ghi "chuỗi liền"), 5.8, 1.6 K, 3.1 F (tủ đồ tắt) |
| Q16 | U3-19, U3-20, U2-08 (mục 4) | 2.1 ("đang chờ … gửi"), 2.3 E, 6.9 |
| Q17 | U4-09 | 0.7, 5.3, 1.6a (thanh 0/1), khung tuần 1 buổi ở 1.1 và 1.3 (theo `research/01-programming.md:479`) |
| Q18 | U2-06, U4-17 | 2.3 (tuần sau khi đã thắng), 2.3a (chủ đã có băng tay), 3.1 và 3.2 (dòng cách có băng tay) |
| Q19 | U4-25, U3-35, U4-26, U0-10 (phần kỷ lục) | 1.4e, 1.6c R, 4.7 E |
| Q20 | U4-18 | 3.2 D, 4.7 (chỉ khi chọn B) |
| Q21a | U0-13 | 0.14b |
| Q21b | U0-16 | 0.11, 0.13 |
| Q21c | U2-13 | 2.6, 2.7 (nội dung bảng chia sẻ) |
| Q22 | U0-05, U0-09 | 0.8a (đề nghị lời hứa), 0.15, 1.1 (nhãn), 1.3 (khung chế độ nhẹ), 1.4e |
| Q23 | U0-06, U0-17 | 0.5 (tuổi), 0.8 (câu 5, 6), 0.8a, 0.9 ("Chỗ khác") |
| Q24 | U1-04, U3-32 | 1.2a, 1.4b (kết quả mức 7–10), 4.4 D, E (chững) |
| Q25 | U0-10, U0-26, U3-23, U3-24, U3-12, U3-33 | 1.4 (mức gợi ý lần đầu), 0.6 ("Đã tập"), 6.8 (điều kiện kết thúc), 6.4 (khung vắng lâu, con số), 4.4 |

---

## 5. Bị loại

**Loại hẳn (2)**

| Mã | Lý do |
|---|---|
| U3-36 | Không phải lỗi. Câu "chỉ 5.3 Sửa lịch tập có nút Lưu riêng" (CLAUDE.md:50) nằm trong mục "Luồng Tôi và Tình huống đặc biệt", tức là chỉ nói về nhánh 5. 4.3 thuộc luồng Tiến độ, được duyệt riêng ngày 2026-12-01, và có nút "Lưu thay đổi" là hợp lý. Khi đồng bộ tài liệu (F42) có thể ghi rõ phạm vi của câu đó. |
| U1-26 | Gợi ý nâng lời hứa là tính năng mới, không phải lỗi logic. Ví dụ "hứa 1 buổi" cũng không xảy ra được, vì app chỉ cho 2–6. Để tới v1.1, làm cùng 6.7 (gợi ý giảm số buổi). |

**Loại một phần hoặc viết lại (13)**

| Mã | Phần bị loại | Lý do |
|---|---|---|
| U2-20 mục 4 | "Hà 6 tuần liền mà mới 5 món" | Không sai. Dữ liệu mẫu có 3 buổi dừng giữa chừng (23/10, 11/11, 16/11), mỗi buổi mất 1 mảnh, nên đúng 15 mảnh = 5 món (U4 đã kiểm). Chữ "người hụt tuần như Khăn mẫu" ở CLAUDE.md:43 dễ hiểu nhầm: dữ liệu mẫu có một tuần nghỉ có phép (2–8/11) và ba buổi dừng giữa chừng, chứ không có tuần hụt. Có thể nói rõ hơn khi người dùng cập nhật CLAUDE.md. |
| U1-12 | Ví dụ "người tập 1 buổi/tuần" | App chỉ cho 2–6 buổi. Phần chính (thứ tự khi chạm nhiều mốc trong một buổi) vẫn đúng, nằm ở F20. |
| U1-19, U3-15, U3-24 | Các ví dụ hạ lời hứa xuống 1, hay "người 1 buổi/tuần" | Viết lại với 2 buổi (hoặc người hứa 2–3 mà mỗi tuần chỉ tới 1 buổi): hệ quả vẫn đúng. Các lỗi này được giữ ở Q9, Q10, Q25. Nếu Q17 chọn cho phép 1 buổi thì ví dụ gốc đúng nguyên văn. |
| U3-23 | "6.8 giới thiệu một thay đổi không có thật" | Sai một nửa. `research/01-programming.md:334–335` có thay đổi thật sau giai đoạn đầu (bài 1–2 tăng theo buổi, khoảng số lần theo mục tiêu). Lỗi là 6.8 mô tả sai thay đổi đó (F38). |
| U3-17 | "Chưa rõ dòng Khôi phục ở 0.1 mở 5.6a hay 6.10" | Đã kiểm: mở 5.6a (`text/0.1.txt`). Thành lỗi cụ thể ở F9. |
| U0-27 | "0.1 khung c bỏ qua 0.2" | Hết nghĩa khi bỏ 0.1 khung c (F9). |
| U2-21 | "2.1 F không có nút Mời ở đầu" | Người soát tự ghi là không lỗi. |
| U2-25 | "Đổi bạn đồng hành không tạo bài đăng" | Người soát tự ghi là chấp nhận được. |
| U2-26 | "2.2 lùi về 2.1 dù vào từ 2.1a E" | Người soát tự ghi là chấp nhận được. |
| U2-13 | "Có mã là xem được tên thành viên ở 0.14b" | Chấp nhận được với một nhóm bạn (người soát tự ghi). Phần gỡ người lạ đã nằm ở Q4. |
| U4-16 | "Hứa thấp là nước đi tốt nhất" | Người soát tự ghi đây là hệ quả của nguyên tắc xếp theo lời hứa riêng, không hẳn là lỗi. Phần "áp dụng ngay khi đổi đầu tuần" giữ ở Q9 phương án D. |

---

## 6. Kế hoạch sửa

**Bước 0. Lấy câu trả lời**
- Người dùng trả lời Q1–Q21, nhanh nhất là chỉ trả lời "theo đề xuất" hoặc nêu mã Q muốn khác.
- Q5 và Q12 chờ phép thử B0 trên iPhone thật. Q5 vẫn chốt được phần luật trước.
- Soạn Q22–Q25 thành gói cho người rà sức khoẻ (D16), gộp với gói "câu hỏi sức khoẻ, phần đau" đã có trong TRACKING.

**Bước 1. Viết luật hệ thống trước** (khoảng 1 buổi)
- Tạo `design/12-system-rules.md` (chưa có file này). Đây là nơi duy nhất ghi luật cho rules engine (B1), gồm 14 mục:
  1. Tuần, ngày, giờ: Thứ Hai 00:00 theo giờ địa phương lúc bắt đầu buổi; múi giờ; giờ máy lùi (Q16).
  2. Buổi: buổi được tính, buổi dừng, buổi đi bộ, nháp, tự kết thúc, buổi thứ hai trong ngày, buổi treo (Q6, F23).
  3. Mảnh và món: trần mỗi tuần, chốt cứng 1 món/tuần, đổi lời hứa, bộ khởi đầu, bản màu, hết món (Q1, Q9, Q11, F1).
  4. Chuỗi riêng: tuần đạt, tuần làm quen, khi nào nhảy số (Q7, Q8, Q17).
  5. Phép, nghỉ và ốm: tích phép, tự dùng, hạn xin, tuần nghỉ (Q2, Q10).
  6. Hội: ai được tính, ai được bỏ ra, mục tiêu và làm tròn, buổi được góp, chuỗi hội, chốt tuần, dữ liệu về muộn (Q3, Q13, Q14, Q16).
  7. Vòng đời thành viên: vào giữa tuần, vắng, rời, gỡ, chuyển quyền, hội đóng, báo bình luận (Q4, Q7).
  8. Sổ thưởng: không thu hồi, mỗi mốc một lần, định nghĩa kỷ lục, huy hiệu, tắt tủ đồ, thưởng thử thách lặp lại (Q15, Q18, Q19, Q20).
  9. Dữ liệu: bảng mỗi loại dữ liệu nằm ở đâu (máy, file, Google, hội) và nguồn nào thắng khi lệch; sổ tóm tắt; bảng gộp; khoá trùng; một tài khoản Google một máy (Q5, F41).
  10. Thứ tự các màn tự hiện (F20).
  11. Luật nút lùi (F25).
  12. Kiểm tra số nhập vào (F12).
  13. An toàn: chế độ nhẹ, ngưỡng đau, sàng lọc, giai đoạn học kỹ thuật, quay lại sau khi vắng (Q22–Q25; ghi rõ "chờ D16" tới khi có câu trả lời).
  14. Mọi con số tạm đặt trong file cấu hình (D15): 80%, 2 tuần vắng, 3 tiếng, 20–30 phút, mức hạ tạ.
- Ghi những luật mới người dùng vừa chốt vào CLAUDE.md và cột "Đã chốt" của TRACKING (người dùng duyệt chữ).
- Sửa tài liệu cũ theo F42.

**Bước 2. Phép thử kỹ thuật ở B0** (không hỏi người dùng)
- Dữ liệu nhập trong Safari hay trong trình duyệt của Zalo có theo sang bản cài không? (Q12)
- iOS có xoá luôn dấu riêng của bản cài khi xoá dữ liệu không? (F9, 6.10)
- Bảng chia sẻ có báo chắc là đã cất file không? (F36)
- Đăng nhập ẩn danh Firebase xảy ra lúc nào: lúc mở app hay lúc vào hội? Người không vào hội có danh tính không? (U0 câu mở 2, 3)
- File sao lưu chứa những gì: buổi đã xoá mềm, nháp, tuần nghỉ đã khai, lịch đang chờ áp dụng (U3 câu mở 11).
- Mọi nhận định về hành vi iOS trong các file U0–U4 đều là suy luận, cần thử trên máy thật (U3 câu mở 14).

**Bước 3. Sửa màn**
- Theo quy ước của CLAUDE.md: Opus dựng, Fable chấm, cập nhật TRACKING. Màn mới phải có mã mới và một dòng Nhật ký. Cỡ: S là sửa chữ hoặc nối nút; M là thêm 1–3 khung; L là màn mới hoặc sửa lớn.
- Làm trước các F không phụ thuộc Q: F1–F14, rồi F15–F56. Sau đó làm các màn ở mục 4 theo từng Q đã chốt.

| Nhánh | Màn và việc | Cỡ |
|---|---|---|
| Màn mới | Nối Google, mã đề xuất 5.6b (Q5) | L |
| Màn mới | Buổi đã xoá: danh sách và Lấy lại (F10) | M |
| Màn mới | Danh sách bài tập, giữa 4.1 và 4.4 (F40) | M |
| Màn mới | Xoá dữ liệu của tôi (Q4) | M |
| 0 | 0.1 (F9, Q12); 0.2 (F29, Q12); 0.4, 0.5 (F31, F48, Q23); 0.7 (Q8, Q17); 0.8, 0.8a, 0.9 (Q22, Q23, F47); 0.10 (F18); 0.11–0.13 (F26–F28, Q21b); 0.14, 0.14a, 0.14b (F8, F30, Q21a); 0.15 (Q7); biến thể "mở từ mục Tôi" (F24); thanh tiến độ (F46); lưu từng bước (F7) | M mỗi cụm, cả nhánh L |
| 1 | 1.1 (F5, F17, Q6, Q7, Q8, Q10) | L |
| 1 | 1.2, 1.2a, 1.2b (F6, F19, F21, Q24) | M |
| 1 | 1.3, 1.4, 1.4b–1.4f (F2, F11, F12, F22, F23, F26, F45, Q22, Q25) | M |
| 1 | 1.5, 1.6, 1.6a, 1.6b, 1.6c (F4, F11, F20, F43, F44, Q1, Q10, Q11, Q15, Q19) | L |
| 1 | 1.7, 1.4g (Q6) | S |
| 2 | 2.1 (F32, F34, F35, Q3, Q4, Q7, Q13, Q14, Q16) | L |
| 2 | 2.2 (F32, Q4); 2.3, 2.3a (F3, F33, Q14, Q18) | M |
| 2 | 2.5 (F49, Q4, Q7); 2.6, 2.7 (F30, F35, F50, Q21c); 2.9 (F24) | M |
| 3 | 3.1, 3.2, 3.3 (F3, F4, F15, F49, F51, F52, Q11, Q15) | M |
| 4 | 4.1, 4.2, 4.3, 4.4, 4.5, 4.7 (F12, F39, F40, F48, Q15, Q19, Q24) | M |
| 5 | 5.1, 5.3 (F1, F37, Q9, Q17) | M |
| 5 | 5.4, 5.5, 5.6, 5.6a, 5.8 (F9, F10, F27, F31, F36, F41, F53, F55, F56, Q4, Q5, Q15) | M |
| 6 | 6.3 (F13, Q2, Q3, Q10) | L |
| 6 | 6.4, 6.8, 6.10, 6.12, 6.16 (F7, F9, F14, F38, F54, Q6, Q25) | M |
| Dữ liệu mẫu | Một bộ dữ liệu chung cho nhánh 1–2, script kiểm theo từng ngày (F16) | M |

**Bước 4. Soát lại**
- Chạy lại mô phỏng của U4 bằng luật mới (script đã có công tắc cho từng chỗ luật còn mở) để kiểm chuỗi hội, trần món, hết món.
- Cho một agent khác đi lại các kịch bản trong BRIEF trên các màn đã sửa.
- Đưa người dùng xem kèm link bấm thử.
- Theo D14, chỉ bắt đầu code (B1) sau bước này.
