# Kế hoạch sửa màn theo sổ luật mới (2026-12-06)

Ngày: 2026-12-06. Viết từ `design/12-system-rules.md` (197 luật R1.1–R17.46, nguồn chuẩn), `ux-review/TONG-HOP.md` (F1–F56, Q1–Q25), `research/02-safety-rules.md`, `CLAUDE.md`, `TRACKING.md` và chữ của các bản mẫu trong `ux-review/text/`.

Tài liệu này nói **màn nào phải sửa, sửa trạng thái nào, sửa thành gì**. Nó không đổi luật. Chỗ sổ luật để hở hoặc nói ngược nhau nằm ở mục 7, kèm đề xuất, chứ không tự đoán.

## Bổ sung đợt 1 (lần 5, đã dựng)

Đợt 0 và Đợt 1 đã dựng và đẩy lên (RUN 14, `blender/out/via/n1203/fix15`, commit 365a29b và b5e6fbc), qua ba vòng soát của Fable. Việc dựng và soát đổi một số luật và nhiều chữ trên màn; người dùng chốt thêm L-01, L-04 ngày 2026-12-08. Tất cả đã vào sổ luật ở lần sửa thứ năm (mục 22 của `12-system-rules.md`, ngày 2026-12-09), cùng L22–L24 của mục 7. Mục này ghi lại khung mới và chữ mới để kế hoạch khớp bản dựng; bảng từng màn ở mục 3 và 4 đã sửa theo (dòng có chữ "(lần 5)"). Chữ của bảng "Bổ sung đợt 1 (lần 4)" ngay dưới là của lần 4; chỗ đã đổi có ghi "(lần 5)".

**Khung mới đã dựng (51)**

| Màn | Khung mới | Chữ hoặc đường đi đã đổi | Luật |
|---|---|---|---|
| 0.8 | RX, MW | B tách câu hỏi và dòng gợi ý; M "Khớp, cột sống, dây chằng", "Dưới 12 tuần" mở MW; P hỏi số tuần (ô số), "Đã khám hậu sản chưa?" chỉ từ tuần 6, sinh mổ hỏi số tuần và "bác sĩ cho tập chưa" một lần; R hết câu mà nhóm đổi thì "Tiếp" (RX) | R17.6, R17.12, R17.14, R16.4 |
| 0.8a | T, U, UJ, VH, D, DB, GB, DS, DC, EP, DP, SW, SC, RE, RV, RB, RM, RS, RT, RU, RH, RJ | W "bấm “Tôi đã hỏi bác sĩ, được tập”"; lời báo nhãn lúc onboarding "Từ tuần sau, hội thấy chủ có nhãn Nghỉ ốm. Không ai thấy lý do."; "Khăn chỉ xếp buổi đi bộ nhẹ"; G "Mục tiêu này đang tạm khoá." (GB "Hai mục tiêu này đang tạm khoá."); M "kỹ thuật viên vật lý trị liệu"; EP, DP nút "Tôi đã hỏi bác sĩ rồi" | R17.7–R17.14, R17.17, R17.20, R17.23, R16.4 |
| 0.15 | — | W dòng chờ theo trạng thái, "Chủ tập tạ thì mới bắt đầu có mảnh."; O lời mới cho người từ 65 tuổi, dòng mảnh ngắn chỉ ở O | R17.8, R17.16 |
| 1.1 | YL, HS, YP, HP, HB, PD, YC | Y, H: chip theo chữ chờ, "chờ chủ trả lời", nút viền trong thẻ, "Rồi" mở đúng màn xác nhận, "Chủ trả lời trong tuần này để Khăn giữ chuỗi nhé."; HP ngày mẫu Thứ Hai 14/12 | R17.10, R17.13, R17.14, R17.35 |
| 1.2, 1.2a, 1.2c | — | 1.2 D "Đi bộ nhẹ, nếu đi không đau"; 1.2a H lời mới, S và X "Về câu hỏi đầu buổi"; 1.2c "[Vùng] hôm qua giờ sao rồi?", Hết đau / Như cũ / Đau hơn, đọc theo hàng đã áp, "ngày tập" | R17.27, R17.29, R17.30 |
| 1.4b | — | P ghi chú mỏi cơ; B bỏ "Giữ nguyên, tập tiếp", số kg theo bài; C "ít nhất như 5–6"; T "Nghe rắc" kèm 9–10 sang 6.1 NX; K2 chỉ ở E | R17.26, R17.28, R2.6 |
| 1.7 | V, WP | W dòng lý do theo trạng thái | R17.10, R17.13, R17.14 |
| 5.1 | I | Dòng Sức khoẻ theo lý do còn lại | R17.8 |
| 5.7 | IB, IP, IQ, JP, IO, IC | I giữ liên kết "Tôi đã hỏi bác sĩ, được tập"; G "Chủ tự bật", "dừng khi còn làm nổi 3 lần nữa"; C, D "ngày tập" | R17.8, R17.10, R17.13, R17.14, R17.30 |
| 6.1 | GL, SL, NX, NC, EA, PE, PG, PH, HH, PR, PX | "Chỉ dừng chỗ đang đau"; N "Tập tiếp, bỏ bài dùng gối"; R "Tôi có đau ngực" / "Đúng, tôi bấm nhầm"; S trỏ câu hỏi tuần 1.1 HS; H chỉ cho người không có "giữ"; P nhóm sản khoa có "Kết thúc buổi" riêng, hai nút cùng kiểu, vệt mờ không phủ nút | R17.13, R17.34, R17.35 |
| 6.2 | — | F "Chủ ốm sang tuần thứ hai rồi"; A "14 ngày tập"; G hiện cho mọi người sinh trong 12 tháng | R6.10, R17.14, R17.30 |

Các khung 0.8 RX, MW; 0.8a T, U, D, VH, DS; 1.7 V; 5.1 I có trong bản dựng nhưng RULES-WORDING không kể tên; vẫn ghi ở đây và ở bảng từng màn.

**Chuyển sang đợt sau** (phán 6 của Fable; chi tiết ở bảng từng màn): 1.1 E cho người ở trạng thái Y; 5.1 I còn mời "Xin nghỉ có phép" lúc chỉ đi bộ (5.1 A, I và 6.3 M mới); 1.4g P mang dòng K2 "có mảnh" cho các cửa B, C, X, D, S của 1.4b. Cả ba thuộc Đợt 3.

**Dọn ở Đợt 0 (kparts), làm đầu Đợt 2:** đưa vào kparts các chuỗi chữ sức khoẻ còn định nghĩa riêng: WAIT_LABEL_NEXT, WAIT_MORE, WAIT_MORE_SAN, tiêu đề GB, dòng thẻ S, dòng UJ, SUB7_ASK, WAIT_SAN, WAIT_OB, ký hiệu (!), `WAIT_FOR["cs"] = "chờ bác sĩ cho tập"` (1.1 YC, 5.7 IC, 0.8a SC), EP_YES "Tôi đã hỏi bác sĩ rồi". Sửa ba chỗ chữ cũ: K.G3_TEXT còn mở đầu "Dừng chỗ này."; 6.2 C còn dòng 115 xám cũ; screens6_13 còn "bảy câu".

## Bổ sung đợt 1 (lần 4)

Sổ luật có thêm lần sửa thứ tư (mục 22 của `12-system-rules.md`, theo `ux-review/RULES-CHECK.md`). Đợt 1 đang dựng, nên phần của Đợt 1 nằm riêng ở đây để người dựng thêm vào ngay. Các đợt khác đã ghi thẳng vào bảng của từng màn (dòng có chữ "(lần 4)") và tóm ở mục 5. Công thêm cho Đợt 1: khoảng 0,75 buổi.

**Thành phần chung (Đợt 0) mà Đợt 1 dùng**

| Mã | Thêm gì | Luật |
|---|---|---|
| K2 · dòng "tính gì" | "Có mảnh" khi buổi dừng có một trong bốn cửa: báo đau từ mức 3; đau nhói, buốt, tê, lan ở mọi mức; app bảo dừng bài hay dừng vùng (đau tăng dần, dấu hiệu sau sinh, "Chỉ dừng chỗ đang đau" của 6.1, tên nút từ lần 5); kết thúc qua 6.1. Báo hơi ê 1–2 không tăng rồi dừng là tự dừng, không có mảnh. Thêm chữ "Tập thêm · giờ máy đang lùi" | R2.5, R2.6, R1.5 |
| K3 · nhãn hội | Mỗi người một nhãn; nhiều nhãn thì lấy nhãn nói ít nhất: Tuần làm quen, Nghỉ có phép, Nghỉ ốm, Đang vắng, Nghỉ. "Nghỉ ốm" dùng cho cả tuần chỉ đi bộ | R8.17 |

**Màn của Đợt 1**

| Màn | Khung | Thêm hoặc đổi | Luật |
|---|---|---|---|
| 6.1 | mới Q · vào từ "Ngực" | Từ "Ngực" ở 1.2a hoặc 1.4b: coi như nhóm gọi 115. "Không có dấu hiệu nào, quay lại" thành "Tôi bấm nhầm". Mọi lối ra khác, kể cả đóng app ở màn này mà không chọn gì, kích hoạt R17.35 (lần mở sau là 6.1 E) | R17.34 (N2) |
| 6.1 | mới R · xác nhận bấm nhầm | "Chủ không đau ngực, chỉ bấm nhầm thôi?" Nút chính "Tôi có đau ngực" (lần 5, L-08), nút phụ "Đúng, tôi bấm nhầm" (về màn trước, không kích hoạt gì) | R17.34 (N2) |
| 6.1 | C · trước buổi | Nút của nhóm hai là "Hôm nay không tập tạ" (không có buổi để kết thúc), cũng kích hoạt R17.35 | R17.34 (N2) |
| 6.1 | A | "Không có dấu hiệu nào, quay lại" không có khi vào từ "Ngực" | R17.34 |
| 6.1 | H · đã đi khám | Lựa chọn đầu tên là "Bác sĩ cho tập". "Dặn nghỉ thêm" mở tấm S, không mở 6.3. Chọn một trong hai lựa chọn đầu giữa tuần: "Tuần này Khăn vẫn giữ chuỗi tới Chủ nhật; từ giờ buổi tạ có mảnh như thường." | R17.35, R6.7, R17.10 (a, N3) |
| 6.1 | mới S · tấm "Dặn nghỉ thêm" | "Khăn giữ chuỗi cho chủ, không tốn phép." Dòng nhỏ nói nhãn Nghỉ ốm và chỗ báo khi bác sĩ cho tập: câu hỏi hằng tuần 1.1 HS (lần 5, L-20). Một nút "Về Hôm nay" (1.1 Y). Không chọn tuần, không xét hạn còn kịp | R6.7, R17.35 (a) |
| 6.1 | G · chọn Ổn rồi | Thêm dòng báo trước: "Trong lúc chờ, trong hội chủ có nhãn Nghỉ ốm. Không ai thấy lý do." | R17.10 |
| 6.1 | N · nhóm ba | "Chỉ dừng chỗ đang đau" (tên nút từ lần 5) là app bảo dừng vùng: dừng buổi sau đó có mảnh | R2.6 (N1) |
| 1.2a | O · Chỗ khác | "Ngực" vào 6.1 Q (có "Tôi bấm nhầm") | R17.34 |
| 1.4b | P | "Ngực" vào 6.1 Q | R17.34 |
| 1.4b | A · hơi ê 1–2 | Dừng buổi khi chỉ báo 1–2 không tăng là tự dừng, không có mảnh. Tấm không nói thêm; 1.4g Y nói lúc chủ dừng | R2.5 (CN2) |
| 1.4b | B, X, D · 3–4, nhói, 7–8 | Dừng buổi sau đó có mảnh (K2). Lần 5 (phán 5c): không hiện dòng K2 trên tấm vì buổi còn chạy; 1.4g (Đợt 3) nói "có mảnh" | R2.6 |
| 1.4b | C · tăng dần | Đau tăng dần là app bảo dừng bài: dừng buổi sau đó có mảnh | R2.6 (N1) |
| 1.4b | S · sau sinh | App bảo dừng bài, nên dừng buổi sau đó có mảnh | R2.6 (N1) |
| 0.8a | W, B, S, M · chỉ đi bộ | Dòng báo trước: "Trong lúc chờ, trong hội chủ có nhãn Nghỉ ốm. Không ai thấy lý do." (lần 5: lúc onboarding là "Từ tuần sau, hội thấy chủ có nhãn Nghỉ ốm. Không ai thấy lý do.") Vào lúc tuần không còn kịp: "Tuần này vẫn tính như thường; từ Thứ Hai Khăn giữ chuỗi cho chủ." Mang bầu chưa được cho tập và sau sinh còn chỉ đi bộ cũng là tuần chỉ đi bộ | R17.8, R17.10 (N3) |
| 0.8a | O, C · xác nhận đã hỏi bác sĩ | Lúc đang chỉ đi bộ: "Tuần này Khăn vẫn giữ chuỗi cho chủ tới hết Chủ nhật. Từ giờ buổi tạ có mảnh như thường; đủ 3 buổi là tuần giữ lời." | R17.10 (N3) |
| 1.1 | Y · chỉ đi bộ | Khung dùng cho mọi trạng thái chỉ đi bộ do app đặt: nhóm đỏ chưa xác nhận, mang bầu chưa được cho tập, sau sinh còn chỉ đi bộ, sau 6.1 | R17.10 (N3) |
| 1.1 | mới H · "Chủ đã đi khám chưa?" | Từ tuần chỉ đi bộ liền thứ ba, mỗi tuần một thẻ trong khung Y (sau sinh: "Chủ đã khám hậu sản chưa?"). "Rồi" mở đúng chỗ xác nhận (lần 5: 0.8a D, DP, DB, DS, DC; 6.1 H, HH, PR; lần 4 ghi "0.8a C, B hoặc S" là sai lối). "Chưa": "Được, tuần này Khăn vẫn giữ chuỗi cho chủ." Chưa trả lời thì thẻ nằm đó tới Chủ nhật, kèm "Chủ trả lời trong tuần này để Khăn giữ chuỗi nhé." (lần 5) | R17.10 (V4) |
| 1.1 | mới I · tuần vừa được cho tập lại | Chip tuần "Tuần này vẫn giữ chuỗi tới Chủ nhật · buổi tạ có mảnh như thường", nút chính "Vào tập" | R17.10 (N3) |
| 5.7 | I · chờ bác sĩ | Từ tuần chỉ đi bộ liền thứ ba có thêm câu "Chủ đã đi khám chưa?" như 1.1 H | R17.10 (V4) |
| 5.7 | mới K · "Tôi không còn mang bầu" | Lựa chọn trung tính ở khung J, không hỏi lý do. Khăn nói "Cảm ơn chủ đã báo Khăn." rồi mở 0.8 R. Lần 5 (L24): làm lại xong thì bên thận trọng hơn thắng: ra đỏ thì chỉ đi bộ; ra vàng hoặc xanh thì ở chế độ nhẹ, ra theo R17.24 (0.8a C). Chờ D16 | R17.13 (V9) |
| 1.2c | (mọi khung) | Chỉ tự hiện từ ngày hôm sau theo giờ máy. Chưa trả lời (bỏ qua hay bị dời) thì 1.2 hỏi ở bước đầu | R17.29 (n3) |

## Tóm tắt

| | Số |
|---|---|
| Màn sửa | **74** trên 79 màn bản đầu (S 18, M 42, L 14), thêm **170 khung mới** (14 của lần 4), cộng **51 khung** đã dựng thêm ở Đợt 1 (lần 5), 1 khung mới cho Đợt 3 (6.3 M) và ba dòng việc trên khung cũ chuyển sang Đợt 3 (1.1 E, 1.4g P, 5.1 A, I) |
| Màn mới | **6**: 1.2c, 1.4h, 5.6b, 5.8a, 5.8b, 6.17 (38 khung) |
| Không cần sửa riêng | 3: 0.3, 2.1a, 6.15 |
| Chỉ sửa spec | 2: 1.4e, 5.4a |
| Đợt | **8** (Đợt 0 nền chung, rồi 1–7) |
| Công | **khoảng 24,5 buổi** (Đợt 0: 1,5 · 1: 5,25 · 2: 2,1 · 3: 5 · 4: 4 · 5: 3,25 · 6: 2,1 · 7: 1,5), gồm khoảng 2 buổi của lần 4. Lần 5 thêm khoảng 0,25 buổi cho Đợt 3 (mục 5), chưa cộng vào các số trên; phần Đợt 1 của lần 5 đã dựng xong |
| Render Blender mới | **0** |
| Cần người dùng | 2 (mục 6) |
| Lỗ hổng sổ luật | 24 đã đóng (L22–L24 vào sổ luật ở lần 5); L-01, L-04 người dùng chốt 2026-12-08 và đã vào sổ luật; 2 chỗ hở làm thận trọng và 1 tính năng chưa quyết (mục 7) |

Cả 197 luật, F1–F56 và Q1–Q25 đều có chỗ trong tài liệu này: trên một màn, trong bảng thành phần chung, hoặc trong danh sách luật chỉ chạy trong máy (mục 2). Đã kiểm bằng script.

## 0. Cách đọc

- **Khung:** chữ cái là `id` của `<section class="unit">` trong bản mẫu, bỏ chữ `u` (khung `uD` của 1.1 là "1.1 D"). Khung cũ ghi đúng chữ cái; khung thêm ghi **mới** kèm một chữ cái chưa dùng ở màn đó, để không đụng khung cũ.
- **Luật:** mã R của sổ luật; F, Q của TONG-HOP.
- **Cỡ** (theo TONG-HOP mục 6, bước 3): **S** là sửa chữ hoặc nối nút; **M** là thêm 1–3 khung; **L** là màn mới hoặc sửa lớn.
- **Công** tính bằng **buổi**, như cột "Ước lượng (buổi)" ở Lộ trình của TRACKING, gồm cả Opus dựng, tự soát `design/review-checklist.md`, Fable chấm và Opus sửa. Lấy nhịp của TK1–TK4 làm thước: 79 màn làm mới hết khoảng 15–17 buổi, tức 0,2–0,3 buổi một màn. Quy đổi: S = 0,1 buổi, M = 0,25 buổi, L = 0,5 buổi. Màn có khung ở nhiều đợt thì công chia theo số dòng của mỗi đợt.
- **(chờ D16):** chữ về sức khoẻ phải qua người rà chuyên môn trước khi vào app (R17.1). Có nguyên văn ở R17 hoặc `research/02` thì lấy nguyên văn. Chỗ luật chỉ nói ý (ví dụ 1.2a A, S; 1.4b D, E; 6.1 G, N; 1.7 W; 1.4 C) thì đây là bản nháp diễn lại đúng ý luật, không thêm ý y khoa nào, và cũng chờ D16.
- **{bạn}:** tên bạn đồng hành hiện tại của chủ. Bản mẫu vẫn dùng Khăn làm mẫu, nhưng code luôn lấy tên thật (F31).
- **Đợt:** mỗi khung thuộc đúng một đợt ở mục 5. Màn có khung ở nhiều đợt (1.1, 1.2, 1.3, 1.4, 1.6, 1.7, 0.15, 5.1, 5.2, 5.8) ghi đợt theo từng khung.
- **Hình:** cả kế hoạch **không cần render Blender mới**. Mọi khung mới dùng lại ảnh đã có (ghi tên ảnh hoặc màn mượn ảnh). Lý do từng chỗ ghi ở dòng "Hình".

## 1. Khung của kế hoạch (chốt trước khi viết)

- **Mã mới** theo đúng cách đánh mã của TRACKING: tấm trượt, thông báo hay màn con thì thêm chữ cái sau mã màn chủ. Không dùng lại các mã đã có dòng ở TRACKING cho bản 1.1 hay về sau: 0.16, 2.4, 2.5a, 2.8, 2.10, 2.11, 3.3a, 3.4, 3.5, 4.6, 4.8, 4.9, 5.9, 5.11, 6.5, 6.6, 6.7. Sổ luật đã đặt sẵn 5.6b (R13.8).
- **Sáu mã mới:** 1.2c, 1.4h, 5.6b, 5.8a, 5.8b, 6.17 (mục 4).
- **Dùng khung mới của màn cũ thay cho màn mới** khi việc đó nằm gọn trong màn cũ: quản lý thành viên (2.5), xử lý báo cáo (2.1, 2.2), vắng lâu (6.4, F14; màn 6.6 vẫn để bản 1.1), chờ bác sĩ (1.1, 1.3, 1.7, 0.15), tuần làm quen (1.1, 1.6, 2.x, 0.14b, 0.15), chế độ nhẹ (1.1, 1.3, 1.4, 1.5, 4.4, 5.7, 5.8), câu hỏi mới của 0.8 (0.8), 0.9 mở rộng (0.9), 6.1 viết lại (6.1), danh sách bài tập của F40 (tấm trên 4.1), báo bị gỡ khỏi hội (2.9 và dải ở 1.1).
- **Tính "màn sửa":** màn có ít nhất một thay đổi nhìn thấy trong bản mẫu (chữ, nút, đường đi, khung). Màn chỉ nhận thành phần chung đã sửa ở Đợt 0 (thanh tiến độ F46, nút lùi F25, tên {bạn} F31) mà không có gì riêng thì xếp vào "Không cần sửa riêng" (mục 8). Màn chỉ đổi chữ trong `08-screen-plan.md`, bản mẫu giữ nguyên, xếp vào "Chỉ sửa spec".
- **Không đụng:** bản mẫu, `CLAUDE.md`, `TRACKING.md`, sổ luật, research. Các dòng TRACKING cần thêm cho mã mới nằm ở mục 9 để người dùng dán.

## 2. Thành phần và dữ liệu chung (Đợt 0)

Làm trước mọi màn, vì nhiều màn dùng chung. Mỗi mục là một khối HTML/JS dùng lại được trong bản mẫu, kèm một ô trong bảng dữ liệu mẫu.

| Mã | Thành phần | Làm gì | Màn dùng | Luật |
|---|---|---|---|---|
| K1 | Bộ dữ liệu mẫu chung | Gộp data4x, data5x, data6x thành một bộ cho nhánh 1–6, script dựng kiểm theo từng ngày. Sửa số theo luật mới: 1.1 F chuỗi 7 (không phải 6); mục tiêu thử thách làm tròn xuống (tổng 19 → 15, tổng 17 → 13, tổng 31 → 24); 1.6 và 4.3 cùng số set; lời khen chỉ nhắc bài có trong buổi; buổi báo đau rồi dừng (4.3 D, 1.6) **có mảnh**. Thêm người mẫu cho các ca mới: Thảo (tuần làm quen), Đức (Đang vắng), Chi (Nghỉ ốm), Bảo (vào lại hội cũ), một người ở chế độ nhẹ (chỉ chủ thấy) | Mọi màn nhánh 1–6 | F16, R16.7, R9.3, R5.1 |
| K2 | Dòng "tính gì" | Một dòng cùng kiểu, cùng chỗ cho mọi kết quả của một buổi: "Tính 1 buổi · có 1 mảnh", "Tính 1 buổi · không có mảnh (tự dừng giữa chừng)", "Tập thêm · không tính, không có mảnh", "Nháp · chưa tính", "Đi bộ · không tính vào lời hứa". Chữ sinh từ luật, không viết tay ở từng màn. Lần 4: "có mảnh" khi buổi dừng có một trong bốn cửa của R2.6 (báo đau từ mức 3; đau nhói, buốt, tê, lan ở mọi mức; app bảo dừng bài hay dừng vùng: đau tăng dần, dấu hiệu sau sinh, "Chỉ dừng chỗ đang đau"; kết thúc qua 6.1, kể cả nút của nhóm sản khoa); báo hơi ê 1–2 không tăng rồi dừng là tự dừng. Thêm "Tập thêm · giờ máy đang lùi" (R1.5). Lần 5 (phán 5c): ở 1.4b chỉ khung E (buổi kết thúc ngay) có dòng K2; ở B, C, X, D, S buổi còn chạy nên không hiện K2, và 1.4g (Đợt 3) phải nói "có mảnh" cho các cửa đó. Ở 6.1, dòng K2 nằm trong nút "Kết thúc buổi" | 1.2b, 1.4g, 1.6, 4.2, 4.3, 6.12, 1.7, 1.4b E, 6.1 | R1.5, R2.1–R2.13, R4.2 |
| K3 | Nhãn hội | Năm nhãn, cùng kiểu viên nỉ trung tính, không màu cảnh báo: "Nghỉ có phép", "Nghỉ ốm", "Nghỉ", "Tuần làm quen", "Đang vắng". Nhãn thay chỗ số buổi khi người đó không được tính; nhãn "Nghỉ" đứng cạnh số buổi vì người đó vẫn được tính. Thêm dòng không tên "Một thành viên đã rời". Lần 4: mỗi người một nhãn; nhiều nhãn cùng lúc thì lấy nhãn nói ít nhất, theo thứ tự Tuần làm quen, Nghỉ có phép, Nghỉ ốm, Đang vắng, Nghỉ. "Nghỉ ốm" dùng cho cả tuần chỉ đi bộ | 2.1, 2.3, 2.3a, 2.5 | R8.17, R8.11, R9.1 |
| K4 | Danh sách chỗ đau | Bốn vùng có trên hình (vai, lưng dưới, cổ tay, gối) và nút "Chỗ khác" mở danh sách chữ: cổ, khuỷu tay, hông, cổ chân, bàn chân, vết mổ (chỉ khi câu 6 của 0.8 là Có). 1.2a và 1.4b thêm "Ngực" ở cuối danh sách, chạm là sang thẳng 6.1. 0.9 không có "Ngực". Dùng chung dữ liệu giữa 0.9, 1.2a, 1.4b, 5.7 | 0.9, 1.2a, 1.4b, 5.7 | R17.15, R17.26 |
| K5 | Dòng "Dừng ngay" | Dòng hổ phách ở đầu tấm: "Đau ngực, chóng mặt, khó thở, tim đập loạn? **Dừng ngay**" (chờ D16). Chạm là sang 6.1 | 1.2a, 1.4b | R17.26, F6 |
| K6 | Biến thể "mở lại từ mục Tôi" | Màn onboarding mở lại từ 5.x hoặc 2.9: không có thanh tiến độ, nút lùi về màn vừa rời, nút cuối là "Xong" về màn gốc, bỏ "Để sau, sang bước tiếp", không bao giờ dẫn tới 0.15. Lần 5 (L-03): 0.8 mở lại chỉ "Xong" về màn gốc khi nhóm không đổi (hoặc ra toàn Không); nhóm đổi thì "Tiếp" sang dạng K6 của biến thể 0.8a tương ứng (RE, RV, RB, RM, RS, RT, RU, RH, RJ) | 0.2, 0.8, 0.8a, 0.9, 0.10–0.13, 0.14a, 0.14b | F24, R16.4 |
| K7 | Luật nút lùi | Nút lùi về màn vừa rời, không viết cứng. Toast bản mẫu "Bản mẫu: về <mã>" lấy theo màn đã mở | 0.4, 0.5, 0.9, 1.3 M, 2.6, 3.2, 3.3, 4.4, 4.5, 4.7, 5.3, 5.6, 5.6a, 6.3 H và mọi màn mới | F25, R16.4 |
| K8 | Thanh tiến độ onboarding | Chia ba chặng có tên: "Bạn đồng hành" (0.3–0.4), "Về chủ" (0.5–0.9), "Phòng tập và hội" (0.10–0.14b). Không còn báo 90% khi còn bảy màn | 0.2–0.15 | F46 |
| K9 | Nhãn chế độ nhẹ | Viên nhỏ "Chế độ nhẹ" ở 1.1; dòng ở 1.3 "Chế độ nhẹ: tạ nhẹ hơn, nghỉ lâu hơn, dừng sớm"; câu đích ở 1.4 "dừng khi còn dư 4 lần". Chỉ chủ thấy, hội không thấy | 1.1, 1.3, 1.4, 5.1, 5.7 | R17.22 |
| K10 | Kiểm số nhập | Hỏi lại một câu khi số bằng 0 hoặc lệch quá 2 lần so với lần trước; 1.4c và 1.4h chỉ nhận 0,25–50 kg; 4.3 hỏi lại khi nhảy quá 2 nấc tạ. Câu hỏi lại: "125 kg à? Lần trước chủ làm 12,5 kg." nút "Đúng rồi" / "Sửa lại" | 1.4c, 1.4d, 1.4h, 4.3 | R16.6, F12 |
| K11 | Tấm "Chọn món kế tiếp" | Thẻ nhỏ "Chọn món kế tiếp · đang giữ 2 mảnh" khi chủ thoát 1.6b mà chưa chọn. Chạm mở 1.6b | 1.1, 3.1 | R4.10, F4 |
| K12 | Hàng chờ màn tự hiện | Một bộ chạy lúc mở app: tối đa một màn chặn và một dải mỗi lần mở, màn bị dời hiện lần sau. Thứ tự theo R16.2, cộng các màn mới ở mục 7 L1 (chờ chốt) | 1.1 và mọi màn tự hiện | R16.2, R12.2 |
| K13 | Dải trên 1.1 | Một chỗ, một dải (chỗ của 6.11 và 6.15): thêm các dải mới "Chủ không còn ở hội …" (R8.14), "Đã một năm từ lần Khăn hỏi sức khoẻ" (R17.11), "Giờ trên máy đang lùi" (R1.5) | 1.1, 6.11, 6.15, 6.14 | R16.2, R8.14, R17.11, R1.5 |

