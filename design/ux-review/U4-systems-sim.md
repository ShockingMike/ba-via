# U4 — Mô phỏng hệ thống theo thời gian (2026-12-06)

Phạm vi: không đi từng màn mà cho thời gian chạy. Năm người trong một hội, mỗi người một lời hứa và một kiểu sống lộn xộn, chạy 12 tuần theo từng ngày, rồi chạy lướt tới tuần 30.

## Cách làm

- **Luật dùng để mô phỏng** chỉ lấy từ bốn tài liệu: `CLAUDE.md`, `design/06-avatar-wardrobe.md`, `design/11-wardrobe-catalog.md`, `design/08-screen-plan.md`. Khi hai tài liệu đá nhau, thứ tự ưu tiên là CLAUDE.md > 11 > 08 > 06, và mỗi lần phải chọn đều được ghi thành một lỗi.
- **Prototype** (`design/ux-review/text/*.txt`) chỉ dùng để so, không dùng làm luật. Chỗ nào bốn tài liệu im lặng mà prototype tự đặt luật thì ghi rõ "prototype tự đặt".
- Mô phỏng chạy bằng script theo ngày (không tính tay). Mỗi chỗ luật không nói rõ là một công tắc trong script; mỗi công tắc phải bật là một lỗi hoặc một câu hỏi mở. Bảng đầy đủ ở Phụ lục.
- Chưa mở ảnh trong `shots/`: mọi con số trích dưới đây đọc từ chữ của prototype.

## Năm người

| Người | Lời hứa | Kiểu sống | Cạnh muốn thử |
|---|---|---|---|
| **An** | 6 | Tuần nào cũng đủ. Tuần 4 tập cả 7 ngày, tuần 6 có một ngày hai buổi, tuần 9 dừng một buổi vì đau rồi tập bù Chủ nhật | Tập quá sức, hết món, huy hiệu số buổi |
| **Bảo** | 3 | Hụt tuần 2 (2/3), tuần 4 (0 buổi, không mở app), tuần 9 (1 buổi + 2 đi bộ) | Mảnh dồn sang tuần sau, phép không ai dùng, chạm mốc lần hai |
| **Chi** | 1 | Tập Thứ Bảy. Ốm tuần 5 và 6 (dùng 2 phép), chấn thương tuần 9 khi hết phép | Phép nghỉ, hết phép, lời hứa 1 buổi |
| **Dũng** | 2 | Người mới, vào hội **Thứ Năm tuần 3**. Tuần 9 có buổi bắt đầu 23:30 Chủ nhật | Vào giữa tuần, buổi vắt qua tuần |
| **Em** | 4 → 2 | Hay đi bộ thay buổi tạ, tuần 2 chỉ đi bộ. Thứ Hai tuần 5 hạ lời hứa (muốn 1, app chỉ cho tới 2) | Đi bộ, đổi lời hứa giữa tuần |

## Kết quả 12 tuần (tóm tắt)

| Người | Buổi tính | Tuần đạt | Chuỗi cuối / dài nhất | Món thường + bản màu | Mốc | Phép cuối (đã mất) |
|---|---|---|---|---|---|---|
| An | 74 | 12/12 | 12 / 12 | 6 + 5 | 4, 12 | 2 (mất 2) |
| Bảo | 30 | 9/12 | 3 / 4 | 6 + 3 | 4 | 2 (mất 1) |
| Chi | 9 | 9/12 | 3 / 6 | 6 + 2 | 4 | 1 |
| Dũng | 19 | 9/10 | 9 / 9 | 6 + 3 | 4 | 2 (mất 1) |
| Em | 21 | 6/12 | 2 / 2 | 6 + 2 | — | 2 |

Hội: thử thách tuần đạt **10/12 tuần**, chuỗi của hội **chưa bao giờ quá 2 tuần**.

Điều chạy đúng như thiết kế: người hứa 1 buổi và người hứa 6 buổi nhận món nhanh như nhau; tuần hụt không làm mất mảnh; đi bộ không lọt vào bộ đếm nào.

## Đếm lỗi

| Mức | Số lỗi |
|---|---|
| chặn | 2 |
| nặng | 7 |
| vừa | 12 |
| nhẹ | 5 |
| **Cộng** | **26** |

---

## Lỗi mức chặn

### U4-01 · chặn · Đổi lời hứa giữa tuần cho ra 2–3 món trong một tuần
- **Người và kịch bản:** Em, hứa 4, đang gom Dép 2/4. Thứ Hai tuần 5 vào 5.3 hạ xuống 2 rồi tập đủ 4 buổi tuần đó.
- **Các bước:** 5.1 → 5.3 C (giảm, Lưu) → 4 buổi tạ trong tuần → 1.6 → 1.6a → 1.6b → … → 1.6a lần hai.
- **Mong đợi:** `CLAUDE.md` dòng 36: "tối đa 1 món/tuần". 5.3 cũng ghi ở thẻ Giữ nguyên: "Tối đa 1 món mỗi tuần".
- **Thực tế:** ba luật đã chốt ghép lại thì vỡ trần:
  1. "số mới áp dụng từ món sau" (`CLAUDE.md` dòng 50; 5.3: "Từ món sau: mỗi món N mảnh");
  2. "tuần này giữ lời hứa cũ" (5.3: "tuần này vẫn 4 buổi"), nên tuần 5 Em vẫn được 4 mảnh;
  3. món đang gom giữ số mảnh cũ.
  
  Thứ Ba Em đủ Dép (2/4 + 2). Món kế bắt đầu sau khi đã lưu số mới nên chỉ cần 2 mảnh; Thứ Năm và Thứ Bảy đủ luôn Mũ. **Hai món trong một tuần** (Phụ lục, Em tuần 5).
- **Lách được:** người hứa 6 cứ Thứ Hai lưu "2", Chủ nhật tuần sau lưu lại "6". Tuần có lời hứa 6 mà món chỉ cần 2 mảnh cho 3 món; tuần lời hứa 2 cho 1 món. Đã chạy thử bằng script 10 tuần: người lách tập 40 buổi nhận **18 món** (các tuần lẻ 3 món), người hứa 6 tập thật thà 60 buổi nhận 10 món.
- **Tài liệu đá nhau:** 06 mục 3.1 điểm 3, 08 mục 0.7 ("1/N món mỗi buổi… Đổi N sau này không lách được trần") và 08 mục 6.1 phần T1 ("mảnh lưu theo phần của một món") đều lưu tiến độ theo **phần của một món**, nên không thể vỡ trần. `CLAUDE.md` dòng 50 đổi sang đếm mảnh theo món nhưng không thêm chốt chặn.
- **Đề xuất sửa:** số mảnh của món mới lấy theo **lời hứa đang có hiệu lực trong tuần món đó bắt đầu**, không theo số vừa lưu. Thêm một chốt cứng trong bộ máy: mỗi tuần tối đa một lần "thanh đầy". Sửa câu ở 5.3 thành "Từ tuần sau: mỗi món N mảnh".

### U4-02 · chặn · Gom hết bản màu thì không còn gì để gom, 1.6b kẹt
- **Người và kịch bản:** An (và mọi người tập đều). 6 món thường xong ở tuần 6, 18 bản màu (6 món × 3 màu, theo 3.2 F "Bản màu · có 2/4") xong ở **tuần 24–25**. Dũng, Bảo, Chi, Em tới điểm này ở tuần 27–29.
- **Các bước:** tuần 25, 1.6 (mảnh cuối) → 1.6a (bản màu thứ 18) → 1.6b.
- **Mong đợi:** 1.6a luôn dẫn sang 1.6b để chọn món kế. Mỗi buổi tính có 1 mảnh.
- **Thực tế:** 1.6b chỉ có ba trạng thái: còn từ 3 món, còn ít hơn 3, bày bản màu. Không có trạng thái "hộp trống". Nút "Gom món này" chỉ sáng khi đã chọn một ô, nên màn không có đường đi tiếp. Sau đó mỗi buổi vẫn sinh 1 mảnh mà không có món nào nhận; thẻ mảnh ở 1.6, thẻ "Đang gom" ở 3.1 và dòng "1 mảnh mới" ở 1.1 đều không có trạng thái này. Không tài liệu nào trong bốn tài liệu nói chuyện gì xảy ra khi hết bản màu. (Số bản màu: 06 mục 5.2 ghi "mỗi món có 3 bản màu" cho danh mục cũ, 3.2 vẽ đúng 3; danh mục 11 không nhắc lại.)
- **Cùng lúc đó mọi thứ khác cũng hết:** mốc cuối là 26 tuần (4.1 không có trạng thái "Mốc tiếp theo" sau 26, trong khi 2.5 đã vẽ Minh 27 tuần liền); băng tay hội đã nhận từ lần thắng đầu (xem U4-17). Từ tuần 27 người tập đều nhất không còn phần thưởng nào.
- **Đề xuất sửa:** thêm trạng thái "hết món" cho 1.6, 1.6a → 1.1 (bỏ 1.6b), 3.1 và 4.1. CẦN NGƯỜI DÙNG QUYẾT mảnh thừa đi đâu: (a) để dành cho đợt món sau (hợp với luật "tiến độ không mất"), có trần; (b) ngừng phát mảnh, chỉ còn lời khen. Ghi số bản màu mỗi món (3) vào tài liệu 11.

---

## Lỗi mức nặng

