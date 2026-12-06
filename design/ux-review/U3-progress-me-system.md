# U3 · Rà logic nhánh 4 (Tiến độ), 5 (Tôi và cài đặt), 6 (Hệ thống và tình huống đặc biệt)

Ngày soát: 2026-12-06. Người soát: U3.

Nguồn đã đọc: `CLAUDE.md`, bảng quyết định D1–D17 trong `TRACKING.md`, `design/08-screen-plan.md` mục 4.x–6.x, `design/06-avatar-wardrobe.md` (luật mảnh), và phần chữ của 30 prototype trong `design/ux-review/text/` (4.1–4.5, 4.7, 5.1–5.8, 5.10, 6.1–6.4, 6.8–6.16). Có đọc thêm 1.1, 1.2, 1.6, 2.5, 2.7, 0.1, 0.5 ở những chỗ nhánh 4–6 dẫn sang.

Chưa làm:
- Chưa mở ảnh trong `shots/`; chỉ đọc chữ, thuộc tính bấm (`data-go`, `data-back`, `data-say`) và JS của prototype. Các nhận xét "màn không có nút X" dựa trên HTML, không dựa trên ảnh.
- Chưa đọc `design/screens.json` và `design/11-wardrobe-catalog.md`; `06-avatar-wardrobe.md` chỉ tra theo từ khoá.
- Nhánh 2 (Hội) chỉ tra từ khoá. Các mục chạm tới hội (U3-01, 03, 12, 20) cần đối chiếu với người soát nhánh 2 để khỏi trùng.

Tổng: **41 mục**. Chặn 2 · Nặng 10 · Vừa 21 · Nhẹ 8. Có 9 mục **CẦN NGƯỜI DÙNG QUYẾT** (U3-03, 05, 10, 11, 15, 19, 20, 24 và một nửa của U3-01).

## Người và đường đã đi (20)

| # | Người | Đường đi |
|---|---|---|
| P1 | Hà tập đều (dữ liệu mẫu) | 5.1 A → 4.1 A → 4.2 A → 4.3 A/B → 4.4 A → 4.5 A → 4.7 A |
| P2 | Người mới, tuần đầu, chưa có gì | 5.1 → 4.1 B → 4.2 D → 4.5 C/F → 4.7 B → 5.7 B → 6.13 |
| P3 | Người hay bỏ buổi, vừa lỡ một tuần | 6.4 A → 1.1 → 4.1 C → 4.2 E → 4.7 |
| P4 | Người ốm có sốt, còn phép | 1.2 (ốm có sốt) → 6.3 F → 1.1 (tuần nghỉ) → 4.1 D → 6.4 D |
| P5 | Người đi xa hoặc ốm khi hết phép | 5.1 → 6.3 G |
| P6 | Người chấn thương kéo dài | 5.7 C → 5.7 D → 6.2 A → 6.2 D → 6.3 |
| P7 | Đổi máy, có file, chưa nối Google | 5.6 A → C → E; máy mới 0.1 → 5.6a A → B → F → mã hội |
| P8 | iPhone tự xoá dữ liệu, có Google, không có file | 6.10 A → B → E → 4.1 / 4.2 |
| P9 | Mất hết, không file, không Google | 6.10 C → D → 0.3 → vào lại hội |
| P10 | Máy mới đã tập 3 buổi rồi mới tìm ra file | 5.6a C → H (gộp), 5.6a D (thay) |
| P11 | Đổi lịch: 3 → 4, 3 → 2, 6 → 2, người mới bấm lên 5 | 5.3 A → B / C / D / E → Lưu → 5.1 |
| P12 | Đổi bạn đồng hành Khăn → Bình | 5.5 E → F → G → 5.1 F → 4.x |
| P13 | Không có mạng ở phòng tập | 1.6 → 6.9 A → B → C → E; xin nghỉ lúc mất mạng |
| P14 | Bấm lung tung, thoát giữa chừng, vắt qua nửa đêm và qua tuần | 6.12 A → E; 6.12 B, D, F; 4.3 E → K; 5.3 lùi khi chưa lưu |
| P15 | Vắng 3 tháng rồi quay lại | 6.16 → 1.1 → 6.4 (?) → 5.7 → hội |
| P16 | Người chỉ đi bộ; người 1 buổi/tuần; người 6 buổi/tuần | 4.1, 4.2, 4.7, 6.8, 5.3 |
| P17 | Người đổi ngày giờ điện thoại, hoặc bay sang múi giờ khác | 1.1 → 1.6 → 4.1 → 6.3 → 6.12 |
| P18 | Xoá buổi hôm nay, xoá buổi cũ, rồi muốn lấy lại | 4.3 F / J → 4.2 F → 5.8 |
| P19 | Người muốn xoá hết dữ liệu và rời app | 5.1 → 5.8 → 5.10 → 2.7 |
| P20 | Người tắt tủ đồ vài tuần rồi bật lại | 5.8 B → 1.6 (tủ đồ tắt) → 5.8 A → 3.1 |

---

## Mức CHẶN

### U3-01 · Chặn · Khôi phục khi chưa nối Google để lại một "thành viên ma" không ai gỡ được
- **Người và kịch bản:** P7. Hà đổi máy, có file sao lưu, chưa nối Google.
- **Các bước:** máy mới 0.1 → 5.6a B → 5.6a F → nhập mã hội.
- **Mong đợi:** Hà về lại đúng chỗ của mình trong hội, hội vẫn giữ được chuỗi.
- **Thực tế:**
  - 5.6a F ghi "Nối lại với Hội Tạ Nhỏ Cầu Giấy… chủ nhập lại mã hội một lần". Nhưng `CLAUDE.md` chốt "Không nối Google thì vào lại hội là thành viên mới", và 6.10 C nói "Hội thấy chủ là thành viên mới; chuỗi tuần bắt đầu lại từ tuần này". Hai màn nói hai điều.
  - Bản Hà cũ (danh tính ẩn danh của máy cũ) vẫn nằm trong hội và không bao giờ tập nữa. D12 đòi **tất cả** thành viên đạt mục tiêu, nên chuỗi tuần của hội không thể đạt lại.
  - Không màn nào của nhánh 2 có chức năng gỡ thành viên (đã tra mọi file `text/2.*.txt`, kế hoạch màn và `TRACKING.md`). Bản ma chỉ biến mất nếu "rời hội", mà không ai bấm thay nó được.
  - Nếu Hà là người lập hội thì quyền đổi tên, đổi mã kẹt ở bản ma. Luật "người lập hội rời thì quyền sang người vào sớm nhất" (2.7) chỉ chạy khi có người rời.
  - Máy của Hà hiện "6 tuần liền" (5.6a F), còn hội thấy Hà mới có chuỗi "bắt đầu từ tuần này" (2.5). Hai con số cho cùng một người.
  - Hội đủ 10 người (2.5) thì Hà mới không vào lại được, vì bản ma chiếm chỗ.
- **Đề xuất sửa:**
  - File sao lưu mang theo một mã nhận lại chỗ (bí mật, lưu cùng hồ sơ thành viên trên Firebase). Khôi phục xong thì nhận lại đúng chỗ cũ, không tạo người mới. Khi đó câu "nối lại" ở 5.6a F mới đúng.
  - Dù chọn cách nào vẫn cần: người lập hội gỡ được thành viên, và thành viên không mở app N tuần thì tự chuyển sang trạng thái không tính vào chuỗi hội.
  - **CẦN NGƯỜI DÙNG QUYẾT:** giữ luật "thành viên mới" (thì phải thêm gỡ thành viên và sửa chữ 5.6a F), hay cho file sao lưu nhận lại chỗ cũ.

### U3-02 · Chặn · Khôi phục đúng cách vẫn mất chuỗi tuần: chuỗi có hai nguồn và file luôn cũ hơn thực tế
- **Người và kịch bản:** P7, P8. Hà sao lưu ngày 13/11 (5.6 A: "12 ngày trước"), ngày 25/11 iPhone xoá dữ liệu.
- **Các bước:** 6.10 A → 5.6a B → Khôi phục; hoặc 6.10 B → E (Google) → 5.6a.
- **Mong đợi:** 6.10 A hứa "Có bản sao lưu là lấy lại được hết". Chuỗi 6 tuần còn nguyên.
- **Thực tế:**
  - File 13/11 thiếu mọi buổi từ 16/11. `CLAUDE.md`: "chuỗi tuần tính lại từ lịch sử đã gộp". Tính lại thì tuần 16–22/11 là 0/3, chuỗi về 0. Với nhịp nhắc 2 tuần hoặc 1 tháng (5.6), gần như lần mất dữ liệu nào cũng thiếu ít nhất một tuần, tức là mất chuỗi.
  - 5.6a B xem trước ghi "6 tuần liền" (số lúc sao lưu). Sau khi bấm Khôi phục, số thật có thể là 0. Màn xem trước nói một đằng, kết quả một nẻo.
  - Người đã nối Google: 6.10 E nói "Chuỗi tuần đã về" từ Google, 5.6a G nói "chuỗi tuần về đủ". Nhưng ngay sau đó file được gộp và chuỗi "tính lại từ lịch sử". Không có luật nào nói nguồn nào thắng.
  - Trạng thái 6.10 E (chỉ có Google, chưa có file) tự mâu thuẫn ở 4.x: 4.1 có "6 tuần liền" nhưng ô "Buổi tính vào lời hứa" là 0, lịch 4 tuần trống, 4.2 trống, 4.7 mất huy hiệu "4 tuần liền" và "Buổi thứ 10", tủ đồ trống dù hội vẫn thấy bạn đồng hành mặc đồ. Từ trạng thái này mà xoá một buổi ở 4.3 thì chuỗi được tính lại từ đâu?
  - Phép nghỉ, mảnh đang gom, huy hiệu đã có: không rõ nằm ở file hay ở Google.