**Luật chỉ chạy trong máy, không có màn riêng** (ghi để đủ, code theo sổ luật, không cần thiết kế): R1.1–R1.4, R1.6, R2.11 (chỉ hiện qua 6.12), R4.1, R4.3–R4.5, R4.7, R4.9, R4.14, R4.16, R5.1–R5.2, R5.4, R5.6–R5.7, R6.1 (trừ dòng ở 1.6), R7.4–R7.5, R8.1–R8.2, R8.5–R8.6, R9.1–R9.5, R9.8, R9.11, R10.1, R10.3, R10.6, R11.4–R11.5, R11.8–R11.9, R12.1–R12.2, R12.6–R12.7, R13.1, R13.5, R13.12, R14.6–R14.7, R15.3–R15.4, R16.1–R16.3, R16.8–R16.9, R17.2–R17.3, R17.38, R17.40, R17.42–R17.43. Nhiều luật trong số này vẫn đổi chữ trên màn; chỗ đó ghi ở màn.

## 3. Màn sửa

Mỗi màn: tiêu đề có cỡ; dòng **Luật** kê mã R, F, Q; dòng **Hình**; bảng khung. Khung không nhắc tới thì giữ nguyên.

### Nhánh 0: Lần đầu mở app

#### 0.1 · Chào mừng: hộp đồ bỏ quên · S
**Luật:** R13.10, R14.4; F9; Q12. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A · trong trình duyệt | iPhone chưa cài: bỏ dòng "Đã dùng app rồi? Khôi phục dữ liệu", vì khôi phục chỉ có sau khi cài (R14.4). Android vẫn hiện dòng này | 5 |
| B · đã cài | Dòng đổi thành "Đã dùng app rồi? Lấy lại dữ liệu" và mở **6.10** (đủ ba đường file, dán, Google), không mở 5.6a | 5 |
| C · máy trống từng có dữ liệu | Bỏ khung: 6.10 làm đúng việc này | 5 |

#### 0.2 · Cài app · M
**Luật:** R14.1–R14.5; F29, F24; Q12. **Hình:** dùng lại Găng chỉ nút Cài app.

| Khung | Thay đổi | Đợt |
|---|---|---|
| I · iPhone Safari | Giữ "Để sau", thêm ngay dưới nút: "Dùng trong trình duyệt thì dữ liệu sẽ không theo sang bản cài." | 5 |
| O · iPhone trong Zalo, Messenger | Bỏ "Để sau". Nút chính "Chép đường dẫn", một dòng "Mở Safari, dán đường dẫn rồi cài từ đó nhé." | 5 |
| mới E · Android cài xong | "Cài xong rồi. Mở Tạ Nhỏ từ màn hình chính nhé." Không còn nút nào khác | 5 |
| mới F · Android, trình duyệt không cài được | "Trình duyệt này chưa cài được app. Chủ mở bằng Chrome nhé." nút "Chép đường dẫn" | 5 |
| mới G · Android bấm Huỷ ở hộp thoại | "Chưa cài. Lúc nào muốn cài thì vào Tôi." nút chính "Cài lại", nút phụ "Để sau" | 5 |
| mới H · mở từ thẻ "Cài app" ở 5.1 | Ba bước có số, không có thanh tiến độ (K6): 1 "Sao lưu trước" (→ 5.6, về lại đây), 2 cài như khung I, 3 "Mở bản vừa cài, chọn Lấy lại dữ liệu ở màn đầu" (R14.4) | 5 |

#### 0.4 · Đặt tên và chọn màu bạn đồng hành · S
**Luật:** R8.4, R4.17; F31, F48, F25. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| K, KX | Dòng dưới ô tên: "Đây là tên bạn đồng hành. Trong hội, mọi người gọi chủ bằng tên chủ (hỏi ở bước sau)." Mọi chữ "tổ" thành "hội" | 4 |
| KD · trùng tên bạn trong hội | Bỏ khung: lúc này chủ chưa ở hội nào. Kiểm trùng tên chủ dời sang 0.14b (R8.4) | 4 |
| (mọi khung) | Lùi về 0.3 chọn bạn khác: tên chủ tự gõ được giữ, chỉ tên gợi ý mới đổi theo | 4 |

#### 0.5 · Hồ sơ: về chủ · M
**Luật:** R17.4, R8.4, R17.36; F48, F25; Q23. **Hình:** dùng lại "Khăn Mây cầm sổ tay".

| Khung | Thay đổi | Đợt |
|---|---|---|
| M · đang điền | Tên gọi tối đa 16 ký tự, bộ đếm chỉ hiện khi gần chạm. Ô tuổi nhận 18–90. Dòng giải thích: "Giới tính và cân nặng chỉ dùng để chọn mức tạ thử đầu tiên. Bỏ trống thì Khăn bắt đầu ở mức nhẹ nhất." "tổ" thành "hội". Số cân ở đây là lần ghi đầu của 4.5 | 1 |
| W · bỏ trống cân | Cùng dòng giải thích ở trên | 1 |
| R · số ngoài khoảng | Khoảng tuổi mới 18–90 | 1 |
| mới A · dưới 18 tuổi | Lỗi ô nhập (6.14 kiểu 1): "Tạ Nhỏ dành cho người từ 18 tuổi." Nút Tiếp tắt, không có nhánh 16–17 | 1 |
| mới L · tên quá 16 ký tự | Lỗi ô nhập: "Tên dài tối đa 16 ký tự." | 1 |

#### 0.6 · Mục tiêu và trình độ · M
**Luật:** R17.39, R17.41, R17.44; F48; Q25. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| L · giảm mỡ, mới tập | "4 tuần đầu" thành "Giai đoạn học kỹ thuật: ít nhất 4 tuần có tập và 8 buổi. Chưa đủ thì Khăn kéo dài thêm." | 2 |
| O · sức mạnh, đã tập | Thẻ "Đã tập" mở thêm câu "Lần gần nhất chủ tập đều là khi nào?" bốn lựa chọn: "Vẫn đang tập, hoặc nghỉ dưới 2 tháng" · "Nghỉ 2–6 tháng" · "Nghỉ 6 tháng tới 2 năm" · "Nghỉ hơn 2 năm" (mốc 2 năm: mục 7 L11) | 2 |
| Z · bước 2 chưa chọn | Dòng nhỏ trên thẻ "Đã tập": "Nghỉ lâu rồi? Chọn Mới tập cũng được." | 2 |
| mới P · chọn "Nghỉ 2–6 tháng" | "Lần đầu gặp mỗi bài chính, Khăn hỏi mức cũ rồi cho bắt đầu ở khoảng một nửa." (R17.44 dòng 57–180 ngày) | 2 |
| mới Q · chọn "Nghỉ 6 tháng tới 2 năm" hoặc "hơn 2 năm" | "Nghỉ lâu rồi thì Khăn coi như mới tập lại: dò mức từ nhẹ." 6 tháng tới 2 năm: học kỹ thuật rút gọn 4 buổi (R17.44). Hơn 2 năm: tự chuyển sang Mới tập (R17.39) | 2 |

#### 0.7 · Lời hứa tuần · M
**Luật:** R3.1, R3.2, R2.12; Q8, Q17; F42. **Hình:** dùng lại viên nỉ trên bàn (một viên).

| Khung | Thay đổi | Đợt |
|---|---|---|
| M · 3 buổi | "Streak và mảnh đồ" thành "Chuỗi tuần và mảnh đồ tính theo số này." Giữ dòng "Ví dụ thôi, ngày tập chủ tự chọn" (không có ngày cố định) | 3 |
| T · 2 buổi | Nút trừ không còn tắt ở 2 | 3 |
| S · người mới chọn 6 | Giữ gợi ý 3–4 buổi tạ, thêm "Đi bộ không tính vào lời hứa." | 3 |
| mới R · 1 buổi | Một viên nỉ. "1 buổi mỗi tuần: Khăn ra một buổi toàn thân 3 bài chính. Mỗi món chỉ cần 1 mảnh." Nút trừ tắt ở 1 | 3 |

#### 0.8 · Sàng lọc sức khoẻ · L
**Luật:** R17.1, R17.5–R17.7, R17.11–R17.14; F24; Q23. **Hình:** dùng lại "Khăn cầm sổ tay, chăm chú nghe chủ" (ba nét mặt có sẵn).

Tám câu, nguyên văn `research/02` mục 2.2 A (chờ D16). Câu "chấn thương" chuyển sang 0.9. Câu 7 ẩn khi giới tính là Nam.

1. "Bác sĩ đã bao giờ nói chủ có **bệnh tim** không?" · "Ví dụ: mạch vành, suy tim, rối loạn nhịp, từng đột quỵ."
2. "Bác sĩ đã bao giờ nói chủ bị **huyết áp cao** không?" · "Đang uống thuốc huyết áp cũng chọn Có."
3. "Chủ có bị **đau, tức ngực**, hoặc **khó thở bất thường** lúc ngồi yên hay lúc gắng sức nhẹ không?" · "Tim hay đập loạn, hồi hộp cũng chọn Có. Mỏi cơ ngực sau buổi tập thì không tính."
4. "Trong 12 tháng qua chủ có **ngất**, hoặc chóng mặt tới mức mất thăng bằng không?" · "Tính cả lúc tập lẫn lúc bình thường."
5. "Chủ có **bệnh lâu năm** nào khác, hoặc đang uống thuốc đều theo đơn không?" · "Ví dụ: tiểu đường, bệnh thận, hen suyễn, loãng xương, thoái hoá khớp."
6. "Trong **12 tháng qua** chủ có **mổ** không?" · "Tính cả mổ nội soi và mổ đẻ."
7. "Chủ đang **mang bầu**, hoặc sinh em bé trong 12 tháng qua?"
8. "Có bác sĩ nào dặn chủ **hạn chế vận động**, hoặc chỉ tập khi có người theo dõi không?" · "Kể cả lời dặn từ trước mà chủ vẫn đang theo."

| Khung | Thay đổi | Đợt |
|---|---|---|
| F · câu 1 vừa mở | Câu 1 mới. Thanh câu "Câu 1/8" | 1 |
| C · câu 3 chọn Không | Câu 3 mới | 1 |
| Y · câu 6 chọn Có | Câu 6 giờ là "mổ trong 12 tháng", chọn Có thì mở câu phụ (khung M) | 1 |
| L · câu 7 | Câu 7 giờ là mang bầu và không còn là câu cuối; câu cuối là câu 8 | 1 |
| mới H · câu phụ của câu 2 | "Huyết áp của chủ lúc nghỉ gần đây có từ 160/90 trở lên không?" ba nút Có / Không / Không biết, cùng hàng với Có, Không | 1 |
| mới B · câu phụ của câu 5 | Tiêu đề "Bệnh của chủ đang ổn chứ?", dòng gợi ý "Ổn là uống thuốc đều, bác sĩ không dặn kiêng vận động." (lần 5) Ổn / Chưa ổn / Không chắc, kèm ô chọn nhiều "Bệnh gì: Tiểu đường · Bệnh thận · Khác" | 1 |
| mới M · câu phụ của câu 6 | Ba ý trong một thẻ: "Mổ cách đây bao lâu?" Dưới 12 tuần / 3–12 tháng · "Mổ gì?" Tim / Khớp, cột sống, dây chằng / Loại khác · "Bác sĩ mổ đã cho chủ tập lại chưa?" Rồi / Chưa / Chưa hỏi. "Dưới 12 tuần" mở khung MW (lần 5) | 1 |
| mới P · câu phụ của câu 7 | "Đang mang bầu" / "Đã sinh". Đã sinh thì hỏi tiếp: "Sinh thường hay sinh mổ?", "Sinh cách đây mấy tuần?" (ô số như tuần thai; app tự đếm tới mốc 6 và 12 tuần), "Đã khám hậu sản chưa?" (chỉ hỏi khi đã từ tuần 6), sinh mổ thì thêm "Bác sĩ đã cho chủ tập lại chưa?" (chỉ hỏi một lần: ở câu phụ của câu 6 nếu câu 6 là Có). Đang mang bầu: hỏi tuần thai (mục 7 L6). (lần 5, L-01, L-18; R17.14) | 1 |
| mới MW · số tuần sau mổ | "Mổ cách đây mấy tuần?" (ô số) khi mổ dưới 12 tuần, để app đếm tới hết tuần 12. Người có câu 7 thì câu này đứng sau câu 7, và bỏ qua khi ca mổ chính là ca sinh mổ của câu 7: số tuần chỉ hỏi một lần (N-06). Người Nam: ngay sau câu 6. Đã dựng (lần 5, R17.12) | 1 |
| mới N · giới tính Nam | 7 câu, câu 7 không hiện, thanh câu "Câu 7/7" | 1 |
| mới E · hết câu | Toàn Không: sang 0.9. Có đỏ, vàng, mổ, bầu, sau sinh: sang 0.8a đúng biến thể (bảng nhóm ở R17.7); vàng mà có "giữ" (bầu, sau sinh, mổ chưa tới mốc) sang VH (lần 5) | 1 |
| mới R · mở lại | Từ 5.7 "Trả lời lại", từ dải 12 tháng ở 1.1 (R17.11) hay từ 6.4 G (R17.45): biến thể K6, dòng đầu "Trả lời lại 8 câu nhé. Câu trả lời mới thay câu cũ." Hết câu: nhóm không đổi hoặc toàn Không thì "Xong" về 5.7; nhóm đổi thì "Tiếp" (khung RX) (lần 5, L-03; ra toàn Không là chỗ hở làm thận trọng, sổ luật mục 20) | 1 |
| mới RX · trả lời lại, nhóm đổi | Hết câu không về thẳng 5.7 mà "Tiếp" sang dạng mở lại của 0.8a: đỏ RE, vàng RV (có "giữ": RH), bầu RB, mổ RM, sau sinh RS hoặc RT, mổ đã được cho tập RU hoặc RJ. Đã dựng (lần 5, L-03, R16.4) | 1 |

#### 0.8a · Khuyên hỏi bác sĩ trước · L
**Luật:** R17.7–R17.10, R17.11–R17.14, R17.17, R17.18, R17.20, R17.23, R17.24, R16.4; F47, F24; Q22, Q23. **Hình:** dùng lại "Khăn đứng yên bên cạnh, chăm chú". Chữ sức khoẻ chờ D16. Lần 5: mọi màn chỉ đi bộ viết "Khăn chỉ xếp buổi đi bộ nhẹ" (E, O, W, M, RE, RM, B, RB, SC), không viết "chỉ ra" (M-07).

| Khung | Thay đổi | Đợt |
|---|---|---|
| E · vừa mở (thành **nhóm đỏ**) | Tiêu đề "Chủ nên hỏi bác sĩ trước khi tập tạ." Thẻ "Vì sao" kê các câu Có. Hai nút: "Tôi đã hỏi bác sĩ, được tập" và "Tôi sẽ hỏi. Trong lúc chờ, cho tôi đi bộ" (R17.8) | 1 |
| O · đã hỏi bác sĩ, được tập | Nhóm đỏ: vào chế độ nhẹ, không ra bài thường (R17.8, R17.17). Bệnh tim, câu 8: "Chủ ở chế độ nhẹ tới khi bác sĩ cho tập bình thường." Khăn ghi ngày xác nhận (R17.11) Xác nhận lúc đang chỉ đi bộ: "Tuần này Khăn vẫn giữ chuỗi cho chủ tới hết Chủ nhật. Từ giờ buổi tạ có mảnh như thường; đủ 3 buổi là tuần giữ lời." (lần 4) | 1 |
| L · đã chọn chế độ nhẹ | "đổi lại được trong Cài đặt" thành "Xem và đổi ở Tôi › Sức khoẻ" (F47). Ba ý: "tạ nhẹ hơn, nghỉ lâu hơn, dừng sớm" | 1 |
| mới V · **nhóm vàng** | "Chủ nên hỏi bác sĩ khi tiện. Trong lúc chờ, chủ tập được ở chế độ nhẹ." (R17.9). Nút chính "Tập ở chế độ nhẹ" (sang L), nút phụ "Tôi đã hỏi bác sĩ, được tập bình thường" (ra bài thường; tiểu đường, bệnh thận chỉ ra bằng nút này, R17.23) | 1 |
| mới W · đỏ, chọn "Tôi sẽ hỏi" | "Trong lúc chờ, Khăn chỉ xếp buổi đi bộ nhẹ và bài học động tác không tạ. Hỏi xong, chủ vào Tôi › Sức khoẻ bấm “Tôi đã hỏi bác sĩ, được tập”." (lần 5: đúng tên nút ở 5.7 I) Dòng "Tuần chờ bác sĩ không làm mất chuỗi tuần." (R17.10). Nhãn hội: mục 6, CN1. Dòng báo trước lúc onboarding (tuần làm quen): "Từ tuần sau, hội thấy chủ có nhãn Nghỉ ốm. Không ai thấy lý do." (lần 5, L-15, M-07; xong onboarding đúng Thứ Hai thì "Trong lúc chờ, trong hội chủ có nhãn Nghỉ ốm. Không ai thấy lý do.") Vào lúc tuần không còn kịp: "Tuần này vẫn tính như thường; từ Thứ Hai Khăn giữ chuỗi cho chủ." (lần 4) | 1 |
| mới K · lời hứa trên 3 khi vào chế độ nhẹ | Hỏi một lần: "Chủ đang hứa 5 buổi. Ở chế độ nhẹ, Khăn gợi ý khoảng 3 buổi tạ, cách ngày; ngày còn lại đi bộ." Nút "Đổi thành 3 buổi" / "Giữ 5 buổi" (R17.18) | 1 |
| mới G · mục tiêu bị khoá | Chủ chọn "Sức mạnh" ở 0.6 rồi vào chế độ nhẹ (R17.20): "Mục tiêu này đang tạm khoá." (lần 5) Bày các thẻ mục tiêu còn lại của 0.6 (mục 7 L4). Hiện mỗi khi chế độ nhẹ bật lên (0.8a O, D, các khung chế độ nhẹ, 6.1 H, 0.15), rồi tới tấm K nếu lời hứa trên 3 (lần 5, L-16). Mang bầu: khung GB | 1 |
| mới B · đang mang bầu | "Chủ nên hỏi bác sĩ sản trước khi tập tạ." Nút "Bác sĩ đã đồng ý cho tôi tập" (chế độ nhẹ suốt thai kỳ, không có nút ra) và "Tôi sẽ hỏi. Trong lúc chờ, cho tôi đi bộ". Dòng nói thật: "Tạ Nhỏ chưa có chương trình riêng cho bà bầu. Đây là bài nhẹ đã bỏ các động tác nên tránh." (R17.13) Chọn "Tôi sẽ hỏi": tuần chờ tính như Nghỉ ốm, cùng dòng báo nhãn như W (lần 4) | 1 |
| mới S · sau sinh | Theo R17.14 (lần 5): sinh thường dưới 6 tuần: "Giai đoạn này chủ đi bộ nhẹ thôi nhé." kèm "Còn {n} tuần nữa tới mốc khám hậu sản." (thêm "và tập cơ đáy chậu" khi đã có bài, mục 7 L5); không có học động tác. Từ tuần 6 chưa khám: khung SW. Sinh mổ chưa được cho tập: khung SC. Đã qua: khung T. Giai đoạn chỉ đi bộ: cùng dòng báo nhãn như W (lần 4) | 1 |
| mới M · mới mổ | Theo bảng R17.12. Dưới 12 tuần chưa được cho tập: như khung E. Đã được cho tập: khung U. Mổ tim, khớp, cột sống, dây chằng trong 3–12 tháng: thêm "Loại mổ này có lịch tập lại riêng. Chủ theo lịch của bác sĩ hoặc kỹ thuật viên vật lý trị liệu nhé." (lần 5); đã được cho tập: khung UJ. Chưa được cho tập: cùng dòng báo nhãn như W (lần 4) | 1 |
| mới C · mở lại từ 5.7 để xác nhận | K6. Tiêu đề "Xác nhận đã hỏi bác sĩ". Một nút "Tôi đã hỏi bác sĩ, được tập bình thường" (sang 6.17 B, hai tuần chuyển tiếp). Dòng nhỏ "Đây là lời chủ tự khai. Khăn ghi lại ngày hôm nay." (R17.11, R17.24) Cùng dòng tuần ra như O (lần 4). Đây là lối ra bài thường, không phải chỗ xác nhận của người đang chỉ đi bộ (lần 5, L-13) | 1 |
| mới T · sau sinh, chế độ nhẹ | Đã qua giai đoạn chỉ đi bộ (sinh thường đã qua tuần 6 và đã khám, hoặc sinh mổ đã được cho tập): "Chế độ nhẹ tới ít nhất tuần 12 sau sinh; tạm bỏ gập bụng, plank và bài nhảy." Đã dựng (lần 5, R17.14, R17.17) | 1 |
| mới U · mổ dưới 12 tuần, đã được cho tập | "Chế độ nhẹ tới hết tuần 12 sau mổ. Chủ chỉ chỗ mổ ở bước sau để Khăn tránh." Đã dựng (lần 5, R17.12) | 1 |
| mới UJ · mổ đặc biệt 3–12 tháng, đã được cho tập | Chế độ nhẹ không có mốc tuần: tới khi chủ xác nhận "được tập bình thường" ở 5.7 (0.8a C); kèm dòng lịch tập lại riêng. Đã dựng (lần 5, R17.12) | 1 |
| mới VH · vàng có "giữ" | Vàng kèm mang bầu, sau sinh hay mổ chưa tới mốc: không có nút "Tôi đã hỏi bác sĩ, được tập bình thường"; chế độ nhẹ tới mốc, các bài bị bỏ vẫn bỏ. Đã dựng (lần 5, L-09, R17.9) | 1 |
| mới D · xác nhận lúc đang chỉ đi bộ (đỏ) | K6, mở từ 5.7 I hoặc nút viền "Đã hỏi bác sĩ rồi?" và câu hỏi tuần ở 1.1: vào chế độ nhẹ, tuần đang chỉ đi bộ vẫn giữ tới Chủ nhật; xong về màn vừa rời (K7). Tấm G, K nếu cần. Đã dựng (lần 5, L-13, R17.8, R17.10) | 1 |
| mới DB · mang bầu, xác nhận bác sĩ sản | K6, nút "Bác sĩ đã đồng ý cho tôi tập": chế độ nhẹ suốt thai kỳ, rồi tấm GB. Đã dựng (lần 5, L-02, R17.13) | 1 |
| mới GB · mục tiêu bị khoá khi mang bầu | "Hai mục tiêu này đang tạm khoá." Giảm mỡ và Sức mạnh cùng khoá; chọn Tăng cơ hoặc Khoẻ tổng quát. Đã dựng (lần 5, R17.13, R17.20) | 1 |
| mới DS · sau sinh thường, xác nhận khám hậu sản | K6, nút "Tôi đã khám hậu sản, được tập": chế độ nhẹ tới ít nhất tuần 12. Mở từ câu hỏi tuần 1.1 HP hoặc 5.7 IP. Đã dựng (lần 5, L-01, R17.14) | 1 |
| mới DC · sinh mổ, xác nhận bác sĩ cho tập | K6, nút "Bác sĩ đã cho tập": chế độ nhẹ tới ít nhất tuần 12, kể cả dưới 6 tuần (lời bác sĩ mổ thắng). Mở từ 1.1 YC, 5.7 IC, 0.8a SC. Đã dựng (lần 5, L-01, L-18, R17.12, R17.14) | 1 |
| mới EP · đỏ kèm lý do chỉ đi bộ khác | Ví dụ đau, tức ngực và sinh thường dưới 6 tuần. Nút "Tôi đã hỏi bác sĩ rồi" (kết quả vẫn là đi bộ, M-04) và lối chỉ đi bộ nhẹ, không có học động tác (M-03). Thẻ nói lý do còn lại (M-01): "Chủ vẫn chỉ đi bộ nhẹ. Còn 2 tuần nữa tới mốc khám hậu sản."; từ tuần 6 chưa khám, sinh mổ hay mổ chưa được cho tập thì dùng chữ chờ của lý do đó. Đã dựng (lần 5, N-01, R17.8, R17.10, R17.14) | 1 |
| mới DP · xác nhận, cùng người mẫu EP | K6 từ 5.7 hoặc 1.1: Khăn ghi lại, chủ vẫn chỉ đi bộ, thẻ nói lý do còn lại; chế độ nhẹ khi hết mọi lý do (ví dụ qua 0.8a DS). Nút "Tôi đã hỏi bác sĩ rồi". Đã dựng (lần 5, N-01, M-01, M-04) | 1 |
| mới SW · sau sinh thường từ tuần 6, chưa khám | Vẫn chỉ đi bộ; thẻ không đếm tuần: "Chủ khám hậu sản xong thì báo Khăn ở Hôm nay hoặc Tôi › Sức khoẻ." Đã dựng (lần 5, N-07, R17.14) | 1 |
| mới SC · sinh mổ, bác sĩ chưa cho tập | Chỉ đi bộ nhẹ, không đếm tuần (không có mốc 6 tuần); chữ chờ "chờ bác sĩ cho tập"; nút "Bác sĩ đã cho tập" sang DC; "Khăn chỉ xếp buổi đi bộ nhẹ". Đã dựng (lần 5, L-01, R17.14) | 1 |
| mới RE, RV, RB, RM, RS, RT, RU, RH, RJ · dạng mở lại | Dạng K6 của E, V, B, M, S (gồm SW, SC), T, U, VH, UJ, mở từ 0.8 RX khi trả lời lại mà nhóm đổi: không thanh tiến độ, nút lùi về màn vừa rời, nút cuối "Xong" về 5.7. Nhãn Nghỉ ốm có ngay tuần này: "Trong lúc chờ, trong hội chủ có nhãn Nghỉ ốm. Không ai thấy lý do." Đã dựng (lần 5, L-03, R16.4, R17.8) | 1 |