### U4-03 · nặng · Dừng buổi vì đau thì mất mảnh, khai mệt trước thì được mảnh
- **Người và kịch bản:** An tuần 9: Thứ Tư đau gối, báo đau ở 1.4b rồi dừng sau 3 bài. Chi tuần 10: vừa hết chấn thương, tập thử 1 bài rồi dừng.
- **Các bước:** 1.4 → 1.4b → 1.4g → 1.5 → 1.6 H ("Tính 1 buổi · không có mảnh").
- **Mong đợi:** 06 mục 4 luật 5: "Tuần deload và buổi vùng vàng / đỏ cho mảnh như buổi thường", để không ai "giấu mệt để được tính". 06 mục 3.1 điểm 1: buổi có 1 bài đủ set là buổi đạt, có mảnh.
- **Thực tế:** `CLAUDE.md` dòng 35 chốt buổi dừng giữa chừng không có mảnh. Buổi rút gọn 3 bài do khai "rất mệt" lúc check-in thì có mảnh (1.6 E, 4.3 "Rút gọn 3 bài · 1 mảnh"); buổi 3 bài do báo đau giữa chừng thì không (4.3: "đau gối ở bài bước lùi, dừng sau 3/6 bài, tính 1 buổi · không có mảnh"). Cùng khối lượng tập, người nghe cơ thể bị thiệt.
- **Hậu quả trong mô phỏng:**
  - An đủ lời hứa cả 12 tuần nhưng từ tuần 9 **mãi chậm một mảnh**: món về Thứ Hai tuần sau chứ không về trong tuần.
  - Chi tuần 10: tuần đạt, chuỗi lên, **0 mảnh**.
  - Dữ liệu mẫu của chính prototype: Hà đủ 6 tuần nhưng mới có 5 món thường, vì ba buổi dừng giữa chừng (4.2: 23/10, 11/11 "Báo đau", 16/11). Câu "ai đạt mục tiêu thì cứ 1 tuần được 1 món" (06 mục 3.1) không còn đúng.
- **Lách theo cách hại sức khoẻ:** cố tập hết bài khi đang đau để khỏi mất mảnh. Hoặc lách vô hại: hôm nào cũng chọn 30 phút ở 1.2 để buổi chỉ có 3–4 bài.
- **Đề xuất sửa:** CẦN NGƯỜI DÙNG QUYẾT (luật do người dùng chốt 2026-11-26). Phương án nhẹ nhất: buổi dừng **sau khi báo đau ở 1.4b hoặc qua 6.1** vẫn có mảnh; chỉ buổi tự bỏ dở mới không có. Phương án rộng hơn: xong từ nửa số bài là có mảnh.

### U4-04 · nặng · Cứu chuỗi của hội bằng cách xin nghỉ vào tối Chủ nhật, nghỉ không phép, hoặc rời hội
- **Người và kịch bản:** Bảo tuần 9, tối Chủ nhật mới có 1/3 buổi; cả hội đang chờ anh để giữ chuỗi. Chi tuần 9 hết phép, xin "Tuần nghỉ".
- **Các bước:** 1.1 → 6.3 A → chọn "Tuần này" → 6.3 D → Nghỉ tuần này. Hoặc 6.3 G → "Vẫn nghỉ, không chờ phép". Hoặc 2.7 → Rời hội, Thứ Hai vào lại bằng mã.
- **Mong đợi:** D12 (`CLAUDE.md` dòng 45): chuỗi của hội chỉ đạt khi **tất cả** đạt; chỉ "người nghỉ **có phép**" được loại khỏi chuỗi và mục tiêu.
- **Thực tế:**
  1. 6.3 cho xin nghỉ "Tuần này" vào bất kỳ ngày nào, kể cả sau khi đã hụt ("2 buổi đã tập… chỉ không tính vào lời hứa tuần"). Một phép biến tuần hụt thành tuần không tính, cho cả cá nhân lẫn hội.
  2. Prototype tự đặt: nghỉ **không phép** cũng được loại khỏi hội (6.3 G: "Thấy nhãn Nghỉ… Không tính chủ vào mục tiêu và chuỗi của hội"). Tuần đã hụt thì chuỗi cá nhân đằng nào cũng về 0, nên bấm "Tuần nghỉ" không tốn gì với bất kỳ ai sắp hụt (Bảo tuần 9, Em tuần 7 và 10), chứ không riêng người đang có chuỗi 0. Chuỗi của hội vì thế luôn cứu được miễn phí.
  3. Mục tiêu thử thách cũng tụt theo. Ví dụ theo số của 2.1: hội đang 13/16, Đức 0/3 xin nghỉ tối Chủ nhật thì mục tiêu thành ⌈0,8 × 16⌉ = 13 và thử thách thành công.
  4. Rời hội rồi vào lại không có luật nào chặn.
  5. Các màn 2.1 G, 2.3 C, 2.5 C, 2.3a F chỉ vẽ nhãn "Nghỉ có phép"; nhãn "Nghỉ" (không phép) mà `CLAUDE.md` dòng 50 nhắc tới không có ở màn hội nào.
- **Mặt hại:** bảng 2.1 nêu tên người đang kéo cả hội ("Chưa tập · 0/3" ngay trên câu "Cả hội đạt tuần khi ai cũng đủ lời hứa"). Người đó chịu sức ép tiêu phép, hoặc tập cho có một bài (buổi 1 bài vẫn tính).
- **Đề xuất sửa:** CẦN NGƯỜI DÙNG QUYẾT ba điểm.
  1. Hạn xin nghỉ cho "tuần này": đề xuất chỉ nhận khi tuần chưa hụt chắc (số ngày còn lại ≥ số buổi còn thiếu), hoặc chấp nhận hẳn đây là "phép cứu chuỗi" và nói rõ.
  2. Nghỉ không phép: vẫn tính vào chuỗi và mục tiêu của hội (đúng chữ D12).
  3. Người rời hội giữa tuần vẫn được tính cho tuần đó; vào lại thì từ tuần sau.

### U4-05 · nặng · Xin nghỉ rồi huỷ nghỉ: bảo hiểm miễn phí, hoặc ép dồn buổi sau khi ốm
- **Người và kịch bản:** (a) Người khôn: Thứ Hai nào cũng xin nghỉ có phép, vẫn tập bình thường, Chủ nhật đủ buổi thì huỷ. (b) Chi ốm từ Thứ Hai, Thứ Năm khoẻ lại.
- **Các bước:** 6.3 F (nghỉ tuần này) → tập (1.1 X có nút "Tập thêm hôm nay") → 6.3 H → Huỷ nghỉ.
- **Mong đợi:** phép là thứ dùng khi phải nghỉ; tuần nghỉ "đóng băng mọi bộ đếm" (06 mục 4 luật 4).
- **Thực tế:** 08 mục 6.3 có nêu trạng thái "Huỷ nghỉ vì khoẻ lại" nhưng không tài liệu nào ghi luật của nó. Prototype tự đặt (6.3 H): "đủ 3 buổi từ nay tới Chủ nhật thì chuỗi lên 8 tuần, chưa đủ thì chuỗi tính lại từ đầu. Phép được trả lại."
  - Nếu buổi đã tập trong lúc nghỉ được tính lại khi huỷ: kịch bản (a) là bảo hiểm không mất gì. Phép không bao giờ bị tiêu trừ tuần thật sự hụt.
  - Nếu không được tính lại (đúng chữ "từ nay"): kịch bản (b) buộc người vừa hết sốt tập 3 buổi trong Thứ Năm–Chủ nhật, nếu không thì mất chuỗi. Giữ tuần nghỉ thì các buổi nhẹ của Chi không có mảnh ("tuần nghỉ không có mảnh"). Đường nào cũng phạt người khoẻ lại sớm.
  - Xin nghỉ cho tuần **đã đạt** (người hứa ít đạt ngay Thứ Hai rồi ốm): chuỗi vừa nhảy có lùi lại không, món vừa nhận có giữ không? Không có luật.
  - Mảnh của các buổi trong tuần nghỉ có được trả khi huỷ không? Không có luật.
  - 1.6 không có trạng thái cho buổi tập trong tuần nghỉ (xem U4-19).
- **Đề xuất sửa:** CẦN NGƯỜI DÙNG QUYẾT. Đề xuất: tuần nghỉ có phép vẫn **phát mảnh** cho buổi tập (chỉ lời hứa và chuỗi đứng yên), và nếu trong tuần nghỉ chủ tập đủ N buổi thì tuần tự thành tuần đạt, phép tự trả. Khi đó không cần nút huỷ, không có gì để lách, không ai bị ép dồn buổi.

### U4-06 · nặng · Người vào giữa tuần: ba chỗ không có luật, và làm đứt chuỗi của hội ngay tuần đầu
- **Người và kịch bản:** Dũng xong onboarding và vào hội Thứ Năm tuần 3, hứa 2, tập được 1 buổi Thứ Bảy.
- **Các bước:** 0.7 → … → 0.14b → 0.15 → 1.1 W ("Tuần đầu · 0/2") → 2.1.
- **Mong đợi:** `CLAUDE.md` dòng 45 chỉ nói: "Người vào giữa tuần không đổi mục tiêu tuần đó". 2.5 B: "Chuỗi bắt đầu từ tuần này".
- **Thực tế, ba câu không có luật:**
  1. **Tuần đầu không trọn có cần đủ N không?** Mọi dữ liệu mẫu đều bắt đầu Thứ Hai (5/10). Người vào Thứ Bảy hứa 3 thì không thể đủ (mỗi ngày tính 1 buổi), tuần đầu chắc chắn "hụt".
  2. **Buổi của người mới có tính vào thử thách tuần đó không?** Mục tiêu không tính lời hứa của họ; nếu buổi của họ vẫn được cộng thì mời thêm người giữa tuần là cách bơm số (tuần 3: 14 buổi nếu tính Dũng, 13 nếu không).
  3. **Người mới có phải đủ lời hứa thì hội mới đạt tuần không?** Nếu có, Dũng 1/2 là đủ làm hội hụt tuần 3 dù anh mới có 4 ngày. (Trong bảng, tuần 3 hội đằng nào cũng hụt vì Em 3/4; nhưng giả sử Em đủ thì Dũng là người duy nhất làm đứt.) Lời chào đầu tiên của hội dành cho người mới thành "bạn làm đứt chuỗi".