- **Đề xuất sửa:**
  - Lưu một "mốc chuỗi" (chuỗi N tính đến tuần W, số phép, các mốc đã nhận) ở cả file lẫn Google. Khi tính lại, các tuần trước mốc W được coi là đã đạt; chỉ tính từ lịch sử cho các tuần sau W.
  - Quãng giữa ngày sao lưu và ngày khôi phục không coi là tuần hụt (hoặc hỏi một câu: "Từ 13/11 đến nay chủ có tập không?").
  - 5.6a B ghi rõ số chuỗi sẽ có **sau** khi khôi phục, không phải số trong file.
  - Viết rõ bảng: mỗi loại dữ liệu nằm ở đâu (máy, file, Google, hội) và nguồn nào thắng khi lệch.

---

## Mức NẶNG

### U3-03 · Nặng · "Tuần nghỉ" không có phép vẫn được miễn khỏi chuỗi và mục tiêu của hội, không giới hạn — CẦN NGƯỜI DÙNG QUYẾT
- **Người và kịch bản:** P5. Một thành viên hay bỏ buổi, đã hết phép.
- **Các bước:** 5.1 → 6.3 G → "Vẫn nghỉ tuần sau, không chờ phép" (hoặc chọn "Tuần này" vào tối Chủ nhật).
- **Mong đợi:** D12: chuỗi hội chỉ đạt khi tất cả đạt; chỉ người **nghỉ có phép** được miễn. `CLAUDE.md` về hết phép chỉ nói "chuỗi tuần tính lại, hội thấy Nghỉ".
- **Thực tế:** 6.3 G ghi "Hội: Thấy nhãn Nghỉ, không thấy lý do. Không tính chủ vào mục tiêu và chuỗi của hội". Vậy ai sắp hụt tuần chỉ cần khai "Tuần nghỉ" (không tốn gì ngoài chuỗi cá nhân vốn đã mất) là hội không bị đứt chuỗi vì mình. Phép nghỉ mất ý nghĩa với hội, và D12 bị vô hiệu. Cả hội cùng khai nghỉ thì chuỗi hội đạt với 0 người tập?
- **Đề xuất sửa:** chọn một trong hai:
  - (a) Tuần nghỉ không phép **vẫn tính** vào chuỗi hội như một tuần hụt; hội thấy nhãn "Nghỉ" chỉ để biết.
  - (b) Giữ như 6.3 G nhưng giới hạn (ví dụ 1 tuần không phép mỗi 8 tuần), và tuần có 0 người tập thật thì chuỗi hội đứng yên, không tăng.

### U3-04 · Nặng · Hết phép: nút chính ghi "Nhắc chủ khi có phép" nhưng bấm xong lại là "Đã ghi tuần nghỉ"; hai nút không rõ khác gì nhau
- **Người và kịch bản:** P5. Thứ Tư 9/12, Hà sắp đi xa tuần 14–20/12, chưa có phép, tuần này còn thiếu buổi.
- **Các bước:** 6.3 G → "Nhắc chủ khi có phép" (nút chính), hoặc "Vẫn nghỉ tuần sau, không chờ phép" (nút phụ).
- **Mong đợi:** biết chắc bấm nút nào thì tuần sau được ghi là nghỉ, và chuỗi sẽ ra sao.
- **Thực tế:**
  - JS của 6.3: khi số phép là 0, nút chính đổi chữ thành "Nhắc chủ khi có phép", nhưng bấm thì sang bước xong với tiêu đề "Đã ghi tuần nghỉ" và tấm tóm tắt "Nghỉ có phép · Đi xa · 14–20/12 · Còn 0 phép". Nút phụ hiện "Đã ghi tuần nghỉ 14–20/12. Chuỗi tính lại…". Cả hai nút đều ghi tuần nghỉ; chữ "nhắc" không khớp việc app làm.
  - Dòng trên màn: "đủ 3 buổi tuần này thì tuần sau thành nghỉ có phép". Vậy nếu bấm nút chính mà tuần này **không** đủ 3 buổi thì tuần sau là gì: nghỉ không phép (chuỗi về 0), hay không nghỉ nữa (tuần hụt, hội đứt chuỗi)? Chưa có luật.
  - D17: bản đầu không có thông báo đẩy. Nếu "nhắc" là thật thì chỉ có thể là một dải khi mở app; người đang đi xa không mở app.
- **Đề xuất sửa:** một nút chính "Nghỉ tuần sau", ghi tuần nghỉ ngay. Một dòng: "Đủ 3 buổi tuần này thì tuần nghỉ tự dùng phép mới, chuỗi giữ nguyên. Chưa đủ thì chuỗi tính lại." Bỏ chữ "nhắc" và bỏ nút phụ. Tấm tóm tắt không ghi "Nghỉ có phép" khi chưa có phép.

### U3-05 · Nặng · Ốm có sốt hoặc chấn thương khi hết phép: app báo mất chuỗi, đẩy người ốm đi tập — CẦN NGƯỜI DÙNG QUYẾT
- **Người và kịch bản:** P5, P6. Hà đã dùng phép cho chuyến công tác 30/11, hai tuần sau bị sốt; hoặc bác sĩ dặn nghỉ gối 4 tuần.
- **Các bước:** 1.2 (Đang ốm, có sốt) → 6.3; hoặc 6.2 D "Bác sĩ dặn nghỉ thêm" → 6.3.
- **Mong đợi:** người ốm được khuyên nghỉ mà không bị phạt. 1.2 nói "Xin nghỉ có phép thì chuỗi tuần vẫn giữ".
- **Thực tế:**
  - 6.3 F (vào từ 1.2) chỉ vẽ trường hợp còn phép. Không có trạng thái "ốm có sốt, 0 phép". Theo 6.3 G thì màn sẽ ghi "Chuỗi 7 tuần liền: tính lại từ đầu". Câu của 1.2 thành sai.
  - Chấn thương thường dài 3–6 tuần; tối đa 2 phép, mỗi phép 1 tuần. Từ tuần thứ ba người đau phải chọn giữa chuỗi và cái gối.
  - Đường lách có sẵn và hại sức khoẻ: buổi dừng giữa chừng xong 1 bài vẫn tính 1 buổi (luật 1.4g). Người sốt sẽ vào phòng làm 1 bài × 3 ngày để giữ chuỗi.
- **Đề xuất sửa:** chọn một:
  - (a) Lý do Ốm có sốt (từ 1.2) và "Bác sĩ dặn nghỉ" (từ 6.2) luôn giữ chuỗi, không tốn phép; phép chỉ dùng cho Đi xa.
  - (b) Cho "vay" phép: số phép âm, trả bằng 4 tuần đủ buổi kế tiếp.
  - (c) Giữ luật hiện tại, nhưng thêm trạng thái 6.3 "ốm, hết phép" với lời nói rõ sức khoẻ trước, và sửa câu ở 1.2.

### U3-06 · Nặng · Thẻ Hôm nay (1.1) không có lối xin nghỉ và không có lối huỷ nghỉ như 6.3 đã hứa
- **Người và kịch bản:** P4. Hà xin nghỉ tuần này, thứ Năm khoẻ lại muốn huỷ.
- **Các bước:** 6.3 E → 1.1 (khung "Tuần nghỉ có phép đang bật") → tìm nút huỷ.
- **Mong đợi:** 6.3 ghi "Đổi ý thì huỷ ở thẻ Hôm nay"; phần mô tả 6.3 ghi "mở từ thẻ Hôm nay (1.1)".
- **Thực tế:** ở `text/1.1.txt`, thẻ tuần nghỉ là một khối chữ không bấm được; nút duy nhất là "Tập thêm hôm nay" (sang 1.2). Không khung nào của 1.1 dẫn sang 6.3. Khung 6.3 A còn tự ghi nguồn vào là 1.1 (`data-origin="1.1"`). Lối thật duy nhất là 5.1 → "Xin nghỉ có phép" (`data-go="6.3"`), và không có gì nói rằng dòng đó mở khung H (đang nghỉ, có nút huỷ) thay vì khung A khi đang nghỉ. 6.3 H lùi về 1.1 dù vào từ 5.1.
- **Đề xuất sửa:** thẻ tuần nghỉ ở 1.1 bấm được, mở 6.3 H. Thêm một dòng "Xin nghỉ có phép" ở 1.1 ngày thường (hoặc sửa chữ 6.3 thành "ở tab Tôi"). Dòng ở 5.1 khi đang nghỉ ghi "Đang nghỉ tuần này · xem hoặc huỷ".