#### 0.9 · Vùng hay đau hoặc chấn thương cũ · M
**Luật:** R17.15, R17.12; F24, F25; Q23, Q24. **Hình:** dùng lại hình trong gương mặt trước và sau. "Chỗ khác" là danh sách chữ như 1.2a O, không thêm lớp hình.

| Khung | Thay đổi | Đợt |
|---|---|---|
| E · chưa chọn | Tiêu đề phụ thành câu hỏi: "12 tháng qua chủ có chấn thương, hoặc chỗ nào ở xương, khớp, gân, cơ hay đau khi vận động không?" (chờ D16). Thêm nút "Chỗ khác" (K4) | 1 |
| Q · từ câu 6 của 0.8 | Câu 6 giờ là mổ: "Chủ chỉ chỗ mổ cho Khăn tránh nhé." "Vết mổ" có sẵn trong Chỗ khác | 1 |
| N · không đau chỗ nào | Nếu đã khai mổ (câu 6) hoặc vừa bỏ hết các chỗ đã chọn: sang khung X | 1 |
| mới O · tấm Chỗ khác | Cổ, khuỷu tay, hông, cổ chân, bàn chân, vết mổ (chỉ khi câu 6 là Có). Chọn được nhiều. Chỗ đã chọn hiện thành viên chữ dưới hình. Không có "Ngực" | 1 |
| mới X · hỏi lại | "Chỗ mổ giờ ổn hẳn rồi à?" (hoặc "chỗ chấn thương") nút "Ổn rồi, không đau" / "À, vẫn còn" (quay lại chọn) | 1 |
| mới R · mở lại từ 5.7 | Mẫu cho K6: không thanh tiến độ, nút cuối "Xong" về 5.7 | 1 |

#### 0.10 · Phòng tập đầu tiên · S
**Luật:** D7; F18. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| H · lấy phòng của bạn trong hội | Bỏ khung ở bản đầu (D7; lúc này chủ cũng chưa vào hội) | 7 |

#### 0.11 · Checklist dụng cụ của phòng · S
**Luật:** R16.10; F28; Q21b. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| W · tập ở nhà, tích rất ít | Thẻ nói thật nhóm động tác nào chưa có bài, có tính dây nếu chủ khai ở 0.13: "Với chỗ này, nhóm Kéo và Đẩy qua đầu chưa có bài. Khăn ra buổi toàn thân với những bài làm được." Bỏ câu hứa "một sợi dây là đủ" | 7 |
| (mọi khung) | Số bài ghi "chưa trừ chỗ đau, Khăn tính lại ở bước cuối" | 7 |

#### 0.12 · Bước tạ của phòng · M
**Luật:** R16.6; F26. **Hình:** dùng lại ba hình nỉ thanh đòn, đĩa, tạ tay, và biểu tượng tạ ấm, khung Smith có sẵn ở 0.11; lựa chọn của khung K, M là chữ.

| Khung | Thay đổi | Đợt |
|---|---|---|
| P, D · đĩa nhỏ nhất | Thêm "Số khác" (ô nhập, K10: 0,25–50 kg) | 7 |
| T · tạ tay | Thêm "Số khác" và "Tạ lẻ, không đều" (mở ô gõ các quả phòng có) | 7 |
| mới K · tạ ấm | Khi 0.11 có tạ ấm: "Tạ ấm ở đây có những quả nào?" 8 / 12 / 16 kg / Số khác / Chưa biết | 7 |
| mới M · khung Smith | Khi 0.11 có khung Smith: "Thanh của khung Smith nặng bao nhiêu?" Không rõ, coi như 0 / 7 kg / 15 kg / Chưa biết | 7 |
| (đường đi) | Không có món nào cần hỏi thì bỏ qua 0.12, sang thẳng 0.13 | 7 |

#### 0.13 · Dụng cụ cá nhân · S
**Luật:** F27, F28, F24. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| G · dây và găng tay | Bỏ găng tay và đai lưng (app không dùng tới). Khung G bỏ | 7 |
| E, B, N | "thêm trong Cài đặt" thành "sửa ở Tôi › Phòng tập". N (không mang gì): một dòng nói thật nhóm động tác thiếu bài ở phòng vừa nhập, như 0.11 W | 7 |
| (mở lại) | Mở từ dòng "Đồ chủ mang theo" của 5.4 theo K6, "Xong" về 5.4 | 7 |

#### 0.14 · Hội: lập hoặc vào · M
**Luật:** R8.5; F8. **Hình:** dùng lại "Khăn đứng cạnh ba chiếc hộp đồ bỏ quên".

| Khung | Thay đổi | Đợt |
|---|---|---|
| mới H · đã có hội (lùi từ 0.15) | Không còn hai lựa chọn. Thẻ hiện hội đang có: "Chủ đang ở Hội Tạ Nhỏ Cầu Giấy · 4 người." Nút "Tiếp" sang 0.15 | 4 |

#### 0.14a · Lập hội mới · S
**Luật:** R15.1, R1.6; F8, F24. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| D · tạo xong | Nút chính thành "Tiếp" (sang 0.15; mở từ 2.9 thì về 2.1). "Chia sẻ mã" thành nút phụ. Nội dung chia sẻ: "Vào Hội Tạ Nhỏ Cầu Giấy trên app Tạ Nhỏ: mở [địa chỉ app], cài lên màn hình chính, rồi nhập mã X7K-DH2." | 4 |
| (mở từ 2.9) | Theo K6, không có thanh tiến độ | 4 |

#### 0.14b · Vào hội bằng mã · M
**Luật:** R7.3, R8.3, R8.4, R8.6, R8.12, R8.16, R15.2; F30, F31, F24; Q21a. **Hình:** dùng lại "Khăn chờ chủ gõ mã" và ảnh cả hội vẫy chào.

| Khung | Thay đổi | Đợt |
|---|---|---|
| W · mã sai | "Không có hội nào có mã này, hoặc mã đã được đổi." Thêm nút phụ "Tập một mình trước" | 4 |
| F · hội đã đủ 10 người | Nút "Lập hội mới" và "Tập một mình trước" | 4 |
| P · mã đúng, xem trước | Hội đã có người trùng cả bạn đồng hành lẫn màu: dòng nhẹ "Hội đã có một Khăn Bạc hà. Chủ đổi màu không?" nút nhỏ "Đổi màu" (mở bảng màu của 0.4) / "Cứ giữ" | 4 |
| S · vào thành công | Dòng thêm: "Tuần này là tuần làm quen với hội: chủ chưa tính vào mục tiêu, buổi của chủ vẫn góp vào quạt." | 4 |
| mới D · tên chủ trùng | Lỗi ô nhập: "Trong hội đã có một Hà. Chủ thêm một chữ cho dễ phân biệt nhé." Ô sửa tên (tối đa 16 ký tự) ngay trên thẻ, sửa xong mới vào được | 4 |
| mới V · vào lại hội cũ trong 8 tuần | "Chào mừng chủ về lại Hội Tạ Nhỏ Cầu Giấy. Tuần này chủ vẫn được tính." Không có tuần làm quen; cùng danh tính thì bài cũ nối lại | 4 |
| mới X · mã của hội đã đóng | "Mã này đã hết dùng: hội đã đóng." Nút "Lập hội mới" / "Tập một mình trước" | 4 |
| mới R · vào lại bị chặn | Đã vào lại hội này một lần trong 8 tuần: "Chủ vừa vào lại hội này ngày 7/12. Từ Thứ Hai 1/2 chủ mới vào lại được." Nút "Lập hội mới" / "Tập một mình trước" (R8.12) (lần 4) | 4 |

#### 0.15 · Bộ khởi đầu và tuần đầu tiên · M
**Luật:** R7.1, R7.2, R3.1, R16.10, R17.8, R17.13, R17.16, R17.17; F8, F28, F48. **Hình:** dùng lại "Khăn mặc băng cổ tay vải và tất lệch đôi, giơ tay khoe".

| Khung | Thay đổi | Đợt |
|---|---|---|
| H · có hội | Hôm nay không phải Thứ Hai: "Tuần này là tuần làm quen: tập được buổi nào hay buổi đó. Chuỗi tuần bắt đầu từ Thứ Hai." | 3 |
| H, S | Thẻ tóm tắt thêm số phút ("3 buổi · 60 phút"); số bài tính lại sau khi trừ chỗ đau, nói thật nhóm thiếu bài | 7 |
| H, S | Cuối thẻ có liên kết nhỏ "Tập ở chế độ nhẹ" cho mọi người (R17.17) | 1 |
| H, S | Lùi về thì 0.14 hiện hội đang có (0.14 H) | 4 |
| L · chế độ nhẹ | Dòng K9; lời hứa là số chủ đã chọn ở 0.8a K | 1 |
| mới W · chờ bác sĩ | Dòng chờ theo trạng thái, dùng chữ chờ của R17.8 (lần 5, L-17): nhóm đỏ "Trong lúc chờ hỏi bác sĩ: đi bộ nhẹ và học động tác không tạ."; mang bầu "Trong lúc chờ bác sĩ sản cho tập: đi bộ nhẹ."; sau sinh "chờ mốc khám hậu sản" hay "chờ khám hậu sản": đi bộ nhẹ, không có học động tác. Thanh mảnh 0/N ghi "Chủ tập tạ thì mới bắt đầu có mảnh." (lần 5) | 1 |
| mới O · từ 65 tuổi | Dòng không chặn: "Chủ ngoài 65 rồi, Khăn cho mình bắt đầu chậm hơn một chút. Lâu rồi chủ chưa khám sức khoẻ thì nên khám một lần." kèm nút nhỏ "Tập ở chế độ nhẹ" (lần 5, R17.16). Riêng khung này, dòng mảnh rút ngắn: "Mỗi buổi xong: 1 mảnh. Đủ 3 mảnh là của Khăn." | 1 |
| mới R · lời hứa 1 | Thanh "0/1", "Mỗi buổi là một món." | 3 |

### Nhánh 1: Vòng lặp hằng ngày

#### 1.1 · Hôm nay · L
**Luật:** R2.2, R2.8, R2.10, R2.12, R3.1, R3.2, R5.1, R6.4, R6.8, R7.1, R7.2, R8.14, R6.9, R17.8, R17.10, R17.11, R17.13, R17.14, R17.22, R17.35, R4.10; F4, F5, F17; Q6, Q7, Q8, Q10. **Hình:** dùng lại kh_sleepy (C), ảnh Khăn đi bộ của 1.7 (Y), các dáng đã có.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A · vừa mở | Bỏ "theo lịch". Chip tuần "còn 2 buổi tuần này". Dưới thẻ buổi thêm hai lối nhỏ: "Đi bộ" (sang 1.7 B) và "Xin nghỉ tuần này" (sang 6.3) | 3 |
| R · ngày nghỉ | Không còn ngày nghỉ theo lịch. Khung thành "Hôm qua vừa tập": bong bóng "Hôm qua chủ tập rồi, hôm nay nghỉ cho cơ hồi lại cũng được." Nút chính vẫn "Vào tập", nút phụ "Đi bộ" | 3 |
| D · đã tập xong hôm nay | "Xem lại buổi tập" mở 4.3. Buổi hôm nay đã dừng giữa chừng: nút chính "Tập tiếp buổi lúc sáng" (gộp vào cùng buổi). Buổi trọn: nút phụ nhỏ "Tập thêm" kèm "không tính, không có mảnh" | 3 |
| F · tuần đã đủ | Chuỗi "7 tuần liền" (không phải 6). Nút phụ "Tập thêm · không tính, không có mảnh" | 3 |
| U · buổi dở từ hôm qua | Buổi đã tự kết thúc sau 3 tiếng (R2.8): một dòng "Buổi tối qua đã tự kết thúc, tính cho Thứ Tư." Không có "Tập tiếp" | 3 |
| X · tuần nghỉ có phép | Thẻ tuần bấm được, mở 6.3 H. Không có chữ "huỷ". Thêm "Tập đủ 3 buổi thì tuần này thành tuần giữ lời, phép trả lại." | 3 |
| W · tuần đầu | "Tuần làm quen · tập được buổi nào hay buổi đó", "Chuỗi tuần bắt đầu từ Thứ Hai." Xong onboarding đúng Thứ Hai thì là tuần thường, không có dòng này | 3 |
| mới C · hôm nay nghỉ theo ý chủ | Sau "Nghỉ hôm nay" ở 1.2 hoặc 1.2b: Khăn ngủ trong hộp, "Hôm nay nghỉ. Mai gặp lại chủ." Không tốn phép. Nút nhỏ "Đổi ý, vào tập" | 3 |
| mới E · đã đi bộ hôm nay | "Đi bộ 25 phút xong rồi. Đi bộ không tính vào lời hứa." Tuần chưa đủ thì nút chính vẫn "Vào tập" (đi bộ không chiếm suất trong ngày) | 3 |
| E · người đang chỉ đi bộ (khung Y) | Chuyển từ Đợt 1 (phán 6): người ở trạng thái Y đã đi bộ hôm nay thì không có "Vào tập"; thẻ giữ lời chờ của Y và nút viền xác nhận (R17.10) (lần 5) | 3 |
| mới S · tuần Nghỉ ốm | Thẻ tuần "Nghỉ ốm · chuỗi tuần đứng yên · từ lúc khai không có mảnh"; mảnh trước lúc khai vẫn giữ (chờ D16; lần 4). Nút "Vào tập" vẫn có | 3 |
| mới N · lời hứa 1 | Chip "1 buổi mỗi tuần · toàn thân 3 bài" | 3 |
| mới L · chế độ nhẹ | Viên "Chế độ nhẹ" cạnh tên buổi (K9) | 2 |
| mới Y · chờ bác sĩ | Khăn đi bộ. "Trong lúc chờ hỏi bác sĩ, hôm nay mình đi bộ nhẹ nhé." Nút chính "Đi bộ" (1.7 W), liên kết "Học trước động tác, không tạ" (1.3 H) chỉ cho nhóm đỏ (lần 5, L-17). Lối ra là nút viền trong thẻ (lần 5): "Đã hỏi bác sĩ rồi?" sang 0.8a D (không phải 0.8a C, L-13; đỏ kèm sau sinh dưới 6 tuần: 0.8a DP), mang bầu sang 0.8a DB; vào trạng thái này sau 6.1 nhóm gọi 115 hoặc nhóm hai thì là "Đã đi khám rồi?", sang 6.1 H. Chip tuần theo chữ chờ của R17.8, ví dụ "Tuần chờ hỏi bác sĩ · chuỗi tuần tạm dừng, không mất" (lần 5); vào trạng thái này khi tuần không còn kịp: khung YL. Tuần đầu (tuần làm quen): nhãn hội là "Tuần làm quen", dòng nhắc "Từ tuần sau, hội thấy chủ có nhãn Nghỉ ốm. Không ai thấy lý do." (lần 5, L-15). Mọi trạng thái chỉ đi bộ do app đặt dùng khung này: nhóm đỏ chưa xác nhận, mang bầu chưa được cho tập, sau sinh còn chỉ đi bộ (khung YP, YC), sau 6.1 (lần 4), mang bầu sau nhóm sản khoa (khung HB) | 1 |
| mới H · thẻ "Chủ đã đi khám chưa?" | Từ tuần chỉ đi bộ liền thứ ba, mỗi tuần một thẻ trong khung Y. Câu theo trạng thái (R17.10, lần 5): "Chủ đã đi khám chưa?" (đỏ, mang bầu chờ bác sĩ sản, sau 6.1), "Chủ đã khám hậu sản chưa?" (khung HP), "Bác sĩ cho tập lại chưa?" (sinh mổ chưa được cho tập; sau "Dặn nghỉ thêm": khung HS), "Bác sĩ sản cho tập lại chưa?" (khung HB). "Rồi" mở đúng màn xác nhận, đã chọn sẵn, có nút lùi: 0.8a D (DP), DB, DS, DC; 6.1 H (HH), PR (lần 5; L22 và lần 4 ghi "0.8a C, B hoặc S", sai lối). "Chưa" thì "Được, tuần này Khăn vẫn giữ chuỗi cho chủ.", thẻ nhường chỗ cho thẻ đi bộ có nút viền. Lúc chưa trả lời, chip nói "chờ chủ trả lời" (L-20); thẻ nằm đó tới Chủ nhật, kèm "Chủ trả lời trong tuần này để Khăn giữ chuỗi nhé." (lần 5, WAIT_ASK_LATE). Không phải màn tự hiện (mục 7, L22) (lần 4) | 1 |
| mới I · tuần vừa được cho tập lại | Ra khỏi chỉ đi bộ giữa tuần: chip tuần "Tuần này vẫn giữ chuỗi tới Chủ nhật · buổi tạ có mảnh như thường", nút chính "Vào tập" (lần 4) | 1 |
| mới YL · vào chỉ đi bộ khi tuần không còn kịp | Chip "Tuần này vẫn tính như thường; từ Thứ Hai Khăn giữ chuỗi cho chủ.", không có nhãn Nghỉ ốm tuần này; còn lại như Y. Đã dựng (lần 5, L-05, R17.10) | 1 |
| mới HS · câu hỏi tuần sau "Dặn nghỉ thêm" | "Bác sĩ cho tập lại chưa?" thay cho "Chủ đã đi khám chưa?". "Rồi" sang 6.1 H; "Chưa" thì thẻ đi bộ có nút viền "Bác sĩ cho tập rồi?". Đã dựng (lần 5, L-20, R17.35) | 1 |
| mới YP · sau sinh thường, trước tuần 6 | Chỉ đi bộ; thẻ "Còn 2 tuần nữa tới mốc khám hậu sản."; chữ chờ "chờ mốc khám hậu sản"; chưa có câu hỏi tuần và nút xác nhận; không có học động tác. Đã dựng (lần 5, L-01, R17.14) | 1 |
| mới HP · sau sinh thường, từ tuần 6 | Thẻ "Chủ đã khám hậu sản chưa?" theo mẫu H; "Rồi" sang 0.8a DS. Ngày mẫu Thứ Hai 14/12 (sinh 28/10, mốc 9/12; N-04). Đã dựng (lần 5, L-01, R17.14) | 1 |
| mới HB · mang bầu, sau nhóm sản khoa | Chỉ đi bộ, giữ chuỗi, không tốn phép, nhãn Nghỉ ốm; dòng dấu hiệu sản khoa; nút viền "Bác sĩ sản cho tập lại rồi?" sang 6.1 PR; từ tuần chờ thứ ba câu "Bác sĩ sản cho tập lại chưa?"; không có học động tác, không có "Cho tập bình thường". Đã dựng (lần 5, L-04, R17.13) | 1 |
| mới PD · mang bầu, chính ngày dừng ở nhóm sản khoa | Không mời đi bộ hay tập. Nút chính "Mở điện thoại để gọi", dòng nhỏ "Tạ Nhỏ không lưu số bác sĩ, chủ chọn số trong máy."; liên kết "Tôi gọi rồi" trả lời bong bóng ("Tốt rồi. Giờ chủ nghỉ ngơi nhé."), nút chính lặng xuống. Thẻ có dòng K2 của buổi đã dừng, dòng dấu hiệu sản khoa, và lời "từ mai chỉ đi bộ nhẹ". Không có nút xác nhận trong thẻ hôm đó (vòng sửa 3 bỏ nút "Bác sĩ sản cho tập lại rồi?"); từ hôm sau là khung HB. Đã dựng (lần 5, N-02, R17.13) | 1 |
| mới YC · sinh mổ, bác sĩ chưa cho tập | Chỉ đi bộ ở mọi tuần, không đếm "còn mấy tuần"; chip "Tuần 3 sau sinh"; chữ chờ "chờ bác sĩ cho tập"; nút viền "Bác sĩ đã cho tập" bấm được lúc nào cũng được, sang 0.8a DC; từ tuần chờ thứ ba câu "Bác sĩ cho tập lại chưa?". Đã dựng (lần 5, L-01, R17.14) | 1 |
| mới Z · dải hỏi lại sức khoẻ | Dải K13: "Đã một năm từ lần Khăn hỏi sức khoẻ. Trả lời lại 8 câu nhé?" sang 0.8 R; x là Để sau | 1 |
| mới K · thẻ Chọn món kế tiếp | K11: "Chọn món kế tiếp · đang giữ 2 mảnh", chạm mở 1.6b K | 6 |
| mới V · dải bị gỡ khỏi hội | Dải K13: "Chủ không còn ở Hội Tạ Nhỏ Cầu Giấy. Nhật ký và tủ đồ vẫn nguyên." Chạm sang 2.9 F | 4 |

#### 1.2 · Check-in · M
**Luật:** R6.3, R6.7, R6.8, R6.9, R17.13, R17.15, R17.19, R17.27, R17.29; F11, F19, F21; Q2, Q24. **Hình:** dùng lại kh_ready, kh_expr_tired.