- **Đề xuất sửa:** tuần vào hội (và tuần đầu dùng app nếu không bắt đầu Thứ Hai) là **tuần làm quen**: không tính vào chuỗi cá nhân lẫn chuỗi hội, không tính vào mục tiêu, buổi tập vẫn góp vào thanh thử thách và vẫn có mảnh. 1.1 W và 2.5 B nói đúng điều đó ("Chuỗi bắt đầu từ Thứ Hai").

### U4-07 · nặng · Lịch sử bị sửa sau khi phần thưởng đã phát: tính lại hay giữ nguyên?
- **Người và kịch bản:** Bảo xoá một buổi cũ ở 4.3; hoặc khôi phục và gộp dữ liệu ở 5.6a; hoặc xin nghỉ muộn làm các buổi đã tính thành không tính.
- **Các bước:** 4.2 → 4.3 → Xoá buổi (tấm xác nhận) → 4.2 E (Hoàn tác).
- **Mong đợi:** `CLAUDE.md` dòng 48: "chuỗi tuần ngắn lại, món đã ghép giữ nguyên, chỉ bớt mảnh". Dòng 50: khôi phục thì "chuỗi tuần tính lại từ lịch sử đã gộp".
- **Thực tế:** chuỗi cá nhân tính lại từ lịch sử (4.3: "Chuỗi tuần: 6 → 1 tuần liền"), nhưng không có luật cho những thứ đã phát theo chuỗi cũ:
  1. **Chuỗi và thử thách của hội.** Một người xoá buổi của tuần đã qua thì tuần đó của cả hội có thành hụt không? Nếu tính lại, một cú bấm của một người làm đứt chuỗi của mọi người; băng tay đã phát thì sao?
  2. **Phép** đã cộng nhờ tuần đạt thứ 4, nay chỉ còn 3 tuần đạt; phép đó có khi đã dùng.
  3. **Mốc.** Chuỗi về 1 thì "Mốc tiếp theo" lại là 4 tuần trong khi Kính bơi đã có (xem U4-13). Huy hiệu "Buổi thứ 10" đã phát mà số buổi tính tụt xuống 9.
  4. **Mảnh khi thanh đang 0/N.** Tấm xác nhận luôn ghi "Chìa khoá… về 1/3". Nếu thanh đang 0 (vừa nhận món) thì trừ vào đâu?
  5. **Lách:** tuần có một buổi dừng giữa chừng rồi một buổi vượt lời hứa (An tuần 9). Xoá buổi dừng giữa chừng thì buổi vượt thành buổi thứ 6, có được mảnh bù không?
- **Đề xuất sửa:** tách hai lớp. **Lịch sử** (buổi, chuỗi cá nhân hiện tại, số buổi) luôn tính lại. **Sổ thưởng** (món, mốc, huy hiệu, phép đã cộng, kết quả tuần của hội, băng tay) chỉ ghi thêm, không bao giờ thu hồi và không phát lần hai. Kết quả tuần của hội chốt lúc hết Chủ nhật và không đổi nữa. Xoá buổi chỉ bớt mảnh của món đang gom, tối thiểu về 0.

### U4-08 · nặng · Buổi vượt lời hứa có tính cho hội không? Tính thì khuyến khích tập quá sức
- **Người và kịch bản:** An hứa 6. Tuần 9 An đã dừng một buổi vì đau, Chủ nhật tập buổi thứ 7. Cùng tuần Chi nghỉ không phép.
- **Các bước:** 1.1 F ("Tập thêm hôm nay") → 1.6 D ("Tính 1 buổi · không thêm mảnh") → 2.1 / 2.3.
- **Mong đợi:** 06 mục 4 luật 2: "Buổi vượt N không cho gì"; luật 13: bảng nhóm không thành "cuộc đua khối lượng".
- **Thực tế:** không tài liệu nào nói buổi vượt có góp vào thanh thử thách và vào phần trăm xếp hạng hay không. 1.6 D ghi "Tính 1 buổi". Không khung nào của 2.1 hay 2.3 có người vượt lời hứa (không có "7/6 buổi" hay "117%").
  - Tuần 9 trong mô phỏng: mục tiêu 12 (nếu nghỉ không phép vẫn tính), hội góp 12 nếu tính buổi thứ 7 của An và 11 nếu không. **Buổi thứ 7 của một người vừa báo đau quyết định cả hội thắng hay thua.**
  - Lời hứa của An là 6/14 tổng lời hứa. An nghỉ một tuần là hội không thể thắng (4 người còn lại góp tối đa 8 < 12), trong khi Chi (hứa 1) gần như không ảnh hưởng thử thách.
  - Nếu phần trăm không có trần, người đứng đầu bảng là người tập vượt nhiều nhất.
- **Đề xuất sửa:** mỗi người góp tối đa bằng lời hứa của mình; phần trăm tối đa 100%, ai đủ thì đồng hạng (2.1 H đã có kiểu đồng hạng). Ghi một dòng vào `CLAUDE.md`. Thêm một khung 2.1 có người đã đủ và tập thêm.

### U4-09 · nặng · Không tạo được lời hứa 1 buổi/tuần; người tập 1 buổi bị kẹt ở "hụt" mãi mãi
- **Người và kịch bản:** Chi chỉ tập được Thứ Bảy. Em muốn hạ xuống 1.
- **Các bước:** 0.7 (nút trừ) hoặc 5.3 (nút trừ).
- **Mong đợi:** BRIEF nêu "người tập 1 buổi/tuần" là một kiểu người phải soát. `research/01-programming.md` dòng 479 cũng nói tuần chỉ tập 1 buổi vẫn giữ được khối cơ.
- **Thực tế:** 08 mục 0.7 ghi "Số buổi/tuần: 2–6" và 0.7, 5.3 khoá đúng như vậy (`Math.max(2,Math.min(6,v))`, nút trừ tắt khi n ≤ 2). `CLAUDE.md` không chốt mức tối thiểu, và chưa tài liệu nào xét hậu quả của nó với người chỉ tập được 1 buổi:
  - Chi buộc chọn 2 mà tập 1: **không bao giờ đạt tuần**, chuỗi luôn 0, không bao giờ có Kính bơi, không tích được phép, và hội có Chi thì **chuỗi của hội luôn bằng 0**. Cách duy nhất để không kéo hội là tuần nào cũng bấm "Tuần nghỉ" (U4-04).
  - Em tuần 5 muốn 1, chỉ hạ được tới 2, rồi vẫn hụt tuần 7 và 10.
  - Bảng ở Phụ lục chạy Chi với lời hứa 1 như đề bài yêu cầu, tức là một trạng thái app hiện không tạo ra được.
- **Lưu ý nếu cho phép 1:** mỗi buổi là một món (thanh 0/1), "mảnh" mất nghĩa; một buổi 1 bài mỗi tuần là đủ giữ mọi thứ.
- **Đề xuất sửa:** CẦN NGƯỜI DÙNG QUYẾT. (a) Cho phép 1 buổi (cần khung tuần 1 buổi ở research/01). (b) Giữ tối thiểu 2, ghi vào `CLAUDE.md`, và thêm lời giải thích ở 0.7 khi bấm trừ ở mức 2.

---

## Lỗi mức vừa

### U4-10 · vừa · Thử thách 80% và chuỗi hội 100% kể hai chuyện ngược nhau
- **Người và kịch bản:** cả hội, 12 tuần.
- **Các bước:** 2.3a ("Cả hội bật được quạt rồi!") Thứ Bảy → 2.1 Thứ Hai.
- **Mong đợi:** hai con số của hội cùng cho thấy hội đang tốt hay chưa.
- **Thực tế:** thử thách đạt 10/12 tuần; chuỗi hội là 0 ở 7/12 tuần, cao nhất 2. Hai tuần có chuỗi đầu tiên (5 và 6) là hai tuần Chi nghỉ ốm. Tuần 1 hội thắng thử thách (12/12) và cùng tuần đó hụt chuỗi vì Em 2/4. Prototype cũng vậy: 2.3 D thắng 16/16 sáng Thứ Bảy trong khi Lan mới 3/4 và Đức 1/3. Thắng thử thách không cần hai người này, còn chuỗi hội thì cần cả hai tập nốt trong hai ngày cuối tuần.
- **Vì sao đáng lo:** với hội thật 5–6 người, chuỗi hội gần như luôn 0–2, và luôn có một cái tên cụ thể là lý do. Chuỗi hội cũng không có mốc hay phần thưởng nào ở bản đầu (món "Streak nhóm 4 tuần" của 06 mục 3.2 đã bỏ; 08 mục 2.10 "mỗi mốc của tổ mở một mảnh chuyện" để về sau).
- **Đề xuất sửa:** CẦN NGƯỜI DÙNG QUYẾT (D12 đã chốt "tất cả"). Phương án: chuỗi hội đi theo **thử thách** (tuần đạt = hội góp đủ mục tiêu), một con số, một câu chuyện. Hoặc giữ "tất cả" nhưng không nêu tên người thiếu trên 2.1.

### U4-11 · vừa · Phép nghỉ phải tự xin, từng tuần một, không ai báo là mình có phép
- **Người và kịch bản:** Bảo tuần 4 bận, không mở app, có 1 phép. Tuần 9 hụt, có 2 phép. Chi ốm hai tuần liền.
- **Các bước:** (không có bước nào: đó là vấn đề) hoặc 1.2 → 6.3 F mỗi Thứ Hai.
- **Mong đợi:** phép "giữ chuỗi tuần khi chủ phải nghỉ" (6.3).
- **Thực tế:**
  - Phép chỉ có tác dụng nếu chủ mở app **trong tuần đó** và đi hết 6.3. Người ốm nặng hay đi xa không mạng thì mất chuỗi dù có phép. Bảo mất chuỗi 4 tuần ở tuần 9 trong khi đang giữ 2 phép.
  - 6.3 chỉ có "Tuần này" và "Tuần sau". Ốm hai tuần thì tuần sau phải vào xin lần nữa.
  - Không màn nào tự báo "chủ vừa có thêm 1 phép" (tìm trong toàn bộ `text/`: không có). Số phép chỉ nằm ở một dòng phụ của 5.1. Nút "Nhắc chủ khi có phép" ở 6.3 G chỉ giúp người đã tự vào xin nghỉ lúc hết phép.
  - Phép thừa mất lặng lẽ khi đã đủ 2: An mất 2 phép trong 12 tuần, 6 phép sau 28 tuần.