### U3-07 · Nặng · Luật gộp khi khôi phục chỉ nói về buổi tập và chuỗi; mọi thứ khác chưa có luật
- **Người và kịch bản:** P10. Máy mới đã qua onboarding (chọn Găng, 4 buổi/tuần) và tập 3 buổi, rồi tìm ra file cũ (Khăn, 3 buổi/tuần, 9 món).
- **Các bước:** 5.6a C → "Gộp với dữ liệu trên máy" → 5.6a H.
- **Mong đợi:** biết rõ sau khi gộp mình là ai, có gì.
- **Thực tế:** 5.6a H chỉ nói "23 buổi tạ, 6 tuần liền, 9 món đồ; 1 buổi trùng chỉ giữ một". Chưa có luật cho:
  - Hồ sơ, bạn đồng hành, màu, số buổi/tuần, số phút: lấy của máy hay của file?
  - Tủ đồ và mảnh: máy có món khởi đầu và 2 mảnh, file có 9 món và 2/3 mảnh. Cộng lại, hay tính lại từ lịch sử? Hai bên cùng nhận một món trong cùng một tuần thì vi phạm "tối đa 1 món/tuần". Hai bên cùng chọn một món ở 1.6b thì thành hai món giống nhau.
  - Phép nghỉ và các tuần nghỉ đã khai.
  - Buổi đã xoá mềm trên máy nhưng còn trong file: sống lại?
  - Phòng tập trùng tên, cân nặng cùng ngày, nhật ký đau, vùng đang theo dõi, câu trả lời sức khoẻ (một bên "Có", một bên "Không": phải lấy bên an toàn hơn).
  - Kỷ lục và gợi ý tạ lần sau.
- **Đề xuất sửa:** viết một bảng gộp cho từng loại dữ liệu trước khi code. Gợi ý: nhật ký (buổi, cân, đau) thì hợp lại; trạng thái suy ra (chuỗi, kỷ lục, mảnh, gợi ý tạ) thì tính lại; lựa chọn (hồ sơ, bạn đồng hành, lịch) thì hỏi một câu "giữ của máy này hay của file"; sức khoẻ lấy bên thận trọng hơn. 5.6a H hiện thêm các dòng đó.

### U3-08 · Nặng · "Nối Google" chưa có màn nào, dù D1 đã chốt và 5.6a, 6.10 dựa vào nó
- **Người và kịch bản:** P7, P8. Hà bấm "Nối Google" ở 5.1.
- **Các bước:** 5.1 A → dòng "Nối Google · Không bắt buộc".
- **Thực tế:** phần mô tả 5.1 ghi "Nối Google: bản mẫu chưa có màn riêng". Không có mã màn trong `TRACKING.md`. Thiếu các trạng thái:
  - nối thành công; huỷ giữa chừng; lỗi mạng (D1 dùng đăng nhập ẩn danh rồi nâng cấp);
  - tài khoản Google này đã gắn với một hồ sơ Tạ Nhỏ khác (máy cũ, hoặc người nhà dùng chung);
  - gỡ nối, đổi tài khoản;
  - dòng ở 5.1 sau khi nối (hiện email? repo công khai nhưng app thì được);
  - đăng nhập trên máy thứ hai khi máy cũ **vẫn còn dùng**: hai máy cùng một danh tính trong hội, nhật ký mỗi máy một khác, chuỗi ai ghi đè ai;
  - 0.1 trên máy mới: có lối "Đã nối Google? Đăng nhập" không (6.10 có, nhưng 6.10 chỉ hiện khi máy "từng có dữ liệu").
- **Đề xuất sửa:** thêm mã màn mới (ví dụ 5.6b · Nối Google) với các trạng thái trên. Luật đề xuất: một tài khoản Google chỉ có một máy đang hoạt động; đăng nhập máy mới thì máy cũ chuyển sang chỉ xem.

### U3-09 · Nặng · App hứa "lấy lại buổi đã xoá trong 30 ngày ở Cài đặt" nhưng Cài đặt không có chỗ đó
- **Người và kịch bản:** P18. Hà xoá nhầm buổi 13/11, dải Hoàn tác ở 4.2 F tắt sau vài giây.
- **Các bước:** 4.3 J → "Xoá buổi" → 4.2 F → (dải tắt) → 5.1 → 5.8.
- **Mong đợi:** 4.3 ghi "Lấy lại được trong 30 ngày ở Cài đặt". 6.12 cũng ghi "Lấy lại được trong 30 ngày" khi bỏ buổi dở.
- **Thực tế:** 5.8 chỉ có: âm thanh, rung, giữ màn hình sáng, nghỉ giữa set, tủ đồ, cho hội thấy kỷ lục. Không có "Buổi đã xoá". Không màn nào khác có. Sau vài giây, buổi coi như mất hẳn, kèm chuỗi 6 → 1 (4.3 J).
- **Đề xuất sửa:** thêm dòng "Buổi đã xoá (n)" ở 5.8 hoặc cuối 4.2, mở danh sách có nút Lấy lại; nói rõ lấy lại thì chuỗi, mảnh, gợi ý tạ tính lại. Cũng cần nói file sao lưu có chứa buổi đã xoá mềm hay không.

### U3-10 · Nặng · Không có đường xoá dữ liệu, xoá tài khoản hay bắt đầu lại — CẦN NGƯỜI DÙNG QUYẾT
- **Người và kịch bản:** P19. Một người bạn thôi dùng app, muốn xoá mọi thứ; hoặc muốn làm lại từ đầu.
- **Các bước:** 5.1 → 5.8 → 5.10 → 2.7.
- **Thực tế:**
  - "Bắt đầu lại từ đầu" chỉ có ở 6.10, tức là chỉ khi máy đã mất dữ liệu.
  - 2.7 có "Rời hội" nhưng không nói tên, bài đăng, bình luận, đập tay của người đó trên Firebase còn hay mất.
  - Người đã nối Google: không có gỡ nối, không có xoá bản tóm tắt trên máy chủ.
  - 5.10 nói rõ dữ liệu nằm ở đâu nhưng không có nút nào để xoá. Máy có câu trả lời sức khoẻ và nhật ký đau.
- **Đề xuất sửa:** một mục ở cuối 5.8 hoặc 5.10: "Xoá dữ liệu của tôi", hai mức: (1) xoá trên máy này, (2) xoá cả phần trên hội và Google. Xác nhận kiểu 4.3 (nút chính là Giữ lại), gợi ý sao lưu trước. Người dùng quyết: bài đăng cũ trong hội bị xoá hay giữ lại dưới tên "Bạn đã rời".

### U3-11 · Nặng · Giảm số buổi/tuần làm món đang gom chậm nhiều tuần, trái lời "không mất gì" — CẦN NGƯỜI DÙNG QUYẾT
- **Người và kịch bản:** P11. Người 6 buổi/tuần, món đang gom 1/6, mệt nên giảm xuống 2 buổi (đúng việc app khuyên ở 6.7).
- **Các bước:** 5.3 C → Lưu.
- **Mong đợi:** 5.3: "Bớt buổi thì không mất gì đâu". Kế hoạch màn 6.7: "giảm N không mất mảnh, không chậm nhịp nhận đồ". `06-avatar-wardrobe.md` dòng 103: tiến độ lưu theo **phần của một món**.
- **Thực tế:** `CLAUDE.md` (2026-12-01) chốt khác: "món đang gom giữ số mảnh cũ, số mới áp dụng từ món sau"; 5.3 hiện "vẫn cần 3 mảnh". Cộng với luật ở 1.6 (khung vượt lời hứa: "Tuần này đủ mảnh rồi. Mảnh tiếp có từ tuần sau"): món cần 6, còn thiếu 5, mỗi tuần chỉ được 2 mảnh, nên mất **3 tuần** cho một món, thay vì 1 tuần. Người vừa giảm tải vì mệt bị phạt đúng lúc cần được đỡ. Hai tài liệu chốt đá nhau.
- **Đề xuất sửa:** chọn một:
  - (a) Về lại luật "phần của một món": 1/6 thành 1/6 của món, mỗi buổi mới góp 1/N mới. Đổi N kiểu gì cũng tối đa 1 món/tuần, không ai thiệt.
  - (b) Giữ luật mảnh cũ nhưng khi **giảm** N thì số mảnh còn thiếu được hạ xuống không quá N mới.
  - (c) Giữ nguyên, nhưng 5.3 C phải nói thật: "Chìa khoá còn thiếu 5 mảnh, với 2 buổi/tuần là khoảng 3 tuần."

### U3-12 · Nặng · Vắng hơn 56 ngày (ví dụ 3 tháng) không có trạng thái nào ở bản đầu
- **Người và kịch bản:** P15. Hà nghỉ từ 27/11, quay lại đầu tháng 3.
- **Các bước:** 6.16 → 1.1 → 6.4 ?
- **Thực tế:**
  - 6.4 chỉ có ba mức tới 56 ngày; "Hơn 56 ngày là 6.6 (để v1.1)". Kế hoạch màn nói bộ máy vẫn phải hạ tạ về 50–60% từ bản đầu. Vậy người vắng 3 tháng thấy 6.4 C ("nhẹ khoảng một phần ba") trong khi tạ thật giảm một nửa, hoặc không thấy gì.
  - 5.7: vùng "đang theo dõi" đếm theo ngày lịch (5.7 C "6 ngày", 5.7 D "vẫn đau sau 15 ngày"). Vùng đang theo dõi lúc bỏ đi sẽ thành "vẫn đau sau 96 ngày" và đẩy sang 6.2, dù không ai báo đau.
  - Hội: thành viên vắng 12 tuần làm chuỗi hội đứt cả 12 tuần (D12), không ai gỡ được (xem U3-01).
  - Câu trả lời sức khoẻ, phòng tập, lịch đã cũ 3 tháng; 6.6 (hỏi lại nhanh) để v1.1.
  - Người mới còn trong giai đoạn học kỹ thuật: 6.8 có hiện lại không?