| Khung | Thay đổi | Đợt |
|---|---|---|
| S · như mọi khi | Thẻ "Như mọi khi" lấy chỗ đau của lần check-in gần nhất: "Đau: gối trái, đau nhẹ" hoặc "Không đau" | 3 |
| G, Y · kết quả | Thẻ kết quả thêm dòng chỗ đau. Chữ vùng vàng thống nhất với 1.3 Y: "Hơi mệt: mỗi bài bớt 1 lượt, tạ giữ nguyên." | 3 |
| G · ở chế độ nhẹ, chọn Sung | Biến thể chữ: "Sung thì tốt. Ở chế độ nhẹ, Khăn vẫn giữ tạ như kế hoạch." | 2 |
| V · ốm có sốt | Hai nút: "Nghỉ hôm nay" (sang 1.1 C, không tốn gì) và "Xin nghỉ cả tuần" (sang 6.3 F). Bỏ câu "Xin nghỉ có phép thì chuỗi tuần vẫn giữ". Còn phép: "Xin nghỉ cả tuần thì dùng 1 phép, chuỗi tuần đứng yên." Hết phép: "Hết phép thì tuần này là Nghỉ ốm: chuỗi tuần đứng yên, không tốn gì. Từ giờ tới hết tuần, buổi tập không có mảnh; mảnh đã có vẫn giữ." (chờ D16; lần 4). Tuần không còn kịp: còn phép thì nút thành "Xin nghỉ tuần sau" (dùng phép); hết phép thì không đặt trước được: "Tuần sau còn ốm thì chủ khai lại vào tuần sau nhé." (lần 4). Dòng "Tuần này chỉ còn 1 ngày mà thiếu 3 buổi, nên tuần này tính như thường." Sau 21:00 hôm nay không còn đếm là một ngày: "Đã quá 21:00 nên hôm nay không tính vào hạn." (lần 4) | 3 |
| P · hôm qua có báo đau | Thay bằng câu của 1.2c khi chủ chưa trả lời lúc mở app: "Gối trái hôm qua giờ sao rồi?" Hết đau / Như cũ / Đau hơn; dòng nhỏ nói buổi tới làm gì theo hàng luật đã áp hôm qua (lần 5, L-07, R17.29) | 1 |
| mới D · đau 9–10 (từ 1.2a) | "Đau mức này thì hôm nay nghỉ tạ, và chủ nên đi khám. Không tốn phép." Nút chính "Nghỉ hôm nay" (1.1 C), nút phụ "Đi bộ nhẹ, nếu đi không đau" (lần 5), dòng chữ "Khi nào nên đi khám?" (6.2) (chờ D16) | 1 |
| mới B · đang mang bầu | Thẻ nhắc mỗi buổi: "Uống đủ nước, tránh chỗ nóng, thấy không khoẻ thì dừng." Dòng dấu hiệu: "Ra máu, rỉ nước ối, cơn gò đau đều: dừng tập và gọi bác sĩ sản." (chờ D16) | 1 |
| (vùng đã khai ở 0.9) | Không hỏi lại mỗi ngày; chỉ hỏi khi vùng đó có báo đau trong 14 ngày gần nhất (R17.15) | 1 |

#### 1.2a · Hôm nay đau chỗ nào? · M
**Luật:** R17.15, R17.26, R17.27, R17.33; F6, F21; Q24. **Hình:** dùng lại "Khăn lo lắng, tay đặt lên đúng chỗ đau", hình trong gương. Chữ chờ D16.

| Khung | Thay đổi | Đợt |
|---|---|---|
| P · vừa mở | Dòng K5 ở đầu tấm | 1 |
| O · Chỗ khác | Danh sách K4, cuối là "Ngực". Chạm "Ngực" sang thẳng 6.1 C, không qua mức và kiểu đau Vào từ "Ngực" thì 6.1 có "Tôi bấm nhầm" (6.1 Q) (lần 4) | 1 |
| R · gối đau nhẹ 3–4 | "Hôm nay bài dùng gối hạ một nấc, biên độ ngắn hơn, không tăng tạ." | 1 |
| H · lưng dưới đau vừa 5–6 | "Khăn đổi sang bài tương tự. Chủ làm thử, chỉ hơi ê (0–2) thì tập. Không có bài như vậy thì hôm nay bỏ nhóm bài đó." (lần 5, R17.27) | 1 |
| X · cổ tay nhói | "Đau nhói thì hôm nay không tập cổ tay. Các chỗ khác vẫn tập được." Nút chính "Xem khi nào nên đi khám" (6.2), nút phụ "Về câu hỏi đầu buổi" (lần 5) | 1 |
| mới A · hơi ê 1–2 | "Hơi ê thôi. Khăn ghi lại, hôm nay tập bình thường." | 1 |
| mới S · đau nhiều 7–8 | "Đau nhiều thì hôm nay không tập gối. Các chỗ khác vẫn tập được." Nút như khung X ("Về câu hỏi đầu buổi", lần 5) | 1 |
| mới Z · rất đau 9–10 | Sang 1.2 D | 1 |
| mới M · thêm chỗ đau | Nút nhỏ "Thêm chỗ đau khác" ở kết quả, quay lại bước chọn chỗ; kết quả gộp hai chỗ, mỗi chỗ một dòng | 1 |

#### 1.2b · Hôm nay vùng đỏ: chọn cách tập · S
**Luật:** R2.2, R2.3, R2.4, R2.12, R6.9; Q10. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| T, S, W, R | Dòng kết quả của mỗi thẻ lấy theo trạng thái thật (K2): tuần đã đủ thì buổi rút gọn ghi "Tập thêm · không tính, không có mảnh"; tuần Nghỉ ốm ghi "Tính 1 buổi · không có mảnh"; đã có buổi tính hôm nay ghi "Tập thêm". "Nghỉ hôm nay" sang 1.1 C | 3 |

#### 1.3 · Buổi tập hôm nay (xem trước) · L
**Luật:** R3.1, R17.8, R17.13, R17.16, R17.19, R17.20, R17.22, R17.25, R17.27, R17.31, R17.36, R17.37, R17.41, R17.44, R17.46; F11, F12, F45; Q22, Q25. **Hình:** dùng lại hình kiểu động tác và "Khăn ôm sẵn tạ tay cho bài đầu tiên".

| Khung | Thay đổi | Đợt |
|---|---|---|
| Y · hơi mệt | Chữ thống nhất với 1.2 Y | 3 |
| P · bỏ bài vì đau | Nhãn trên bài theo bậc: 3–4 "Hạ một nấc vì gối"; 5–6 "Đổi bài vì gối"; 7–8 và nhói "Hôm nay không tập gối"; sau 7–10 "Tạm khoá tới khi gối hết đau" | 1 |
| T · học kỹ thuật | "4 tuần đầu" thành "Giai đoạn học kỹ thuật (4 tuần có tập và 8 buổi)" | 2 |
| M · mở giữa buổi | Nút lùi về 1.4, không về 1.2. Chạm một bài đã xong mở 1.4d để sửa set của bài đó (F12) | 3 |
| mới L · chế độ nhẹ | Dòng K9. Mỗi bài 10–15 lần; 1–2 set trong 2 tuần đầu rồi 2–3 set. Bài bị loại đổi sang máy hoặc tạ tay, nhãn "Đổi sang máy (chế độ nhẹ)". Buổi 60 phút: "Phần tạ tối đa 45 phút, cuối buổi 5 phút đi chậm." | 2 |
| mới F · lần đầu gặp bài | Nhãn "Lần đầu · Khăn dò mức", số theo mức thử R17.36 ("4 kg · 2 set × 10"). Cột thấp trong 4 tuần đầu: tạ đòn đổi sang tạ tay, nhãn "Tạ tay thay tạ đòn trong 4 tuần đầu" | 2 |
| mới X · hai tuần chuyển tiếp | "Hai tuần chuyển tiếp: 8–12 lần, tạ giữ nguyên, dừng khi còn 3 lần." | 2 |
| mới E · đang mang bầu | Dòng nhắc "Uống nước, tránh nóng, thấy không khoẻ thì dừng." Bài nằm ngửa, nằm sấp, nín thở gồng, nhảy đã đổi, nhãn "Đổi vì đang mang bầu". Từ 65 tuổi: mỗi buổi có một bài thăng bằng hoặc một chân có vịn, nhãn "Bài thăng bằng" | 2 |
| mới R · buổi rút gọn | 3 bài chính, nửa số set, tạ nhẹ 10%. Dòng K2 "Tính 1 buổi · có 1 mảnh" | 3 |
| mới A · lên dần sau khi vắng | "Quay lại sau một thời gian: mỗi bài một nửa mức cũ, 2 set, dừng khi còn 4–5 lần. Nghỉ ngắn không làm mất thành quả." | 3 |
| mới N · lời hứa 1 | "Toàn thân · 3 bài chính" | 3 |
| mới H · học trước, không tạ | Cho người chờ bác sĩ: danh sách bài của buổi đầu, không số tạ, mỗi bài chỉ có nút "Xem động tác" (1.4a L), không có nút Bắt đầu. Dòng "Học trước cho quen. Khi bác sĩ cho tập, Khăn ra buổi nhẹ." | 1 |

#### 1.4 · Đang tập · L
**Luật:** R2.11, R17.19, R17.25, R17.31, R17.36, R17.37, R17.44, R17.46, R11.1; F11, F12, F23, F45; Q22, Q25. **Hình:** dùng lại bóng trong gương và kh_copy; thả lỏng dùng dáng đi bộ của 1.7.

| Khung | Thay đổi | Đợt |
|---|---|---|
| M · set chính | Dòng "Lần trước" chỉ có khi đã từng làm bài này. Chạm ô số mở 1.4d. Có nút mở danh sách bài (1.3 M) | 3 |
| R · đang nghỉ | Chỗ của 1.4f dùng cho 1.4h ở lần đầu làm bài | 2 |
| mới F · lần đầu làm bài | Không có "Lần trước". Ô số điền sẵn mức thử, đích "10 lần". Bong bóng "Lần đầu làm bài này, Khăn dò mức cho chủ. Làm 10 lần rồi nói Khăn nghe." Xong set thì 1.4h hỏi | 2 |
| mới H · chế độ nhẹ | Đích "10–15 lần · dừng khi còn dư 4 lần". Một dòng mỗi bài: "Thở ra lúc đẩy hoặc kéo. Không nín thở." Đồng hồ nghỉ 2–3 phút, không có nút bỏ qua. Biến thể chuyển tiếp: "8–12 lần · dừng khi còn 3 lần" | 2 |
| mới A · lên dần sau khi vắng | Đích "dừng khi còn 4–5 lần". Không có thẻ kỷ lục | 3 |
| mới P · bài đang hạ nấc vì đau | Nhãn nhỏ trên tên bài: "Hạ một nấc vì gối" | 1 |
| mới C · thả lỏng cuối buổi (chế độ nhẹ) | Sau bài cuối, trước 1.5: "Đi chậm 5 phút cho nhịp tim xuống." đồng hồ 5 phút. Người khai huyết áp cao: bắt buộc, không có nút bỏ qua. Người khác ở chế độ nhẹ: có "Bỏ qua" | 2 |
| (mọi khung) | 20–30 phút không ghi set thì nhả khoá giữ màn hình sáng, lần chạm sau mở 6.12 (R2.11) | 3 |

#### 1.4a · Hướng dẫn động tác · S
**Luật:** R17.8, R17.36. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| V · từ buổi tập | "Bắt đầu với 10 kg (nam) · 6 kg (nữ)" thành mức thử của chính chủ theo R17.36: "Mức thử của chủ: 4 kg. Hai lần đầu Khăn dò lên dần." | 2 |
| L · từ thư viện | Dùng cho "Học trước động tác" của người chờ bác sĩ: dòng mức tạ thành "Chưa cầm tạ: học động tác trước." | 2 |

#### 1.4b · Báo đau giữa buổi · L
**Luật:** R2.5, R2.6, R2.7, R17.14, R17.26, R17.28, R17.31, R17.33; F2, F45; Q1, Q24. **Hình:** dùng lại hình trong gương và nét mặt lo của 1.2a. Chữ chờ D16.

| Khung | Thay đổi | Đợt |
|---|---|---|
| P · vừa mở | Dòng K5. "Chỗ khác" dùng K4, có "Ngực" (sang 6.1 A). Sửa lỗi JS khi chọn Chỗ khác rồi "Nhói, buốt" "Ngực" vào 6.1 Q (có "Tôi bấm nhầm") (lần 4). Dưới K5 có ghi chú mỏi cơ như 1.2a P, nói cả mỏi cơ ngực, để chủ biết trước khi chạm Ngực (lần 5, L-10) | 1 |
| T · kiểu đau | Thêm lựa chọn "Nghe rắc, sưng nhanh, khớp lệch" (sang 6.1 N: dừng chỗ đó, chỗ khác tập tiếp); đã chọn mức 9–10 thì sang 6.1 NX, nút chính "Kết thúc buổi" (lần 5, L-11, R17.28) | 1 |
| A · hơi ê 1–2 | Thêm "Lần sau vẫn theo kế hoạch." Dừng buổi khi chỉ báo 1–2 không tăng là tự dừng, không có mảnh (R2.5); tấm không nói thêm, 1.4g Y nói lúc chủ dừng (lần 4) | 1 |
| B · đau nhẹ 3–4 | Câu mới: "Giảm tạ còn 10 kg và xuống chậm 3 giây. Lần sau Khăn bắt đầu thấp hơn một nấc; hai buổi không đau thì thử lại mức cũ." Bỏ "lần sau Khăn vẫn tăng tạ như bình thường" Dừng buổi sau đó có mảnh (lần 4). Số kg tính theo bài đang tập. Không có nút "Giữ nguyên, tập tiếp": không có lối từ chối giảm tạ (lần 5, L-21, R17.28) | 1 |
| C · từ 5 hoặc tăng dần | Thêm "Các bài sau dùng gối hôm nay hạ một nấc." Kiểu "tăng dần" ở mức 1–6 về khung này; tăng dần ở 7–8, 9–10 về D, E vì hàng nghiêm hơn thắng: tăng dần xử lý "ít nhất như mức 5–6" (lần 5, phán 5a, R17.26) Đau tăng dần là app bảo dừng bài: dừng buổi sau đó có mảnh (lần 4) | 1 |
| X · nhói, buốt | "Dừng bài này, hôm nay không tập gối nữa. Các chỗ khác vẫn tập được." Nút chính "Xem khi nào nên đi khám" (6.2 B), nút phụ "Sang bài sau" Dừng buổi sau đó có mảnh (lần 4) | 1 |
| mới D · đau nhiều 7–8 | "Đau nhiều thì dừng bài này và không tập gối nữa hôm nay." Nút như X Dừng buổi sau đó có mảnh (lần 4) | 1 |
| mới E · rất đau 9–10 | "Hôm nay mình dừng buổi ở đây, và chủ nên đi khám." Nút chính "Kết thúc buổi" (sang 1.5, rồi 1.6 S). Đã xong ít nhất 1 bài: K2 "Tính 1 buổi · có 1 mảnh"; chưa xong bài nào: "Buổi này chưa tính, không sao cả." | 1 |
| mới Q · hỏi lại sau một set | Sau set kế của bài đã giảm tạ vì 3–4, trên màn nghỉ: "Gối sau set này thế nào?" Đỡ hơn / Như cũ / Đau hơn. Như cũ hoặc Đau hơn sang khung C | 1 |
| mới S · sau sinh | Người sau sinh thấy thêm một dòng dưới K5: "Són tiểu, nặng tức vùng chậu? Dừng bài này." Chạm thì dừng bài và mời 6.2 G (mục 7 L8) App bảo dừng bài, nên dừng buổi sau đó có mảnh (lần 4) | 1 |

#### 1.4c · Hỏi bước tạ lần đầu · M
**Luật:** R16.6; F26. **Hình:** dùng lại "Khăn nhấc thử cái đĩa tạ nhỏ nhất".

| Khung | Thay đổi | Đợt |
|---|---|---|
| D, P, B, M, S | Chạm ra ngoài tấm nghĩa là "Chưa biết", có dòng nhỏ báo lại | 3 |
| mới W · đĩa nhỏ nhất | Sau câu thanh đòn: "Đĩa nhỏ nhất ở đây bao nhiêu?" 1,25 / 2,5 / 5 kg / Số khác / Chưa biết | 3 |
| mới E · số ngoài khoảng | K10: "Số khác" chỉ nhận 0,25–50 kg | 3 |

#### 1.4d · Sửa số và ghi chú bài · M
**Luật:** R16.6; F12. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| C, O | Ô rỗng thì nút Xong tắt | 3 |
| mới Z · số lạ | K10: "125 kg à? Lần trước chủ làm 12,5 kg." nút "Đúng rồi" / "Sửa lại". Hỏi cả khi số bằng 0 | 3 |

#### 1.4f · App tự chỉnh giữa buổi · M
**Luật:** R16.6; F22. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| D · hạ tạ | "Khăn hạ 5%" thành làm tròn theo bước tạ của phòng: "Set đầu hụt 2 lần so với lần trước. Khăn hạ một nấc cho các set sau: còn 10 kg." | 3 |
| mới G · nấc tạ nhảy xa | "Nấc tạ ở đây nhảy xa, nên Khăn giữ 12,5 kg và hạ đích còn 8 lần." | 3 |

#### 1.4g · Dừng buổi giữa chừng · M
**Luật:** R2.5–R2.10; Q1, Q6. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| Y · đã xong ít nhất 1 bài | "Kết thúc buổi tại đây" kèm K2 "Tính 1 buổi · không có mảnh (tự dừng giữa chừng)". "Để đó, lát quay lại tập nốt" thành "Để đó, tập tiếp trong hôm nay", dòng "Quá 3 tiếng không ghi set thì buổi tự kết thúc ở đây." Buổi chỉ báo hơi ê 1–2 (không tăng dần) cũng vào khung này (lần 4) | 3 |
| N · chưa xong bài nào | "Lưu nháp · chưa tính. Tập tiếp được trong 3 tiếng." | 3 |
| mới P · đã báo đau trong buổi | "Kết thúc buổi tại đây" kèm "Tính 1 buổi · có 1 mảnh. Dừng vì đau là đúng." Chỉ khi buổi có một trong bốn cửa của R2.6: báo đau từ mức 3; nhói, buốt, tê, lan; app đã bảo dừng bài hay dừng vùng; qua 6.1 (lần 4) | 3 |
| P · dòng K2 cho các cửa của 1.4b | Chuyển từ Đợt 1 (phán 5c, phán 6): 1.4b chỉ có dòng K2 ở khung E, nên dừng buổi sau khi qua 1.4b B, C, X, D hay S thì chính 1.4g phải nói "có mảnh" (khung P), không rơi vào khung Y (lần 5) | 3 |

#### 1.5 · Buổi này thế nào? · S
**Luật:** R16.3, R17.19, R17.37. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| L · chọn Nhẹ | Chữ theo trạng thái: chế độ nhẹ "Ghi rồi. Thêm một buổi nhẹ như vầy nữa là Khăn cho lên một nấc."; hai lần dò mức "Ghi rồi. Khăn dò xong mức cho lần sau." | 2 |

#### 1.6 · Xong buổi · L
**Luật:** R1.5, R2.2–R2.6, R2.10, R4.6, R4.8, R4.13, R4.15, R5.5, R5.7, R6.1, R6.4, R6.9, R7.1, R10.2, R17.10, R16.3, R16.7, R17.21, R17.46; F11, F16, F20, F43, F44, F45; Q1, Q9, Q10, Q11, Q15. **Hình:** dùng lại kh_win, dáng ăn mừng của Bình, Găng.

| Khung | Thay đổi | Đợt |
|---|---|---|
| B · buổi thường | Lời khen chỉ nhắc bài có trong buổi (K1). Dòng nhỏ "Buổi này: Vừa · sửa" mở lại ba lựa chọn của 1.5 | 3 |
| D · vượt lời hứa | "Tuần này đủ mảnh rồi" thành "Tuần này đủ buổi rồi. Buổi này là tập thêm: không tính, không có mảnh." | 3 |
| H · dừng giữa chừng | Chỉ còn ca tự bỏ dở: K2 "Tính 1 buổi · không có mảnh". Ngày in "Hôm nay", không in "Nay" Gồm cả buổi chỉ báo hơi ê 1–2 rồi dừng (lần 4) | 3 |
| R · buổi thứ hai trong ngày | K2 "Tập thêm · không tính, không có mảnh" | 3 |
| mới S · dừng vì an toàn | Buổi có một trong bốn cửa của R2.6 (báo đau từ mức 3; nhói, tê, lan; app bảo dừng bài hay vùng; qua 6.1; lần 4): "Dừng vì đau là đúng. Tính 1 buổi · có 1 mảnh." Mảnh bay vào thanh như buổi thường | 3 |
| mới W · tuần làm quen | Đủ N mà chuỗi không lên: "Tuần làm quen đủ 3 buổi rồi. Chuỗi tuần bắt đầu từ Thứ Hai." Mảnh vẫn có | 3 |
| mới Z · chuỗi 0 lên 1 | "Tuần đầu tiên giữ lời. Chuỗi tuần: 1." | 3 |
| mới ZA · chuỗi đang 0 (sau tuần hụt) | Buổi giữa tuần khi chuỗi đang 0: "Chuỗi tuần: 0 · dài nhất 6 tuần. Đủ 3 buổi tuần này là lên 1." Trung tính, không biểu tượng vỡ | 3 |
| mới G · vừa có thêm phép | Dòng trong thẻ tuần: "Đủ 4 tuần giữ lời: chủ có thêm 1 phép nghỉ (đang có 2)." | 3 |
| mới V · tập trong tuần nghỉ có phép | "Tuần nghỉ mà vẫn tập: có mảnh như thường." Đủ N: "Đủ 3 buổi: tuần này thành tuần giữ lời, phép trả lại cho chủ." | 3 |
| mới Q · tuần Nghỉ ốm | "Tuần Nghỉ ốm: buổi này vẫn tính, nhưng không có mảnh. Mảnh của buổi trước lúc khai vẫn giữ." (chờ D16; lần 4) | 3 |
| mới T · tập nốt buổi lúc sáng | "Tập nốt xong buổi lúc sáng: thành buổi trọn, có 1 mảnh." Nếu buổi đó đã có mảnh: "Buổi này đã có mảnh từ trước." | 3 |
| C · có kỷ lục | Số liệu không trùng kỷ lục đầu tiên ngày 9/10 (K1). Chế độ nhẹ hoặc đang lên dần sau vắng: không khen kỷ lục kg | 6 |
| K · tủ đồ tắt | "Tủ đồ đang ẩn. Mảnh và món vẫn tích, bật lại là thấy đủ." | 6 |
| mới U · thanh khác lời hứa | Sau khi giảm lời hứa: thanh "1/3" kèm "Từ khi chủ đổi sang 2 buổi, Chìa khoá chỉ còn thiếu 2 mảnh." | 6 |
| mới Y · thanh đầy lần hai trong tuần | "Thanh đầy rồi. Tuần này chủ đã nhận một món, nên Mũ lưỡi trai vào tủ sáng Thứ Hai." Nút chính "Xong" Nhiều món cùng chờ: "Còn 1 món nữa đang chờ, về Thứ Hai tuần sau." Mỗi tuần chỉ một món về (R4.8) (lần 4) | 6 |
| mới X · hết món | Không có thẻ mảnh. Một dòng "Tủ đã đủ, chờ đợt món mới." | 6 |
| mới L · chạm lại mốc đã có | Một dòng "Lại đủ 4 tuần liền. Kính bơi chủ có từ trước rồi." Không sang 1.6c | 6 |
| mới ZC · buổi bắt đầu lúc giờ máy lùi | Giờ máy nhỏ hơn mốc lớn nhất app từng thấy quá 10 phút: dải 6.14 E ở đầu màn, K2 "Tập thêm · giờ máy đang lùi: không tính cho tuần nào, không có mảnh" (lần 4) | 3 |
| mới ZD · tuần vừa ra khỏi chỉ đi bộ | "Tuần này Khăn vẫn giữ chuỗi cho chủ tới Chủ nhật. Buổi tạ hôm nay có mảnh như thường." Đủ N: "Đủ 3 buổi: tuần thành tuần giữ lời." (lần 4) | 3 |
| mới ZB · có kỷ lục đầu tiên | "Kỷ lục đầu tiên: Squat ôm tạ 12,5 kg × 12." Nút chính "Xem mốc" (sang 1.6c R). Chế độ nhẹ: kỷ lục số lần | 6 |
| M · tấm Gửi vào hội | Mỗi buổi một bài: đã đăng rồi thì nút thành "Thêm vào bài đã đăng" khi có mốc hoặc món mới | 4 |

#### 1.6a · Nhận món · M
**Luật:** R3.1, R4.8, R4.11, R4.13, R10.2, R12.2; F3, F43, F51. **Hình:** dùng lại ba nhịp ghép món đã có.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A · món thường | Món mới thay món đang mặc cùng ô: một dòng "Băng đô len thay chỗ Mũ lưỡi trai. Mũ vẫn trong tủ." "Gửi vào hội" thêm món vào bài của buổi nếu đã đăng | 6 |
| H · món đầu tiên | Lời hứa 1: "cần 1 mảnh" | 6 |
| mới L · bản màu cuối, hết món | Sau Đeo luôn hoặc Cất vào tủ: "Tủ đã đủ, chờ đợt món mới." Về thẳng 1.1, không sang 1.6b | 6 |
| mới O · còn đúng 1 món thường | Không sang 1.6b: "Món cuối của đợt này là Chìa khoá tủ số 17, Khăn bày luôn." | 6 |
| mới M · món chờ tới Thứ Hai | Chạy ở lần mở app đầu tiên từ Thứ Hai: tiêu đề "Món tuần trước về rồi" (mục 7 L15) Còn món chờ: dòng "Món kế tiếp về Thứ Hai tuần sau." (R4.8) (lần 4) | 6 |
| (băng tay) | Băng tay "Hội mình" không đi qua 1.6a: tự vào tủ, xử lý ở 2.3a B | 6 |

#### 1.6b · Chọn món kế tiếp · M
**Luật:** R4.8, R4.10, R4.11, R4.15; F4. **Hình:** dùng lại "Khăn bới hộp".

| Khung | Thay đổi | Đợt |
|---|---|---|
| mới K · mở từ thẻ ở 1.1 hoặc 3.1 | Bong bóng "Chủ đang giữ 2 mảnh. Chọn món nào thì 2 mảnh vào món đó luôn." Chọn xong thanh hiện 2/3 (vẫn theo trần 1 món mỗi tuần) Số mảnh cần của món vừa chọn theo lời hứa của tuần có mảnh đầu tiên đang giữ, không theo tuần chọn (R4.4) (lần 4) | 6 |
| (thoát không chọn) | Mảnh vẫn giữ, thẻ K11 hiện ở 1.1 và 3.1. Tủ đồ đang ẩn thì app tự chọn theo thứ tự danh mục, không hiện màn này | 6 |