- **Đề xuất sửa:** CẦN NGƯỜI DÙNG QUYẾT: tuần kết thúc với 0 buổi mà còn phép thì **tự dùng phép** (kiểu đóng băng chuỗi), báo ở 6.4 khi quay lại. Thêm một dòng ở 1.6 khi được cộng phép. Cho chọn 2 tuần liền ở 6.3 khi có 2 phép.

### U4-12 · vừa · Cách tích phép và lúc chuỗi "tính lại" chưa đủ rõ để code
- **Người và kịch bản:** Bảo (tuần đạt không liền nhau), An (luôn đủ 2 phép), Chi (hết phép).
- **Các bước:** 1.6 (buổi làm đủ tuần đạt thứ 4, thứ 8…) → 5.1 (xem số phép) → 6.3 A hoặc 6.3 G.
- **Mong đợi:** `CLAUDE.md` dòng 50: "bắt đầu 1 phép, cứ 4 tuần đủ buổi thêm 1, giữ tối đa 2; hết phép vẫn nghỉ được nhưng chuỗi tuần tính lại". Câu này phải đủ để hai người code ra cùng một con số.
- **Thực tế, bốn chỗ hở:**
  1. "Cứ 4 tuần đủ buổi thêm 1": 4 tuần **cộng dồn** hay **liền nhau**? Cộng dồn thì Bảo có phép thứ hai ở tuần 6; liền nhau thì tới tuần 8. Dữ liệu của Hà hợp với cả hai.
  2. Khi đã đủ 2 phép, bộ đếm 4 tuần chạy tiếp (phép mất) hay dừng chờ? Sau khi dùng 1 phép, phải chờ bao lâu?
  3. Hết phép mà nghỉ: `CLAUDE.md` dòng 50 ghi chuỗi "tính lại", 08 mục 6.3 (dòng 1166 trở đi) ghi "streak dừng lại". Hai nghĩa khác nhau.
  4. Chuỗi về 0 **lúc nào**: lúc bấm "Vẫn nghỉ", lúc tuần nghỉ bắt đầu, hay lúc nó kết thúc? Nếu trong "Tuần nghỉ" không phép mà chủ vẫn tập đủ N thì sao?
- **Đề xuất sửa:** ghi vào `CLAUDE.md`: cộng dồn; đủ 2 phép thì bộ đếm dừng và chạy lại khi còn dưới 2; tuần nghỉ không phép là một tuần thường (đủ buổi thì vẫn đạt, không đủ thì chuỗi về 0 khi hết Chủ nhật). Sửa chữ ở 08.

### U4-13 · vừa · Chạm lại mốc 4 tuần sau khi đứt chuỗi: không có luật
- **Người và kịch bản:** Bảo có Kính bơi ở tuần 8, đứt chuỗi tuần 9, tuần 13 lại đủ 4 tuần liền. Chi cũng vậy ở tuần 13.
- **Các bước:** 1.6 P ("3 → 4, Xem mốc") → 1.6c A → "Nhận quà" → 1.6a R.
- **Mong đợi:** tài liệu 11 mục 2: "Nhận ngay khi chạm mốc". Kính bơi chỉ có một chiếc.
- **Thực tế:** 4.1 C (vừa lỡ tuần, đã có huy hiệu 4 tuần) vẫn ghi "Mốc tiếp theo · 4 tuần liền". Lần hai chạm 4: 1.6c có ăn mừng lại không, nút "Nhận quà" dẫn tới món đã có, 4.7 đã có huy hiệu. Không tài liệu nào nói.
- **Đề xuất sửa:** mỗi mốc chỉ phát một lần trong đời. "Mốc tiếp theo" luôn là mốc **chưa có** gần nhất (với Bảo là 12). Lần hai chạm 4 chỉ là một dòng khen ở 1.6, không qua 1.6c.

### U4-14 · vừa · Trần mảnh tính theo số buổi hay số mảnh? Câu "Tuần này đủ mảnh rồi" có thể sai
- **Người và kịch bản:** An tuần 9: 5 buổi trọn, 1 buổi dừng giữa chừng (buổi thứ 3), rồi buổi thứ 7 Chủ nhật.
- **Các bước:** 1.6 H (buổi 3, không mảnh) → … → 1.6 D (buổi 7).
- **Mong đợi:** 06 mục 3.1 điểm 4: "Buổi vượt quá N trong tuần: không mảnh". Điểm 2: "Thanh tăng tối đa đúng 1 món mỗi tuần".
- **Thực tế:** hai câu cho hai kết quả. Theo điểm 4, buổi thứ 7 không có mảnh, tuần đó An chỉ có 5 mảnh. Theo điểm 2, An mới có 5/6 mảnh nên buổi thứ 7 được mảnh thứ 6. 1.6 D nói "Tuần này đủ mảnh rồi. Mảnh tiếp có từ tuần sau", sai với cách đầu (mới 5/6).
- **Đề xuất sửa:** trần là **N mảnh mỗi tuần** (không phải N buổi). Người lỡ một mảnh được gỡ bằng một buổi trọn khác trong tuần; không ai được hơn 1 món/tuần. Nếu sửa U4-03 thì lỗi này gần như tự hết.

### U4-15 · vừa · Hạ lời hứa khi thanh đang dở thì nhận món chậm hẳn
- **Người và kịch bản:** người hứa 6 đang 1/6, hạ xuống 2 vì quá sức (đúng lời khuyên của 6.7).
- **Các bước:** 6.7 → 5.3 C → Lưu.
- **Mong đợi:** 06 mục 4 luật 15: giảm N "không làm mất tiến độ và không làm chậm nhịp nhận đồ". 5.3: "Bớt buổi thì không mất gì đâu."
- **Thực tế:** `CLAUDE.md` dòng 50: món đang gom giữ số mảnh cũ. Còn thiếu 5 mảnh, mỗi tuần giờ chỉ có 2 mảnh: món đó mất **2,5 tuần**. Với 4 → 2 khi đang 1/4: 1,5 tuần. Đúng lúc người dùng làm điều app khuyên thì bị chậm quà.
- **Đề xuất sửa:** khi đổi lời hứa, quy đổi thanh đang dở theo tỉ lệ (1/6 → làm tròn lên trên thang mới), hoặc quay về cách lưu "phần của một món" của 06. Kết hợp với cách sửa U4-01.

### U4-16 · vừa · Tuần đổi lời hứa vẫn chấm theo số cũ; và lời hứa thấp nhất là nước đi tốt nhất
- **Người và kịch bản:** Em, sáng Thứ Hai tuần 5 nhận ra 4 buổi là quá nhiều, hạ xuống 2.
- **Các bước:** 5.1 → 5.3 C: "Từ Thứ Hai… · tuần này vẫn 4 buổi", "Tuần này còn 1 buổi để giữ chuỗi" → Lưu.
- **Mong đợi:** người vừa hạ lời hứa cho vừa sức thì tuần đó được chấm theo lời hứa vừa sức; và lời hứa cao hơn không bị thiệt so với lời hứa thấp.
- **Thực tế:**
  - Em sửa kế hoạch ngay đầu tuần, tập đúng 2 buổi như lời hứa mới, tuần đó vẫn "hụt" và hội vẫn đứt chuỗi. (Trong mô phỏng Em tập 4 buổi để lộ U4-01; nhánh 2 buổi là nhánh thường gặp hơn.)
  - Ngược lại nếu cho áp dụng ngay thì tối Chủ nhật hạ số là biến tuần hụt thành tuần đạt.
  - Món, chuỗi, phép, mốc đều không phụ thuộc N. Hứa 2 nhận đúng những gì hứa 6 nhận, còn làm mục tiêu hội thấp đi và chuỗi hội dễ giữ hơn. Một hội tính toán sẽ cùng hạ về 2. Đây là hệ quả của nguyên tắc "xếp theo lời hứa của riêng mỗi người", không hẳn là lỗi, nhưng nên biết.
- **Đề xuất sửa:** CẦN NGƯỜI DÙNG QUYẾT: đổi lời hứa **trước buổi tập đầu tiên của tuần** thì áp dụng ngay tuần đó; sau đó thì từ tuần sau. Giới hạn mỗi tuần đổi một lần.

### U4-17 · vừa · Thắng thử thách lần hai trở đi không có thưởng; người vào sau không bao giờ có băng tay
- **Người và kịch bản:** hội thắng thử thách ngay tuần 1 (12/12) và nhận Băng tay "Hội mình". Dũng vào tuần 3.
- **Các bước:** 2.3 → 2.3a → 1.6a (băng tay) tuần 1; rồi 2.3 các tuần 3, 5–12.
- **Mong đợi:** 2.3: "Đủ N buổi, cả hội cùng nhận". 08 mục 2.3: "MVP: 3 thử thách" (quạt trần, tấm rèm, cửa kho).
- **Thực tế:** chỉ có một món thưởng hội. Chín lần thắng sau đó không có luật: thưởng gì, cảnh nào, thứ tự ba thử thách, hết ba thì sao (08 mục 2.10 "mảnh ký ức" để về sau). 2.3 D chỉ ghi "Băng tay đã về tủ cả hội". Dũng vào sau lần thắng đầu, 3.1 của anh ghi "Chưa có · Thử thách hội"; các lần thắng sau có phát cho riêng anh không thì không rõ. Băng tay tới ở tuần 1, trước cả món thường đầu tiên của Em. Hội một người (2.1 F) có mục tiêu ⌈0,8 × 3⌉ = 3: tự thắng một mình là có món "cả hội".
- **Đề xuất sửa:** CẦN NGƯỜI DÙNG QUYẾT phần thưởng lặp lại: bản màu của băng tay theo từng thử thách, hoặc chỉ cảnh phòng tập đổi khác. Mỗi lần hội thắng, ai chưa có băng tay thì nhận. Thử thách chỉ mở khi hội có từ 2 người.