- **Đề xuất sửa:** thêm một khung 6.4 E "vắng lâu" ngay ở bản đầu: tạ về khoảng một nửa, 2 set, hỏi một câu "chỗ đau có gì đổi không" (sang 5.7). Bộ đếm theo dõi đau dừng khi không có buổi tập. Thành viên không mở app 3 tuần thì hội coi như đang nghỉ, không tính vào chuỗi (liên quan U3-03).

---

## Mức VỪA

### U3-13 · Vừa · Ốm một ngày bị dẫn thẳng vào nghỉ cả tuần
- **Người và kịch bản:** P4. Thứ Hai Hà sốt nhẹ.
- **Các bước:** 1.2 (Đang ốm, có sốt) → nút "Nghỉ hôm nay" → 6.3 F.
- **Thực tế:** JS của 1.2: ở màn kết quả, vùng `sick` thì nút chính chuyển sang 6.3; chữ trên nút là "Nghỉ hôm nay". 6.3 F là bước xác nhận nghỉ **cả tuần**, dùng 1 phép, "tuần nghỉ không có mảnh". Người khỏi vào thứ Tư vẫn kịp 3 buổi, nhưng đã lỡ khai nghỉ tuần. Không có lối "chỉ nghỉ hôm nay, chưa cần xin tuần".
- **Đề xuất sửa:** 1.2 có hai nút: "Nghỉ hôm nay" (về 1.1, không tốn gì) và "Xin nghỉ cả tuần" (sang 6.3 F). Lần mở app sau hỏi lại như 6.1 E.

### U3-14 · Vừa · Xin nghỉ "tuần này" hồi tố và huỷ nghỉ: buổi đã tập trong tuần nghỉ được tính thế nào
- **Người và kịch bản:** P4, P14.
- **Các bước:** 6.3 C (Tuần này) → tập 2 buổi trong tuần nghỉ → 6.3 H → "Huỷ nghỉ".
- **Thực tế:**
  - 6.3 H: "đủ 3 buổi **từ nay** tới Chủ nhật thì chuỗi lên 8 tuần". Hai buổi đã tập trong tuần nghỉ ("được ghi lại, không tính") có được tính lại không? Có được trả mảnh không?
  - Huỷ vào thứ Bảy: chỉ còn 2 ngày, mỗi ngày tối đa 1 buổi, nên chắc chắn mất chuỗi. Tấm xác nhận không tính điều này.
  - Vì xin "tuần này" được tới tối Chủ nhật và huỷ thì "phép được trả lại", phép thành một kiểu bảo hiểm: thứ Hai nào cũng khai nghỉ, cuối tuần đủ buổi thì huỷ. Nếu đó là ý đồ (giống đóng băng chuỗi) thì ổn, nhưng nên nói rõ.
  - Xin nghỉ tuần này khi đã có buổi: mảnh đã nhận giữ lại. Nếu buổi đó vừa làm đầy thanh và đã nhận món thì sao?
- **Đề xuất sửa:** luật: huỷ nghỉ thì mọi buổi trong tuần được tính lại như thường, kèm mảnh. Tấm huỷ tính sẵn: "Chủ có 2 buổi, cần thêm 1 buổi trước Chủ nhật" hoặc "Không còn đủ ngày: huỷ thì chuỗi tính lại". Chốt hạn xin nghỉ tuần này (ví dụ hết Chủ nhật).

### U3-15 · Vừa · Luật tích phép còn hở, và chỉ xin được tuần này hoặc tuần sau — CẦN NGƯỜI DÙNG QUYẾT
- **Người và kịch bản:** P5, P6. Người đi công tác 2 tuần; người đang giữ 2 phép.
- **Thực tế:**
  - "Cứ 4 tuần đủ buổi thêm 1": dữ liệu mẫu cho thấy đếm cộng dồn (tuần đủ thứ 4 và thứ 8), không cần liền. Nhưng chưa nói: khi đang giữ 2 phép, các tuần đủ buổi có được "để dành" không? Dùng 1 phép xong phải chờ đủ 4 tuần mới, hay có ngay?
  - Sau khi chuỗi về 0 (lỡ tuần), bộ đếm 4 tuần có về 0 không?
  - 6.3 chỉ cho chọn "Tuần này" hoặc "Tuần sau". Chuyến đi 2 tuần phải mở app giữa chuyến để khai tuần thứ hai. Đang nghỉ tuần này có xin tiếp tuần sau được không: chưa có khung.
  - Đổi số buổi/tuần xuống 1 để "đủ buổi" dễ hơn và tích phép nhanh: có chấp nhận không?
  - Dòng ở 5.1 khi 0 phép ghi gì?
- **Đề xuất sửa:** viết gọn 5 dòng luật vào file cấu hình (D15) và hiện đúng một câu ở 6.3. Cho chọn tới 2 tuần liền nếu đủ phép.

### U3-16 · Vừa · Khoá trùng "cùng ngày, cùng buổi" nuốt mất buổi phụ cùng ngày
- **Người và kịch bản:** P10.
- **Thực tế:** `CLAUDE.md` ghi trùng là "cùng ngày, cùng bài"; 5.6a H ghi "cùng ngày, cùng buổi". Dữ liệu mẫu ở 4.2 có ngày 20/11 với **hai** buổi Toàn thân A (55 phút, và buổi phụ 35 phút). Với khoá này, một trong hai sẽ bị coi là trùng và mất. Cũng chưa nói giữ bản nào khi hai bản khác nhau (một bản đã sửa set ở 4.3, một bản dừng giữa chừng).
- **Đề xuất sửa:** mỗi buổi có mã riêng và giờ bắt đầu; trùng là cùng mã. Chỉ khi không có mã mới so ngày và giờ bắt đầu. Hai bản khác nhau thì giữ bản sửa sau cùng.

### U3-17 · Vừa · Máy trống: 0.1 khung c và 6.10 là hai màn cho cùng một việc; lối Google chỉ có ở 6.10; 6.10 C biết tên hội dù máy trống
- **Người và kịch bản:** P8, P9, và người mua máy mới.
- **Thực tế:**
  - Mô tả 6.10: "Mở thay cho 0.1 khi app thấy máy trống dù từng có dữ liệu", nhờ "dấu riêng của bản cài (cần thử trên iPhone thật ở B0)". Nhưng 0.1 cũng có khung c "Máy trống nhưng từng có dữ liệu" với lời khác ("Máy mới, nhưng ba bạn đồng hành trong hộp vẫn nhớ chủ"). Hai màn cho một tình huống, chưa rõ màn nào hiện.
  - Nếu iOS dọn luôn dấu riêng, hoặc đây là máy mới mua, người dùng thấy 0.1 a/b. Cả ba khung của 0.1 đều có dòng "Đã dùng app rồi? Khôi phục dữ liệu" (tốt). Chưa rõ dòng đó mở 5.6a (chỉ có file và dán) hay 6.10 (có thêm Google). Nếu mở 5.6a thì người đã nối Google mà không có file bị kẹt: 5.6a không có lối đăng nhập Google.
  - 6.10 B tự nhận "trước khi đăng nhập app chưa biết tên". Vậy mà 6.10 C lại ghi tên "Hội Tạ Nhỏ Cầu Giấy".
  - 6.10 D → 0.3 rồi "sau này tìm thấy file thì vẫn gộp vào được": rơi đúng vào U3-07.
- **Đề xuất sửa:** bỏ một trong hai (0.1 c hoặc 6.10). Dòng "Khôi phục dữ liệu" ở 0.1 luôn mở màn có đủ ba đường: file, dán, Google. 6.10 C bỏ tên hội.

### U3-18 · Vừa · "Đã cất xong" ở 5.6: app không biết được file đã cất hay chưa
- **Người và kịch bản:** P7.
- **Các bước:** 5.6 A → Xuất file → 5.6 C (bảng chia sẻ) → 5.6 E.
- **Thực tế:** thiết kế nói "ngày sao lưu chỉ đổi khi bảng chia sẻ cất xong". Trình duyệt không báo chắc việc này: bảng chia sẻ trả về thành công cả khi người dùng gửi file vào một app rồi bỏ; còn tải file kiểu Android thì không có tín hiệu nào. Không có khung "đã huỷ bảng chia sẻ". Ngày sao lưu sai kéo theo nhắc sai (6.11), và người dùng yên tâm nhầm.
- **Đề xuất sửa:** ghi ngày khi file được tạo và trao cho hệ điều hành, kèm chữ "Đã tạo file lúc…", không khẳng định "đã cất". Thêm khung "Chủ đóng bảng chia sẻ rồi: file chưa được cất" với nút thử lại. Thử trên máy thật ở B0.

### U3-19 · Vừa · Chưa có luật nào cho đổi ngày giờ điện thoại và đổi múi giờ — CẦN NGƯỜI DÙNG QUYẾT
- **Người và kịch bản:** P17. Người chỉnh ngày lùi về Chủ nhật để ghi bù buổi; người bay sang múi giờ khác; người chỉnh nhầm đồng hồ lên tương lai.
- **Thực tế:** mọi thứ chạy trên máy (6.9: "chuỗi tuần, mảnh đồ" chạy trên máy). Những luật sau đều phụ thuộc đồng hồ máy mà chưa nói gì:
  - tuần bắt đầu thứ Hai 00:00 theo giờ nào;
  - "mỗi ngày tối đa 1 buổi tạ";
  - tuần nghỉ còn mấy ngày;
  - nháp giữ 7 ngày, xoá mềm 30 ngày, nhắc sao lưu 3 ngày, đau quá 14 ngày, mức trễ 4–10–21–56 ngày ở 6.4;
  - buổi có giờ ở tương lai rồi đồng hồ quay lại: 4.2 xếp thế nào, chuỗi tính thế nào.
  - Lùi ngày để ghi buổi vào tuần đã hụt là cách lách chuỗi cá nhân và chuỗi hội.