#### 1.6c · Chạm mốc · M
**Luật:** R5.5, R11.1, R11.2, R11.6, R11.7, R16.1, R10.2; F20, F43; Q15, Q19. **Hình:** dùng lại k3_win và huy hiệu nỉ đã có.

| Khung | Thay đổi | Đợt |
|---|---|---|
| D, E, F · buổi thứ 10/50/100 | Tên mốc "10 buổi giữ lời", "50 buổi giữ lời", "100 buổi giữ lời" | 6 |
| W · 10 tuần đạt cộng dồn | "10 tuần giữ lời (không cần liền nhau)" | 6 |
| R · kỷ lục đầu tiên | Chỉ có từ lần tập thứ ba của một bài; dữ liệu mẫu đổi ngày cho khớp (K1) | 6 |
| mới G · nhiều mốc một buổi | Một màn gộp: "Hai mốc trong một buổi: 4 tuần liền và 10 buổi giữ lời." Quà theo thứ tự mốc chuỗi, kỷ lục đầu tiên, món thường | 6 |
| (mọi khung) | Mốc đã có thì không vào 1.6c (1.6 L). "Gửi vào hội" gộp vào bài đã đăng của buổi | 6 |

#### 1.7 · Buổi đi bộ · M
**Luật:** R2.12, R13.9, R17.8, R17.13, R17.27; F5. **Hình:** dùng lại dáng đi bộ của cả ba.

| Khung | Thay đổi | Đợt |
|---|---|---|
| B · mở từ 1.1 | Mở từ nút phụ "Đi bộ" của 1.1 A, R, E; lùi về 1.1 | 3 |
| mới W · chờ bác sĩ hoặc đau 9–10 | Lời mở "Đi nhẹ thôi, vẫn nói được cả câu là vừa." Mang bầu thêm "Uống nước, tránh chỗ nóng." Dòng lý do theo chữ chờ của R17.8 (ví dụ sau 6.1 "Trong lúc chờ đi khám"; đau 9–10 "Vì hôm nay chủ đau nhiều", mở từ nút "Đi bộ nhẹ, nếu đi không đau" của 1.2 D) (lần 5) | 1 |
| mới V · mang bầu, chờ bác sĩ sản | Như W, thẻ mở đầu thêm "Uống đủ nước, tránh chỗ nóng, thấy không khoẻ thì dừng." và dòng dấu hiệu "Ra máu, rỉ nước ối, cơn gò đau đều: dừng tập và gọi bác sĩ sản.", vì người chỉ đi bộ không qua 1.2. Đã dựng (lần 5, L-12, R17.13) | 1 |
| mới WP · sau sinh thường, trước tuần 6 | Như W, dòng lý do "Trong lúc chờ mốc khám hậu sản", thẻ thêm "Còn 2 tuần nữa tới mốc khám hậu sản." Không đặt dòng dấu hiệu sau sinh ở đây (dòng đó thuộc màn tập). Đã dựng (lần 5, L-01, R17.14) | 1 |

### Nhánh 2: Hội

#### 2.1 · Hội · L
**Luật:** R5.7, R6.5, R8.11, R13.7, R8.11, R8.15, R8.17, R9.1–R9.4, R9.6, R9.7, R9.9, R9.10, R9.12, R10.5; F16, F32, F34, F35; Q3, Q4, Q7, Q13, Q14, Q16. **Hình:** dùng lại avatar có đồ và ba bạn chồng nhau.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A · vừa mở | Thẻ thử thách "8/15 · Mục tiêu 15 trên 19 buổi đã hứa" (làm tròn xuống). Phần trăm tối đa 100. Dòng chuỗi hội không nêu tên người thiếu: "Cả hội đạt tuần khi ai cũng đủ lời hứa · còn 2 người chưa đủ." Tab Hội có chấm khi có tin mới Số chuỗi hội giữa tuần là số tạm: chạm số thấy "Số tạm, chốt hẳn sau Thứ Hai." (R9.8) (lần 4) | 4 |
| C · có bình luận mới | Dải thêm loại "Lan trả lời bình luận của chủ" | 4 |
| F · hội 1 người | "Tuần này chưa có thử thách: cần ít nhất 2 người." Nút mời giữ | 4 |
| G · nghỉ có phép | Bỏ chữ "(tạm)". Nhãn K3. Buổi Tú tập trước khi xin vẫn nằm trên thanh; mục tiêu chỉ giảm Mục tiêu giữ phần Tú đã góp: "Mục tiêu 13 trên 17 buổi (có 1 buổi Tú đã góp)" (R9.2, R9.3) (lần 4) | 4 |
| H · đồng hạng | Ai đủ lời hứa đều 100%, đồng hạng | 4 |
| mới J · Thứ Hai, tuần trước chưa chốt | Dòng tuần trước: "Tuần trước: đang chờ Minh gửi" thay cho "hụt", tới hết Thứ Hai | 4 |
| mới K · đủ năm nhãn | Bảng tuần có "Nghỉ có phép", "Nghỉ ốm", "Tuần làm quen", "Đang vắng" (thay số buổi, không xếp hạng) và "Nghỉ" (đứng cạnh số buổi, vẫn xếp hạng). Dòng không tên "Một thành viên đã rời" tới hết tuần | 4 |
| mới L · chuỗi hội 0 | "Chuỗi của hội: 0 tuần · dài nhất 5 tuần." Trung tính, không biểu tượng vỡ | 4 |
| mới N · dải báo cáo (người lập hội) | "Có 1 bình luận bị báo · Xem" sang 2.2 K | 4 |
| mới O · dải nhận quyền | "Chủ giờ giữ quyền lập hội, vì Hà đã rời hội." Chạm sang 2.7 | 4 |
| mới P · có người vượt lời hứa | An tập 7 buổi khi hứa 6: dòng ghi "6/6 · 100%", thanh chỉ nhận 6 | 4 |
| mới Q · tấm "Đây là tôi" (bản mới) | Người được chọn là bản mới thấy tấm ở 2.1: "Người lập hội hỏi: bản cũ 'Lan' trong hội là của chủ, trước khi máy mất dữ liệu?" Nút chính "Đây là tôi", nút phụ "Không phải tôi" (mục 7, L23) (lần 4) | 4 |

#### 2.2 · Chi tiết bài đăng · M
**Luật:** R10.2, R10.4, R10.5, R10.7; F32, F43; Q4. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A · bài buổi tập | Mốc và món của cùng buổi nằm chung một bài | 4 |
| E · xoá bài của chủ | Xoá xong có toast "Đã xoá bài · Hoàn tác" | 4 |
| G · đang viết bình luận | Mất mạng: bình luận vẫn gửi được, nằm cuối danh sách với dấu đồng hồ "chờ gửi" | 4 |
| I · báo bình luận | Báo xong bình luận ẩn với người báo, toast "Đã báo · Hoàn tác". Nút ba chấm của bài người khác có thêm "Báo dòng tự viết" | 4 |
| mới K · người lập hội xử lý báo cáo | Mở từ dải 2.1 N: bình luận bị báo có viền hổ phách, hai nút "Giữ lại" / "Gỡ", dòng "Người viết không biết ai đã báo." Nội dung của chính người lập hội bị báo thì người vào sớm nhất còn hoạt động thấy thẻ này | 4 |

#### 2.3 · Thử thách tuần · M
**Luật:** R6.5, R7.3, R8.4, R9.2–R9.7, R9.9, R9.10, R9.14; F16, F34, F53; Q14, Q18. **Hình:** dùng lại cảnh quạt trần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A · đang chạy | "8/15", dòng "Mục tiêu 15 trên 19 buổi đã hứa". Dòng luật mới: "Quạt tính theo tổng buổi; chuỗi của hội tính theo từng người." | 4 |
| C · Tú nghỉ có phép | Buổi Tú đã tập trước khi xin vẫn trên thanh: "8/13", dòng mục tiêu "13 trên 17 buổi: lời hứa của người được tính, cộng 1 buổi Tú đã góp" (R9.2, R9.3; lần 4) | 4 |
| D · đã đủ | "15/15" | 4 |
| E · tuần trước chưa đủ | "13/15", "hoãn sang tuần sau". Thứ Hai: "đang chờ Minh gửi" | 4 |
| G · hội 10 người | "13/24". Phân biệt người bằng tên viết tắt dưới đoạn thanh, không bằng màu | 4 |
| mới H · tuần sau khi đã thắng | Phần thưởng: "Lần này quạt quay lại, cả hội ăn mừng. Ai chưa có băng tay thì nhận lần này." | 4 |
| mới I · dưới 2 người được tính | "Tuần này chưa có thử thách: hội cần ít nhất 2 người được tính." | 4 |
| mới J · ai góp gì đủ ca | An "góp 6 (tối đa bằng lời hứa)"; Thảo "Tuần làm quen · góp 2"; Chi "Nghỉ ốm · góp 1" | 4 |

#### 2.3a · Cả hội làm được rồi · M
**Luật:** R9.13, R9.14; F3, F33; Q18. **Hình:** dùng lại cảnh quạt và các dáng của nhịp 1, nhịp 2 (Đức vẫy chào, Tú nằm thảm).

| Khung | Thay đổi | Đợt |
|---|---|---|
| B · nhịp 2 | "Nhận băng tay" thành hai nút "Đeo luôn" / "Cất vào tủ", cả hai về 2.1. Băng tay đã tự vào tủ lúc hội đủ buổi | 4 |
| E · hội 10 người | "25/25" thành "24/24" (làm tròn xuống) | 4 |
| F, G | Bỏ chữ "(đề xuất, chờ chốt)" | 4 |
| mới H · góc nhìn người góp 0 buổi | "Cả hội để phần chủ một chiếc." Không ghi con số | 4 |
| mới I · góc nhìn người đang nghỉ | "Chủ cứ nghỉ, băng tay đã ở trong tủ." | 4 |
| mới J · lần thắng sau, chủ đã có băng tay | Chỉ nhịp 1, nút "Về hội". Người tuần làm quen, Đang vắng cũng có tên trong hàng và cũng nhận | 4 |

#### 2.5 · Thành viên · L
**Luật:** R5.7, R7.3, R8.4, R8.12, R8.7, R8.11, R8.13–R8.15, R8.17, R13.7; F35, F49; Q4, Q7. **Hình:** dùng lại avatar có đồ.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A · vừa mở | Chạm một dòng mở tấm thành viên (khung F), không mở 2.5a | 4 |
| B · có người mới vào | Nhãn "Tuần làm quen". Chuỗi là chuỗi riêng thật của người đó (người đã tập một mình 10 tuần thì ghi 10) | 4 |
| C · nghỉ có phép | Nhãn K3 | 4 |
| mới F · tấm thành viên | Tên, bạn đồng hành, lời hứa, chuỗi tuần. Người lập hội thấy thêm "Gỡ khỏi hội" (chữ hổ phách) | 4 |
| mới G · xác nhận gỡ | "Gỡ Đức khỏi hội? Đức vẫn được tính tới hết tuần này. Bài cũ của Đức vẫn giữ. Đức vào lại được nếu còn mã." Nút chính "Giữ lại", nút viền "Gỡ" | 4 |
| mới H · Đang vắng | Dòng có nhãn "Đang vắng", không có số ngày vắng. Người lập hội gỡ được (gồm cả bản cũ của người đã khôi phục máy mà chưa nối Google) Gỡ bản cũ của người đã khôi phục máy dùng khung J (lần 4) | 4 |
| mới I · quyền đã chuyển | Nhãn "lập hội" nằm ở dòng của người đang giữ quyền | 4 |
| mới J · chọn lý do gỡ | Tấm gỡ của người lập hội có hai lựa chọn: "Gỡ khỏi hội" (khung G) và "Đã có bản mới". Chọn cái sau thì chọn đúng một người vào hội trong 2 tuần gần đây: "Ai là bản mới của Lan?" (R8.11, R13.7) (lần 4) | 4 |
| mới K · chờ bản mới xác nhận | "Đang chờ Lan (mới) xác nhận." Bản cũ vẫn ở dòng Đang vắng tới khi có xác nhận (lần 4) | 4 |
| mới L · đã gỡ bản cũ | Bản cũ biến khỏi danh sách và thôi được tính từ đầu tuần này; bản mới nhận lại tên "Lan". Toast "Đã gỡ bản cũ của Lan." (lần 4) | 4 |

#### 2.6 · Mời vào hội · S
**Luật:** R15.1–R15.3; F30; Q21c. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A · còn chỗ | Bảng chia sẻ gửi: "Vào Hội Tạ Nhỏ Cầu Giấy trên app Tạ Nhỏ: mở [địa chỉ app], cài lên màn hình chính, rồi nhập mã X7K-DH2." | 4 |
| F · mất mạng | Thêm "Mã có thể đã đổi." | 4 |

#### 2.7 · Cài đặt hội · M
**Luật:** R8.10, R8.13, R8.15, R8.16, R15.2; F35, F50. **Hình:** dùng lại "Khăn dán nhãn tên hội lên chiếc hộp".

| Khung | Thay đổi | Đợt |
|---|---|---|
| A, C · sửa tên | Một cách lưu duy nhất: "Huỷ" / "Lưu tên" | 4 |
| D · xác nhận rời hội | "Chủ vẫn được tính tới hết tuần này." Người lập hội: "Quyền lập hội sẽ sang Minh (người vào sớm nhất còn hoạt động)." Tấm nói theo số người thật Chủ vừa vào lại hội này trong 8 tuần: thêm "Rời bây giờ thì tới 1/2 chủ mới vào lại hội này được." (R8.12) (lần 4) | 4 |
| G · mất mạng | Thêm "Mã có thể đã đổi." | 4 |
| mới H · lỗi tên hội | Trống: "Hội cần một cái tên." Quá dài: "Tên hội dài tối đa 16 ký tự." | 4 |
| mới I · người cuối cùng rời | "Chủ là người cuối cùng. Rời hội thì hội đóng và mã hết dùng." | 4 |
| (chữ) | Bỏ "(đề xuất tạm, chờ chốt)" | 4 |

#### 2.9 · Chưa có hội · M
**Luật:** R8.9, R8.14; F24. **Hình:** dùng lại dáng ngồi trên nắp hộp.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A, B | 0.14a và 0.14b mở từ đây theo K6, xong về 2.1 | 4 |
| mới F · bị gỡ khỏi hội | "Chủ không còn ở Hội Tạ Nhỏ Cầu Giấy. Nhật ký, chuỗi tuần và tủ đồ vẫn nguyên." Hai nút như A | 4 |
| mới G · tự rời sau khi vắng lâu | "Trong lúc chủ vắng, Khăn đã cho chủ ra khỏi Hội Tạ Nhỏ Cầu Giấy. Vào lại bằng mã lúc nào cũng được." | 4 |

### Nhánh 3: Tủ đồ

#### 3.1 · Tủ đồ · M
**Luật:** R4.10, R4.12, R4.13, R4.15, R9.15; F3, F4, F49, F51. **Hình:** dùng lại ảnh mặc đồ đã render (băng tay trên Khăn lấy từ 3.3 D).

| Khung | Thay đổi | Đợt |
|---|---|---|
| A, B | Nhóm "Tay" đổi tên "Cánh tay" | 6 |
| B · cuộn xuống | Băng tay chưa có, chưa có hội: dòng "Lập hoặc vào hội để có" | 6 |
| F · tủ đồ tắt | "Tủ đồ đang ẩn. Mảnh và món vẫn tích, bật lại là thấy đủ." Nút "Bật lại" mở 5.8 | 6 |
| mới J · đã có băng tay | Ô Băng tay có dấu tick, Khăn đeo ở cánh tay | 6 |
| mới K · thẻ Chọn món kế tiếp | K11 ở đầu lưới | 6 |
| mới L · tủ đã đủ | "Tủ đã đủ, chờ đợt món mới." Không còn thanh mảnh | 6 |

#### 3.2 · Chi tiết món · M
**Luật:** R9.14, R9.15; F25, F51, F52; Q18. **Hình:** dùng lại ảnh băng tay của 3.2 E.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A, C | Cốc và Tạ: "Cùng chỗ cầm tay với Tạ lon sữa: cầm món này thì Tạ cất vào tủ." | 6 |
| E · băng tay | Dòng "Người vào hội sau nhận ở lần thắng kế tiếp." | 6 |
| mới H · băng tay, chưa có hội | Nút chính "Lập hoặc vào hội" (sang 2.9) | 6 |

#### 3.3 · Mặc thử · M
**Luật:** F15, F25, F51. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| B, G · mặc thử món chưa có | "Mặc phần đã có": ô nào đang giữ món chưa có (kể cả bản màu chưa có) thì trả lại món đã lưu trước đó của ô ấy | 6 |
| (mọi khung) | Ô "Tay" đổi tên "Cánh tay" | 6 |
| mới X · lùi khi bộ đồ đã đổi | "Bỏ bộ vừa thử?" nút chính "Mặc bộ này", nút phụ "Bỏ" | 6 |

### Nhánh 4: Tiến độ

#### 4.1 · Tiến độ · M
**Luật:** R5.5, R11.7, R2.12; F39, F40; Q15. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A · vừa mở | Ô "buổi tính vào lời hứa" thành "buổi giữ lời". "Mốc tiếp theo" là mốc gần nhất chủ chưa có | 6 |
| C · vừa lỡ tuần | Đã có Kính bơi: "Mốc tiếp theo: 12 tuần liền" | 6 |
| mới F · có đi bộ, chưa có buổi tạ | "Chưa có buổi tạ nào · đi bộ 3 lần." Lịch hiện vòng rỗng | 6 |
| mới G · tấm Từng bài tập | Chạm ô "Từng bài tập · 9 bài": danh sách tên bài và mức tạ gần nhất, chạm một bài sang 4.4 | 6 |
| mới H · đã có cả ba mốc | Ô "Mốc tiếp theo" thành "Chuỗi dài nhất" | 6 |

#### 4.2 · Lịch sử buổi tập · M
**Luật:** R2.2–R2.6, R5.2, R6.8, R7.1; F39; Q1. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A, B | Chip ngoại lệ theo K2: "Dừng vì an toàn · có mảnh" (chỉ khi có một trong bốn cửa của R2.6; báo hơi ê 1–2 rồi dừng là "Tự dừng · không mảnh"; lần 4), "Tự dừng · không mảnh", "Tập thêm · không tính" (thay "buổi phụ cùng ngày"), "Rút gọn · có mảnh" Buổi bắt đầu lúc giờ máy lùi: chip "Tập thêm · giờ máy lùi" (R1.5) (lần 4) | 5 |
| C | Thẻ đi bộ mở 4.3 L. Dòng đếm đầu màn tính cả đi bộ | 5 |
| mới G · tuần đặc biệt | Thẻ tuần trung tính: "Nghỉ ốm · chuỗi đứng yên", "Tuần làm quen", "Đứng yên · sau khôi phục" | 5 |

#### 4.3 · Chi tiết một buổi · M
**Luật:** R2.6, R11.3, R12.3, R12.4, R16.3, R16.5, R16.6; F10, F12, F39, F44; Q15. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| D, G · có báo đau, dừng | "tính 1 buổi · không có mảnh" thành "Tính 1 buổi · có 1 mảnh (dừng vì an toàn)" khi buổi có một trong bốn cửa của R2.6 (báo đau từ mức 3; nhói, tê, lan; app bảo dừng bài hay vùng; qua 6.1). Báo hơi ê 1–2 rồi dừng thì "Tính 1 buổi · không có mảnh (tự dừng)" (lần 4) | 5 |
| E, H, I · đang sửa | Thêm và xoá set được. Một dòng "Sửa số không tạo kỷ lục hay quà mới." Chip "Sau buổi" chạm được để sửa câu trả lời của 1.5 | 5 |
| F, J · xoá | Thêm "Huy hiệu và quà đã nhận vẫn giữ." và "Lấy lại trong 30 ngày ở Cài đặt › Buổi đã xoá." | 5 |
| mới L · buổi đi bộ | Ngày, số phút, K2 "Đi bộ · không tính vào lời hứa". Không có bài, không sửa set | 5 |
| mới M · hỏi lại số lạ | K10: nhảy quá 2 nấc tạ thì hỏi lại | 5 |

#### 4.4 · Chi tiết bài tập · M
**Luật:** R11.1, R17.21, R17.31, R17.32, R17.42, R17.43, R17.46; Q24. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| C · mới tập 1 lần | "Hai lần đầu là dò mức. Kỷ lục tính từ lần thứ ba." | 2 |
| D · bài không tạ (plank) | "3 tuần chưa giữ lâu hơn" chỉ là mô tả. Chỉ gọi là chững khi đủ 4 lần tập tính được và qua 3 tuần có tập | 2 |
| E, F · "đang chững sau báo đau" | Đổi thành "Đang hạ một nấc vì gối": buổi đang chịu luật đau không tính là chững. Giữ dòng "Hai buổi liền đủ 12 lần không đau thì thử lại 7 kg." | 2 |
| mới G · chế độ nhẹ | Bỏ ô "sức nâng 1 lần ước tính" | 2 |
| mới H · chững thật | "Squat ôm tạ giữ 15 kg qua 4 lần tập trong 3 tuần. Khăn giữ thêm 2 buổi rồi đổi số lần." Mục tiêu Giảm mỡ: "Giữ được tạ là đạt." | 2 |

#### 4.5 · Cân nặng · S
**Luật:** R11.9, R17.13; F48. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A, D | Số cân ở 0.5 là lần ghi đầu ("6/10 · lúc bắt đầu") | 7 |
| B | Một ngày ghi hai lần thì lần sau thay lần trước, toast "Đã thay số hôm nay" | 7 |

#### 4.7 · Huy hiệu · S
**Luật:** R5.5, R11.6–R11.8; Q15, Q19. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A, E, F | Tên "10/50/100 buổi giữ lời", "10 tuần giữ lời"; thước "20/50 buổi giữ lời". Số khớp 4.1 và 4.2 | 6 |
| C, D | Huy hiệu đã có không bao giờ mất; sau tuần lỡ, "sắp chạm" là mốc chưa có gần nhất | 6 |

### Nhánh 5: Tôi

#### 5.1 · Tôi · M
**Luật:** R3.3, R6.1, R6.4, R13.8, R14.4, R17.8, R17.22; F5, F37, F56; Q12. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A · vừa mở | Dòng Lịch tập khi đang chờ áp dụng: "3 buổi · từ 30/11: 4 buổi". Dòng phép: "Phép nghỉ: 1"; đang nghỉ: "Đang nghỉ · xem" (sang 6.3 H, không có huỷ) | 3 |
| A, I · phép lúc chỉ đi bộ | Chuyển từ Đợt 1 (phán 6): 5.1 I còn mời "Xin nghỉ có phép · còn 1 phép" trong lúc chỉ đi bộ. Tuần chỉ đi bộ đã được giữ không tốn phép (R17.10), nên 6.3 mở từ đây phải nói tuần này đã được giữ, không cần phép (xem thêm 6.3). Vẽ thêm lời dòng Sức khoẻ của các trạng thái ngoài nhóm đỏ (hiện chỉ có trong chú thích, sổ luật mục 20) (lần 5) | 3 |
| B · cuộn xuống | Dòng "Nối Google" sang 5.6b, ghi trạng thái ("Đã nối" / "Chưa nối, không bắt buộc") | 5 |
| D · chưa cài app | Thẻ dẫn qua ba bước Sao lưu, Cài, Khôi phục (0.2 H) | 5 |
| E · chế độ nhẹ | Giữ. Thêm biến thể chờ bác sĩ: "Đang chờ hỏi bác sĩ · đi bộ nhẹ" ở dòng Sức khoẻ | 1 |
| mới I · chờ hỏi bác sĩ | Khung riêng cho biến thể chờ bác sĩ của E (không phải chế độ nhẹ nên không có nhãn chế độ nhẹ): dòng Sức khoẻ "Đang chờ hỏi bác sĩ · đi bộ nhẹ", chạm sang 5.7 I. Dòng đổi theo lý do còn lại (chữ chờ R17.8): "Đang chờ bác sĩ sản cho tập", "Đang chờ mốc khám hậu sản", "Đang chờ khám hậu sản", "Đang chờ bác sĩ sản cho tập lại"; đỏ đã xác nhận mà còn sau sinh dưới 6 tuần: "Đang chờ mốc khám hậu sản · đi bộ nhẹ" (M-02). Đã dựng (lần 5, R17.8, R17.10) | 1 |
| F, G · Bình, Găng | Chú thích khung: đổi bạn đồng hành giữ nguyên màu | 7 |

#### 5.2 · Sửa hồ sơ · M
**Luật:** R8.4, R17.4, R17.13, R17.16, R17.20, R17.39, R17.41; F38, F48. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A · vừa mở | Dòng cân khi chưa có số: "Chưa ghi · ghi ở Cân nặng" | 7 |
| B · đổi mục tiêu | Thẻ bị khoá mờ đi, dòng lý do: "Tạm khoá ở chế độ nhẹ" (Sức mạnh) hoặc "Tạm khoá khi đang mang bầu" (Giảm mỡ, Sức mạnh) | 2 |
| E · đổi trình độ, bước 2 | Sang Đã tập: "Chủ ra khỏi giai đoạn học kỹ thuật. Lần đầu gặp mỗi bài chính, Khăn hỏi chủ đang nâng bao nhiêu." Sang Mới tập: "Giai đoạn học kỹ thuật bắt đầu lại từ đầu." Sang Đã tập thì hỏi lại câu "Lần gần nhất chủ tập đều là khi nào?" của 0.6 (bốn lựa chọn như 0.6 O); nghỉ hơn 2 năm thì vẫn ở lại giai đoạn học kỹ thuật (lần 4) | 2 |
| H · tuổi | Bộ chọn bắt đầu từ 18. Qua 65: "Từ 65 tuổi, Khăn cho bắt đầu chậm hơn một chút." | 7 |
| mới I · lỗi tên | Quá 16 ký tự, hoặc trùng tên một người trong hội: lỗi ô nhập như 0.14b D | 7 |