### U4-18 · vừa · Món mốc 12 và 26 tuần gần như ngoài tầm người hay hụt; lối đi vòng của 06 đã mất
- **Người và kịch bản:** Bảo (9/12 tuần đạt, chuỗi dài nhất 4), Em (6/12, dài nhất 2).
- **Các bước:** 3.1 (Huy chương "Mốc 12 tuần liền", Vương miện "Mốc 26 tuần liền") → 3.2 D → 4.7.
- **Mong đợi:** 06 mục 3.2 có mốc 10/25/50 tuần đạt **cộng dồn** kèm món, với lý do: "Người từng đứt streak vẫn tới được hai món huyền thoại".
- **Thực tế:** danh mục 11 chỉ giữ ba mốc chuỗi liền. 26 tuần liền chỉ được hụt tối đa số tuần bằng số phép tích được, mà phép lại phải tự xin (U4-11). Bảo và Em là hai kiểu người thường gặp nhất. Nếu cứ sống như 12 tuần đầu, họ sẽ không có Huy chương hay Vương miện, và "12/12 món" ở 3.1 là đích họ không tới được. (Phụ lục C cho họ tập đều tăm tắp từ tuần 13 mới thấy hai món này.) "10 tuần giữ lời" ở 1.6c/4.7 chỉ là huy hiệu. Món "Tái xuất" còn trong 08 mục 6.4 nhưng 6.4 prototype đã bỏ ("chờ người dùng").
- **Đề xuất sửa:** CẦN NGƯỜI DÙNG QUYẾT: (a) Huy chương cũng mở ở 12 tuần đạt cộng dồn và Vương miện ở 26 tuần cộng dồn (chuỗi liền thì tới sớm hơn); hoặc (b) giữ nguyên và chấp nhận hai món này là của người tập đều. Xoá "Tái xuất" khỏi 08 nếu không làm.

### U4-19 · vừa · Luật sinh ra những trạng thái mà màn chưa vẽ
- **Người và kịch bản:** mọi người, ở các thời điểm khác nhau.
- **Các bước:** 1.4 → 1.5 → 1.6 (→ 1.6c → 1.6a → 1.6b); 4.1; 2.1.
- **Mong đợi:** mỗi trạng thái bộ luật sinh ra đều có một khung đã vẽ (BRIEF: "trống, lần đầu, số 0, số rất lớn").
- **Thực tế:**
  1. **1.6 khi chuỗi bằng 0**: buổi đầu tiên của mọi người mới (Dũng tuần 3), và mọi buổi của Em trong 4 tuần đầu. Cả 15 khung của 1.6 đều có chuỗi 6, 7 hoặc 4; không có "Tuần đầu" hay "Chuỗi mới" (tìm trong `1.6.txt`: 0 kết quả). Buổi làm đủ tuần đầu tiên (0 → 1) cũng chưa có.
  2. **1.6 cho buổi tập trong tuần nghỉ có phép** (1.1 X có nút "Tập thêm hôm nay"): dòng "tính gì" phải nói không tính, không mảnh; chưa có khung.
  3. **Hai mốc trong một buổi** (4 tuần liền + kỷ lục đầu tiên, hoặc + "buổi thứ 10", "10 tuần giữ lời"): `CLAUDE.md` dòng 44 chỉ xếp thứ tự mốc → món mốc → món thường → 1.6b. Tuần 13 Bảo có cả huy hiệu 10 tuần và chạm lại mốc 4. Thêm 2.3a tự hiện nếu buổi đó làm hội đủ thử thách: chuỗi dài nhất có thể là 1.6 → 1.6c → 1.6a → 1.6c → 1.6a → 1.6a → 1.6b → 2.3a → 1.6a.
  4. **4.1 và 4.7 sau mốc 26**: "Mốc tiếp theo" trống (An tuần 27; Minh ở 2.5 đã 27 tuần).
  5. **2.1 và 2.3 khi có người vượt lời hứa** (U4-08) và **nhãn "Nghỉ" không phép** (U4-04).
  6. **Được cộng phép** (U4-11).
- **Đề xuất sửa:** thêm các khung trên; gộp nhiều mốc của một buổi vào một lần 1.6c (một màn, nhiều huy hiệu) để chuỗi màn không quá dài.

### U4-20 · vừa · Mục tiêu thử thách: cách làm tròn và lúc được đổi giữa tuần chưa ghi thành luật
- **Người và kịch bản:** cả hội; Chi xin nghỉ Thứ Tư tuần 6.
- **Các bước:** 2.1 A → 2.3 A; 6.3 (một người xin nghỉ) → 2.1 G → 2.3 C.
- **Mong đợi:** `CLAUDE.md` dòng 45: "Mục tiêu thử thách = 80% tổng lời hứa (tạm)"; người nghỉ có phép không tính; người vào giữa tuần không đổi mục tiêu.
- **Thực tế:**
  - Mọi con số prototype khớp **làm tròn lên** của 80% (19 → 16, 17 → 14, 11 → 9, 18 → 15, 31 → 25), nhưng `CLAUDE.md` chỉ ghi "80% tổng lời hứa (tạm)". Làm tròn lên khiến hội nhỏ thành 100%: tổng lời hứa 2, 3, 4 cho mục tiêu 2, 3, 4.
  - Mục tiêu **đổi giữa tuần** khi có người xin nghỉ (tuần 6: 12 → 11 từ Thứ Tư; 2.3 C: "mục tiêu nhẹ đi chút"), nhưng **không đổi** khi có người vào. Buổi người nghỉ đã tập trước khi xin nghỉ bị rút khỏi thanh (2.1 A 8/16 so với 2.1 G 7/14). Thanh có thể **tụt** giữa tuần, và hội đã "đủ" có thể thành "chưa đủ" (hoặc ngược lại) sau một cú bấm.
  - Người đổi lời hứa: mục tiêu dùng số cũ cho tới Thứ Hai (hợp lý, nhưng chưa ghi).
- **Đề xuất sửa:** ghi công thức `⌈0,8 × tổng lời hứa⌉` vào `CLAUDE.md`. Thử thách đã đủ thì chốt, không mở lại. Buổi đã góp trước khi xin nghỉ vẫn nằm trên thanh.

### U4-21 · vừa · Tắt tủ đồ thì mảnh không được gom, tức là mất
- **Người và kịch bản:** người tắt tủ đồ 3 tuần cho đỡ phân tâm rồi bật lại.
- **Các bước:** 5.8 (tắt) → 1.6 K ("Tủ đồ đang tắt · Không gom mảnh") → 5.8 (bật).
- **Mong đợi:** 06 mục 3.1 điểm 5: "Tiến độ không bao giờ mất". Luật 14: khi tắt, "streak và huy hiệu vẫn chạy" (không nói gì về mảnh).
- **Thực tế:** prototype tự đặt là không gom. Ba tuần đủ buổi mất 3 món; mốc chạm trong lúc tắt (Kính bơi) có phát không thì không rõ.
- **Đề xuất sửa:** tắt tủ đồ chỉ **ẩn** phần mảnh và món; mảnh vẫn tích ngầm, bật lại thì nhận dồn (mỗi lần mở một món). Món mốc chờ trong tủ.

---

## Lỗi mức nhẹ

### U4-22 · nhẹ · 1.1 "Tuần đã đủ 3 buổi" vẫn ghi 6 tuần liền
- **Người và kịch bản:** Hà (dữ liệu mẫu), vừa tập xong buổi thứ 3 của tuần, quay về Hôm nay.
- **Các bước:** 1.6 A (6 → 7) → Xong → 1.1 F.
- **Mong đợi:** `CLAUDE.md` dòng 44: chuỗi "nhảy số ngay ở buổi làm đủ tuần". 6.3 cũng ghi "Thứ Sáu 27/11 đủ tuần, chuỗi 7".
- **Thực tế:** 1.1 F (Thứ Bảy 28/11, 3/3 buổi) vẫn hiện "6 tuần liền". Luật không thể sinh ra trạng thái này.
- **Đề xuất sửa:** đổi chip ở 1.1 F thành 7.

### U4-23 · nhẹ · Vài con số trong prototype không khớp nhau
- **Người và kịch bản:** người xem lần lượt các màn của cùng một ngày mẫu (Hà, Thứ Tư 25/11).
- **Các bước:** 1.6 C → 4.1 → 4.3 → 4.4; 2.1 A; 1.6 P → 4.2; 2.1 D.
- **Mong đợi:** các màn dùng chung một bộ dữ liệu thì cùng một con số (BRIEF: "số liệu có khớp với màn trước và màn sau không").
- **Thực tế:**
  1. 1.6 C (Thứ Hai 23/11, "không phải lần đầu"): kỷ lục Squat ôm tạ 12,5 kg × 12. Nhưng 4.3 và 1.6c ghi đúng con số đó là **kỷ lục đầu tiên** ngày 9/10; 4.4 ghi squat đã lên 15 kg; 4.1 ghi kỷ lục ngày 23/11 là Kéo cáp 27,5 kg × 9.
  2. 2.1 A (Thứ Tư): bài "Linh nhận Kính bơi · Mốc 4 tuần liền" đăng "Hôm qua", trong khi Linh mới 1/3 buổi tuần này. Mốc chỉ chạm ở buổi làm đủ tuần, tức là muộn nhất Chủ nhật.
  3. 1.6 P (đủ tuần thứ 4) vẽ thanh 3/3 đầy cùng lúc; theo lịch sử ở 4.2 (buổi 23/10 dừng giữa chừng) thì tối 30/10 thanh của Hà mới 2/3.
  4. 2.1 D (Thứ Hai, chuỗi hội 4) vẫn giữ bài "Cả hội đủ 3 tuần liền! · Thứ Hai".