- **Đề xuất sửa:** lưu giờ UTC kèm múi giờ lúc ghi; ngày và tuần của một buổi chốt theo giờ địa phương lúc bắt đầu, không tính lại khi đổi múi. Nếu đồng hồ máy sớm hơn buổi mới nhất đã ghi: hiện một dòng báo và không cho buổi mới tính vào tuần đã chốt. Người dùng quyết có cần chống lách chặt hơn (dùng giờ máy chủ khi có mạng) hay tin nhau.

### U3-20 · Vừa · Buổi tập và tuần nghỉ ghi lúc mất mạng tới hội muộn, sau khi tuần đã chốt — CẦN NGƯỜI DÙNG QUYẾT
- **Người và kịch bản:** P13. Minh tập buổi thứ 3 tối Chủ nhật ở phòng không có mạng, thứ Ba mới mở app. Hoặc Hà xin nghỉ lúc đang ở sân bay không có mạng.
- **Thực tế:** 6.9: "iPhone chỉ gửi lúc app đang mở". Chuỗi hội và thử thách tuần chốt lúc nào thì chưa nói. Nếu chốt đầu thứ Hai thì hội bị tính hụt oan và 2.3a (ăn mừng) không bao giờ hiện cho tuần đó. Nếu chờ thì chờ bao lâu, và trong lúc chờ 2.1 hiện gì. Tương tự: xin nghỉ giữa tuần thì mục tiêu thử thách của hội tuần đó có tính lại không, 2 buổi Hà đã góp có bị trừ không (luật "người vào giữa tuần không đổi mục tiêu" chưa phủ trường hợp này).
- **Đề xuất sửa:** tuần của hội "tạm chốt" đầu thứ Hai và được tính lại khi dữ liệu muộn về (trong 7 ngày). 2.1 hiện "đang chờ Minh" thay vì "hụt". Xin nghỉ giữa tuần: bỏ lời hứa của người đó khỏi mục tiêu, buổi đã góp vẫn giữ.

### U3-21 · Vừa · Thứ tự các màn và dải "hiện một lần khi mở 1.1" chưa được định
- **Người và kịch bản:** P4. Thứ Hai 9/11, Hà mở app sau tuần ốm: cùng lúc đủ điều kiện cho 6.4 D (về sau tuần nghỉ), 6.8 A (hết 4 tuần đầu, đúng ngày 9/11), 6.11 (quá hạn sao lưu), 6.15 (bản mới), có thể cả 6.12 (buổi dở) và 6.1 E (hỏi thăm sau lần dừng khẩn).
- **Thực tế:** chỉ có một luật: "bản mới đi trước, nhắc sao lưu chờ lần mở sau" (6.15 E). 6.4 là lớp phủ, 6.8 là màn toàn phần, 6.12 là tấm trượt, 6.1 E là màn hỏi: không rõ cái nào trước, cái nào dời sang lần mở sau, cái nào mất hẳn nếu bị cái khác che.
- **Đề xuất sửa:** một bảng ưu tiên, mỗi lần mở tối đa một màn chặn và một dải: 6.14 (lỗi dữ liệu) → 6.10 → 6.1 E → 6.12 → 6.4 → 6.8 → dải 6.15 → dải 6.11. Màn bị dời thì hiện ở lần mở kế tiếp, không mất.

### U3-22 · Vừa · 5.3 sau khi Lưu không có trạng thái "đang chờ áp dụng"
- **Người và kịch bản:** P11. Thứ Tư Hà đổi 3 → 4 buổi, bấm Lưu; thứ Sáu mở lại 5.3 để xem.
- **Thực tế:**
  - 5.3 chỉ có khung trước khi lưu. Sau khi lưu về 5.1; dòng "Lịch tập · 3 buổi mỗi tuần · 60 phút" ở 5.1 hiện 3 hay 4?
  - Mở lại 5.3: bộ đếm hiện 3 (đang chạy) hay 4 (sắp chạy)? Muốn huỷ thay đổi trước thứ Hai thì làm sao? (5.2 có nhãn "Đã đổi · Từ Thứ Hai 30/11" cho mục tiêu; 5.3 không có.)
  - Bấm lùi khi đã đổi mà chưa Lưu: không có câu hỏi "Bỏ thay đổi?" như 4.3 K. Đây là màn duy nhất của nhánh 5 không tự lưu, nên dễ mất thay đổi nhất.
  - Mục tiêu thử thách của hội tuần sau đổi theo, hội có thấy không?
- **Đề xuất sửa:** thêm khung "Đã lưu, áp dụng từ Thứ Hai 30/11" có nút Huỷ thay đổi; dòng 5.1 ghi "3 buổi · từ 30/11: 4 buổi"; thêm xác nhận khi lùi lúc chưa lưu.

### U3-23 · Vừa · 6.8 nói "từ tuần này tạ lên theo từng buổi" nhưng 4.4 cho thấy luật đó chạy từ buổi đầu; thiếu biến thể theo mục tiêu và trình độ
- **Người và kịch bản:** P1, P16.
- **Thực tế:**
  - 6.8 A: "Từ tuần này · Tạ lên theo từng buổi: buổi nào mọi set chạm số lần trên cùng thì buổi sau lên một nấc". 4.4 C (ngày 5/10, buổi đầu tiên) đã ghi "Khi cả 3 set chạm 12 lần, Khăn tăng lên 15 kg", và biểu đồ 4.4 A lên 15 kg ngày 26/10, trong 4 tuần đầu. 6.8 B còn nói "Tạ vẫn tăng theo cách cũ". Vậy điều duy nhất đổi là lời nhắc động tác; màn đang giới thiệu một thay đổi không có thật.
  - Chú thích 6.8 A nói "khung 8–12 lần chuyển sang khoảng của mục tiêu", thân màn nói "số lần giữ nguyên". Chỉ đúng với Tăng cơ. Người chọn Sức mạnh (5–8 lần, 5.2) hay Giảm mỡ: 4 tuần đầu tập khoảng nào, 6.8 hiện gì?
  - 5.2 đổi trình độ sang "Đã tập" giữa 4 tuần đầu: giai đoạn học kỹ thuật kết thúc luôn hay chạy tiếp? Đổi ngược về "Mới tập": bắt đầu lại? Tấm xác nhận 5.2 E không nói, và cũng không nói đổi trình độ có hiệu lực từ khi nào (mục tiêu thì có: "từ Thứ Hai 30/11").
- **Đề xuất sửa:** chốt 4 tuần đầu khác gì về tạ (ví dụ: tăng chậm hơn, hoặc không khác) rồi sửa 6.8 hoặc 4.4 cho khớp. Thêm khung 6.8 cho mục tiêu khác Tăng cơ. Thêm một dòng ở 5.2 E về giai đoạn học kỹ thuật và ngày áp dụng.

### U3-24 · Vừa · 6.8 kích theo tuần lịch: người 1 buổi/tuần "xong 4 tuần đầu" sau 4 buổi — CẦN NGƯỜI DÙNG QUYẾT (cần rà chuyên môn, D16)
- **Người và kịch bản:** P16, P3. Người hứa 1 buổi/tuần; người hứa 3 nhưng mỗi tuần chỉ đến 1.
- **Thực tế:** 6.8 hiện "đầu tuần tập thứ 5 (tuần nghỉ có phép không tính)". Màn ghi "12 buổi, 18 kỷ lục. Chủ đã quen động tác rồi" (số của Hà). Người mới chỉ tập 4–5 buổi cũng nhận câu "đã quen động tác" và bị cắt lời nhắc xuống chỉ còn set đầu. Tuần hụt (không phải nghỉ có phép) có tính là "tuần tập" không: chưa nói.
- **Đề xuất sửa:** điều kiện theo số buổi (ví dụ đủ 4 tuần **và** ít nhất 8 buổi), hoặc theo số lần tập mỗi bài. Chưa đủ thì tự kéo dài, không cần hỏi.

### U3-25 · Vừa · Tắt tủ đồ: mảnh, quà mốc và quà hội trong lúc tắt đi đâu
- **Người và kịch bản:** P20. Một người không thích tủ đồ, tắt 3 tuần rồi bật lại.
- **Thực tế:** 5.8: "Bật: có mảnh sau mỗi buổi. Tắt: chuỗi, huy hiệu vẫn chạy." 1.6 (khung tủ đồ tắt): "Không gom mảnh. Bật lại trong Cài đặt khi muốn gom đồ." Vậy 9 buổi trong lúc tắt mất mảnh vĩnh viễn, mà 5.8 không cảnh báo lúc tắt (06: "tiến độ không bao giờ mất"). Còn chưa nói:
  - Chạm mốc 4 tuần lúc đang tắt: huy hiệu có, còn Kính bơi (quà kèm, 4.7) có vào tủ không? 1.6c có nút "Nhận quà" không?
  - Quà thử thách của hội (Băng tay "Hội mình", "cả hội đều nhận"): người tắt tủ đồ có nhận không?
  - Tab Tủ đồ trên thanh điều hướng lúc tắt: còn hay ẩn? Hội có còn thấy bạn đồng hành của người đó mặc đồ không?