#### 5.3 · Sửa lịch tập · L
**Luật:** R3.1, R3.3, R3.4, R4.4, R4.6–R4.8, R17.18; F1, F25, F37; Q9, Q17. **Hình:** dùng lại cảnh bàn và viên nỉ của 0.7.

| Khung | Thay đổi | Đợt |
|---|---|---|
| B · tăng lên 4 | "từ món sau mỗi món 4 mảnh" thành "Món bắt đầu từ Thứ Hai 30/11: mỗi món 4 mảnh. Chìa khoá đang gom vẫn cần 3." | 3 |
| C · giảm xuống 2 | Bỏ "không mất gì đâu". Nói đúng luật: "Chìa khoá đang 2/3, còn thiếu 1 mảnh: không chậm đi. Món sau mỗi món 2 mảnh." Ví dụ khi đang 1/6: "từ Thứ Hai thanh thành 1/3" | 3 |
| mới F · đã lưu, chờ áp dụng | "Đã lưu. Từ Thứ Hai 30/11: 4 buổi." Nút "Huỷ thay đổi" (bỏ hẳn thay đổi đang chờ) | 3 |
| mới G · lùi khi chưa lưu | "Bỏ thay đổi chưa lưu?" Nút chính "Lưu", nút phụ "Bỏ" | 3 |
| mới H · 1 buổi | Nút trừ xuống được 1: "1 buổi mỗi tuần: toàn thân 3 bài chính, mỗi món 1 mảnh." | 3 |
| mới L · chế độ nhẹ, tăng quá 3 | Bong bóng hỏi một lần: "Ở chế độ nhẹ, Khăn gợi ý khoảng 3 buổi tạ, cách ngày. Chủ vẫn muốn 4 buổi?" | 3 |

#### 5.4 · Phòng tập của tôi · S
**Luật:** F27. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A, B | Thêm dòng "Đồ chủ mang theo · dây kháng lực", chạm mở 0.13 theo K6 | 7 |

#### 5.5 · Bạn đồng hành của tôi · S
**Luật:** R4.17; F31, F53. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| F · xác nhận đổi | Đếm đủ: "cả 9 món, 2 bản màu và băng tay đều vừa". Danh sách đi theo chủ thêm "phép nghỉ". Tên chủ tự đặt thì giữ ("Khăn Mây" giữ nguyên); chỉ tên gợi ý mới đổi | 6 |
| G · đã đổi | Tên theo luật trên | 6 |

#### 5.6 · Sao lưu · M
**Luật:** R13.2, R13.9; F36, F55. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A · vừa mở | Thẻ "Trong file sao lưu" thêm "Sổ tóm tắt: chuỗi tuần, phép, mốc, món đã có" và dòng "File có cả phần sức khoẻ; chủ cất ở chỗ riêng." Chọn nhịp nhắc: 2 tuần / 1 tháng. Dòng "Nối Google" sang 5.6b | 5 |
| C · vừa tạo file | "Đã tạo file lúc 18:42." Ngày sao lưu đổi theo lúc tạo file | 5 |
| E · đã cất xong | Bỏ khung: app không biết chắc file đã được cất | 5 |
| mới G · đóng bảng chia sẻ mà chưa cất | "File chưa được cất. Chủ thử lại nhé." Nút "Chia sẻ lại" | 5 |

#### 5.6a · Khôi phục từ file · M
**Luật:** R13.3–R13.7, R14.4, R16.4; F9, F41, F56; Q5. **Hình:** dùng lại ảnh khôi phục xong của Khăn, Bình.

| Khung | Thay đổi | Đợt |
|---|---|---|
| B · xem trước | Chuỗi là số sẽ có sau khi khôi phục: "Chuỗi tuần sau khi khôi phục: 5 tuần. Quãng sau ngày sao lưu đứng yên, không tính hụt." | 5 |
| B, C | Nút "Khôi phục" đi qua khung kết quả F, G, H | 5 |
| F · xong, chưa nối Google | "Vào lại hội bằng mã thì chủ là thành viên mới. Bản cũ của chủ sẽ thành Đang vắng, người lập hội gỡ được." Thêm: "Người lập hội có thể gỡ bản cũ với lý do Đã có bản mới; khi đó chủ lấy lại tên cũ." (R13.7) (lần 4) | 5 |
| H · đã gộp | "cùng ngày, cùng buổi" thành "Buổi trùng là buổi cùng mã: giữ bản sửa sau cùng." "chuỗi tuần tính lại từ lịch sử đã gộp" thành "Các tuần đã có trong sổ tóm tắt giữ nguyên; tuần sau đó tính từ buổi đã gộp, không bao giờ tính hụt." | 5 |
| (mọi khung) | Nút lùi về màn đã mở (6.10, 5.6). Chỉ mở được sau khi đã cài | 5 |
| mới M · hỏi một câu khi gộp | "Máy này và file khác nhau ở bạn đồng hành và lịch tập. Giữ bên nào?" "Giữ của máy này" / "Lấy theo file". Dòng nhỏ "Phần sức khoẻ: Khăn giữ câu trả lời thận trọng hơn." | 5 |
| mới N · máy có dấu "đã tự xoá" | Xem trước nói thật: "Chủ đã tự xoá dữ liệu ngày 20/11, nên các tuần sau ngày sao lưu tính như thường: tuần thiếu buổi là hụt." Chuỗi xem trước tính theo luật đó (R13.3, R13.11) (lần 4) | 5 |

#### 5.7 · Sức khoẻ và vùng đau · L
**Luật:** R17.5, R17.8, R17.10, R17.11, R17.12, R17.13, R17.14, R17.15, R17.17, R17.23, R17.24, R17.30, R17.31, R17.35, R17.45. **Hình:** dùng lại dáng nghiêm túc của 0.8 và hình trong gương. Chữ chờ D16.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A · vừa mở | "bảy câu" thành "8 câu". Ngày trả lời gần nhất, "Khăn hỏi lại sau 12 tháng". Liên kết "Sức khoẻ có gì thay đổi?" sang 0.8 R | 1 |
| C · đang theo dõi | "6 ngày" thành "6 ngày tập" (ngày tập là ngày có check-in; lần 5, R17.30) | 1 |
| D · quá 14 ngày | "14 ngày tập" (lần 5, R17.30) | 1 |
| E · chế độ nhẹ do câu trả lời | Bỏ nút "Tắt chế độ nhẹ". Thay bằng "Tôi đã hỏi bác sĩ, được tập bình thường" (sang 0.8a C). Dòng "Đủ 12 tuần và 24 buổi, Khăn sẽ hỏi chủ có muốn sang bài thường." Bệnh tim, tiểu đường, thận, câu 8: chỉ có nút xác nhận bác sĩ | 1 |
| F · xem câu hỏi | "Xem 7 câu" thành "Xem 8 câu", nguyên văn 0.8 mới | 1 |
| G · tắt chế độ nhẹ | Chỉ cho người tự chọn chế độ nhẹ. Thẻ ghi "Chủ tự bật" (bật ở Cài đặt hay ở 0.15); tắt thì qua 2 tuần chuyển tiếp, "dừng khi còn làm nổi 3 lần nữa" (lần 5, L-17) | 1 |
| mới H · bài đang khoá | "Bài cho gối đang tạm khoá." Nút "Hết đau rồi": mở lại ở khoảng một nửa mức cũ, 2 set | 1 |
| mới I · chờ bác sĩ | "Đang chờ hỏi bác sĩ: đi bộ nhẹ và học động tác." Nút "Tôi đã hỏi bác sĩ, được tập" (0.8a D; lần 5: không phải 0.8a C, L-13). Sau 6.1 nhóm gọi 115 hoặc nhóm hai là khung I61: "Đang chờ đi khám: đi bộ nhẹ.", không có học động tác, nút "Bác sĩ cho tập" (6.1 H); sau "Dặn nghỉ thêm": "Đang nghỉ thêm theo lời bác sĩ: đi bộ nhẹ." (người dùng chốt 2026-12-15, R17.8, R17.35). Từ tuần chỉ đi bộ liền thứ ba có thêm câu "Chủ đã đi khám chưa?" như 1.1 H (lần 4); "Rồi" là nút xác nhận của lý do đang hỏi, nên nút đó không lặp lại dưới ô hỏi (Đợt 2, V-49). Đỏ kèm sau sinh dưới 6 tuần: "Rồi" và liên kết sang 0.8a DP; xác nhận xong thẻ thành dạng IQ (lần 5, M-02) | 1 |
| mới J · đang mang bầu | "Đang mang bầu: chế độ nhẹ suốt thai kỳ." Không có nút tắt. Nút "Tôi đã sinh em bé" (mục 7 L7) Thêm lựa chọn trung tính "Tôi không còn mang bầu" (khung K) (lần 4) | 1 |
| mới K · "Tôi không còn mang bầu" | Không hỏi lý do. Khăn nói một câu "Cảm ơn chủ đã báo Khăn." rồi mở 0.8 R như khi sức khoẻ thay đổi. Làm lại xong thì bên thận trọng hơn thắng: ra đỏ thì chỉ đi bộ (R17.8); ra vàng hoặc xanh thì ở chế độ nhẹ, ra bằng xác nhận bác sĩ (0.8a C). Lời và đường đi riêng chờ D16 (lần 5: L24 đã vào R17.13) | 1 |
| mới IB · mang bầu, chờ bác sĩ sản | "Đang chờ bác sĩ sản cho tập: đi bộ nhẹ" (không có học động tác). Nút "Bác sĩ đã đồng ý cho tôi tập" sang 0.8a DB (rồi tấm GB), kèm "Tôi đã sinh em bé" và "Tôi không còn mang bầu". Từ tuần chờ thứ ba có câu hỏi tuần như I. Dòng dấu hiệu sản khoa. Đã dựng (lần 5, L-02, R17.13) | 1 |
| mới IQ · sau sinh thường, trước tuần 6 | "Đang chờ mốc khám hậu sản"; "Còn 2 tuần nữa tới mốc khám hậu sản."; nút "Tôi đã khám hậu sản, được tập" chưa bấm được, dòng nhỏ nói nút mở từ tuần 6. Đã dựng (lần 5, L-01, R17.14) | 1 |
| mới IP · sau sinh thường, từ tuần 6, chưa khám | "Đang chờ khám hậu sản"; nút "Tôi đã khám hậu sản, được tập" bấm được lúc nào cũng được (sang 0.8a DS), không chờ câu hỏi tuần. Đã dựng (lần 5, L-01, R17.14, R17.10) | 1 |
| mới IC · sinh mổ, bác sĩ chưa cho tập | "Đang chờ bác sĩ cho tập"; "Tuần 3 sau sinh" (không đếm còn mấy tuần); nút "Bác sĩ đã cho tập" bấm được lúc nào cũng được, sang 0.8a DC. Đã dựng (lần 5, L-01, R17.14) | 1 |
| mới JP · sau sinh, chế độ nhẹ | "Tuần 8 sau sinh · Chế độ nhẹ tới ít nhất tuần 12 sau sinh"; tạm bỏ gập bụng, plank, bài nhảy; không có nút tắt hay lối sang bài thường trước mốc ("giữ"); dòng nhỏ nói cách ra: qua tuần 12, đã khám, 8 buổi gần nhất không báo dấu hiệu sau sinh, rồi 2 tuần chuyển tiếp. Đã dựng (lần 5, L-09, R17.23) | 1 |
| mới IO · mang bầu, sau nhóm sản khoa | "Đang chờ bác sĩ sản cho tập lại"; Khăn giữ chuỗi, không tốn phép, hội thấy Nghỉ ốm. Nút "Bác sĩ sản cho tập lại" bấm được lúc nào cũng được, sang 6.1 PR (đã chọn sẵn, có nút lùi; N-03); không có "Cho tập bình thường". Vẫn có "Tôi đã sinh em bé", "Tôi không còn mang bầu". Đã dựng (lần 5, L-04, R17.13) | 1 |

#### 5.8 · Cài đặt · M
**Luật:** R4.15, R12.3, R13.11, R17.17, R17.19; F10; Q4, Q15. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A · vừa mở | Thêm "Buổi đã xoá (2)" sang 5.8a, và cuối trang "Xoá dữ liệu của tôi" (chữ hổ phách) sang 5.8b | 5 |
| B · tủ đồ tắt | Dòng phụ: "Chỉ ẩn: mảnh, món, mốc vẫn tích. Bật lại là thấy đủ." | 6 |
| E · chọn thời gian nghỉ | Ở chế độ nhẹ chỉ chọn 2–3 phút | 2 |
| mới F · dòng chế độ nhẹ | Công tắc "Tập ở chế độ nhẹ" cho người tự chọn. Người vào do câu trả lời sức khoẻ thấy "Đang bật theo câu trả lời sức khoẻ · xem ở Sức khoẻ" (sang 5.7) | 2 |

#### 5.10 · Giới thiệu và lưu ý y tế · S
**Luật:** R13.1, R17.5. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| B · cuộn xuống | Thẻ dữ liệu theo R13.1: hội thấy gì; Google giữ danh tính và sổ tóm tắt; nhật ký chi tiết, cân nặng, sức khoẻ không bao giờ lên hội hay Google. Nguồn: "Câu hỏi sức khoẻ do Tạ Nhỏ soạn, dựa theo PAR-Q+ và hướng dẫn sàng lọc ACSM." | 7 |

### Nhánh 6: Hệ thống và tình huống đặc biệt

#### 6.1 · Dừng ngay: dấu hiệu nguy hiểm · L
**Luật:** R2.6, R2.7, R6.7, R16.4, R17.8, R17.10, R17.12, R17.13, R17.14, R17.23, R17.25, R17.28, R17.33–R17.35. **Hình:** dùng lại dáng nghiêm túc. Chữ chờ D16.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A · từ 1.4b | Nhóm gọi 115 thêm "khó thở nặng, không nói hết câu" và "ngất". Nhóm hai đổi lời: "Dừng buổi hôm nay. Ngồi hoặc nằm nghỉ, có người ở cạnh. Kèm đau ngực, ngất, hoặc nghỉ khoảng 10 phút không đỡ: gọi 115. Đỡ rồi cũng nên đi khám trước khi tập lại." Thêm dòng "Mệt lạ, buồn nôn, khó thở bất thường cũng có thể là dấu hiệu tim." Nút "Kết thúc buổi" kèm K2 "Tính 1 buổi · có 1 mảnh" khi đã xong ít nhất 1 bài. Mỗi nhóm một việc riêng để app biết chủ đang ở nhóm nào: nhóm gọi 115 "Gọi 115", nhóm hai "Kết thúc buổi", nhóm ba "Chỉ dừng chỗ đang đau" (chủ chỉ chỗ đau rồi sang khung N; lần 5). "Không có dấu hiệu nào, quay lại" giữ nguyên và không kích hoạt gì (mục 7 L20), trừ khi vào từ "Ngực" (khung Q, lần 4) | 1 |
| C, D | Nhóm hai đổi lời như A. C (trước buổi): không có buổi để kết thúc, nên nút của nhóm hai là "Hôm nay không tập tạ", cũng kích hoạt R17.35 (lần 4). Nhóm ba của C là "Chỉ dừng chỗ đang đau", sang khung NC (lần 5) | 1 |
| E · lần mở app sau | Chỉ sau 6.1 vì nhóm gọi 115 hoặc nhóm hai (đau ngực, chóng mặt, khó thở quá mức, tim đập loạn, ngất). Kể cả khi chọn "Ổn rồi", Khăn vẫn nói "Chủ nên đi khám trước khi tập tạ lại." Bong bóng "vẫn tính 1 buổi vì đã xong 2 bài" thêm "có mảnh"; chưa xong bài nào: "Buổi đó chưa tính, không sao cả." Mở từ 1.2a: khung EA. Người mang bầu không bao giờ thấy E: khung PE hoặc PX (lần 5) | 1 |
| F · vẫn chưa khoẻ | Nghỉ hôm nay là nút chính; thêm "Khăn giữ chuỗi cho chủ, không tốn phép." và dòng báo nhãn Nghỉ ốm (tuần không còn kịp: "Tuần này vẫn tính như thường; từ Thứ Hai Khăn giữ chuỗi cho chủ."). Không có "Xin nghỉ cả tuần" (lần 5, L-05, L-06, R17.10) | 1 |
| mới G · chọn Ổn rồi | Cùng phạm vi với E. "Mừng chủ ổn. Trong lúc chờ đi khám, Khăn chỉ xếp buổi đi bộ nhẹ." (lần 5, M-07) Nút "Đã đi khám" (khung H), "Về Hôm nay" (1.1 Y) Dòng báo trước: "Trong lúc chờ, trong hội chủ có nhãn Nghỉ ốm. Không ai thấy lý do." (lần 4); tuần không còn kịp: khung GL | 1 |
| mới H · đã đi khám | "Bác sĩ dặn sao?" ba lựa chọn: "Bác sĩ cho tập" (vào chế độ nhẹ), "Cho tập bình thường" (ra luôn, qua 2 tuần chuyển tiếp), "Dặn nghỉ thêm" (tấm S, không qua 6.3). Cùng phạm vi với E. Chọn một trong hai lựa chọn đầu giữa tuần: "Tuần này Khăn vẫn giữ chuỗi tới Chủ nhật; từ giờ buổi tạ có mảnh như thường." (lần 4). Khung này chỉ cho người không có "giữ": người sau sinh hay mới mổ chưa qua tuần 12 thấy HH; người mang bầu đi PE hoặc PX rồi PH (lần 5, L-04, R17.35) | 1 |
| mới N · nhóm ba | Từ "Chỉ dừng chỗ đang đau" hoặc từ kiểu đau "Nghe rắc, sưng nhanh, khớp lệch" ở 1.4b dưới mức 9: "Dừng chỗ này. Các chỗ khác vẫn tập được. Chủ nên đi khám sớm." (chữ đầu còn là chữ cũ, sửa cùng K.G3_TEXT ở việc dọn kparts) Nút chính "Tập tiếp, bỏ bài dùng gối" (lần 5; về 1.4, mọi bài dùng chỗ đó rời khỏi buổi), nút phụ "Kết thúc buổi" có dòng K2 trong nút, dòng chữ "Khi nào nên đi khám?" (6.2). Không chuyển sang chỉ đi bộ. "Chỉ dừng chỗ đang đau" là app bảo dừng vùng: dừng buổi sau đó có mảnh (lần 4) | 1 |
| mới Q · vào từ "Ngực" | Từ "Ngực" ở 1.2a (dựa trên khung C) hoặc 1.4b (dựa trên khung A): coi như nhóm gọi 115. Lối "Không có dấu hiệu nào, quay lại" thay bằng "Tôi bấm nhầm". Mọi lối ra khác, kể cả đóng app ở màn này mà không chọn gì, kích hoạt R17.35; lần mở sau là E (lần 4) | 1 |
| mới R · xác nhận bấm nhầm | Hỏi lại một câu: "Chủ không đau ngực, chỉ bấm nhầm thôi?" Nút chính "Tôi có đau ngực" (về Q), nút phụ "Đúng, tôi bấm nhầm" (về màn trước, không kích hoạt gì) (lần 5, L-08) | 1 |
| mới S · tấm "Dặn nghỉ thêm" | Tấm xác nhận ngắn thay cho 6.3: "Khăn giữ chuỗi cho chủ, không tốn phép." Dòng nhỏ nói nhãn Nghỉ ốm và chỗ thật để báo khi bác sĩ cho tập: câu hỏi hằng tuần ở Hôm nay (1.1 HS, "Bác sĩ cho tập lại chưa?") (lần 5, L-20). Một nút "Về Hôm nay" (1.1 Y). Không chọn tuần, không xét hạn còn kịp (lần 4); tuần vào không còn kịp: khung SL | 1 |
| mới P · đang mang bầu | Thêm nhóm: "Ra máu, rỉ nước ối, cơn gò đau đều: dừng và gọi bác sĩ sản." Nhóm này có nút "Kết thúc buổi" riêng (có mảnh, không kích hoạt R17.35; người dùng chốt L-04). Nút của nhóm sản khoa và của nhóm chóng mặt cùng một kiểu (nút phụ hai dòng, dòng K2 trong nút); chỉ "Gọi 115" nổi; màu không lái việc chọn nhóm. Cột dài hơn một màn: cắt gọn trên một khối trọn vẹn, có vệt mờ thật ở đáy (chỉ bật khi có nội dung bị khuất), vệt mờ chỉ phủ chữ, không phủ nút (lần 5, V-04, vòng sửa 3, R17.34) | 1 |
| mới GL · Ổn rồi, tuần không còn kịp | Vào 6.1 tối Thứ Bảy, tuần đang 0/3: dòng dưới nút "Tuần này vẫn tính như thường; từ Thứ Hai Khăn giữ chuỗi cho chủ.", không có dòng nhãn Nghỉ ốm. Đã dựng (lần 5, L-05, R17.10) | 1 |
| mới SL · "Dặn nghỉ thêm", tuần không còn kịp | "Từ Thứ Hai, Khăn giữ chuỗi cho chủ, không tốn phép."; tuần này vẫn tính như thường, nhãn Nghỉ ốm từ tuần sau. Đã dựng (lần 5, L-05, R17.35) | 1 |
| mới NX · nhóm ba ở mức 9–10 | "Nghe rắc" kèm mức 9–10: nút chính "Kết thúc buổi" (dòng K2), nút phụ "Tập tiếp, bỏ bài dùng gối"; không chỉ đi bộ, không kích hoạt R17.35. Đã dựng (lần 5, L-11, R17.28) | 1 |
| mới NC · nhóm ba trước buổi | Từ khung C: nút chính "Vào tập, bỏ bài dùng gối" (1.3), nút phụ "Hôm nay nghỉ" (1.1); không kích hoạt R17.35, không chỉ đi bộ. Đã dựng (lần 5, L-19, R17.34) | 1 |
| mới EA · lần mở sau, khi 6.1 mở từ 1.2a | Chưa có buổi nên không có dòng tính 1 buổi; bong bóng nói hôm qua chủ nghỉ trước khi vào tập; còn lại như E. Đã dựng (lần 5, L-19, R17.35) | 1 |
| mới PE · mang bầu, lần mở sau nhóm sản khoa | Lời riêng: "Chủ gặp bác sĩ sản chưa?", dòng dấu hiệu sản khoa. Ba lựa chọn: "Bác sĩ sản cho tập lại" (chế độ nhẹ tới hết thai kỳ), "Bác sĩ sản dặn nghỉ thêm" (tấm giữ chuỗi), "Chưa gặp bác sĩ sản" (PG). Không có "Cho tập bình thường". Đã dựng (lần 5, L-04, R17.13) | 1 |
| mới PG · chưa gặp bác sĩ sản | Chỉ đi bộ nhẹ tới khi bác sĩ sản cho tập lại; "Khăn giữ chuỗi cho chủ, không tốn phép." kèm dòng nhãn Nghỉ ốm (hoặc dòng tuần không còn kịp); câu hỏi tuần ở 1.1 HB. Đã dựng (lần 5, R17.13, R17.10) | 1 |
| mới PH · "Bác sĩ sản dặn sao?" | Hai lựa chọn "Bác sĩ sản cho tập lại", "Dặn nghỉ thêm"; có nút lùi K7 (N-03). Không có "Cho tập bình thường". Đã dựng (lần 5, R17.13, R16.4) | 1 |
| mới PR · PH mở từ câu hỏi tuần hay 5.7 | Mở từ 1.1 HB ("Rồi") hoặc 5.7 IO: "Bác sĩ sản cho tập lại" đã chọn sẵn, nút Xong bấm được ngay, nút lùi về màn vừa rời. Xong: chế độ nhẹ tới hết thai kỳ, tuần này vẫn giữ chuỗi tới Chủ nhật. Đã dựng (lần 5, N-03, R16.4, R17.13) | 1 |
| mới HH · đã đi khám, người có "giữ" | Thẻ trên đầu nhắc mốc; hai lựa chọn: "Bác sĩ cho tập" (dòng phụ ghi thẳng "tới ít nhất tuần 12"; người mới mổ: tới hết tuần 12 sau mổ) và "Dặn nghỉ thêm"; không có "Cho tập bình thường". Đã dựng (lần 5, L-04 vòng 2, M-09, R17.35) | 1 |
| mới PX · mang bầu, lần mở sau "Gọi 115" hay nhóm chóng mặt | Lời chung "Chủ đi khám chưa?" và dòng "Chủ nên đi khám trước khi tập tạ lại" của R17.35, dạng cho người mang bầu: "Bác sĩ cho tập lại" (chế độ nhẹ tới hết thai kỳ), "Bác sĩ dặn nghỉ thêm" (tấm giữ chuỗi, câu hỏi tuần "Bác sĩ cho tập lại chưa?"), "Chưa đi khám". Không có "Cho tập bình thường". Đã dựng (lần 5, M-08, R17.13, R17.35) | 1 |