- **Đề xuất sửa:** sửa số ở các khung trên cho khớp bộ dữ liệu của 4.2.

### U4-24 · nhẹ · Tài liệu luật còn chữ cũ trái với điều đã chốt
- **Người và kịch bản:** người viết bộ luật (rules engine) đọc 06 và 08 để code.
- **Các bước:** đọc 06 mục 3, 08 mục 3 và mục 6.1 phần T1 mà không đối chiếu `CLAUDE.md`.
- **Mong đợi:** `CLAUDE.md` là luật cao nhất; tài liệu dưới không còn câu trái với nó.
- **Thực tế:**
  1. 06 mục 3.2 còn món cho 10/25/50 tuần cộng dồn, "Streak nhóm 4 tuần", "Tái xuất", món mùa; danh mục 11 không có. 06 mục 3.1 điểm 1 còn câu buổi đi bộ vùng đỏ "nên tính" (trái D9).
  2. 08 mục 2.4: "tuần đạt khi mọi người (hoặc từ 80% tổ)"; D12 đã chốt mọi người.
  3. 08 mục 6.3: hết phép thì "streak dừng lại"; `CLAUDE.md`: "tính lại".
  4. 08 mục 6.4: "Vắng từ 3 tuần: nhận món Tái xuất".
  5. 08 mục 4.7: "4/12/26 tuần đạt"; đúng ra là tuần **liền**.
  6. 08 mục 0.7, mục 5.3, mục 6.1 phần T1 và 06 mục 3.1 điểm 3: tiến độ "lưu theo phần của một món"; `CLAUDE.md`: giữ số mảnh cũ (xem U4-01, U4-15).
  7. 08 mục 6.10: không có file thì "lấy lại tên, vía, streak từ bản tóm tắt trên tổ"; `CLAUDE.md` dòng 50: không nối Google thì vào lại hội là thành viên mới.
- **Đề xuất sửa:** thêm một dòng "đã thay bằng…" ở đầu các mục này để người code không đọc nhầm.

### U4-25 · nhẹ · "Kỷ lục đầu tiên" chưa đủ định nghĩa; ai cũng có Tạ lon sữa trong tuần 1–3
- **Người và kịch bản:** cả năm người, 1–3 tuần đầu.
- **Các bước:** 1.4 → 1.4e → 1.6 → 1.6c R → 1.6a T.
- **Mong đợi:** Tạ lon sữa là món **hiếm**; danh mục 11 mục 5 ước kỷ lục đầu tiên "thường rơi vào tuần 2–5".
- **Thực tế:** dữ liệu mẫu cho thấy kỷ lục đầu tiên ngày 9/10, buổi thứ ba của tuần 1, và 25 kỷ lục sau 8 tuần. 08 mục 1.4e chỉ nêu hai loại (về tạ, về số lần ở cùng mức tạ), không nói mốc so sánh: lần thứ hai tập một bài mà hơn lần đầu đã là kỷ lục chưa? Sửa một set cũ ở 4.3 (9 → 10 lần) có tạo kỷ lục và phát Tạ lon sữa không? Xoá buổi có kỷ lục đầu tiên thì sao (thuộc U4-07)?
- **Đề xuất sửa:** ghi định nghĩa kỷ lục vào spec; kỷ lục chỉ sinh ra lúc tập, không sinh ra lúc sửa.

### U4-26 · nhẹ · Huy hiệu số buổi đi ngược nguyên tắc "không đua khối lượng"
- **Người và kịch bản:** An (hứa 6, hay tập thêm) so với Dũng và Chi.
- **Các bước:** 1.6 → 1.6c D/E/F → 4.7.
- **Mong đợi:** 06 mục 4 luật 1–2: không có gì thưởng cho tập 7 ngày/tuần hay tập vượt lời hứa.
- **Thực tế:** An có "Buổi thứ 50" ở tuần 9 và "Buổi thứ 100" ở tuần 17. Dũng tới 50 ở tuần 28; Chi (nếu hứa 1) cần gần một năm cho 50. Buổi vượt lời hứa và buổi 1 bài đều đếm, nên đây là bộ đếm duy nhất thưởng cho tập 7 ngày/tuần. 06 mục 3.2 đã biết và cố ý không gắn đồ. Khi số buổi tính tụt vì xoá buổi hoặc xin nghỉ muộn, huy hiệu đã phát thành sai (U4-07).
- **Đề xuất sửa:** chỉ đếm buổi nằm trong lời hứa (tối đa N mỗi tuần), hoặc chấp nhận và ghi rõ.

---

## Kịch bản đã đi qua mà không thấy lỗi

- **Trần 1 mảnh mỗi ngày** và **buổi thứ hai trong ngày** (An tuần 6): không tính, không mảnh, khớp 1.6 R và 4.2.
- **Đi bộ không tính** (Em, Bảo): không lọt vào lời hứa, mảnh, chuỗi, thử thách; khớp 1.6 F, 1.7, 4.1.
- **Mảnh dồn sang tuần sau** (Bảo tuần 2 → 3): món về ở buổi đầu tuần, không phải buổi làm đủ tuần; 1.6 → 1.6a → 1.6b chạy được giữa tuần; chưa bao giờ quá 1 món/tuần khi lời hứa không đổi.
- **Mốc và món cùng một buổi** (An, Thứ Bảy tuần 4: Cốc + Kính bơi): thứ tự 1.6 → 1.6c → món mốc → món thường → 1.6b có luật rõ.
- **Buổi vắt qua nửa đêm Chủ nhật** (Dũng tuần 9): tính cho tuần bắt đầu, khớp 6.12 F; buổi tối Thứ Hai sau đó vẫn tính bình thường.
- **Nghỉ có phép hai tuần liền** (Chi tuần 5–6): chuỗi 4 giữ nguyên, tuần 7 lên 5; khớp 4.1 D và 6.4 D.
- **Người hứa ít và người hứa nhiều nhận món nhanh như nhau** (Chi, Dũng, An đều xong 6 món thường ở tuần 6–9).
- **Bộ dữ liệu của Hà tự khớp**: bắt đầu 5/10; chuỗi 6 ngày 25/11; phép 1 → 2 (30/10) → 1 (2/11) → 0 (30/11); 20 buổi tính; 25 kỷ lục; 15 mảnh = 5 món + Chìa khoá bắt đầu 0/3; huy hiệu 3/8; "9/12 món".
- **Mọi mục tiêu thử thách trong 2.1, 2.3, 2.3a** bằng ⌈80% tổng lời hứa⌉ và tổng các dòng bằng con số to.
- **Xoá buổi** (4.3): chuỗi tính lại đúng trong cả bốn ví dụ (6 → 1, 6 → 5, giữ nguyên).

## Câu hỏi còn mở

1. Buổi đạt cần gì để có mảnh: xong hết bài app ra, hay một tỉ lệ nào đó? (U4-03)
2. Xin nghỉ "tuần này" có hạn chót không? Nghỉ không phép có được loại khỏi hội không? (U4-04)
3. Buổi tập trong tuần nghỉ: có mảnh không; huỷ nghỉ thì các buổi đó được tính lại không? (U4-05)
4. Tuần vào hội và tuần đầu không trọn tính thế nào? (U4-06)
5. Thành viên rời hội giữa tuần: lời hứa và buổi của họ còn trong mục tiêu tuần đó không? Hội chỉ còn 1 người thì thử thách và chuỗi hội ra sao?
6. Kết quả tuần của hội chốt lúc nào: ngay khi người cuối đủ buổi (như chuỗi cá nhân), hay sáng Thứ Hai (như bài đăng ở 2.1)? Người mất mạng cả tuần, sáng Thứ Ba mới đồng bộ buổi của tuần trước thì sao?
7. Giờ của máy: buổi tính theo đồng hồ máy. Hai thành viên khác múi giờ, hoặc người chỉnh đồng hồ, thì "tuần" của hội là tuần nào?
8. Hết bản màu thì mảnh đi đâu? (U4-02) Mỗi món có đúng 3 bản màu không?
9. Thưởng thử thách từ lần thắng thứ hai; thứ tự ba thử thách. (U4-17)
10. Lời hứa tối thiểu là 1 hay 2? (U4-09)
11. Phép: cộng dồn hay liền nhau; có tự dùng không? (U4-11, U4-12)
12. Đổi bạn đồng hành (D6) và nối Google không nằm trong mô phỏng này; U1–U3 và U5 soát theo màn.

---

## Phụ lục A — Giả định của mô phỏng

Mỗi dòng là một chỗ bốn tài liệu không nói rõ, và giá trị script đã dùng.

| Công tắc | Giá trị dùng | Lỗi liên quan |
|---|---|---|
| Tuần | Thứ Hai → Chủ nhật | — |
| Lời hứa 1 buổi | Cho phép (để chạy Chi theo đề bài) | U4-09 |
| Buổi dừng giữa chừng (≥ 1 bài) | Tính 1 buổi, không mảnh | U4-03 |
| Trần mảnh trong tuần | Buổi tính thứ N+1 trở đi không có mảnh | U4-14 |
| Số mảnh của món mới sau khi lưu lời hứa mới | Theo số vừa lưu ("từ món sau") | U4-01 |
| Chốt cứng 1 món/tuần | Không có (để lộ lỗi) | U4-01 |
| Tích phép | Mỗi 4 tuần đạt cộng dồn; đủ 2 thì phép mới mất | U4-12 |
| Tuần nghỉ có phép | Không buổi nào tính; buổi đã tập trước khi xin bị rút khỏi lời hứa, mảnh giữ | U4-05 |
| Nghỉ không phép | Chuỗi về 0; loại khỏi hội (theo prototype 6.3 G) | U4-04 |
| Mốc 4/12/26 | Phát một lần; lần hai ghi "không có luật" | U4-13 |
| Kỷ lục đầu tiên | Buổi thứ hai của cùng một kiểu buổi (An, Bảo: tuần 1; Chi, Em: tuần 3; Dũng: tuần thứ ba của anh) | U4-25 |
| Tuần đầu không trọn | Vẫn cần đủ N | U4-06 |
| Mục tiêu thử thách | ⌈0,8 × tổng lời hứa của người có mặt từ Thứ Hai, trừ người nghỉ⌉ | U4-20 |
| Buổi góp vào thử thách | Tính cả ba cách: mọi buổi tính / có trần bằng lời hứa / không tính người mới vào | U4-06, U4-08 |
| Chuỗi hội | Mọi người không nghỉ đều đạt, kể cả người mới vào | U4-06, U4-10 |
| Số bản màu | 18 (6 món × 3 màu, theo 3.2) | U4-02 |
| Tuần 13–30 | Ai cũng theo lịch "tuần thường" của mình (chạy lướt) | — |