- **Đề xuất sửa:** tắt chỉ là ẩn: mảnh và quà vẫn tích ngầm, bật lại là thấy đủ. Sửa dòng phụ: "Tắt: không hiện mảnh và đồ; bật lại vẫn còn đủ."

### U3-26 · Vừa · Sau khi lỡ tuần, 4.1 ghi "Mốc tiếp theo: 4 tuần liền" dù huy hiệu và quà 4 tuần đã nhận rồi
- **Người và kịch bản:** P3.
- **Các bước:** 4.1 C → 4.7.
- **Thực tế:** 4.1 C: "7 tuần giữ lời hứa · Chuỗi dài nhất 7 tuần · Mốc tiếp theo 4 tuần liền". Hà đã có huy hiệu "4 tuần liền" ngày 30/10 và Kính bơi (4.7 A). Đạt 4 tuần liền lần nữa thì không có gì mới, hoặc 1.6c ăn mừng lần hai và tặng Kính bơi lần hai. Trong khi mốc gần thật sự là "10 tuần giữ lời" (còn 3 tuần, không cần liền). 4.7 ở trạng thái này cũng chưa vẽ: "12 tuần liền" ghi "còn 12 tuần liền" hay "0/12"?
- **Đề xuất sửa:** "Mốc tiếp theo" lấy mốc **chưa có** gần nhất tính từ dữ liệu: ở đây là "10 tuần giữ lời · còn 3 tuần". Mốc chuỗi đã nhận không nhận lại. Thêm một khung 4.7 "sau khi lỡ tuần".

### U3-27 · Vừa · Xoá buổi cũ: tấm xác nhận chưa nói về huy hiệu, quà mốc, phép, kỷ lục và hội
- **Người và kịch bản:** P18.
- **Các bước:** 4.3 B (buổi 9/10, buổi có "kỷ lục đầu tiên") → Xoá buổi này.
- **Thực tế:** tấm xác nhận chỉ kê: chuỗi 6 → 5, tuần về 2/3, "Chìa khoá tủ số 17 về 1/3", gợi ý tạ. Chưa có luật cho:
  - Kỷ lục đầu tiên (9/10) và quà Tạ lon sữa; huy hiệu "Buổi thứ 10" (26/10 thành buổi thứ 9); huy hiệu "4 tuần liền" và Kính bơi (xoá 13/11 làm chuỗi 6 → 1, nhưng xoá một buổi trong 4 tuần đầu thì mốc 30/10 không còn đúng). Thu hồi hay giữ? Luật "món đã ghép giữ nguyên" mới nói về món thường.
  - Phép nghỉ đã được cộng nhờ tuần đó (và đã dùng).
  - "Bớt mảnh ở món đang gom": khi món đang gom đang 0 mảnh thì bớt vào đâu? Buổi bị xoá đã góp mảnh cho một món ghép từ tháng trước, nhưng lại trừ vào Chìa khoá hôm nay: người dùng khó hiểu vì sao.
  - Hội: bài đăng của buổi đó, số buổi đã góp vào thử thách tuần cũ, chuỗi cá nhân hội đang thấy (2.5 ghi Hà 6).
  - Xoá buổi chính của ngày 20/11 thì buổi phụ cùng ngày có lên thành buổi tính không?
- **Đề xuất sửa:** luật gọn: huy hiệu, quà mốc, món đã ghép, phép đã cộng **không thu hồi**; chỉ chuỗi hiện tại, số buổi, mảnh của món đang gom (không xuống dưới 0) và gợi ý tạ tính lại. Tấm xác nhận thêm một dòng "Huy hiệu và quà đã nhận vẫn giữ". Hội: chỉ cập nhật chuỗi cá nhân, không tính lại tuần cũ của hội.

### U3-28 · Vừa · Sửa buổi ở 4.3 có thể tạo kỷ lục giả, và không sửa được lỗi thường gặp nhất
- **Người và kịch bản:** P18, P14.
- **Các bước:** 4.3 E → H → I → Lưu thay đổi.
- **Thực tế:**
  - Sửa 6 kg × 9 thành 10 kg × 12 ở một buổi cũ: có sinh kỷ lục mới, huy hiệu "Kỷ lục đầu tiên", quà Tạ lon sữa, bài đăng kỷ lục vào hội không? Gợi ý tạ lần sau nhảy theo số gõ nhầm (có thể quá nặng). Không có giới hạn hay cảnh báo nào.
  - Không thêm được set bị quên, không xoá được set bấm thừa, không sửa được ngày, phòng, câu trả lời "nhẹ/vừa/quá sức". Buổi dừng giữa chừng (4/6 bài) không bổ sung được bài đã tập mà quên ghi.
  - Buổi cũ hơn bao lâu thì còn sửa được: chưa nói.
- **Đề xuất sửa:** sửa số không sinh ăn mừng, không đăng hội; kỷ lục tính lại lặng lẽ. Nhảy quá 2 nấc tạ so với số đã ghi thì hỏi lại một câu. Cho thêm và xoá set trong chế độ sửa.

### U3-29 · Vừa · Buổi dở: hạn 7 ngày, buổi vắt qua tuần và tuần đã chốt
- **Người và kịch bản:** P14.
- **Các bước:** 6.12 D; 6.12 F; 6.12 A.
- **Thực tế:**
  - "Nháp giữ 7 ngày" chỉ ghi ở 6.12 D (0 bài). Buổi dở đã xong 3 bài mà 7 ngày không mở app: tự kết thúc và tính 1 buổi, hay bị xoá (mất 9 set và một buổi đáng được tính)? `CLAUDE.md` chỉ nói "buổi dở giữ 7 ngày".
  - 6.12 F: sáng thứ Hai bấm "Kết thúc buổi Chủ nhật" làm tuần trước thành 3/3. Chuỗi cá nhân nhảy lên sau khi tuần đã qua: 6.12 A ghi "Kết thúc tại đây sang 1.6", còn 6.12 B và F không nói có qua 1.6 và 1.6c (đủ tuần, chạm mốc) hay về thẳng 1.1. Chuỗi hội tuần trước đã chốt là hụt thì có sửa lại không (xem U3-20)? Nếu đó là buổi làm đầy thanh thì theo luật không có mảnh, ổn.
  - Buổi bắt đầu 23:40 Chủ nhật, xong 00:30 thứ Hai: tính cho Chủ nhật. Thứ Hai tập tiếp một buổi nữa có bị coi là "buổi thứ hai trong ngày" không?
  - 6.12 A: phía sau tấm, 1.1 có nút "Bắt đầu lại buổi mới". Bấm thì buổi dở 3 bài đi đâu: bị xoá, tự kết thúc (tính 1 buổi, buổi mới thành buổi phụ không tính), hay gộp?
  - 6.12 B (dở từ hôm trước) không cho "Tập tiếp". Người dừng lúc 23:50 và mở lại lúc 00:05 bị chặn tập tiếp.
- **Đề xuất sửa:** buổi dở có ≥ 1 bài: quá hạn thì **tự kết thúc** (tính 1 buổi, không mảnh), không xoá. "Hôm trước" tính theo khoảng cách giờ (ví dụ quá 6 tiếng), không theo đổi ngày. "Bắt đầu lại buổi mới" khi còn buổi dở phải hỏi rõ. Ngày của buổi là ngày bắt đầu, và luật 1 buổi/ngày dùng ngày đó.

### U3-30 · Vừa · Người chỉ đi bộ: nhánh 4 đứng yên ở "Tuần đầu" mãi mãi
- **Người và kịch bản:** P16. Người vùng đỏ dài ngày hoặc chỉ thích đi bộ, đã đi 20 buổi.
- **Các bước:** 5.1 → 4.1 → 4.2 → 4.7.
- **Thực tế:** đi bộ không tính (đã chốt). Hệ quả ở 4.x: 4.1 hiện khung B "Tuần đầu… 0 buổi… Chưa có kỷ lục" dù đã dùng app 2 tháng; ô "Lịch sử: Chưa có buổi nào" sai vì 4.2 có 20 thẻ đi bộ; 4.7 là 0/8 và không mốc nào chạm được; 6.8 không bao giờ hiện; 6.11 (nhắc sao lưu "sau buổi thứ 3") có tính buổi đi bộ không? Người này có dữ liệu thật nhưng app coi như chưa bắt đầu.
- **Đề xuất sửa:** 4.1 có khung cho "có buổi đi bộ, chưa có buổi tạ": đếm ngày đã đến (vòng rỗng), một câu trung tính, không gọi là "Tuần đầu". Ô lịch sử ghi "20 buổi đi bộ". Nhắc sao lưu tính mọi buổi.

### U3-39 · Vừa · "Từng bài tập · 9 bài" ở 4.1 mở thẳng 4.4 của một bài; không có danh sách để chọn bài
- **Người và kịch bản:** P1. Hà muốn xem tiến bộ của bài Đẩy tạ trên ghế dốc.
- **Các bước:** 4.1 A → "Từng bài tập · 9 bài" (`data-go="4.4"`).
- **Thực tế:** 4.4 là chi tiết **một** bài và không có chỗ đổi sang bài khác. Danh sách bài (4.9 Thư viện) để v1.1. Muốn xem 8 bài còn lại phải đi 4.2 → tìm một buổi có bài đó → 4.3 → chạm bài. Ô ghi "9 bài" nhưng không đưa ra được 9 bài.
- **Đề xuất sửa:** thêm một màn danh sách ngắn (tên bài, mức tạ gần nhất, có kỷ lục gần đây không) giữa 4.1 và 4.4, hoặc một tấm chọn bài ở đầu 4.4.