#### 6.2 · Nên đi khám · M
**Luật:** R6.7, R6.8, R6.10, R17.14, R17.27, R17.28, R17.30, R17.31; F56. **Hình:** dùng lại hình trong gương. Chữ chờ D16.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A · từ 5.7 | "15 ngày" thành "14 ngày tập" (ngày có check-in; lần 5, R17.30) | 1 |
| B · từ 1.4b | Mở cả từ mức 7–8 (1.2a S, 1.4b D) và từ 1.2c "Đau hơn" | 1 |
| D · đã đi khám | "Dặn nghỉ thêm" sang 6.3 với lý do Chấn thương chọn sẵn; hết phép thì thành Nghỉ ốm | 1 |
| E · bác sĩ cho tập lại | "mở lại từ mức nhẹ" thành "Bài cho gối mở lại ở khoảng một nửa mức cũ, 2 set. Mỗi buổi không đau Khăn lên một nấc." | 1 |
| mới F · tuần ốm thứ hai liền | "Chủ ốm sang tuần thứ hai rồi. Chủ nên đi khám nhé." (lần 5) Tuần chờ bác sĩ không đếm vào lời mời này | 1 |
| mới G · sau sinh | "Són tiểu khi tập, nặng tức vùng chậu, hay bụng còn hở rõ sau 8 tuần: chủ nên gặp bác sĩ hoặc kỹ thuật viên vật lý trị liệu." Hiện cho mọi người sinh trong 12 tháng qua, kể cả khi tập bài thường; app bảo dừng bài nên dừng buổi sau đó có mảnh; nút lùi và "Về buổi tập" về màn vừa rời (lần 5, R17.14) | 1 |

#### 6.3 · Xin tuần nghỉ · L
**Luật:** R5.3, R6.2–R6.11, R9.2, R16.9; F13, F56; Q2, Q3, Q10. **Hình:** dùng lại kh_sleepy, k3_sleepy. Chữ khung Nghỉ ốm chờ D16.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A · lý do | Bốn lý do: Ốm, Chấn thương, Đi xa, Bận | 3 |
| C · chọn tuần | "2 buổi đã tập vẫn ghi lại nhưng không tính" thành "Buổi đã tập tuần này vẫn tính cho chủ và cho quạt của hội. Tuần nghỉ mà vẫn tập thì có mảnh; đủ 3 buổi thì tuần thành tuần giữ lời, phép trả lại." Thêm "Cả hai tuần" khi có 2 phép. "Tuần này" tắt khi không còn kịp: "Tuần này còn 1 ngày mà thiếu 3 buổi, nên chỉ xin được tuần sau." Tuần đã đạt thì không có "Tuần này" "Tuần sau" chỉ cho nghỉ có phép; Nghỉ ốm chỉ khai cho tuần này. Sau 21:00 hôm nay không còn đếm là một ngày để kịp: "Đã quá 21:00 nên hôm nay không tính vào hạn." (lần 4) | 3 |
| D · xem lại | "Hội thấy nhãn Nghỉ có phép, không thấy lý do. Tuần này hội không tính chủ vào mục tiêu." Bỏ "mảnh đứng yên" | 3 |
| F · từ check-in ốm | Vào bằng "Xin nghỉ cả tuần" của 1.2 V, chọn sẵn Ốm | 3 |
| G · hết phép (Đi xa, Bận) | Tiêu đề "Tuần nghỉ". Một nút "Ghi tuần nghỉ", bỏ "Nhắc chủ khi có phép". "Hội thấy nhãn Nghỉ và vẫn tính chủ. Đủ 3 buổi thì tuần vẫn giữ lời; không đủ thì chuỗi tuần tính lại từ đầu khi hết tuần." Tấm tóm tắt ghi "Tuần nghỉ" | 3 |
| H · đang nghỉ | Bỏ nút "Huỷ nghỉ". Thêm "Tập đủ 3 buổi thì tuần này thành tuần giữ lời, phép trả lại." | 3 |
| I · huỷ nghỉ | Bỏ khung | 3 |
| mới J · hết phép (Ốm, Chấn thương) | "Hết phép thì tuần này là Nghỉ ốm: chuỗi tuần đứng yên, không tốn gì. Từ giờ tới hết tuần, buổi tập không có mảnh; mảnh đã có vẫn giữ. Chỉ cho tuần này, không có "Tuần sau" (lần 4). Hội thấy nhãn Nghỉ ốm." | 3 |
| mới K · từ 6.2 dặn nghỉ thêm | Chọn sẵn Chấn thương 6.1 H không còn mở 6.3: "Dặn nghỉ thêm" sau 6.1 dùng tấm 6.1 S (lần 4) | 3 |
| mới L · tuần ốm thứ hai liền | Sau khi xin: "Tuần thứ hai liền rồi. Chủ xem khi nào nên đi khám nhé." sang 6.2 F | 3 |
| mới M · mở lúc đang chỉ đi bộ | Mở từ 5.1 (hay 1.1) trong tuần chỉ đi bộ (R17.10): nói tuần này đã được giữ chuỗi, không cần phép (lời nháp, chờ D16: "Tuần này Khăn đã giữ chuỗi cho chủ, không cần phép."). Không trừ phép cho tuần đang được che. Chuyển từ Đợt 1 (phán 6, 5.1 I) (lần 5) | 3 |

#### 6.4 · Quay lại sau khi vắng · L
**Luật:** R5.7, R6.6, R8.8, R8.9, R17.30, R17.44–R17.46; F14, F54; Q25. **Hình:** dùng lại kh_box.

| Khung | Thay đổi | Đợt |
|---|---|---|
| B · 11–21 ngày | "−10%, buổi đầu dừng sớm hơn 1 lần" | 3 |
| C · 22–56 ngày | Chốt một số: "Tuần đầu mỗi bài nhẹ đi 25% (làm tròn xuống nấc), làm 2/3 số set, rồi tăng dần." | 3 |
| mới E · 57–180 ngày | "Mỗi bài bắt đầu ở khoảng một nửa mức cũ, 2 set, dừng khi còn 4–5 lần. 2–4 tuần là lên lại. Nghỉ ngắn không làm mất thành quả." | 3 |
| mới F · trên 180 ngày | "Lâu rồi mới gặp lại. Khăn dò mức lại từ nhẹ." Đã xong giai đoạn học kỹ thuật: "và nhắc động tác trong 4 buổi đầu"; chưa xong: "và mình học lại động tác từ đầu nhé" (R17.41, R17.44; lần 4) | 3 |
| mới G · vắng vì ốm, chấn thương, mổ | Hai câu: "Chỗ đau giờ sao rồi?" (sang 5.7) và "Từ lần trước tới giờ sức khoẻ chủ có gì thay đổi không?" Có: sang 0.8 R. Không: "Vào tập" | 3 |
| mới H · app đã tự dùng phép | "Trong lúc chủ vắng, Khăn đã dùng 1 phép để giữ chuỗi 7 tuần." | 3 |
| mới I · về hội sau khi vắng | Đang vắng: "Buổi đầu tiên chủ tập là hội tính lại chủ, từ Thứ Hai tới." Đã tự rời: "Chủ đã ra khỏi hội trong lúc vắng. Vào lại bằng mã lúc nào cũng được." (sang 2.9 G) | 3 |
| (mọi khung) | Từ 65 tuổi lùi thêm một dòng của bảng. Bộ đếm theo dõi đau dừng trong lúc vắng | 3 |

#### 6.8 · Hết giai đoạn học kỹ thuật · M
**Luật:** R17.41; F38. **Hình:** dùng lại dáng tự hào. Chữ chờ D16.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A · vừa mở | Hiện khi đủ 4 tuần có tập và 8 buổi (từ 65 tuổi, chế độ nhẹ: 8 tuần và 12 buổi). Chữ viết lại theo `research/01-programming.md` mục 4.4: "Từ tuần này, hai bài đầu buổi tăng tạ theo từng buổi khi chủ đủ số lần. Khoảng số lần theo mục tiêu Tăng cơ: 6–10 lần." Bỏ câu "khoảng số lần giữ nguyên" | 2 |
| B · thêm 2 tuần | "dài nhất 8 tuần" thành "Sau 8 tuần mà chưa đủ 8 buổi, Khăn giữ nhịp học kỹ thuật tới buổi thứ 8." | 2 |
| mới D · theo mục tiêu | Ba biến thể chữ: Sức mạnh "5–8 lần", Giảm mỡ "6–10 lần", Khoẻ tổng quát "8–12 lần" | 2 |
| (khi chưa đủ) | Chưa đủ 8 buổi thì không hiện 6.8, không khen "đã quen động tác" | 2 |

#### 6.9 · Mất mạng và đồng bộ · M
**Luật:** R9.10, R10.7. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A · vừa mở | Danh sách chờ gửi có cả việc xoá và báo. Dòng "Buổi tối Chủ nhật gửi trước hết Thứ Hai vẫn tính cho hội." | 4 |
| mới F · buổi về sau khi hội đã chốt | "Buổi Chủ nhật về muộn: hội đã chốt tuần đó, buổi vẫn tính cho chuỗi tuần của chủ." | 4 |

#### 6.10 · Máy mất dữ liệu · S
**Luật:** R13.2, R13.3, R13.7, R13.8, R13.10; F9. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A · vừa mở | Mở cả từ dòng "Đã dùng app rồi?" của 0.1. "Nối lại Google" sang 5.6b | 5 |
| C · không file, chưa nối Google | Bỏ tên hội. "chuỗi bắt đầu lại (tạm)" thành "Vào lại hội bằng mã thì chủ là thành viên mới; bản cũ của chủ sẽ thành Đang vắng." Thêm như 5.6a F: người lập hội gỡ bản cũ với lý do "Đã có bản mới" thì chủ lấy lại tên cũ (R13.7) (lần 4) | 5 |
| E · sau khi đăng nhập Google | "nhật ký và tủ đồ vẫn cần file" thành "Google mang sổ tóm tắt: chuỗi tuần, phép, mốc và món đã có. Nhật ký chi tiết cần file; không có file thì gợi ý tạ bắt đầu lại." Bỏ "(tạm)" | 5 |

#### 6.11 · Nhắc sao lưu · S
**Luật:** R13.9; F36, F39. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| B · chưa sao lưu lần nào | "sau buổi thứ 3" đếm cả đi bộ | 5 |
| D · vừa sao lưu | "Đã tạo file lúc 18:42", không nói "đã cất" | 5 |

#### 6.12 · Buổi dở dang · M
**Luật:** R1.3, R2.5, R2.6, R2.8–R2.11; F23, F45; Q6. **Hình:** dùng lại kh_ready.

| Khung | Thay đổi | Đợt |
|---|---|---|
| A · dở trong ngày | "Kết thúc tại đây" kèm K2 (không có mảnh; có mảnh nếu buổi có một trong bốn cửa của R2.6, lần 4). Cũng là màn mở khi chạm máy sau 20–30 phút treo | 3 |
| B · dở từ hôm trước | Buổi đã tự kết thúc 3 tiếng sau set cuối: tấm chỉ báo "Buổi tối qua tự kết thúc lúc 21:40, tính cho Thứ Tư: 1 buổi." một nút "Đã hiểu". Nền 1.1 không có "Tập tiếp" | 3 |
| D · chưa xong bài nào | "nháp giữ 7 ngày (tạm)" thành "Tập tiếp được tới 21:10. Sau đó chỉ còn Bỏ hoặc Bắt đầu buổi mới; nháp giữ 7 ngày để xem." | 3 |
| F · qua tuần mới | Bỏ "(tạm)". Chỉ báo, không vá được tuần cũ. Nền không có "Tập tiếp" | 3 |
| mới G · nháp quá 3 tiếng | Hai nút "Bỏ nháp" / "Bắt đầu buổi mới" | 3 |

#### 6.13 · Bộ trạng thái trống · S
**Luật:** F49. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| E · tủ trống | Bỏ khung: sau 0.15 tủ luôn có bộ khởi đầu. Danh sách nơi dùng thêm 5.8a (chưa có buổi nào đã xoá) | 5 |

#### 6.14 · Bộ thông báo lỗi · M
**Luật:** R1.5. **Hình:** không cần.

| Khung | Thay đổi | Đợt |
|---|---|---|
| mới E · dải giờ máy lùi | Kiểu 3 (dải hệ thống), dùng ở 1.1 và 1.6: "Giờ trên máy đang lùi so với lần trước. Buổi này vẫn vào nhật ký, nhưng là tập thêm: không tính cho tuần nào, không có mảnh." Chỉ hiện khi lùi quá 10 phút (R1.5; lần 4) | 5 |

#### 6.16 · Màn chờ mở app · M
**Luật:** R16.8; F7. **Hình:** dùng lại kh_box.

| Khung | Thay đổi | Đợt |
|---|---|---|
| mới E · đang dở onboarding | Tải xong thì mở đúng bước đang dở, bong bóng "Mình làm tiếp nhé." | 7 |

## 4. Màn mới

Sáu mã mới. Mọi việc khác mà sổ luật đòi đều thành khung mới của màn cũ (mục 1).

#### 1.2c · Chỗ đau hôm qua giờ sao rồi? (tấm trượt) · M · Đợt 1
- **Mục đích:** câu hỏi sáng hôm sau cho mọi lần báo đau đã áp một hàng luật: từ mức 3, và cả mức 1–2 khi đau tăng dần hay nhói, tê, lan (R17.29, lần 5, L-07), để biết buổi tới hạ thêm hay đi tiếp.
- **Luật:** R17.29, R17.30, R17.31, R17.15; Q24. Chữ chờ D16.
- **Vào từ:** tự hiện trên 1.1 ở lần mở app kế tiếp sau một lần báo đau từ mức 3 (ở 1.2a hoặc 1.4b), nhưng chỉ từ ngày hôm sau theo giờ máy, để chữ "hôm qua" luôn đúng (lần 4). Chủ chưa trả lời, vì vuốt bỏ qua hay vì tấm bị dời, thì 1.2 hỏi ở bước đầu (1.2 P). **Đi tới:** 1.1, hoặc tiếp check-in; "Đau hơn" có lối sang 6.2.
- **Bố cục:** tấm trượt nửa màn. Khăn lo lắng, tay đặt lên đúng chỗ (ảnh của 1.2a) ở trái, bong bóng ở phải. Một câu to, ba nút cao bằng nhau xếp dọc. Không có nút đóng nổi bật, chỉ có thanh kéo.
- **Hình:** dùng lại "Khăn lo lắng, tay đặt lên đúng chỗ đau" và hình trong gương của 1.2a. Không render mới.

| Khung | Nội dung |
|---|---|
| A · vừa mở | "Gối trái hôm qua giờ sao rồi?" Ba nút: Hết đau / Như cũ / Đau hơn (lần 5, L-07) |
| B · hai chỗ | Hỏi lần lượt trong cùng tấm, đầu tấm ghi "1/2" |
| C · Hết đau | Đọc theo hàng R17.31 đã áp hôm qua, không theo mức thô (lần 5). Hàng 3–4: "Tốt quá. Buổi tới Khăn bắt đầu thấp hơn một nấc như đã hẹn; hai buổi không đau thì thử lại mức cũ." Hàng 5–6 hay đau tăng dần: "Buổi tới Khăn cho thử lại bài gốc, nhẹ hơn khoảng 20%." Bài đang khoá (7–10, hay nhói, tê, lan): "Chủ thấy hẳn rồi thì vào Tôi › Sức khoẻ chọn Hết đau, Khăn mở lại bài." |
| D · Như cũ | Bài gốc đang dùng (hàng 3–4): "Buổi tới, bài dùng gối hạ thêm một nấc và bớt một set." Bài gốc đang được thay (hàng 5–6, tăng dần) hay đang khoá: giữ bài thay thế, không hạ thêm (lần 5, L-21) |
| E · Đau hơn | Như D, thêm dòng chữ "Khi nào nên đi khám?" sang 6.2 |
| F · đã 14 ngày tập | "Gối vẫn đau qua 14 ngày tập. Chủ nên đi khám." ("ngày tập" là ngày có check-in; lần 5, R17.30) Nút chính sang 6.2 A |

#### 1.4h · Dò mức lần đầu làm bài (tấm trượt) · M · Đợt 2
- **Mục đích:** hai lần đầu gặp một bài, dò mức tạ từ mức thử nhẹ bằng một câu ba lựa chọn sau mỗi set; với người "Đã tập", hỏi mức đang nâng (R17.36–R17.40).
- **Luật:** R11.1, R16.6, R17.36–R17.40, R17.44; Q19, Q25.
- **Vào từ:** 1.4, trên màn nghỉ ngay sau mỗi set dò (chỗ của 1.4f); với người "Đã tập", trước set đầu của bài chính lần đầu gặp. **Đi tới:** 1.4.
- **Bố cục:** như 1.4c: tấm thấp, Khăn ôm đĩa tạ nghiêng đầu ở trái, câu hỏi và ba nút lớn ở phải; không che đồng hồ nghỉ.
- **Hình:** dùng lại "Khăn nhấc thử cái đĩa tạ nhỏ nhất" (1.4c). Không render mới.

| Khung | Nội dung |
|---|---|
| A · sau set dò | "Set này thế nào?" Nhẹ "còn làm được 5 lần nữa trở lên" / Vừa "còn 2–4 lần" / Nặng "còn 0–1 lần, hoặc động tác bị xấu đi" |
| B · chọn Nhẹ | "Set sau Khăn cho lên một nấc: 6 kg." |
| C · chọn Vừa | "Giữ 4 kg cho set sau." |
| D · chọn Nặng | "Set sau xuống một nấc: 2 kg. Lần dò này không cần làm tới mệt." |
| E · đã lên 2 nấc hoặc đủ 2 set | "Hôm nay dò tới đây thôi. Lần sau Khăn dò tiếp." |
| F · người Đã tập, lần đầu gặp bài chính | "Gần đây chủ làm bài này mấy kg, mấy lần?" Hai ô số (K10: 0,25–50 kg mỗi quả hoặc mỗi bên), nút "Bắt đầu từ đây", liên kết "Không nhớ" (dò như người mới, cột chọn theo R17.36 như mọi người; lần 4). Nghỉ 2–6 tháng (0.6 P): thêm "Khăn cho bắt đầu ở khoảng một nửa." |
| G · sau khi khai | "Khăn cho bắt đầu ở 20 kg, thấp hơn chủ khai một nấc. Buổi này dừng khi còn 3 lần." |

#### 5.6b · Nối Google · L · Đợt 5
- **Mục đích:** giữ danh tính, chỗ trong hội và sổ tóm tắt khi máy mất dữ liệu; nối, gỡ, gộp và xử lý máy thứ hai (R13.8; tạm, phần iOS chờ B0).
- **Luật:** D1; R8.12, R13.1–R13.4, R13.7, R13.8, R14.4, R16.4; Q5.
- **Vào từ:** 5.1 (dòng Nối Google), 5.6, 6.10 ("Nối lại Google"); khung H tự hiện lúc mở app. **Đi tới:** màn đã mở nó; khung J về 1.1.
- **Bố cục:** trang con của Tôi (nút lùi 44pt, tiêu đề, không thanh tab). Đầu trang là thẻ "Google giữ gì" và "Không bao giờ lên Google" hai cột. Nút chính ghim đáy.
- **Hình:** mặt Khăn trong thẻ Google lấy từ 6.10; hộp đồ bỏ quên lấy từ 5.6a. Không render mới.

| Khung | Nội dung |
|---|---|
| A · chưa nối | Thẻ "Google giữ: tên, bạn đồng hành, chỗ trong hội, sổ tóm tắt (chuỗi tuần, phép, mốc, món đã có)". Thẻ "Không bao giờ lên Google: nhật ký tập chi tiết, cân nặng, câu trả lời sức khoẻ, nhật ký đau". Nút chính "Nối với Google" |
| B · đang nối | Cửa sổ Google mở; nền giữ nguyên, nút chính "Đang nối…" |
| C · nối xong | "Đã nối với h•••@gmail.com. Đồng bộ lần cuối: 18:42." Nút phụ "Gỡ nối" (chữ hổ phách, cuối trang) |
| D · huỷ ở cửa sổ Google | "Chưa nối. Lúc nào muốn thì bấm lại." Nút "Thử lại" |
| E · lỗi | Thẻ lỗi kiểu 6.14 (2): "Chưa nối được với Google. Chủ thử lại sau nhé." |
| F · tài khoản đã có hồ sơ khác | "Tài khoản này đã có hồ sơ của Hà (Khăn, 7 tuần liền) từ máy khác." Hai nút: "Dùng hồ sơ trên Google, gộp với máy này" (sang khung G) / "Dùng tài khoản khác" |
| G · gộp | Hỏi một câu cho phần lựa chọn: "Hai bên khác nhau ở bạn đồng hành và lịch tập. Giữ bên nào?" "Giữ của máy này" / "Lấy theo Google". Nhật ký hợp lại, số tính lại, sức khoẻ lấy bên thận trọng hơn (R13.4) |
| H · máy này đã nhường cho máy khác | Màn chặn lúc mở app: "Tài khoản Google của chủ vừa đăng nhập ở một máy khác. Máy này giờ chỉ xem được." Nút "Dùng máy này" (đăng nhập lại; máy kia thành chỉ xem) và "Chỉ xem" |
| I · gỡ nối | Xác nhận: "Gỡ nối thì máy này vẫn giữ mọi thứ. Nhưng nếu máy mất dữ liệu, chủ sẽ không lấy lại được chỗ trong hội." Nút chính "Giữ nối", nút viền "Gỡ nối" |
| J · khôi phục chỉ bằng Google | "Đã lấy lại: tên, Khăn, chỗ trong Hội Tạ Nhỏ Cầu Giấy, chuỗi 7 tuần, 9 món. Nhật ký chi tiết không có trên Google, nên lần đầu gặp mỗi bài chính, Khăn sẽ hỏi chủ đang nâng bao nhiêu." Nút "Vào Hôm nay" |

#### 5.8a · Buổi đã xoá · M · Đợt 5
- **Mục đích:** lấy lại buổi đã xoá mềm trong 30 ngày (R12.3), nói rõ cái gì được tính lại.
- **Luật:** R9.11, R12.3–R12.5; F10.
- **Vào từ:** 5.8 (dòng "Buổi đã xoá (n)"); liên kết trong tấm xoá của 4.3 và 6.12. **Đi tới:** 5.8.
- **Bố cục:** trang con kiểu 4.2: mỗi buổi một thẻ (ngày, tên buổi, phòng, "còn 23 ngày để lấy lại"), nút "Lấy lại" bên phải thẻ. Không có bạn đồng hành (màn dữ liệu).
- **Hình:** không cần.

| Khung | Nội dung |
|---|---|
| A · có buổi đã xoá | Danh sách, mới xoá nhất ở trên. Dòng đầu: "Buổi đã xoá được giữ 30 ngày." |
| B · xác nhận lấy lại | "Lấy lại buổi Toàn thân B ngày 18/11? Tuần 16–22/11 về 3/3; chuỗi tuần và gợi ý tạ được tính lại. Lúc xoá Khăn đã bớt 1 mảnh của Chìa khoá, nay trả lại 1 mảnh." Biến thể: "Lúc xoá không bớt mảnh nào, nên lấy lại cũng không thêm mảnh." Dòng nhỏ "Kết quả của hội tuần đó không đổi." Nút chính "Lấy lại" |
| C · vừa lấy lại | Toast "Đã lấy lại buổi 18/11", thẻ rời khỏi danh sách |
| D · trống | 6.13 cỡ nhỏ: "Không có buổi nào đã xoá." |
| E · buổi đi bộ | "Lấy lại buổi đi bộ 25 phút? Đi bộ không tính vào lời hứa nên chuỗi không đổi." |

#### 5.8b · Xoá dữ liệu của tôi · M · Đợt 5
- **Mục đích:** hai mức xoá, đều có xác nhận (R13.11).
- **Luật:** R8.11, R8.15, R10.7, R13.1, R13.11; Q4.
- **Vào từ:** 5.8 (dòng cuối trang). **Đi tới:** 5.8 (huỷ); 0.1 qua 6.16 (đã xoá).
- **Bố cục:** trang con, không có bạn đồng hành (như 5.8). Hai thẻ lựa chọn lớn, chữ hổ phách, không dùng màu đỏ (đỏ chỉ để gọi cấp cứu ở 6.1). Nút chính an toàn luôn là "Giữ lại".
- **Hình:** không cần.

| Khung | Nội dung |
|---|---|
| A · chọn mức | Thẻ 1 "Chỉ xoá trên máy này": nhật ký, tủ đồ, hồ sơ trên máy này mất; hội và Google giữ nguyên. Thẻ 2 "Xoá hết: máy này, hội và Google": ra khỏi hội, xoá bài và bình luận, xoá sổ tóm tắt trên Google. Liên kết "Sao lưu trước đã" (sang 5.6) |
| B · xác nhận mức 1 | "Xoá dữ liệu trên máy này?" kê điều mất. Chưa sao lưu và chưa nối Google: thêm "Chủ chưa sao lưu, chưa nối Google: xoá rồi thì không lấy lại được." Nút chính "Giữ lại", nút viền "Xoá trên máy này" Thêm: "Sau này chủ khôi phục từ file cũ thì các tuần sau ngày sao lưu tính như thường (thiếu buổi là hụt), vì chủ tự xoá." App để lại dấu "đã tự xoá" trên máy và Google (R13.11) (lần 4) |
| C · xác nhận mức 2 | "Chủ sẽ rời Hội Tạ Nhỏ Cầu Giấy. Tuần này hội vẫn giữ một dòng 'Một thành viên đã rời' tới hết Chủ nhật. Bài và bình luận của chủ bị xoá. Sổ tóm tắt trên Google bị xoá." Người lập hội: thêm "Quyền lập hội sang Minh." Ô tích "Tôi hiểu là không lấy lại được" rồi mới bấm được nút viền "Xoá hết" |
| D · mất mạng ở mức 2 | "Cần mạng để xoá trong hội và trên Google. Mức 1 thì làm được ngay." |
| E · đang xoá | Thanh chạy, không có nút |
| F · xong | App về màn chờ 6.16 rồi 0.1, như mới cài |