**Lịch từng người** (S = buổi tạ trọn, P = dừng giữa chừng, W = đi bộ, SS = hai buổi một ngày; thứ tự T2 → CN):

- **An** tuần thường: S S S S S S –. Tuần 4: S×7. Tuần 6: Thứ Bảy SS. Tuần 9: S S P S S S S.
- **Bảo** tuần thường: S – S – S – –. Tuần 2: S – S. Tuần 4: không buổi nào. Tuần 6: S – P – S. Tuần 9: S, rồi W Thứ Bảy và Chủ nhật.
- **Chi** tuần thường: S Thứ Bảy. Tuần 5: xin nghỉ có phép Thứ Hai. Tuần 6: xin nghỉ có phép Thứ Tư. Tuần 9: "Tuần nghỉ" không phép. Tuần 10: P Thứ Bảy.
- **Dũng** vào Thứ Năm tuần 3. Tuần thường: S Thứ Tư, S Thứ Bảy. Tuần 3: S Thứ Bảy. Tuần 8: S Thứ Bảy, S Chủ nhật. Tuần 9: S Thứ Tư, S Chủ nhật 23:30. Tuần 11: S Thứ Tư, P Thứ Bảy.
- **Em** tuần 1: S – W S – W. Tuần 2: W – W – – W. Tuần 3: S – S – S W. Tuần 4: S – W – – W. Tuần 5: lưu lời hứa 2 sáng Thứ Hai, rồi S S – S – S. Từ tuần 6: S Thứ Hai, S Thứ Năm. Tuần 7: S, W. Tuần 10: W, W.

## Phụ lục B — Bảng mô phỏng 12 tuần

Cột "Đang gom" là trạng thái cuối tuần. "(giữa tuần)" nghĩa là món về ở một buổi chưa làm đủ tuần.

### An (hứa 6)

| Tuần | Hứa | Buổi tính | Mảnh | Đang gom (cuối tuần) | Đã có | Chuỗi | Phép | Tuần | Sự kiện |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6 | 6/6 | 6 | Dép 0/6 | 1 thường | 1 | 1 | đạt | T5 kỷ lục đầu tiên → Tạ lon sữa; T7 nhận Băng đô |
| 2 | 6 | 6/6 | 6 | Mũ 0/6 | 2 thường | 2 | 1 | đạt | huy hiệu buổi thứ 10; T7 nhận Dép |
| 3 | 6 | 6/6 | 6 | Cốc 0/6 | 3 thường | 3 | 1 | đạt | T7 nhận Mũ |
| 4 | 6 | 7/6 (1 vượt) | 6 | Túi 0/6 | 4 thường | 4 | 2 | đạt | T7 nhận Cốc; +1 phép (còn 2); T7 MỐC 4 tuần → Kính bơi |
| 5 | 6 | 6/6 | 6 | Chìa 0/6 | 5 thường | 5 | 2 | đạt | T7 nhận Túi |
| 6 | 6 | 6/6 (1 buổi phụ) | 6 | màu 1 0/6 | 6 thường | 6 | 2 | đạt | T7 nhận Chìa |
| 7 | 6 | 6/6 | 6 | màu 2 0/6 | 6 thường + 1 màu | 7 | 2 | đạt | T7 nhận màu 1 |
| 8 | 6 | 6/6 | 6 | màu 3 0/6 | 6 thường + 2 màu | 8 | 2 | đạt | T7 nhận màu 2; đủ 4 tuần nhưng đã 2 phép: phép thứ 1 mất |
| 9 | 6 | 7/6 (1 dừng giữa chừng, 1 vượt) | 5 | màu 3 5/6 | 6 thường + 2 màu | 9 | 2 | đạt | huy hiệu buổi thứ 50 |
| 10 | 6 | 6/6 | 6 | màu 4 5/6 | 6 thường + 3 màu | 10 | 2 | đạt | T2 nhận màu 3 (giữa tuần); huy hiệu 10 tuần giữ lời |
| 11 | 6 | 6/6 | 6 | màu 5 5/6 | 6 thường + 4 màu | 11 | 2 | đạt | T2 nhận màu 4 (giữa tuần) |
| 12 | 6 | 6/6 | 6 | màu 6 5/6 | 6 thường + 5 màu | 12 | 2 | đạt | T2 nhận màu 5 (giữa tuần); đủ 4 tuần nhưng đã 2 phép: phép thứ 2 mất; T7 MỐC 12 tuần → Huy chương |

### Bảo (hứa 3)

| Tuần | Hứa | Buổi tính | Mảnh | Đang gom (cuối tuần) | Đã có | Chuỗi | Phép | Tuần | Sự kiện |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3 | 3/3 | 3 | Dép 0/3 | 1 thường | 1 | 1 | đạt | T6 nhận Băng đô; T6 kỷ lục đầu tiên → Tạ lon sữa |
| 2 | 3 | 2/3 | 2 | Dép 2/3 | 1 thường | 0 | 1 | hụt | chuỗi 1→0 |
| 3 | 3 | 3/3 | 3 | Mũ 2/3 | 2 thường | 1 | 1 | đạt | T2 nhận Dép (giữa tuần) |
| 4 | 3 | 0/3 | 0 | Mũ 2/3 | 2 thường | 0 | 1 | hụt | chuỗi 1→0 |
| 5 | 3 | 3/3 | 3 | Cốc 2/3 | 3 thường | 1 | 1 | đạt | T2 nhận Mũ (giữa tuần); huy hiệu buổi thứ 10 |
| 6 | 3 | 3/3 (1 dừng giữa chừng) | 2 | Túi 1/3 | 4 thường | 2 | 2 | đạt | T2 nhận Cốc (giữa tuần); +1 phép (còn 2) |
| 7 | 3 | 3/3 | 3 | Chìa 1/3 | 5 thường | 3 | 2 | đạt | T4 nhận Túi (giữa tuần) |
| 8 | 3 | 3/3 | 3 | màu 1 1/3 | 6 thường | 4 | 2 | đạt | T4 nhận Chìa (giữa tuần); T6 MỐC 4 tuần → Kính bơi |
| 9 | 3 | 1/3 (2 đi bộ) | 1 | màu 1 2/3 | 6 thường | 0 | 2 | hụt | chuỗi 4→0 |
| 10 | 3 | 3/3 | 3 | màu 2 2/3 | 6 thường + 1 màu | 1 | 2 | đạt | T2 nhận màu 1 (giữa tuần) |
| 11 | 3 | 3/3 | 3 | màu 3 2/3 | 6 thường + 2 màu | 2 | 2 | đạt | T2 nhận màu 2 (giữa tuần); đủ 4 tuần nhưng đã 2 phép: phép thứ 1 mất |
| 12 | 3 | 3/3 | 3 | màu 4 2/3 | 6 thường + 3 màu | 3 | 2 | đạt | T2 nhận màu 3 (giữa tuần) |

### Chi (hứa 1, giả định)

| Tuần | Hứa | Buổi tính | Mảnh | Đang gom (cuối tuần) | Đã có | Chuỗi | Phép | Tuần | Sự kiện |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1/1 | 1 | Dép 0/1 | 1 thường | 1 | 1 | đạt | T7 nhận Băng đô |
| 2 | 1 | 1/1 | 1 | Mũ 0/1 | 2 thường | 2 | 1 | đạt | T7 nhận Dép |
| 3 | 1 | 1/1 | 1 | Cốc 0/1 | 3 thường | 3 | 1 | đạt | T7 nhận Mũ; T7 kỷ lục đầu tiên → Tạ lon sữa |
| 4 | 1 | 1/1 | 1 | Túi 0/1 | 4 thường | 4 | 2 | đạt | T7 nhận Cốc; +1 phép (còn 2); T7 MỐC 4 tuần → Kính bơi |
| 5 | 1 | 0/1 | 0 | Túi 0/1 | 4 thường | 4 | 1 | nghỉ phép | T2 xin nghỉ có phép (còn 1) |
| 6 | 1 | 0/1 | 0 | Túi 0/1 | 4 thường | 4 | 0 | nghỉ phép | T4 xin nghỉ có phép (còn 0) |
| 7 | 1 | 1/1 | 1 | Chìa 0/1 | 5 thường | 5 | 0 | đạt | T7 nhận Túi |
| 8 | 1 | 1/1 | 1 | màu 1 0/1 | 6 thường | 6 | 0 | đạt | T7 nhận Chìa |
| 9 | 1 | 0/1 | 0 | màu 1 0/1 | 6 thường | 0 | 0 | Nghỉ (không phép) | T2 xin Tuần nghỉ, không phép; chuỗi 6→0 |
| 10 | 1 | 1/1 (1 dừng giữa chừng) | 0 | màu 1 0/1 | 6 thường | 1 | 0 | đạt |  |
| 11 | 1 | 1/1 | 1 | màu 2 0/1 | 6 thường + 1 màu | 2 | 1 | đạt | T7 nhận màu 1; +1 phép (còn 1) |
| 12 | 1 | 1/1 | 1 | màu 3 0/1 | 6 thường + 2 màu | 3 | 1 | đạt | T7 nhận màu 2 |

### Dũng (hứa 2, vào Thứ Năm tuần 3)