### U3-40 · Vừa · Nút lùi viết cứng ở các màn có nhiều lối vào
- **Người và kịch bản:** P14, P8.
- **Thực tế (theo `data-back`):**
  - 5.6a lùi về 5.6 ở mọi khung, kể cả khi vào từ 0.1 hoặc 6.10 trên máy trống. Người chưa có hồ sơ bấm lùi sẽ rơi vào màn Sao lưu trong tab Tôi của một app chưa có gì.
  - 5.6 lùi về 5.1, kể cả khi vào từ dải nhắc ở 1.1 (6.11) hay từ màn lỗi giữa buổi (6.14 B "Chép buổi này ra"): người đang tập mất đường về buổi.
  - 4.4 lùi về 4.3, dù còn vào từ 4.1 và 1.4a. 4.5 lùi về 4.1, dù còn vào từ 5.2. 4.7 lùi về 4.1, dù còn vào từ 1.6c. 5.3 lùi về 5.1, dù còn vào từ 6.8 C. 6.3 H lùi về 1.1, dù lối vào thật là 5.1.
- **Đề xuất sửa:** ghi một luật chung: nút lùi về màn vừa rời. Riêng 5.6a trên máy trống lùi về 0.1 hoặc 6.10.

### U3-41 · Vừa · 1.6 và 4.3 nói khác nhau về cùng một buổi
- **Người và kịch bản:** P1. Hà xong buổi Toàn thân B ngày 25/11, xem 1.6 rồi mở lại ở 4.3.
- **Các bước:** 1.6 (khung buổi thường giữa tuần) → 4.2 → 4.3 A (chú thích ghi "như 1.6 B").
- **Thực tế:**
  - Số set: 1.6 ghi "52 phút · 6 bài · **17 set**"; 4.3 A ghi "6 bài · **15 set**" (3+3+3+2+2+2).
  - Lời khen ở 1.6: "Squat thêm 2 lần so với tuần trước!". Buổi Toàn thân B ngày 25/11 ở 4.3 A không có bài squat. Trái luật đã chốt "chỉ khen dữ liệu app ghi được".
  - 1.6 khung "Có kỷ lục mới (không phải lần đầu)": "Toàn thân B · Squat ôm tạ 12,5 kg × 12 · nặng hơn lần trước 2,5 kg". Cũng con số đó ở 4.3 B, 4.7 và 1.6c là **kỷ lục đầu tiên**, loại "nhiều lần nhất ở mức tạ này", trong buổi Toàn thân A ngày 9/10.
  - 1.6 khung "Đủ tuần thứ 4 liền": "Toàn thân B · 52 phút" vào thứ Sáu. 4.2 và 4.7: mốc 4 tuần rơi vào thứ Sáu 30/10, buổi Toàn thân A, 54 phút.
- **Phần khớp:** chuỗi 6 và 6 → 7; Chìa khoá tủ số 17 ở 2/3 rồi 3/3; buổi dừng giữa chừng 31 phút 3/6 bài; buổi phụ 35 phút; các dòng "tính gì" cùng luật với chip ở 4.2.
- **Đề xuất sửa:** 1.6 lấy số từ cùng bộ dữ liệu mẫu với 4.x (data4x), như các màn 4.x đang làm. Lời khen chỉ nhắc bài có trong buổi đó.

---

## Mức NHẸ

### U3-31 · Nhẹ · Cân nặng nhập ở onboarding (0.5) không thành điểm đầu ở 4.5
- **Thực tế:** 0.5 có ô cân nặng (bỏ trống được). 4.5 C ghi "Chưa có số nào", và dữ liệu mẫu có lần ghi đầu là 6/10, sau ngày tập đầu 5/10. Người đã nhập cân ở 0.5 sẽ thấy 4.5 trống, còn 5.2 hiện "Cân nặng 57,6 kg · lần cân gần nhất". 5.2 khi chưa có số nào hiện gì? Ngoài ra: ghi hai lần cùng ngày thì ghi đè hay thành hai điểm; không ghi bù được cho ngày cũ.
- **Đề xuất sửa:** số ở 0.5 là điểm đầu của 4.5 (ngày cài app). Một ngày một điểm, ghi lại là sửa. 5.2 khi trống ghi "Chưa ghi · chạm để ghi" và sang 4.5.

### U3-32 · Nhẹ · "N tuần chưa có kỷ lục" đếm cả tuần nghỉ có phép
- **Thực tế:** 4.4 D (plank): kỷ lục 30/10, đến 23/11 ghi "3 tuần chưa có kỷ lục… giữ thêm 2 buổi rồi đổi số set". Trong quãng đó có tuần ốm 2–8/11. 4.4 E cũng vậy ("4 tuần"). Người vừa ốm dậy bị coi là chững và bị đổi cách tập sớm hơn. Luật `CLAUDE.md`: "Chững từ 3 tuần".
- **Đề xuất sửa:** đếm theo số buổi có bài đó (ví dụ 6 buổi), hoặc bỏ tuần nghỉ và quãng vắng khỏi phép đếm.

### U3-33 · Nhẹ · 6.4 C: chú thích nói "một phần tư", màn ghi "một phần ba", số là −30%
- **Thực tế:** mô tả: "nhẹ khoảng một phần tư (khoảng giữa −20 đến −30%)". Thân màn: "Tuần đầu nhẹ khoảng một phần ba". Số: 10 → 7, 6 → 4, 25 → 17,5 (−30% đến −33%). Kế hoạch màn ghi 22–56 ngày là "1–2 tuần làm quen lại".
- **Đề xuất sửa:** chốt một con số trong file cấu hình, chữ và số theo đó.

### U3-34 · Nhẹ · Đổi bạn đồng hành: tên tự đặt bị thay bằng tên gợi ý; nhánh 4 và 6 chỉ có chữ "Khăn"
- **Thực tế:**
  - 5.5 F: "Tên mới Bình Chanh, sửa được". Người đã đổi tên thành "Khăn Mây" hay một tên riêng ("Bông") sẽ mất tên đó khi đổi loại. `CLAUDE.md`: "tên mới chỉ là gợi ý".
  - 4.x và 6.x viết cứng "Khăn giữ chuỗi cho", "Khăn tăng lên 17,5 kg", "Khăn hạ về 6 kg". Chỉ 5.1 F/G, 5.6a J, 1.6 có khung Bình, Găng. Cần ghi rõ mọi câu dùng tên hiện tại của bạn đồng hành (kể cả tên tự đặt), và 4.1 cần hình Bình, Găng.
  - Bài đăng cũ trong hội hiện bạn đồng hành cũ hay mới: chưa nói. Đổi lúc mất mạng: hội thấy muộn (6.9 chưa kê loại việc này).
- **Đề xuất sửa:** nếu tên hiện tại không phải tên mặc định của loại cũ thì giữ nguyên tên; tấm xác nhận có ô tên sửa ngay tại chỗ. Thêm một dòng luật về tên trong câu chữ.

### U3-35 · Nhẹ · Huy hiệu "Buổi thứ 50" đếm 20 hay 21 buổi
- **Thực tế:** 4.7 E: "Tập đủ 50 buổi tạ · 20/50". 4.2 A: "21 buổi tạ · 20 tính vào lời hứa". Chữ nói "buổi tạ" (21), số dùng buổi tính vào lời hứa (20). Buổi phụ cùng ngày, buổi trong tuần nghỉ có phép, buổi vượt lời hứa có tính vào mốc này không?
- **Đề xuất sửa:** chốt một cách đếm và sửa chữ cho khớp ("50 buổi tính vào lời hứa" hoặc đếm mọi buổi tạ).

### U3-36 · Nhẹ · 4.3 có nút "Lưu thay đổi" riêng, trái câu "chỉ 5.3 có nút Lưu riêng"
- **Thực tế:** `CLAUDE.md`: "Tấm trượt lưu ngay khi bấm xác nhận; chỉ 5.3 Sửa lịch tập có nút Lưu riêng." 4.3 E–K: tấm sửa set bấm "Xong" chưa lưu; phải bấm "Lưu thay đổi" của cả trang, có cả hỏi "Bỏ thay đổi?". Cách của 4.3 hợp lý (sửa nhiều set rồi lưu một lần), nhưng câu luật cần nói đúng phạm vi.
- **Đề xuất sửa:** sửa câu trong `CLAUDE.md` thành "trong nhánh 5, chỉ 5.3…; 4.3 Sửa buổi cũng có nút Lưu riêng".

### U3-37 · Nhẹ · File sao lưu chứa câu trả lời sức khoẻ và nhật ký đau, đi qua bộ nhớ tạm và "gửi cho chính mình" mà không có lời nhắc
- **Thực tế:** 5.6 A: file có "Câu trả lời sức khoẻ và nhật ký đau". 5.6 D/F khuyên "dán vào Ghi chú, hoặc gửi cho chính mình". 5.7 và 5.10 lại hứa "chỉ nằm trên máy của chủ". Bản chép là chữ thô, ai cầm máy hay nhận nhầm tin đều đọc được.
- **Đề xuất sửa:** một dòng ở 5.6: "File có cả phần sức khoẻ; chủ cất ở chỗ riêng." Hoặc cho bỏ phần sức khoẻ khỏi bản chép.