#### 6.17 · Sang bài thường (ra khỏi chế độ nhẹ) · M · Đợt 2
- **Mục đích:** hỏi một lần khi người ở chế độ nhẹ đủ điều kiện ra (R17.23), và nói rõ hai tuần chuyển tiếp (R17.25).
- **Luật:** R17.17, R17.23–R17.25. Chữ chờ D16.
- **Vào từ:** tự hiện lúc mở app khi đủ mốc (huyết áp cao, bệnh lâu năm khác, thuốc đều, người từng ở nhóm đỏ vì câu 3, 4 hoặc câu phụ: 12 tuần và 24 buổi không mở 6.1, không báo triệu chứng; sau sinh, sau mổ: qua tuần 12, 8 buổi gần nhất không triệu chứng); 0.8a C và 6.1 H (sang khung B). Không bao giờ hiện cho bệnh tim, tiểu đường, bệnh thận, câu 8 (chỉ ra bằng xác nhận bác sĩ) và người mang bầu. **Đi tới:** 1.1, hoặc 5.7.
- **Bố cục:** màn toàn phần như 6.8: Khăn dáng tự hào ở giữa, ánh sáng dịu, không pháo giấy. Hai con số (tuần, buổi). Nút chính, nút phụ.
- **Hình:** dùng lại dáng tự hào của 6.8. Không render mới.

| Khung | Nội dung |
|---|---|
| A · đủ mốc | "12 tuần, 24 buổi đều đặn, không lần nào phải dừng." "Chủ muốn sang bài thường không? Vẫn nên hỏi bác sĩ khi tiện." Nút "Sang bài thường" / "Ở lại chế độ nhẹ" |
| B · chọn sang | "Hai tuần tới: 8–12 lần mỗi set, tạ giữ nguyên, dừng khi còn 3 lần. Sau đó Khăn tăng tạ như bài thường." Nút "Vào Hôm nay" |
| C · ở lại | "Được. Muốn đổi lúc nào thì vào Tôi › Sức khoẻ." Không tự hỏi lại |
| D · sau sinh, sau mổ | Hỏi thêm "Chủ đã đi khám lại chưa?" Rồi: sang B. Chưa: "Khám xong thì vào Tôi › Sức khoẻ nhé." |

## 5. Thứ tự làm

Mỗi đợt dựng xong, tự soát checklist, Fable chấm, sửa, rồi đưa người dùng xem kèm link bấm thử, trước khi sang đợt sau. Số công lấy từ cỡ ở mục 3 và 4 (mục 0). Màn có khung ở nhiều đợt ghi số khung của đợt đó trong ngoặc, ví dụ "1.1 (2/16)".

| Đợt | Tên | Màn và khung | Vì sao đứng đây | Công (buổi) |
|---|---|---|---|---|
| 0 | Nền chung | K1–K13 ở mục 2: bộ dữ liệu mẫu chung và script kiểm theo ngày, dòng "tính gì", nhãn hội, danh sách chỗ đau, dòng Dừng ngay, biến thể mở lại từ Tôi, luật nút lùi, thanh tiến độ, nhãn chế độ nhẹ, kiểm số nhập, thẻ Chọn món kế tiếp, hàng chờ màn tự hiện, dải trên 1.1 | Mọi đợt sau dùng; sửa số mẫu một lần thay vì sửa ở từng màn | 1,5 |
| 1 | An toàn: sàng lọc, đau, dấu hiệu nguy hiểm | **1.2c** (mới), 0.5, 0.8, 0.8a, 0.9, 1.2a, 1.4b, 5.7, 6.1, 6.2; 0.15 (4/8), 1.1 (2/16: Y, Z), 1.2 (4/8), 1.3 (2/12: P, H), 1.4 (1/8: P), 1.7 (1/2: W), 5.1 (1/5: E) | Ảnh hưởng sức khoẻ nhiều nhất; sinh ra trạng thái "chờ bác sĩ" và chế độ nhẹ mà Đợt 2, 3 dùng. Xong đợt này thì gom mọi chữ "chờ D16" của Đợt 1 và 2 thành một gói cho người rà | 4,5 |
| 2 | An toàn trong buổi: chế độ nhẹ, mức tạ mở đầu, học kỹ thuật | **1.4h**, **6.17** (mới), 0.6, 1.4a, 1.5, 4.4, 6.8; 1.1 (L), 1.2 (G nhẹ), 1.3 (5/12: T, L, F, X, E), 1.4 (4/8: R, F, H, C), 5.2 (B, E), 5.8 (E, F) | Cần lối vào chế độ nhẹ của 0.8a (Đợt 1). Gọn trong vòng một buổi tập nên duyệt riêng được | 2 |
| 3 | Luật buổi và tuần | 0.7, 1.2b, 1.4c, 1.4d, 1.4f, 1.4g, 5.3, 6.3, 6.4, 6.12; 1.1 (11/16), 1.2 (3/8), 1.3 (5/12), 1.4 (3/8), 1.6 (12/20), 1.7 (B), 0.15 (H, R), 5.1 (A) | Đếm buổi, mảnh, phép, tuần làm quen, vắng. Các đợt Hội và Phần thưởng đọc kết quả của đợt này | 4,5 |
| 4 | Hội | 0.4, 0.14, 0.14a, 0.14b, 2.1, 2.2, 2.3, 2.3a, 2.5, 2.6, 2.7, 2.9, 6.9; 0.15 (lùi), 1.1 (V), 1.6 (M) | Cần nhãn hội (K3), tuần làm quen và Nghỉ ốm (Đợt 3) | 3,5 |
| 5 | Dữ liệu | **5.6b**, **5.8a**, **5.8b** (mới), 0.1, 0.2, 4.2, 4.3, 5.6, 5.6a, 6.10, 6.11, 6.13, 6.14; 5.1 (B, D), 5.8 (A) | Ít phụ thuộc đợt khác; 5.8b cần luật rời hội của Đợt 4 | 3 |
| 6 | Phần thưởng | 1.6a, 1.6b, 1.6c, 3.1, 3.2, 3.3, 4.1, 4.7, 5.5; 1.1 (K), 1.6 (7/20), 5.8 (B) | Cần khung đếm mảnh của 1.6 (Đợt 3) và băng tay của 2.3a (Đợt 4) | 2 |
| 7 | Phòng tập, hồ sơ và lặt vặt | 0.10, 0.11, 0.12, 0.13, 4.5, 5.4, 5.10, 6.16; 0.15 (số phút, số bài), 5.1 (F, G), 5.2 (A, H, I) | Ít rủi ro; làm cuối, hoặc song song với Đợt 5 vì không chung file nào trừ 0.15, 5.1, 5.2 | 1,5 |
| | **Cộng** | 74 màn sửa (170 khung mới), 6 màn mới (38 khung) | | **khoảng 22,5**, cộng khoảng 2 của lần 4 (bảng dưới): **khoảng 24,5** |

**Bổ sung lần 4 theo đợt** (sổ luật mục 22, lần 4). Chi tiết ở bảng của từng màn, dòng có chữ "(lần 4)".

| Đợt | Màn và khung thêm hoặc đổi | Công thêm (buổi) |
|---|---|---|
| 0 | K2 (bốn cửa của "dừng vì an toàn", "Tập thêm · giờ máy đang lùi"), K3 (thứ tự nhãn) | tính vào Đợt 1 |
| 1 | Xem mục "Bổ sung đợt 1 (lần 4)" ở đầu tài liệu: 6.1 Q, R, S mới và A, C, G, H, N; 1.1 H, I mới và Y; 5.7 K mới và I, J; 0.8a W, B, S, M, O, C; 1.2a O; 1.4b P, A, B, C, X, D, S; 1.2c | 0,75 |
| 2 | 1.4h F ("Không nhớ" chọn cột theo R17.36); 5.2 E (sang Đã tập thì hỏi lại câu của 0.6) | 0,1 |
| 3 | 1.6 ZC (giờ máy lùi: Tập thêm), ZD (tuần ra khỏi chỉ đi bộ) mới và H, S, Q; 1.4g Y, P; 1.2 V (Nghỉ ốm chỉ cho tuần này, mốc 21:00, mảnh trước lúc khai giữ); 1.1 S; 6.3 C, J, K (mốc 21:00, Nghỉ ốm không đặt trước, 6.1 H không còn mở 6.3); 6.4 F; 6.12 A | 0,5 |
| 4 | 0.14b R mới (vào lại bị chặn 8 tuần); 2.5 J, K, L mới (gỡ bản cũ "Đã có bản mới"); 2.1 Q mới ("Đây là tôi") và A (chuỗi hội là số tạm), G; 2.3 C (mục tiêu giữ phần đã góp); 2.7 D | 0,5 |
| 5 | 5.6a N mới (dấu "đã tự xoá") và F; 5.8b B; 4.2 A, B; 4.3 D, G; 6.14 E (lùi quá 10 phút thì Tập thêm); 6.10 C | 0,25 |
| 6 | 1.6 Y, 1.6a M (món chờ xếp hàng, mỗi tuần một món); 1.6b K (số mảnh theo tuần của mảnh đầu tiên) | 0,1 |
| 7 | không có | 0 |

**Bổ sung lần 5 theo đợt** (sổ luật mục 22, lần 5). Chi tiết ở mục "Bổ sung đợt 1 (lần 5, đã dựng)" và bảng từng màn, dòng có chữ "(lần 5)".

| Đợt | Màn và khung thêm hoặc đổi | Công thêm (buổi) |
|---|---|---|
| 0 | Dọn kparts (chuỗi chữ sức khoẻ, K.G3_TEXT, 6.2 C, screens6_13), làm đầu Đợt 2 | tính vào Đợt 2 |
| 2 | 0.8 RX đổi + 0.8a khung mới RG (dạng mở lại): trả lời lại ra toàn Không thì HẠ TỪNG BẬC (người dùng chốt 2026-12-10, R16.4): đang chỉ đi bộ → "Khăn chuyển chủ sang chế độ nhẹ" (như đã xác nhận bác sĩ, kèm tấm G/K nếu có); đang chế độ nhẹ → "Chủ vẫn ở chế độ nhẹ" kèm điều kiện ra (R17.23); lý do chỉ đi bộ khác còn lại thì giữ (R17.7). Nút "Xong" về màn gốc | 0,15 |
| 1 | Đã dựng: 0.8 RX, MW; 0.8a T, U, UJ, VH, D, DB, GB, DS, DC, EP, DP, SW, SC, RE, RV, RB, RM, RS, RT, RU, RH, RJ; 1.1 YL, HS, YP, HP, HB, PD, YC; 1.7 V, WP; 5.1 I; 5.7 IB, IP, IQ, JP, IO, IC; 6.1 GL, SL, NX, NC, EA, PE, PG, PH, HH, PR, PX; sửa chữ ở mọi màn của Đợt 1 | đã làm |
| 3 | 1.1 E cho người ở trạng thái Y; 5.1 A, I (phép lúc chỉ đi bộ) và 6.3 M mới; 1.4g P (K2 "có mảnh" cho các cửa của 1.4b) | khoảng 0,25 (chưa cộng vào bảng Đợt ở trên và Tóm tắt) |

Song song: Đợt 5 và Đợt 7 không đụng màn của nhau trừ 5.1 và 5.2; nếu hai người làm cùng lúc thì một người giữ hai file đó. Các đợt còn lại nên đi lần lượt vì cùng sửa 1.1, 1.3, 1.4, 1.6.

## 6. Cần người dùng

> **Đã chốt 2026-12-06:** CN1 theo A, CN2 theo B. Cả hai đã vào sổ luật (12-system-rules.md R2.5–R2.6, R8.17, R17.8, R17.10, R17.35; xem mục 22 của sổ luật). Mục này không còn chặn đợt nào.

Chỉ hai việc sổ luật chưa chốt mà là lựa chọn sản phẩm thật. Các chỗ hở khác ở mục 7 đều có đề xuất tạm, không cần hỏi trước khi làm.

| Mã | Câu hỏi | Phương án | Đề xuất | Chặn đợt |
|---|---|---|---|---|
| CN1 | Trong tuần "chờ bác sĩ" (nhóm đỏ chưa xác nhận, R17.10), hội thấy nhãn gì? R17.10 nói "xử lý như tuần Nghỉ ốm" nhưng chỉ kê ba ý, không kê nhãn; năm nhãn ở R8.17 không có nhãn riêng | A: "Nghỉ ốm", như R6.8. B: một nhãn trung tính mới, ví dụ "Tạm nghỉ" (thành sáu nhãn, sửa R8.17) | **A**: không thêm nhãn; 0.8a W báo trước cho chủ "Trong hội, chủ có nhãn Nghỉ ốm, không ai thấy lý do" | 1 (0.8a W), 4 (2.1 K) |
| CN2 | Báo đau mức 1–2 ở 1.4b rồi dừng có được mảnh không? R2.6 cho mảnh với "mọi lần báo đau ở 1.4b". Lý do Q1 chọn C là "khó lách, vì báo đau kéo theo hạ tạ", nhưng mức 1–2 không kéo theo gì (R17.31). Ai cũng có thể bấm "hơi ê" rồi dừng để lấy mảnh | A: giữ R2.6 như chữ. B: chỉ có mảnh khi báo từ mức 3, hoặc báo nhói, tê, lan, hoặc kết thúc qua 6.1 | **B**: đúng ý Q1 (không ai thiệt vì nghe lời app), mà không mở đường lách | 3 (1.4g P, 1.6 S) |

## 7. Lỗ hổng sổ luật

> **Đã đóng hết 2026-12-06.** Người dùng nhận đề xuất tạm của kế hoạch này cho cả 21 chỗ (L3 là CN1, L13 là CN2). Mỗi chỗ đã thành luật trong 12-system-rules.md, ghi "(chốt 2026-12-06, theo đề xuất kế hoạch màn)"; L6–L8 còn chờ người rà chuyên môn. Bảng đối chiếu L → luật nằm ở mục 22 của sổ luật. Bản bảng cũ của mục này nằm trong lịch sử git.
>
> **Lần 5 (2026-12-09):** L22–L24 của lần 4 và các chỗ hở Fable tìm khi dựng Đợt 1 (L-01, L-04, L-07, L-15, dòng đếm tuần) đã vào sổ luật; xem hai bảng dưới và mục 22, lần 5 của sổ luật. Mã có gạch nối (L-01…) là mục Fable ở fix15, khác L1–L24 của tài liệu này. Còn mở: bảng "Còn mở" cuối mục.

| Mã | Luật nay ghi ở |
|---|---|
| L1 | R16.2 (kèm R8.9, R8.14, R12.2, R13.8) |
| L2 | R17.29 |
| L3 | CN1: R8.17, R17.8, R17.10, R17.35 |
| L4 | R17.20, R17.13 |
| L5 | R17.8, R17.13, R17.14 |
| L6, L7 | R17.13 |
| L8 | R17.14 |
| L9 | R17.35, R6.7, R6.8 |
| L10 | R17.11 |
| L11 | R17.39, R17.44 |
| L12 | R8.15 |
| L13 | CN2: R2.5, R2.6 |
| L14 | R15.1 |
| L15 | R4.8, R12.2 |
| L16 | R17.27 |
| L17 | R13.8 |
| L18 | R8.4 |
| L19 | R6.10, R17.10 |
| L20 | R17.34 |
| L21 | R14.4 |

**Chỗ hở của lần 4** (đã vào sổ luật ở lần 5, 2026-12-09; cột cuối là chỗ ghi):

| Mã | Luật | Chỗ hở | Kế hoạch tạm làm | Đã ghi ở (lần 5) |
|---|---|---|---|---|
| L22 | R17.10 (V4), R16.2 | "Mỗi tuần app hỏi một câu" nhưng R16.2 không có chỗ cho câu này, và không nói trả lời "Rồi" thì đi đâu | Thẻ trong 1.1 Y và dòng ở 5.7 I, không phải màn tự hiện. "Rồi" mở đúng chỗ xác nhận của trạng thái đó (6.1 H, 0.8a C, 0.8a B hoặc S) | R17.10, R16.2, R16.4. Sửa theo bản dựng: câu hỏi theo từng trạng thái; "Rồi" mở 0.8a D (DP), DB, DS, DC, 6.1 H (HH), PR, đã chọn sẵn và có nút lùi (0.8a C là lối ra bài thường, B và S là khung onboarding); thêm luật "xác nhận bất cứ lúc nào"; tuần chưa có câu hỏi không cần trả lời |
| L23 | R8.11 (V10) | Bản mới xác nhận "Đây là tôi" ở đâu, và "Không phải tôi" thì sao | Tấm ở 2.1 Q cho đúng người được chọn. "Không phải tôi": bản cũ giữ nguyên, người lập hội thấy "Lan (mới) nói không phải", gỡ thường thì theo R8.11 | R8.11, như đề xuất |
| L24 | R17.13 (V9), R17.24 | Sau "Tôi không còn mang bầu", làm lại 0.8 ra nhóm đỏ hay xanh thì luật nào thắng "ở chế độ nhẹ" | Bên thận trọng hơn thắng: ra đỏ thì chỉ đi bộ (R17.8); ra vàng hoặc xanh thì ở chế độ nhẹ, ra bằng xác nhận bác sĩ (0.8a C) | R17.13, như đề xuất; ý "điều kiện chặt hơn thắng" mở rộng cho mọi người có nhiều lý do (N-01): R17.7, R17.8, R17.10, R17.14, R17.23 |

**Chỗ hở tìm thấy khi dựng Đợt 1** (Fable, fix15; đã vào sổ luật ở lần 5):

| Mã | Chỗ hở | Đã chốt | Đã ghi ở |
|---|---|---|---|
| L-01 | Sau sinh không có đường ra khỏi chỉ đi bộ; app không biết mốc 6, 12 tuần; mổ cũng vậy | Người dùng chốt 2026-12-08: 0.8 hỏi số tuần (ô số), app tự đếm; từ tuần 6 hỏi hằng tuần "Chủ đã khám hậu sản chưa?", xác nhận thì vào chế độ nhẹ tới ít nhất tuần 12; sinh mổ đã được bác sĩ mổ cho tập vào chế độ nhẹ ngay. Kèm luật "xác nhận bất cứ lúc nào": nút xác nhận ở 5.7 và 1.1 bấm được ở mọi tuần, không chờ câu hỏi hằng tuần | R17.10, R17.12, R17.14, R17.17, R17.23 |
| L-04 | 6.1 P: nhóm "Ra máu, rỉ nước ối, cơn gò đau đều" không có nút, và không có luật cho việc sau đó | Người dùng chốt 2026-12-08: nút "Kết thúc buổi" (có mảnh), rồi chỉ đi bộ tới khi chủ xác nhận "Bác sĩ sản cho tập lại" (bất cứ lúc nào, từ hôm sau), rồi chế độ nhẹ tới hết thai kỳ; không bao giờ có "Cho tập bình thường" | R17.13, R17.34, R17.35, R2.6 |
| L-07 | Câu sáng hôm sau không nói gì về đau tăng dần hay nhói ở mức 1–2, và đọc câu trả lời theo mức thô | Hỏi cả khi mức 1–2 mà tăng dần hay nhói, tê, lan; đọc theo hàng R17.31 đã áp hôm qua; "hạ thêm một nấc, bớt một set" chỉ khi bài gốc đang dùng | R17.29, R17.31 |
| L-15 | Tuần đầu là tuần làm quen nên nhãn hội là "Tuần làm quen", không phải "Nghỉ ốm" như 0.8a hứa | Lời onboarding: "Từ tuần sau, hội thấy chủ có nhãn Nghỉ ốm. Không ai thấy lý do." (chữ cuối của M-07) | R17.8 |
| Dòng đếm tuần | Màn chỉ đi bộ sau sinh không nói còn bao lâu | Sinh thường dưới 6 tuần: "Còn {n} tuần nữa tới mốc khám hậu sản."; từ tuần 6 chưa khám: không đếm, "Chủ khám hậu sản xong thì báo Khăn ở Hôm nay hoặc Tôi › Sức khoẻ."; sinh mổ chưa được cho tập: "Tuần {n} sau sinh", không đếm "còn mấy tuần" | R17.14 |

**Còn mở** (chưa thành luật):

| Chỗ | Bản dựng đang làm | Cần gì |
|---|---|---|
| Trả lời lại 0.8 ra toàn Không | "Xong" về thẳng 5.7, không qua 0.8a | Người dùng chọn người đó ra khỏi chỉ đi bộ hay chế độ nhẹ thế nào (sổ luật mục 20) |
| 5.1 I: lời dòng Sức khoẻ ngoài nhóm đỏ | Chỉ có trong chú thích | Vẽ ở Đợt 3 (bảng 5.1) |
| Lưu số bác sĩ sản | Không lưu số. 1.1 PD có nút "Mở điện thoại để gọi" kèm "Tạ Nhỏ không lưu số bác sĩ, chủ chọn số trong máy." | Tính năng mới, CHƯA quyết, không làm. Fable đề xuất hỏi số một lần ở 0.8a B hoặc 1.1 PD; muốn đưa vào thì người dùng chốt, rồi mới thành luật |

## 8. Màn không cần sửa

- **Không cần sửa riêng:** 0.3 (chỉ nhận thanh tiến độ K8 của Đợt 0), 2.1a, 6.15.
- **Chỉ sửa spec, bản mẫu giữ nguyên:**
  - 1.4e: kỷ lục chỉ có từ lần tập thứ ba của một bài; chế độ nhẹ không có thẻ kỷ lục kg; giai đoạn lên dần sau vắng không có kỷ lục (R11.1, R11.2, R17.21, R17.46). Các khung K, R, F vẫn đúng.
  - 5.4a: bỏ khỏi spec chữ "chia sẻ cho tổ" và "phòng lấy từ tổ" (D7). Bản mẫu đã không có.
- **Q20 chọn phương án A:** 3.2 D và 4.7 giữ "tuần liền" như đã duyệt, không đổi.
- **Màn chưa làm (bản 1.1, để sau), không đụng:** 0.16, 2.4, 2.5a, 2.8, 2.10, 2.11, 3.3a, 3.4, 3.5, 4.6, 4.8, 4.9, 5.9, 5.11, 6.5, 6.6, 6.7. Phần "vắng trên 56 ngày" từng định cho 6.6 nay nằm ở 6.4 E, F ngay bản đầu.

## 9. Dòng TRACKING cần thêm

Tài liệu này không sửa TRACKING. Người dùng (hoặc phiên sau, khi được bảo) dán các dòng dưới vào đúng bảng, ngay sau màn chủ, rồi chạy `node tools/tracking-summary.js`. Số màn bản đầu từ 79 thành 85.

```
| 1.2c | Chỗ đau hôm qua giờ sao rồi? (tấm trượt) | Bản đầu | Chưa làm | Mới 2026-12-06 (R17.29) · xem design/ux-review/SCREEN-CHANGES.md |
| 1.4h | Dò mức lần đầu làm bài (tấm trượt) | Bản đầu | Chưa làm | Mới 2026-12-06 (R17.36–R17.40) · xem design/ux-review/SCREEN-CHANGES.md |
| 5.6b | Nối Google | Bản đầu | Chưa làm | Mới 2026-12-06 (R13.8, phần iOS chờ B0) · xem design/ux-review/SCREEN-CHANGES.md |
| 5.8a | Buổi đã xoá | Bản đầu | Chưa làm | Mới 2026-12-06 (R12.3, F10) · xem design/ux-review/SCREEN-CHANGES.md |
| 5.8b | Xoá dữ liệu của tôi | Bản đầu | Chưa làm | Mới 2026-12-06 (R13.11) · xem design/ux-review/SCREEN-CHANGES.md |
| 6.17 | Sang bài thường (ra khỏi chế độ nhẹ) | Bản đầu | Chưa làm | Mới 2026-12-06 (R17.23–R17.25) · xem design/ux-review/SCREEN-CHANGES.md |
```

Dòng Nhật ký:

```
- 2026-12-06 · Opus · Viết `design/ux-review/SCREEN-CHANGES.md` từ sổ luật 12: 74 màn sửa (156 khung mới), 6 màn mới (1.2c, 1.4h, 5.6b, 5.8a, 5.8b, 6.17), 8 đợt, khoảng 22,5 buổi. Cập nhật `design/08-screen-plan.md` và `design/screens.json` theo kế hoạch (102 màn, 85 bản đầu). Hai việc chờ người dùng (CN1, CN2), 21 lỗ hổng sổ luật kèm đề xuất.
- 2026-12-06 · Opus · Cập nhật `SCREEN-CHANGES.md`, `08-screen-plan.md`, `screens.json` theo sổ luật lần 4: 14 khung mới (6.1 Q, R, S; 1.1 H, I; 5.7 K; 1.6 ZC, ZD; 0.14b R; 2.5 J, K, L; 2.1 Q; 5.6a N), sửa chữ "dừng vì an toàn" ở mọi màn, thêm khoảng 2 buổi. Phần Đợt 1 nằm riêng ở mục "Bổ sung đợt 1 (lần 4)".
- 2026-12-09 · Opus · Lượt sửa luật lần 5: áp `blender/out/via/n1203/fix15/RULES-WORDING.md` (ba vòng), L-01, L-04 (chốt 2026-12-08) và L22–L24 vào `12-system-rules.md` (mục 22, lần 5); cập nhật `SCREEN-CHANGES.md` (mục "Bổ sung đợt 1 (lần 5, đã dựng)": 51 khung đã dựng; ba việc chuyển sang Đợt 3; mục 7), `08-screen-plan.md`, `screens.json`.
```