| Tuần | Hứa | Buổi tính | Mảnh | Đang gom (cuối tuần) | Đã có | Chuỗi | Phép | Tuần | Sự kiện |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 2 | 1/2 | 1 | Băng đô 1/2 | 0 thường | 0 | 1 | hụt |  |
| 4 | 2 | 2/2 | 2 | Dép 1/2 | 1 thường | 1 | 1 | đạt | T4 nhận Băng đô (giữa tuần) |
| 5 | 2 | 2/2 | 2 | Mũ 1/2 | 2 thường | 2 | 1 | đạt | T4 nhận Dép (giữa tuần); T4 kỷ lục đầu tiên → Tạ lon sữa |
| 6 | 2 | 2/2 | 2 | Cốc 1/2 | 3 thường | 3 | 1 | đạt | T4 nhận Mũ (giữa tuần) |
| 7 | 2 | 2/2 | 2 | Túi 1/2 | 4 thường | 4 | 2 | đạt | T4 nhận Cốc (giữa tuần); +1 phép (còn 2); T7 MỐC 4 tuần → Kính bơi |
| 8 | 2 | 2/2 | 2 | Chìa 1/2 | 5 thường | 5 | 2 | đạt | huy hiệu buổi thứ 10; T7 nhận Túi (giữa tuần) |
| 9 | 2 | 2/2 | 2 | màu 1 1/2 | 6 thường | 6 | 2 | đạt | T4 nhận Chìa (giữa tuần) |
| 10 | 2 | 2/2 | 2 | màu 2 1/2 | 6 thường + 1 màu | 7 | 2 | đạt | T4 nhận màu 1 (giữa tuần) |
| 11 | 2 | 2/2 (1 dừng giữa chừng) | 1 | màu 3 0/2 | 6 thường + 2 màu | 8 | 2 | đạt | T4 nhận màu 2 (giữa tuần); đủ 4 tuần nhưng đã 2 phép: phép thứ 1 mất |
| 12 | 2 | 2/2 | 2 | màu 4 0/2 | 6 thường + 3 màu | 9 | 2 | đạt | T7 nhận màu 3 |

### Em (hứa 4, từ tuần 6 là 2)

| Tuần | Hứa | Buổi tính | Mảnh | Đang gom (cuối tuần) | Đã có | Chuỗi | Phép | Tuần | Sự kiện |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4 | 2/4 (2 đi bộ) | 2 | Băng đô 2/4 | 0 thường | 0 | 1 | hụt |  |
| 2 | 4 | 0/4 (3 đi bộ) | 0 | Băng đô 2/4 | 0 thường | 0 | 1 | hụt |  |
| 3 | 4 | 3/4 (1 đi bộ) | 3 | Dép 1/4 | 1 thường | 0 | 1 | hụt | T2 kỷ lục đầu tiên → Tạ lon sữa; T4 nhận Băng đô (giữa tuần) |
| 4 | 4 | 1/4 (2 đi bộ) | 1 | Dép 2/4 | 1 thường | 0 | 1 | hụt |  |
| 5 | 4 | 4/4 | 4 | Cốc 0/2 | 3 thường | 1 | 1 | đạt | T2 đổi lời hứa 4→2 (từ tuần 6); T3 nhận Dép (giữa tuần); huy hiệu buổi thứ 10; T7 nhận Mũ; **2 MÓN TRONG 1 TUẦN (U4-01)** |
| 6 | 2 | 2/2 | 2 | Túi 0/2 | 4 thường | 2 | 1 | đạt | T5 nhận Cốc |
| 7 | 2 | 1/2 (1 đi bộ) | 1 | Túi 1/2 | 4 thường | 0 | 1 | hụt | chuỗi 2→0 |
| 8 | 2 | 2/2 | 2 | Chìa 1/2 | 5 thường | 1 | 1 | đạt | T2 nhận Túi (giữa tuần) |
| 9 | 2 | 2/2 | 2 | màu 1 1/2 | 6 thường | 2 | 2 | đạt | T2 nhận Chìa (giữa tuần); +1 phép (còn 2) |
| 10 | 2 | 0/2 (2 đi bộ) | 0 | màu 1 1/2 | 6 thường | 0 | 2 | hụt | chuỗi 2→0 |
| 11 | 2 | 2/2 | 2 | màu 2 1/2 | 6 thường + 1 màu | 1 | 2 | đạt | T2 nhận màu 1 (giữa tuần) |
| 12 | 2 | 2/2 | 2 | màu 3 1/2 | 6 thường + 2 màu | 2 | 2 | đạt | T2 nhận màu 2 (giữa tuần) |

### Hội

| Tuần | Tổng hứa (đầu tuần, trừ nghỉ) | Mục tiêu 80% | Góp (mọi buổi tính) | Góp (trần = lời hứa) | Góp (không tính người mới vào) | Thử thách (mọi buổi) | Thử thách (có trần) | Chuỗi hội | Ai hụt | Ai nghỉ | Thưởng |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 14 | 12 | 12 | 12 | 12 | đạt | đạt | 0 | Em | — | Băng tay |
| 2 | 14 | 12 | 9 | 9 | 9 | chưa | chưa | 0 | Bảo, Em | — |  |
| 3 | 14 | 12 | 14 | 14 | 13 | đạt | đạt | 0 | Dũng, Em | — | không có luật (đã có băng tay) |
| 4 | 16 | 13 | 11 | 10 | 10 | chưa | chưa | 0 | Bảo, Em | — |  |
| 5 | 15 | 12 | 15 | 15 | 15 | đạt | đạt | 1 | — | Chi | không có luật (đã có băng tay) |
| 6 | 13 | 11 | 13 | 13 | 13 | đạt | đạt | 2 | — | Chi | không có luật (đã có băng tay) |
| 7 | 14 | 12 | 13 | 13 | 13 | đạt | đạt | 0 | Em | — | không có luật (đã có băng tay) |
| 8 | 14 | 12 | 14 | 14 | 14 | đạt | đạt | 1 | — | — | không có luật (đã có băng tay) |
| 9 | 13 | 11 (12 nếu nghỉ không phép vẫn tính) | 12 | 11 | 11 | đạt | đạt | 0 | Bảo | Chi(không phép) | không có luật (đã có băng tay) |
| 10 | 14 | 12 | 12 | 12 | 12 | đạt | đạt | 0 | Em | — | không có luật (đã có băng tay) |
| 11 | 14 | 12 | 14 | 14 | 14 | đạt | đạt | 1 | — | — | không có luật (đã có băng tay) |
| 12 | 14 | 12 | 14 | 14 | 14 | đạt | đạt | 2 | — | — | không có luật (đã có băng tay) |

## Phụ lục C — Chạy lướt tuần 13–30

Từ tuần 13 mọi người theo lịch "tuần thường" của mình (Em: 2 buổi/tuần). Chỉ ghi tuần có sự kiện.

| Người | Tuần | Chuỗi | Đã có | Sự kiện |
|---|---|---|---|---|
| An | 17 | 17 | 6 thường + 10 màu | huy hiệu buổi thứ 100 |
| An | 25 | 25 | 6 thường + 18 màu | T2 nhận màu 18 (giữa tuần); **hết món, mảnh không có chỗ vào (U4-02)** |
| An | 26 | 26 | 6 thường + 18 màu | T7 MỐC 26 tuần → Vương miện |
| Bảo | 13 | 4 | 6 thường + 4 màu | huy hiệu 10 tuần giữ lời; chạm lại mốc 4 tuần (đã có quà): không có luật (U4-13) |
| Bảo | 19 | 10 | 6 thường + 10 màu | huy hiệu buổi thứ 50 |
| Bảo | 21 | 12 | 6 thường + 12 màu | T6 MỐC 12 tuần → Huy chương |
| Bảo | 27 | 18 | 6 thường + 18 màu | T2 nhận màu 18 (giữa tuần); **hết món, mảnh không có chỗ vào (U4-02)** |
| Chi | 13 | 4 | 6 thường + 3 màu | huy hiệu buổi thứ 10; huy hiệu 10 tuần giữ lời; chạm lại mốc 4 tuần (đã có quà): không có luật (U4-13) |
| Chi | 21 | 12 | 6 thường + 11 màu | T7 MỐC 12 tuần → Huy chương |
| Chi | 28 | 19 | 6 thường + 18 màu | T7 nhận màu 18 |
| Chi | 29 | 20 | 6 thường + 18 màu | **hết món, mảnh không có chỗ vào (U4-02)** |
| Dũng | 13 | 10 | 6 thường + 4 màu | huy hiệu 10 tuần giữ lời |
| Dũng | 15 | 12 | 6 thường + 6 màu | T7 MỐC 12 tuần → Huy chương |
| Dũng | 27 | 24 | 6 thường + 18 màu | T7 nhận màu 18 |
| Dũng | 28 | 25 | 6 thường + 18 màu | huy hiệu buổi thứ 50; **hết món, mảnh không có chỗ vào (U4-02)** |
| Dũng | 29 | 26 | 6 thường + 18 màu | T7 MỐC 26 tuần → Vương miện |
| Em | 14 | 4 | 6 thường + 4 màu | T5 MỐC 4 tuần → Kính bơi |
| Em | 16 | 6 | 6 thường + 6 màu | huy hiệu 10 tuần giữ lời |
| Em | 22 | 12 | 6 thường + 12 màu | T5 MỐC 12 tuần → Huy chương |
| Em | 27 | 17 | 6 thường + 17 màu | huy hiệu buổi thứ 50 |
| Em | 28 | 18 | 6 thường + 18 màu | T2 nhận màu 18 (giữa tuần); **hết món, mảnh không có chỗ vào (U4-02)** |

Hội tuần 13–30 (ai cũng đủ): thử thách đạt mọi tuần, chuỗi hội lên 20 ở tuần 30, không có thưởng nào sau băng tay tuần 1 (U4-17). An mất tổng cộng 6 phép vì luôn đủ 2 (U4-11). Từ tuần 29 cả năm người đều hết món để gom.