### U3-38 · Nhẹ · Các chỗ lệch chữ và số nhỏ
- 1.1 F ghi "6 tuần liền" vào ngày 28/11 sau 3/3 buổi; theo luật 4.1 phải là 7 (6.11 đã tự ghi chú "cần sửa").
- 6.3 G: tấm tóm tắt bước xong vẫn ghi "Nghỉ có phép · Đi xa · 14–20/12 … Còn 0 phép", trong khi tuần đó là "Tuần nghỉ" không phép và chuỗi tính lại.
- 6.8 A: chú thích nói khoảng số lần đổi theo mục tiêu, thân màn nói giữ nguyên (xem U3-23).
- 5.6a ghi trùng là "cùng ngày, cùng buổi"; `CLAUDE.md` ghi "cùng ngày, cùng bài" (xem U3-16).
- 5.1 F/G ghi "cùng dữ liệu" nhưng màu là Cam và Tím; dễ đọc nhầm thành đổi bạn đồng hành thì đổi màu. Thật ra 5.5 G giữ đúng Bạc hà. Nên thêm chú thích.
- 6.2 D "Bác sĩ dặn nghỉ thêm" sang 6.3: 6.3 không có khung vào từ 6.2 (lý do chọn sẵn Chấn thương).
- 4.2: thẻ buổi đi bộ (31/10) cũng mở 4.3, nhưng 4.3 không có khung cho buổi đi bộ (không có bài, không có set).
- 5.6a B, C: nút "Khôi phục" trong bản mẫu sang thẳng 1.1, bỏ qua khung kết quả F/G/H (nơi nhập lại mã hội).

---

## Kịch bản đã đi qua mà không thấy lỗi

- **Số liệu của Hà khớp nhau giữa các màn:** 4.1 A (6 tuần liền, 20 buổi tính, 2/3) = 4.2 A (21 buổi tạ, 20 tính, 1 đi bộ) = 5.1 A = 4.7 A (20/50, 6/12, 6/10) = 5.5 (chuỗi 6) = 5.6a B (21 buổi tạ, 1 đi bộ, 6 tuần). Buổi thứ 10 rơi đúng 26/10; 4 tuần liền đúng 30/10.
- **Tấm xoá buổi tính đúng chuỗi:** xoá 25/11 giữ chuỗi; xoá 9/10 thì 6 → 5; xoá 13/11 hoặc 11/11 thì 6 → 1. Buổi báo đau (không có mảnh) không ghi dòng mảnh.
- **Phép nghỉ theo dữ liệu mẫu:** bắt đầu 1, hết tuần đủ thứ 4 thành 2, dùng 1 ngày 2/11 còn 1, dùng nốt 30/11 còn 0, tuần đủ thứ 8 có lại 1 (6.3 G). Khớp luật "bắt đầu 1, cứ 4 tuần +1, tối đa 2".
- **Tuần nghỉ có phép ở 4.x:** 4.1 D giữ 7 tuần, 4.2 là thẻ trung tính, 6.4 D giữ chuỗi và giữ tạ.
- **Luật tính buổi ở 1.6 so với 4.x:** các loại buổi của 1.6 (thường, vượt lời hứa, rút gọn vùng đỏ, đi bộ, dừng giữa chừng, buổi thứ hai trong ngày) đều có chip tương ứng ở 4.2 và dòng "tính thế nào" ở 4.3, cùng luật. Chuỗi nhảy ngay ở buổi làm đủ tuần (6 → 7) khớp 4.1 và 6.11 A. Món đang gom (Chìa khoá tủ số 17, 2/3 ngày 25/11) khớp 4.3 và 5.3. Số liệu lệch thì xem U3-41.
- **Trạng thái trống:** 4.1 B, 4.2 D, 4.5 C/F, 4.7 B, 5.7 B đều có câu và việc làm tiếp. 4.4 C (một điểm) và 4.5 D (một điểm) nói rõ vì sao chưa có đường.
- **Sức nâng 1 lần:** 15 × (1 + 10/30) = 20; 12,5 × 10 ra 16,5; 7 × 11 ra 9,5. Đúng công thức, có chữ "ước tính".
- **Sau báo đau:** hạ một nấc, 2 buổi đủ lần không đau thì thử lại (4.4 E, 5.7 A/C, 6.2 E): khớp nhau và khớp `CLAUDE.md`.
- **Tấm trượt lưu ngay:** 5.2 (chọn là lưu), 5.5 (tên, màu, đổi bạn đồng hành), 5.8 (công tắc, thời gian nghỉ), 5.4a, 4.5 đều theo luật. 5.3 có nút Lưu riêng, khoá tới khi có thay đổi.
- **Đổi bạn đồng hành giữ màu:** 5.5 F/G giữ Bạc hà, 9 món mặc vừa, chuỗi, mảnh, huy hiệu giữ.
- **5.3:** số buổi và số phút đều áp dụng từ thứ Hai tuần sau; tuần này giữ lời hứa cũ kể cả khi giảm; người mới bấm lên 5 được gợi ý một lần; món đang gom giữ số mảnh cũ (đúng `CLAUDE.md`, nhưng xem U3-11).
- **Cân nặng chỉ sửa ở 4.5:** 5.2 chỉ hiện số và dẫn sang. 4.5 không màu tốt xấu, không quà.
- **Gợi ý kỹ thuật sau 6.8:** "chỉ nhắc ở set đầu mỗi bài"; chọn học thêm thì nhắc mọi set, tối đa 8 tuần.
- **6.11:** "Để sau" nhắc lại sau 3 ngày, không nhắc trong lúc tập, không lặp trong ngày; 6.15 đi trước 6.11.
- **6.12:** dở cùng ngày, dở hôm trước, 0 bài, đồng hồ nghỉ, bỏ buổi có xác nhận: luật tính khớp 1.4g. Buổi vắt qua tuần tính cho tuần bắt đầu.
- **6.16:** màu nền Android #FFF1CF khớp `CLAUDE.md`.
- **6.1, 6.2:** luôn có đường thoát ("Không có dấu hiệu nào, quay lại"), nút 115 không qua xác nhận, buổi dừng vì an toàn tính theo luật 1.4g, lần mở sau hỏi thăm một câu.
- **6.9:** mọi việc tập chạy trên máy; bài đăng và đập tay có nhãn chờ gửi, gửi lỗi có nút thử lại.
- **6.14:** lỗi ghi dữ liệu báo ngay, có đường chép dữ liệu ra trước khi khôi phục.
- **5.4, 5.4a:** phòng duy nhất không xoá được; xoá phòng "Lần trước" nói rõ phòng nào thay; có Hoàn tác; lịch sử giữ.
- **5.6a:** file hỏng, dán nhầm, máy trống không hỏi gộp hay thay, thay toàn bộ có xác nhận với nút an toàn là chính.

## Câu hỏi còn mở

1. Tuần của app bắt đầu thứ Hai 00:00 theo giờ máy lúc nào (lúc ghi buổi, hay lúc xem)? (U3-19)
2. Chuỗi hội và thử thách tuần chốt lúc nào, và có tính lại khi dữ liệu về muộn không? (U3-20)
3. Mỗi loại dữ liệu nằm ở đâu: máy, file, Google, hội? Cần một bảng duy nhất. Đặc biệt: chuỗi, phép, huy hiệu, tủ đồ, mảnh đang gom. (U3-02)
4. Cả hội cùng nghỉ (có phép hoặc không) thì chuỗi hội tăng, đứng yên hay đứt? (U3-03)
5. Người lập hội có gỡ được thành viên không? Thành viên không mở app nhiều tuần thì sao? (U3-01, U3-12)
6. Bộ đếm "cứ 4 tuần đủ buổi" có về 0 khi lỡ tuần, và có chạy tiếp khi đang giữ 2 phép không? (U3-15)
7. Trong 4 tuần học kỹ thuật, tạ tăng theo luật gì, khác gì sau đó? Mục tiêu Sức mạnh có tập 5–8 lần ngay từ tuần đầu không? (U3-23, cần D16)
8. Món "Tái xuất" (kế hoạch màn 6.4) có còn không, hay bỏ hẳn? 6.4 đang để trống chờ quyết.
9. Mảnh bị giới hạn N mảnh mỗi tuần (1.6: "Tuần này đủ mảnh rồi") và 1 mảnh mỗi ngày. Tuần có buổi dừng giữa chừng chỉ được N−1 mảnh, nên không ra món tuần đó (dữ liệu mẫu có 3 tuần như vậy). Đây có phải ý đồ không, khi luật gốc nói "tối đa 1 món/tuần" và người tập đều "rơi đúng tuần 7"?
10. Huy hiệu và quà mốc có bao giờ bị thu hồi không (xoá buổi, khôi phục, gộp)? (U3-27)
11. File sao lưu có chứa buổi đã xoá mềm, buổi nháp đang dở, tuần nghỉ đã khai, và thay đổi lịch đang chờ áp dụng không?
12. 6.6 (nghỉ dài), 4.6 (tổng kết tuần), 5.9 (thông báo) để v1.1: bản đầu cần ít nhất một khung thay thế cho 6.6. (U3-12)
13. Màn 1.4 đã có trạng thái "nhắc động tác chỉ ở set đầu" sau 6.8 chưa? Ngoài phạm vi U3, cần người soát nhánh 1 xác nhận.
14. Các nhận định về hành vi iOS (xoá dấu cài đặt, tín hiệu của bảng chia sẻ) là suy luận, chưa thử trên máy thật; cần kiểm ở B0.
