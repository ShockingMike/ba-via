# 02 — Luật an toàn: sàng lọc, chế độ nhẹ, ngưỡng đau, mức tạ mở đầu

> Trả lời bốn câu hỏi Q22–Q25 của `design/ux-review/TONG-HOP.md` (Nhóm H, D16).
> Viết ngày 2026-12-06. Đây là **bản đề xuất dựa trên tài liệu**, chưa phải lời khuyên y khoa. Tạ Nhỏ không phải thiết bị y tế. Mục 6 là danh sách ngắn để người học vật lý trị liệu rà trước khi đưa vào app.

## 0. Cách đọc

Dùng cùng bộ nhãn với `01-programming.md`:

| Nhãn | Ý nghĩa |
|---|---|
| **[S]** | Con số hoặc câu lấy thẳng từ nguồn tôi đã mở và đọc trong phiên này (toàn văn hoặc abstract). |
| **[TC]** | Nguồn thứ cấp: tôi chỉ đọc được qua một bài khác tóm tắt lại, hoặc qua đoạn trích của công cụ tìm kiếm. Nên đối chiếu bản gốc. |
| **[D]** | Mặc định thiết kế: tôi suy ra từ các nguồn [S] để app code được, nhưng **không nguồn nào kiểm chứng đúng con số đó**. Để trong file cấu hình. |

Độ tin cậy trong các bảng: **Cao** (nhiều hướng dẫn lớn nói giống nhau), **Vừa** (có hướng dẫn nhưng phải suy ra con số), **Thấp** (ý kiến chuyên gia, khảo sát, hoặc không có nguồn).

**Những nguồn KHÔNG mở được** (đã thử, bị chặn hoặc là sách):

- *ACSM's Guidelines for Exercise Testing and Prescription*, bản 11: là sách. Thay bằng bài báo gốc của thuật toán sàng lọc (Riebe 2015, chỉ đọc được abstract) [S1] và một bài toàn văn chép lại đầy đủ thuật toán cùng chú thích [S2].
- *NSCA Essentials of Strength Training and Conditioning*: là sách. Thay bằng ACSM 2009 [S33] và AHA 2023 [S7].
- ACOG Committee Opinion 804: trang acog.org trả lỗi 402. Chỉ đọc được abstract [S8] và một bài tổng quan tóm tắt lại [S9]. Phần bà bầu dựa chính vào WHO 2020 [S6] và NHS [S12].
- Toàn văn NSCA youth 2009, Lloyd 2014, AAP 2020, NSCA older adults 2019, NICE NG59: bị chặn. Chỉ có abstract và nguồn thứ cấp; chỗ nào dùng đều ghi [TC].

---

## 1. Bảng tóm tắt

| Câu hỏi | Luật đề xuất | Tin cậy |
|---|---|---|
| **Q22** Ai vào chế độ nhẹ | Người trả lời "Có" ở nhóm vàng (huyết áp cao, bệnh lâu năm đang ổn, đang uống thuốc đều), người mang bầu và sau sinh đã được bác sĩ cho tập, người tự chọn. Tuổi 65+ **không** tự vào. | Vừa |
| **Q22** Chế độ nhẹ đổi gì | Gợi ý lời hứa **tối đa 3 buổi tạ/tuần**, cách ngày (người dùng vẫn tự quyết). Mỗi set 10–15 lần, **dừng khi còn làm được ít nhất 4 lần nữa**, không bao giờ tới kiệt sức, không nín thở. Nghỉ 2–3 phút. Buổi tối đa 45–60 phút. Tăng tạ chậm: 2 buổi liền đạt đỉnh số lần mới lên một nấc. Không ăn mừng kỷ lục kg. Ưu tiên máy và tạ tay. | Vừa (hướng), Thấp (con số) |
| **Q22** Ra khỏi chế độ nhẹ | Bệnh tim, tiểu đường, thận: chỉ ra khi người dùng xác nhận đã hỏi bác sĩ. Nhóm còn lại: xác nhận bác sĩ, hoặc sau 12 tuần và 24 buổi không có dấu hiệu lạ. Bà bầu: ở chế độ nhẹ suốt thai kỳ. | Vừa / Thấp |
| **Q23** Câu hỏi sàng lọc | 8 câu ngắn do Tạ Nhỏ tự soạn, **dựa theo** PAR-Q+ và thuật toán ACSM, không gọi là PAR-Q+ (bản gốc cấm sửa). Tách "bệnh tim" khỏi "huyết áp", tách "mới mổ" khỏi "chấn thương". | Cao (nội dung), Vừa (lời Việt) |
| **Q23** Đường đi | **Nhóm đỏ** (đau ngực, ngất, bệnh tim, bác sĩ dặn hạn chế, bệnh chưa kiểm soát, mổ trong 12 tuần, bầu chưa hỏi bác sĩ): khuyên hỏi bác sĩ, trong lúc chờ app chỉ ra buổi đi bộ. **Nhóm vàng**: khuyên hỏi bác sĩ, được tập ngay ở chế độ nhẹ. | Vừa |
| **Q23** Mới mổ | Câu riêng: "mổ trong 12 tháng qua", hỏi thêm thời gian và loại mổ. Dưới 12 tuần vào nhóm đỏ, chờ bác sĩ mổ cho phép. Mổ tim, khớp, cột sống, dây chằng: theo bác sĩ mổ trong cả 12 tháng. | Thấp |
| **Q23** Mang bầu, sau sinh | Cần bác sĩ sản đồng ý trước khi tập tạ. Sau đó luôn ở chế độ nhẹ, bỏ bài nằm ngửa từ tháng thứ 4, không nín thở, không bài dễ ngã. Sau sinh: chờ khám hậu sản 6–8 tuần. | Vừa (hướng), Thấp (chi tiết) |
| **Q23** Tuổi tối thiểu | **16**, và 16–17 tuổi có giới hạn riêng. Nguồn không cho con số nào: mọi hướng dẫn cho người trẻ đều đòi **có người đủ chuyên môn giám sát**. 16 là quyết định sản phẩm. | Thấp |
| **Q23** 65 tuổi trở lên | Không tự bật chế độ nhẹ, không tự đưa sang màn hỏi bác sĩ chỉ vì tuổi. Mặc định khởi đầu chậm hơn (học kỹ thuật ít nhất 8 tuần, 10–15 lần) và một dòng gợi ý. | Vừa |
| **Q23** "Chỗ khác" ở 0.9 | Thêm: cổ, khuỷu tay, hông, cổ chân, bàn chân, vết mổ. 0.9 không có "Ngực"; ở 1.2a và 1.4b nút "Ngực" sang thẳng 6.1. | Vừa |
| **Q24** Ngưỡng đau | 1–2 tập tiếp; 3–4 chỉnh bài; 5–6 đổi bài hoặc bỏ; **7–10 dừng vùng đó hôm nay, bất kể kiểu đau**, mời xem 6.2. Kiểm tra lại sáng hôm sau. | Vừa (khung), Thấp (từng ngưỡng) |
| **Q24** Nhói, tê, lan | Dừng vùng đó ở mọi mức, xem 6.2. | Thấp–Vừa |
| **Q24** Ngực, chóng mặt, khó thở, tim đập loạn | Luôn sang 6.1 ở mọi mức. Nhóm "chóng mặt, khó thở, tim đập loạn" ở 6.1 nên là **kết thúc buổi hôm nay**, không phải "nghỉ rồi tập tiếp". | Cao |
| **Q24** Lần sau (1.4b) | Mức 3–4: lần sau bắt đầu thấp hơn **một nấc**; 2 buổi không đau chạm đỉnh số lần mới về mức cũ. Mức 1–2: không kích hoạt luật. Từ 5: bài thay thế giữ tới khi sáng hôm sau hết đau. | Thấp |
| **Q24** Đếm "chững" | Đếm theo **số lần tập bài đó** ở buổi bình thường: ít nhất 4 lần và trải qua ít nhất 3 tuần có tập. Bỏ tuần nghỉ, buổi vùng đỏ, buổi sau báo đau, buổi quay lại sau khi vắng. | Thấp |
| **Q25** Mức tạ mở đầu | Không có bảng nào được kiểm chứng. Dùng **mức thử nhẹ nhất rồi dò lên**: 2 buổi đầu dừng khi còn 4–6 lần, hỏi "Nhẹ / Vừa / Nặng" sau mỗi set. Từ buổi 3 theo luật `01`. | Vừa (cách làm), Thấp (kg cụ thể) |
| **Q25** Học kỹ thuật | Xong khi đủ **4 tuần có tập VÀ 8 buổi**. Chưa đủ thì kéo dài. | Thấp |
| **Q25** Vắng lâu | Giữ một bảng duy nhất của `01` mục 5.5. Chốt các con số: trễ 11–21 ngày −10%; 22–56 ngày −25% và 2/3 số set; trên 56 ngày về **một nửa**, 2 set; trên 180 ngày coi như người mới. | Vừa (hướng), Thấp (phần trăm) |

---

## 2. Q23 — Sàng lọc (0.8, 0.8a, 0.9)

Phần này viết trước Q22 vì chế độ nhẹ phụ thuộc vào câu trả lời sàng lọc.

### 2.1 Bằng chứng

**Thuật toán sàng lọc của ACSM (2015, dùng trong sách GETP từ bản 10)**

- Quyết định dựa trên ba thứ: (1) người đó có đang vận động đều không, (2) có bệnh tim mạch, chuyển hoá, thận đã biết hoặc có triệu chứng không, (3) muốn tập ở cường độ nào. **Không còn đếm yếu tố nguy cơ** [S1].
- Lý do đổi: luật cũ làm quá nhiều người bị bảo đi khám, thành rào cản tập; biến cố tim khi tập hiếm và thường có dấu hiệu báo trước [S1].
- "Vận động đều" = có kế hoạch, ít nhất 30 phút cường độ vừa, ít nhất 3 ngày/tuần, trong ít nhất 3 tháng gần đây [S2].
- Người **không** vận động đều [S2]:
  - không bệnh, không triệu chứng: bắt đầu cường độ nhẹ đến vừa, **không cần** hỏi bác sĩ, tăng dần;
  - có bệnh tim mạch, chuyển hoá, thận đã biết, không triệu chứng: **nên** hỏi bác sĩ trước khi tập ở bất kỳ cường độ nào;
  - có triệu chứng (dù có bệnh hay không): **nên** hỏi bác sĩ trước khi tập ở bất kỳ cường độ nào.
- Người đang vận động đều mà xuất hiện triệu chứng: **ngừng tập và đi khám** [S3].
- Bệnh được tính [S2]: tim mạch = bệnh tim, mạch ngoại vi, mạch máu não; chuyển hoá = tiểu đường típ 1 và 2; bệnh thận. **Huyết áp cao đơn thuần, bệnh xương khớp, và tuổi KHÔNG nằm trong thuật toán** [S2].
- Danh sách triệu chứng [S2]: đau hoặc tức ở ngực, cổ, hàm, tay; khó thở lúc nghỉ hoặc gắng sức nhẹ; chóng mặt hoặc ngất; khó thở khi nằm hoặc về đêm; phù mắt cá; hồi hộp, tim đập nhanh; đau cách hồi ở chân; tiếng thổi ở tim đã biết; mệt bất thường hoặc khó thở khi làm việc thường ngày.
- Cường độ theo ACSM [S2]: nhẹ = thang Borg 9–11; vừa = 12–13; nặng = từ 14 (thang 6–20, định nghĩa cho bài tim mạch).
- ACSM tự ghi: thuật toán không thay cho đánh giá lâm sàng; chưa có bằng chứng rằng việc đi khám trước khi tập làm giảm tử vong khi tập [S3].
- Áp vào người Mỹ từ 40 tuổi: thuật toán ACSM đưa 54,2% đi hỏi bác sĩ trước mọi kiểu tập; PAR-Q đưa 68,4%; bảng AHA/ACSM cũ đưa 94,5% [S2]. Tức là công cụ nào cũng dễ "báo động quá tay".

**PAR-Q+ (đã đọc trang 1 của cả bản 2015 và bản 2023: bảy câu chính giống hệt nhau)** [S4]

- Bảy câu: (1) bác sĩ từng nói bạn có bệnh tim HOẶC huyết áp cao; (2) đau ngực lúc nghỉ, lúc sinh hoạt, hoặc lúc vận động; (3) mất thăng bằng vì chóng mặt HOẶC mất ý thức trong 12 tháng qua; (4) từng được chẩn đoán bệnh mạn tính khác; (5) đang uống thuốc kê đơn cho bệnh mạn tính; (6) đang có hoặc trong 12 tháng qua có vấn đề xương, khớp, mô mềm có thể nặng lên khi vận động; (7) bác sĩ từng nói chỉ nên vận động khi có giám sát y tế.
- Toàn "Không": được vận động; "bắt đầu chậm và tăng dần".
- Có "Có": làm tiếp các câu hỏi phụ theo từng bệnh. Ví dụ câu phụ: bệnh có khó kiểm soát bằng thuốc không; huyết áp lúc nghỉ có từ **160/90** trở lên không (**không biết thì chọn Có**). Toàn "Không" ở câu phụ: được vận động, khuyên "bắt đầu chậm, 20–60 phút cường độ thấp đến vừa, 3–5 ngày/tuần, gồm cả bài tim mạch và bài cơ". Có "Có" ở câu phụ: tìm thêm tư vấn trước.
- "Hoãn vận động nhiều hơn nếu": đang ốm tạm thời như cảm, sốt; **đang mang thai** (hỏi người chăm sóc sức khoẻ trước); sức khoẻ thay đổi.
- Trên 45 tuổi và **không quen** gắng sức mạnh đến tối đa: hỏi chuyên gia vận động trước khi tập **ở cường độ đó**.
- Dưới tuổi tự ký cam kết theo luật: cha mẹ hoặc người giám hộ ký cùng.
- Kết quả có giá trị tối đa 12 tháng; sức khoẻ thay đổi thì làm lại.
- **Điều khoản sử dụng:** "phải dùng nguyên bảng câu hỏi và KHÔNG được sửa". Vì vậy app không được gọi bản rút gọn tiếng Việt là PAR-Q+.
- Một nghiên cứu 1.019 người ở Singapore: 33,1% phải đi đánh giá thêm theo PAR-Q+; tác giả cho rằng PAR-Q+ "có lẽ báo quá tay"; chỉ 4/7 câu chính được người dân coi là dễ hiểu, nhiều thuật ngữ y khoa [S5]. Đây là lý do nên viết lại cho ngắn.

**WHO 2020** [S6]

- "Thường không cần khám trước khi tập" với người không có chống chỉ định bắt đầu hoạt động nhẹ hoặc vừa, không quá mức đi bộ nhanh hay sinh hoạt thường ngày. Người chưa vận động có thể bắt đầu và tăng dần mà không cần giấy khám. Ai có triệu chứng mới khi tăng mức vận động thì nên đi khám.
- Người lớn: tập cơ ở cường độ vừa trở lên, mọi nhóm cơ lớn, **từ 2 ngày/tuần**.
- Người có bệnh mạn tính: "có thể muốn hỏi" chuyên gia vận động hoặc nhân viên y tế về loại và lượng phù hợp.

**AHA 2023, tập kháng lực với người có và không có bệnh tim mạch** [S7]

- Trước khi bắt đầu, bệnh nhân nên hỏi bác sĩ về chống chỉ định tuyệt đối và tương đối (bảng chống chỉ định nằm trong hình, tôi không đọc được từng dòng).
- Người có huyết áp cao **đã kiểm soát** tập được ở cường độ nhẹ đến vừa, với cách thở đúng. Người uống thuốc hạ áp nên thả lỏng lâu hơn cuối buổi để tránh tụt huyết áp.
- Tiểu đường típ 2 không có chống chỉ định tuyệt đối: tập được; nên đo đường huyết trước và sau buổi. Bệnh võng mạc tiểu đường nặng: **cấm** tập cường độ cao.
- Người có hạn chế cơ xương khớp, viêm khớp nặng, loãng xương nặng, bệnh thần kinh ngoại biên, từng đột quỵ: hợp với cường độ nhẹ đến vừa; **máy có lẽ an toàn hơn tạ tự do**.
- Người có máy tạo nhịp hoặc máy khử rung: hỏi bác sĩ trước khi tập thân trên.
- Sau mổ tim mở xương ức: chưa rõ thời điểm tối ưu để tập tạ lại.
- Chóng mặt, khó thở quá mức, đau tức ngực, hồi hộp: **cần được khám ngay và ngừng tập** cho tới khi bác sĩ cho phép.

**Mang thai và sau sinh**

- WHO 2020 [S6]: phụ nữ mang thai và sau sinh không có chống chỉ định nên vận động ít nhất 150 phút cường độ vừa mỗi tuần, gồm cả bài tim mạch và bài cơ; người chưa vận động thì bắt đầu ít và tăng dần. Lưu ý an toàn: tránh nóng ẩm, uống đủ nước, tránh hoạt động có va chạm, dễ ngã, hoặc thiếu oxy; **tránh hoạt động ở tư thế nằm ngửa sau ba tháng đầu**; phải được dặn các dấu hiệu nguy hiểm để dừng; sau sinh trở lại dần dần, **mổ lấy thai thì hỏi nhân viên y tế**.
- ACOG 804 (abstract) [S8]: khi không có biến chứng sản khoa hay nội khoa, vận động trong thai kỳ an toàn và nên làm; có thể phải chỉnh bài vì thay đổi sinh lý. Theo bài tổng quan tóm tắt lại [S9] [TC]: 30–60 phút mỗi buổi, 150 phút/tuần, cường độ "vừa", tức Borg 12–14.
- AHA 2023 [S7]: tập kháng lực nói chung an toàn và được khuyến nghị trong thai kỳ và sau sinh; trước khi khuyên tập, nhân viên y tế nên loại trừ chống chỉ định (ví dụ doạ sinh non, tiền sản giật, thiếu máu nặng).
- NHS [S12]: cuối thai kỳ tránh nằm ngửa hơn vài phút; tránh hoạt động dễ ngã hoặc va vào bụng; không nên **bắt đầu** một hoạt động mạnh mới khi mang thai; tập cơ 2 buổi/tuần, tập tạ ở phòng gym "nếu trước đó đã tập"; báo cho huấn luyện viên biết mình có thai; dừng nếu thấy không khoẻ hoặc quá nóng.
- Nằm ngửa: tổng quan hệ thống 7 nghiên cứu kết luận **chưa đủ bằng chứng** để nói tập nằm ngửa an toàn hay nên tránh [S10]. Lời khuyên tránh nằm ngửa là thận trọng theo lý thuyết.
- Nín thở rặn (Valsalva), cử tạ kiểu Olympic, nâng nặng khi nằm ngửa: bị khuyên tránh "dựa trên ý kiến chuyên gia, không phải số liệu". Khảo sát 679 người vẫn nâng từ 80% sức tối đa khi mang thai không thấy kết quả xấu hơn [S11]. Nhưng đó là người **đã tập nặng từ trước**, tự báo cáo, không phải người mới.
- Sau sinh, NHS: khám hậu sản lúc 6–8 tuần là dịp hỏi bác sĩ; lúc đầu tránh gập bụng, plank và bài nhảy mạnh; cơ bụng tách thường về lại lúc 8 tuần, còn hở rõ thì gặp bác sĩ; tập cơ đáy chậu hằng ngày [S14]. Sau mổ lấy thai: đi bộ nhẹ, chưa bê gì nặng hơn em bé, các việc nặng "có thể phải chờ khoảng 6 tuần" [S13].
- Dấu hiệu phải dừng khi mang thai theo ACOG [TC, chỉ đọc qua đoạn trích tìm kiếm của trang https://www.dona.org/new-acog-opinion-on-exercise-in-the-childbearing-year]: ra máu âm đạo, cơn gò đau đều, rỉ nước ối. Danh sách đầy đủ của ACOG tôi không mở được: xem mục 6.

**Mới mổ**

- Không có hướng dẫn chuẩn. Tổng quan của Đức: cả 16 nghiên cứu về kiêng gắng sức sau mổ bụng đều là bằng chứng yếu; 78% lời dặn của bác sĩ mổ dựa trên kinh nghiệm riêng; có nơi dặn kiêng tới 6 tháng; về sinh học, thành bụng lấy lại sức chịu lực bình thường khoảng **30 ngày** sau mổ mở lành tốt [S32].
- Khảo sát 127 chuyên gia thoát vị châu Âu: hơn nửa cho rằng **2 tuần** không gắng sức nặng là đủ sau mổ nội soi và sau mổ thoát vị bẹn; **4 tuần** sau mổ mở bụng; khoảng 30% muốn 6–12 tuần sau mổ mở [S31].
- Mổ tim, mổ khớp, mổ cột sống, mổ dây chằng: mỗi loại có phác đồ riêng của bác sĩ mổ; tôi không tìm nguồn chung cho từng loại.

**Tuổi tối thiểu**

- NSCA 2009 (abstract) [S16]: người trẻ được lợi từ tập kháng lực "khi được kê bài và **giám sát** phù hợp"; vị thế số 1 của NSCA: một chương trình "thiết kế đúng và có giám sát" thì tương đối an toàn [TC]. Thanh thiếu niên theo định nghĩa của bài: nữ 12–18, nam 14–18 tuổi. Trong phần tôi đọc được **không có tuổi tối thiểu cho việc tự tập không ai kèm**.
- Faigenbaum và Myer 2010 [S17]: an toàn "với điều kiện người có chuyên môn giám sát mọi buổi tập" và dạy kỹ thuật theo tuổi. Chấn thương ở người trẻ phần lớn là tai nạn; thiếu hướng dẫn dẫn tới sai kỹ thuật và chọn tạ quá nặng. Hai ca nặng được nêu trong bài đều xảy ra ở nhà, không có người kèm. Tai nạn giảm dần theo từng nhóm tuổi 8–13, 14–18, 19–22, 23–30.
- AAP 2020 [S18] [TC]: "không phải chỉ tuổi quyết định"; nhấn mạnh kỹ thuật đúng và có giám sát; trẻ có huyết áp cao chưa kiểm soát, động kinh chưa kiểm soát, một số bệnh tim, hoặc từng hoá trị nên đi khám trước.
- PAR-Q+ [S4]: dưới tuổi tự ký theo luật thì cần chữ ký cha mẹ hoặc người giám hộ.
- Kết luận trung thực: các hướng dẫn cho phép trẻ nhỏ hơn 16 tập **khi có người kèm**, và không nói gì về app tự tập. Con số 16 không có nguồn.

**Người từ 65 tuổi**

- Thuật toán ACSM **không xét tuổi** [S2]. PAR-Q+ chỉ nhắc tuổi 45 cho người không quen mà muốn gắng sức mạnh đến tối đa [S4].
- WHO 2020 [S6]: người từ 65 tuổi theo cùng khuyến nghị với người lớn, thêm hoạt động đa thành phần nhấn vào thăng bằng và sức mạnh, cường độ vừa trở lên, **từ 3 ngày/tuần**, để ngừa ngã.
- NSCA 2019 (abstract) [S21]: tập kháng lực là can thiệp mạnh chống mất cơ và mất sức ở người lớn tuổi; một mục tiêu của tuyên bố là giảm nỗi sợ và rào cản. Theo bản tóm tắt thứ cấp [TC]: người lớn tuổi mới tập hợp với 10–15 lần, bắt đầu một set, tải từ thấp lên vừa; người có bệnh **chưa ổn định** nên hỏi bác sĩ trước.
- Ngừng tập làm mất sức nhiều hơn ở người trên 65 tuổi [S22].

### 2.2 Luật đề xuất

**A. Bộ câu hỏi ở 0.8** (lời do Tạ Nhỏ soạn; ghi nguồn tham khảo ở màn Giới thiệu là "dựa theo PAR-Q+ và hướng dẫn sàng lọc ACSM", không dùng tên PAR-Q+ cho bảng này)

| # | Câu hỏi | Dòng giải thích | "Có" thì vào |
|---|---|---|---|
| 1 | Bác sĩ đã bao giờ nói chủ có **bệnh tim** không? | Ví dụ: mạch vành, suy tim, rối loạn nhịp, từng đột quỵ. | Đỏ |
| 2 | Bác sĩ đã bao giờ nói chủ bị **huyết áp cao** không? | Đang uống thuốc huyết áp cũng chọn Có. | Vàng (hỏi thêm câu phụ) |
| 3 | Chủ có bị **đau, tức ngực**, hoặc **khó thở bất thường** lúc ngồi yên hay lúc gắng sức nhẹ không? | Tim hay đập loạn, hồi hộp cũng chọn Có. Mỏi cơ ngực sau buổi tập thì không tính. | Đỏ |
| 4 | Trong 12 tháng qua chủ có **ngất**, hoặc chóng mặt tới mức mất thăng bằng không? | Tính cả lúc tập lẫn lúc bình thường. | Đỏ |
| 5 | Chủ có **bệnh lâu năm** nào khác, hoặc đang uống thuốc đều theo đơn không? | Ví dụ: tiểu đường, bệnh thận, hen suyễn, loãng xương, thoái hoá khớp. | Vàng (hỏi thêm câu phụ) |
| 6 | Trong **12 tháng qua** chủ có **mổ** không? | Tính cả mổ nội soi và mổ đẻ. | Hỏi thêm (mục C) |
| 7 | Chủ đang **mang bầu**, hoặc sinh em bé trong 12 tháng qua? | Ẩn câu này khi giới tính ở 0.5 là Nam. | Luồng bầu, sau sinh |
| 8 | Có bác sĩ nào dặn chủ **hạn chế vận động**, hoặc chỉ tập khi có người theo dõi không? | Kể cả lời dặn từ trước mà chủ vẫn đang theo. | Đỏ |

Câu "chấn thương" của bản mẫu chuyển hẳn sang 0.9 (xem D). [D], nội dung theo [S2][S4].

Câu 3 rộng hơn PAR-Q+: thêm khó thở bất thường và tim đập loạn, vì cả hai nằm trong danh sách triệu chứng của ACSM [S2] và là dấu hiệu dừng tập ở mục 4.

**Câu phụ** (chỉ hiện khi "Có" ở câu 2 hoặc 5; mượn cách làm của PAR-Q+ [S4]):

- Câu 2: "Huyết áp của chủ lúc nghỉ gần đây có từ 160/90 trở lên không?" Có / Không / **Không biết**. "Có" hoặc "Không biết" thì lên **đỏ**.
- Câu 5: "Bệnh của chủ đang ổn chứ? (uống thuốc đều, bác sĩ không dặn kiêng vận động)" Ổn / Chưa ổn / Không chắc. "Chưa ổn" hoặc "Không chắc" thì lên **đỏ**.
- Câu 5 có thêm ô chọn bệnh: tiểu đường, bệnh thận, khác. Tiểu đường và bệnh thận ở lại vàng nhưng **chỉ ra khỏi chế độ nhẹ khi đã hỏi bác sĩ** (theo ACSM đây là nhóm nên hỏi bác sĩ [S2]).

**B. Đường đi sau 0.8**

| Nhóm | Ai | 0.8a nói gì | Được tập gì |
|---|---|---|---|
| **Đỏ** | "Có" ở câu 1, 3, 4, 8; câu phụ ra đỏ; mổ dưới 12 tuần; mang bầu hoặc sau sinh mà chưa hỏi bác sĩ | "Chủ nên hỏi bác sĩ trước khi tập tạ." Hai lựa chọn: **"Tôi đã hỏi bác sĩ, được tập"** hoặc **"Tôi sẽ hỏi. Trong lúc chờ, cho tôi đi bộ"** | Chưa xác nhận: chỉ có buổi đi bộ nhẹ (1.7) và bài hướng dẫn kỹ thuật không tạ. Đã xác nhận: **mọi người nhóm đỏ đều vào chế độ nhẹ** (ACSM: sau khi bác sĩ cho phép thì bắt đầu nhẹ đến vừa rồi tăng dần [S2]); cách ra xem mục 3.2. Mổ, bầu, sau sinh theo mục C và E |
| **Vàng** | "Có" ở câu 2 hoặc 5 và câu phụ ổn | "Chủ nên hỏi bác sĩ khi tiện. Trong lúc chờ, chủ tập được ở chế độ nhẹ." | Chế độ nhẹ ngay. Chọn "Tôi đã hỏi bác sĩ, được tập" thì ra bài thường |
| **Xanh** | Toàn "Không" | Không hiện 0.8a | Bài thường, bắt đầu bằng giai đoạn học kỹ thuật |

Cơ sở:

- Nhóm đỏ khớp với nhánh "nên hỏi bác sĩ trước mọi cường độ" của ACSM (có triệu chứng; bệnh tim mạch đã biết) [S2], với ba câu PAR-Q+ nặng nhất (2, 3, 7) [S4], và với AHA [S7].
- Cho đi bộ trong lúc chờ khớp với WHO: hoạt động nhẹ không quá mức đi bộ nhanh thường không cần khám trước [S6].
- Nhóm vàng: huyết áp cao đơn thuần và bệnh xương khớp không nằm trong thuật toán ACSM [S2]; PAR-Q+ cho người có bệnh đã kiểm soát bắt đầu ở cường độ thấp đến vừa [S4]; AHA cho người huyết áp đã kiểm soát tập nhẹ đến vừa [S7].
- **Chỗ lệch với bản mẫu đã duyệt:** 0.8a hiện ghi "Trong lúc chờ, chủ vẫn có thể tập" cho mọi câu "Có". Với nhóm đỏ, câu này trái với ACSM và AHA. Đề xuất đổi như bảng trên. Đây là thay đổi sản phẩm: **cần người dùng duyệt**.
- App không kiểm được ai đã hỏi bác sĩ thật. Nút "Tôi đã hỏi bác sĩ" là lời tự khai; app ghi ngày xác nhận và hỏi lại sau 12 tháng (PAR-Q+ có giá trị tối đa 12 tháng [S4]) hoặc khi người dùng báo sức khoẻ thay đổi.

**C. Mới mổ** [D, tin cậy thấp]

- Câu 6 "Có": hỏi thêm ba ý ngắn: "Mổ cách đây bao lâu?" (dưới 12 tuần / 3–12 tháng); "Mổ gì?" (tim / thay khớp, cột sống, dây chằng / loại khác); "Bác sĩ mổ đã cho chủ tập lại chưa?".
- **Dưới 12 tuần**, mọi loại mổ, chưa được bác sĩ mổ cho tập: nhóm đỏ. Đã được cho tập: chế độ nhẹ tới hết tuần thứ 12 sau mổ, và mời chỉ vùng mổ ở 0.9 để app tránh.
- **3–12 tháng**, mổ tim, thay khớp, cột sống, tái tạo dây chằng: hiện dòng "Loại mổ này có lịch tập lại riêng. Chủ theo lịch của bác sĩ hoặc kỹ thuật viên phục hồi chức năng nhé"; chưa được cho tập thì nhóm đỏ, được cho tập thì chế độ nhẹ cho tới khi chủ xác nhận "được tập bình thường".
- **3–12 tháng**, loại mổ khác, đã được cho tập: bài thường, chỉ ghi vùng mổ ở 0.9. Chưa hỏi bác sĩ mổ: nhóm vàng.
- Vì sao 12 tuần: phần lớn chuyên gia chọn 2–4 tuần cho mổ bụng, một phần muốn 6–12 tuần [S31]; 12 tuần là mốc trên của ý kiến chuyên gia, cộng biên an toàn cho các loại mổ tôi không có nguồn. Kiêng quá lâu cũng không có bằng chứng ủng hộ [S32], nên **lời bác sĩ mổ luôn thắng luật này**.
- Mốc 12 tháng cho mổ tim, khớp, cột sống, dây chằng là [D]: tôi không tìm nguồn chung; AHA chỉ ghi rằng sau mổ tim mở xương ức chưa rõ thời điểm tối ưu [S7].

**D. Màn 0.9**

- Đổi tiêu đề phụ thành một câu hỏi đủ ý, gần câu 6 của PAR-Q+ [S4]: "12 tháng qua chủ có chấn thương, hoặc chỗ nào ở xương, khớp, gân, cơ hay đau khi vận động không?"
- Thêm nút **"Chỗ khác"** mở danh sách: cổ, khuỷu tay, hông, cổ chân, bàn chân, vết mổ (chỉ hiện khi câu 6 của 0.8 là "Có"). Giống danh sách của 1.2a để hai màn dùng chung dữ liệu.
- **Không có "Ngực"** ở 0.9 (đau ngực đã hỏi ở câu 3 của 0.8). Ở 1.2a và 1.4b, nút "Ngực" **vẫn giữ** trong "Chỗ khác" nhưng đổi việc: chạm là sang thẳng 6.1, không qua bước mức đau và kiểu đau. Đau ngực là triệu chứng tim mạch cho tới khi bác sĩ nói khác [S2][S28]. Người chỉ mỏi cơ ngực sau buổi tập dùng lối "Không có dấu hiệu nào, quay lại" của 6.1.
- Người đã khai mổ hoặc khai chấn thương mà chọn "Không đau chỗ nào": hỏi lại một câu "Chỗ mổ (chỗ chấn thương) giờ ổn hẳn rồi à?" trước khi cho qua.
- Số liệu ủng hộ danh sách vùng: vị trí chấn thương hay gặp khi tập tạ là vai, lưng dưới, gối, rồi khuỷu và cổ tay (`01` mục 9.1, R77).

**E. Mang bầu và sau sinh** [hướng: vừa; chi tiết: thấp]

1. Câu 7 "Có" → hỏi "Đang mang bầu" hay "Đã sinh" (và sinh thường hay mổ, cách đây mấy tuần).
2. **Đang mang bầu:**
   - Chưa hỏi bác sĩ sản: chỉ đi bộ và tập cơ đáy chậu, cho tới khi chọn "Bác sĩ đã đồng ý cho tôi tập" [S4][S7][S8].
   - Đã hỏi: vào **chế độ nhẹ suốt thai kỳ**, không có nút "bài thường" (đúng phương án A của TONG-HOP).
   - Khoá thêm: mục tiêu "Giảm mỡ" và "Sức mạnh 3–6 lần" không chọn được; không theo dõi cân nặng kiểu giảm cân.
   - Bỏ hoặc đổi bài: (a) **mọi bài nằm ngửa từ tuần 13** (đẩy ngực nằm → đẩy ngực ghế dốc hoặc máy ngồi; hip thrust nằm sàn → kéo cáp, RDL nhẹ; gập bụng nằm → bài đứng hoặc quỳ) [S6][S12], dù bằng chứng trực tiếp còn thiếu [S10]; (b) bài phải nín thở gồng bụng nặng, bài tới kiệt sức [S11 ghi đây là ý kiến chuyên gia]; (c) bài dễ ngã hoặc dễ va vào bụng: nhảy hộp, bước lên bục cao có tạ, tạ đòn kê trên bụng [S6][S12]; (d) nằm sấp.
   - Cường độ: "vẫn nói được cả câu khi đang tập" (Borg 12–14 theo ACOG [S9]).
   - Nhắc mỗi buổi: uống nước, tránh nóng, thấy không khoẻ thì dừng [S6][S12].
   - Dấu hiệu dừng và gọi bác sĩ sản, hiện ở 1.2 và 6.1 khi đang ở luồng bầu: ra máu, rỉ nước ối, cơn gò đau đều [TC], cộng các dấu hiệu chung của 6.1. **Danh sách này chưa đủ, xem mục 6.**
   - Nói thật trên màn: "Tạ Nhỏ chưa có chương trình riêng cho bà bầu. Đây là bài nhẹ đã bỏ các động tác nên tránh."
3. **Sau sinh:**
   - Dưới 6 tuần (sinh thường) hoặc chưa khám hậu sản; mổ lấy thai mà chưa được bác sĩ cho tập: chỉ đi bộ nhẹ và cơ đáy chậu [S6][S13][S14].
   - Sau đó: chế độ nhẹ tới ít nhất **12 tuần sau sinh** [D]; trong giai đoạn này bỏ gập bụng, plank và bài nhảy [S14].
   - Són tiểu khi tập, thấy nặng tức vùng chậu, bụng còn hở rõ sau 8 tuần: dừng bài gây ra và gặp bác sĩ hoặc kỹ thuật viên vật lý trị liệu [S14].
   - Câu hỏi 0.8 "sinh trong năm qua" vẫn giữ để bắt hết trường hợp, nhưng sau 12 tuần, đã khám, không triệu chứng thì được ra bài thường.

**F. Tuổi tối thiểu** [D, tin cậy thấp]

- Đề xuất: **0.5 nhận tuổi từ 16**. Dưới 16: "Tạ Nhỏ dành cho người từ 16 tuổi. Tuổi này tập tạ được, nhưng cần thầy hoặc người lớn có chuyên môn đứng cạnh."
- 16–17 tuổi được dùng với giới hạn: một ô xác nhận "Bố mẹ hoặc người giám hộ của em đồng ý" [S4]; không có mục tiêu "Sức mạnh 3–6 lần"; lời hứa tối đa 4 buổi; luôn giữ ít nhất 2 lần dư mỗi set; không hiện "sức nâng 1 lần ước tính"; lời nhắc "lần đầu làm bài mới, nhờ huấn luyện viên phòng tập xem giúp".
- Vì sao không phải 13: mọi nguồn đều đặt điều kiện có người đủ chuyên môn giám sát [S16][S17][S18]; app không thay được điều đó; tai nạn (rơi tạ, kẹp tay chân) nhiều nhất ở nhóm tuổi nhỏ và giảm dần theo tuổi [S17].
- Vì sao không bắt buộc 18: không nguồn nào nói 16–17 tuổi kém an toàn hơn người lớn mới tập khi theo đúng hướng dẫn. Nhưng nếu người dùng không muốn làm nhánh 16–17 thì **18 là lựa chọn gọn và an toàn hơn** (phương án B của TONG-HOP).
- Chưa tra: quy định của Việt Nam về tuổi tự đồng ý xử lý dữ liệu cá nhân, và nội quy tuổi của phòng tập. Người dùng nên kiểm tra trước khi chốt.

**G. Từ 65 tuổi** [tin cậy vừa]

- Toàn "Không" ở 0.8: **không** sang 0.8a, **không** tự bật chế độ nhẹ. Tuổi không phải tiêu chí của ACSM [S2]; WHO và NSCA đều khuyên người lớn tuổi tập cơ [S6][S21].
- Mặc định khác người trẻ [D]: giai đoạn học kỹ thuật ít nhất 8 tuần; khoảng số lần 10–15 [S21, TC]; mức tạ thử lấy cột thấp nhất (Q25); mỗi buổi có một bài thăng bằng hoặc bài một chân có vịn [S6]; luật vắng lâu lùi thêm một bậc [S22].
- Một dòng ở 0.15, không chặn: "Chủ từ 65 tuổi, Khăn cho bắt đầu chậm hơn một chút. Lâu rồi chủ chưa khám sức khoẻ thì nên khám một lần." Kèm nút nhỏ "Tập ở chế độ nhẹ".
- Chỗ này **lệch nhẹ với phương án A** của TONG-HOP ("từ 65 thì gợi ý chế độ nhẹ và hỏi bác sĩ"): bằng chứng chỉ ủng hộ khởi đầu chậm, không ủng hộ coi tuổi là lý do đi khám.

### 2.3 Cần chuyên gia xác nhận

Lời tiếng Việt của 8 câu; ngưỡng 160/90; danh sách nhóm đỏ; 12 tuần sau mổ; toàn bộ mục E; giới hạn cho 16–17 tuổi.

---

## 3. Q22 — Chế độ nhẹ

### 3.1 Bằng chứng

- ACSM: người có bệnh đã biết, sau khi bác sĩ cho phép, bắt đầu ở cường độ **nhẹ đến vừa** rồi tăng dần theo sức [S2]. ACSM không đưa trần số buổi.
- ACSM 2009: người mới tập **2–3 buổi/tuần**; tải ứng với 8–12 lần tối đa; tăng 2–10% khi làm dư 1–2 lần [S33].
- WHO: tập cơ **từ 2 ngày/tuần**; không có bằng chứng rằng tập cơ nhiều hơn thì lợi thêm theo liều [S6].
- AHA 2023 [S7]:
  - bắt đầu chương trình mới ở **40–60% sức tối đa**, rồi tăng dần tải, số set hoặc số buổi;
  - nhóm bệnh nhân: **tải nhẹ hơn, số lần nhiều hơn** để giảm rủi ro mà vẫn có lợi;
  - nên có ngày nghỉ giữa các buổi;
  - lợi ích lớn nhất đạt ở **30–60 phút tập kháng lực mỗi tuần**; một set 8–12 lần cho 8–10 bài, hai lần mỗi tuần, là đủ;
  - luật "2 cho 2": làm dư 2 lần trong 2 buổi liền thì tăng 2–10%;
  - **sau 6 tháng** tập đều, người không có chống chỉ định mới dùng tải nặng hơn (trên 80%);
  - huyết áp đã kiểm soát: cường độ nhẹ đến vừa với cách thở đúng; uống thuốc hạ áp thì thả lỏng lâu hơn;
  - máy có lẽ an toàn hơn tạ tự do cho người có hạn chế xương khớp, loãng xương nặng, bệnh thần kinh ngoại biên.
- PAR-Q+: người có bệnh đã kiểm soát: bắt đầu chậm, 20–60 phút, cường độ thấp đến vừa, **3–5 ngày/tuần** (gộp cả bài tim mạch) [S4].
- Thang gắng sức dựa trên số lần còn dư: mức 5–6 trên thang 10 ứng với **còn 4–6 lần** [S34].
- Đoán số lần còn dư **kém chính xác khi còn xa lúc kiệt sức**: sai khoảng 1 lần khi còn 0–5 lần, sai hơn 2 lần khi còn 7–10 lần [S36]. Người tập thường đoán **thấp hơn** thực tế gần 1 lần [S37]; một nghiên cứu khác thấy sai số 2,6–3,4 lần [S38]. Kinh nghiệm tập không làm đoán chính xác hơn trong ba nghiên cứu [S36][S37][S39]; riêng [S38] thấy có xu hướng chính xác hơn khi tập lâu.

Kết luận: nguồn cho hướng rõ (nhẹ đến vừa, 2–3 buổi cách ngày, tăng chậm, thở đều, ưu tiên máy). **Không nguồn nào cho trần "3 buổi", "RPE 6" hay "45 phút"**: đó là phép dịch sang số của app, nhãn [D].

### 3.2 Luật đề xuất

**Ai vào**

| Từ đâu | Vào chế độ nhẹ |
|---|---|
| Nhóm vàng ở 0.8a | Có, mặc định |
| Nhóm đỏ sau khi xác nhận "bác sĩ cho tập" (câu 1, 3, 4, 8 và câu phụ ra đỏ) | Có. Bệnh tim và câu 8 ở lại cho tới khi xác nhận lần hai "bác sĩ cho tập bình thường" |
| Mang bầu đã hỏi bác sĩ | Có, suốt thai kỳ |
| Sau sinh đã qua mốc 6–8 tuần | Có, tới ít nhất tuần 12 |
| Mổ dưới 12 tuần, đã được bác sĩ mổ cho tập | Có, tới hết tuần 12 |
| Người tự chọn ở Cài đặt hoặc ở 0.15 | Có |
| 65 tuổi trở lên, toàn "Không" | Không tự vào; chỉ gợi ý |
| 6.1 từng mở vì chóng mặt, ngất, đau ngực, tim đập loạn | Không: quay lại nhóm đỏ cho tới khi chọn "Đã đi khám" (xem Q24) |

**Chế độ nhẹ đổi gì** (mọi con số là [D], để trong cấu hình)

| Mục | Bài thường (người mới) | Chế độ nhẹ | Cơ sở |
|---|---|---|---|
| Lời hứa tuần | 2–6 | App **đề nghị tối đa 3 buổi tạ**, cách ngày; chọn nhiều hơn thì hỏi lại một lần rồi tôn trọng. Ngày còn lại gợi ý đi bộ | Người mới 2–3 buổi [S33]; từ 2 ngày [S6]; ngày nghỉ xen giữa [S7] |
| Số lần mỗi set | 8–12 | **10–15** | Tải nhẹ hơn, lần nhiều hơn [S7] |
| Điểm dừng set | Còn 2–3 lần | **Còn ít nhất 4 lần**; lời trên màn: "Dừng khi vẫn còn làm được thêm 4, 5 lần nữa và vẫn nói được cả câu" | Nhẹ đến vừa [S2][S7]; còn 4–6 lần = mức 5–6 [S34] |
| Kiệt sức, set "làm hết sức" | Không cho ở tạ đòn | **Không có ở bài nào** | [S7]; `01` mục 9.4 |
| Thở | Nhắc ở hướng dẫn | Nhắc ở mỗi bài: "Thở ra lúc đẩy hoặc kéo. Không nín thở." | [S7] |
| Số set | 2–3 | 2 tuần đầu 1–2 set, sau đó 2–3 | Một set đã có lợi [S7] |
| Nghỉ giữa set | 1–3 phút | **2–3 phút**, không có nút "bỏ qua, tập luôn" | [D]; khớp lời hứa "nghỉ lâu hơn" của 0.8a |
| Độ dài buổi | Theo 0.7 | **Tối đa 45 phút** phần tạ (60 phút cả khởi động và thả lỏng); 0.7 chọn 90 phút thì app tự cắt và nói rõ | 30–60 phút/tuần đã đạt phần lớn lợi ích [S7]; 20–60 phút [S4] |
| Thả lỏng cuối buổi | Tuỳ | 5 phút đi chậm, bắt buộc với người khai huyết áp | [S7] |
| Tăng tạ | Mọi set chạm đỉnh thì buổi sau lên một nấc | **Hai buổi liền** mọi set chạm đỉnh và tự chấm "Nhẹ" hoặc "Vừa" mới lên một nấc; nấc nào tăng quá 10% thì thêm số lần trước | "2 cho 2", 2–10% [S7][S33] |
| Check-in "Sung" | Có thể đẩy tạ | Không đẩy tạ, không thêm set | [D] |
| Kỷ lục | Ăn mừng kg (1.4e) | **Không ăn mừng kg**, không hiện "sức nâng 1 lần ước tính"; chỉ khen số buổi, chuỗi tuần, số lần | [D]; phương án A của TONG-HOP |
| Chọn bài | Theo dụng cụ | Ưu tiên máy, cáp, tạ tay. **Không**: tạ đòn đè lên người khi không có thanh chắn (đẩy ngực tạ đòn, squat gánh tạ), đẩy tạ đòn qua đầu, deadlift từ sàn, bài nhảy, bài gồng giữ lâu phải nín thở | Máy an toàn hơn cho nhóm này [S7]; danh sách bài cụ thể là [D] |
| Mục tiêu | Tăng cơ, sức mạnh, giảm mỡ | Mục tiêu "Sức mạnh 3–6 lần" tạm khoá | Tải nặng chỉ sau 6 tháng và khi không có chống chỉ định [S7] |
| Sức ép từ hội | Xếp hạng theo buổi | Mục tiêu tuần tính theo lời hứa đã hạ. Hội không thấy nhãn "chế độ nhẹ" | [D]; riêng tư như lý do nghỉ ở 6.3 |

**Cho người dùng thấy chế độ nhẹ đang chạy** (sửa U0-05): nhãn nhỏ ở 1.1; ở 1.3 dòng "vì sao khác mọi khi" ghi "Chế độ nhẹ: tạ nhẹ hơn, nghỉ lâu hơn, dừng sớm"; ở 1.4 câu đích đổi thành "dừng khi còn dư 4 lần".

**Ra khỏi chế độ nhẹ**

| Nhóm | Cách ra | Cơ sở |
|---|---|---|
| Bệnh tim, tiểu đường, bệnh thận, câu 8 | Chỉ khi chọn "Tôi đã hỏi bác sĩ, được tập bình thường" | ACSM: nhóm này cần bác sĩ cho phép trước khi lên cường độ mạnh, kể cả khi đã tập đều [S2][S3] |
| Huyết áp cao, bệnh lâu năm khác, uống thuốc đều; người từng "Có" ở câu 3, 4 hoặc câu phụ ra đỏ và **đã hỏi bác sĩ** | Xác nhận "bác sĩ cho tập bình thường"; **hoặc** đủ 12 tuần và 24 buổi, không lần nào mở 6.1, không báo triệu chứng: app hỏi một lần "Chủ muốn sang bài thường không? Vẫn nên hỏi bác sĩ khi tiện." | 3 tháng tập đều là mốc "người vận động đều" của ACSM [S2]; con số 24 buổi là [D] |
| Mang bầu | Không ra trong thai kỳ | Mục 2.2 E |
| Sau sinh, sau mổ | Qua mốc tuần 12, đã khám, 8 buổi gần nhất không triệu chứng | [D] |
| Tự chọn | Tắt lúc nào cũng được | — |

- Ra khỏi chế độ nhẹ **không nhảy thẳng** lên bài thường: 2 tuần chuyển tiếp, số lần về 8–12, tạ giữ nguyên, điểm dừng "còn 3 lần" [D].
- Tắt chế độ nhẹ ở Cài đặt khi đang thuộc nhóm phải có bác sĩ: hiện lại tấm 0.8a để xác nhận. App không khoá cứng; **mức ma sát này người dùng quyết**.

### 3.3 Cần chuyên gia xác nhận

Danh sách bài bị loại; ngưỡng "còn 4 lần"; có nên cho huyết áp cao tự ra sau 12 tuần không; người tiểu đường có cần dòng nhắc "đo đường huyết, mang theo đồ ngọt" [S7] không.

---

## 4. Q24 — Ngưỡng đau và dấu hiệu nguy hiểm

### 4.1 Bằng chứng

**Mô hình theo dõi đau**

- Gốc từ Thomeé 1997 (đau khớp bánh chè–đùi, nữ 15–28 tuổi) [S23]. Theo một tổng quan 2025: thang 0–10 chia ba vùng, **dưới 2 là an toàn, 2–5 là chấp nhận được, trên 5 là nguy cơ cao**, với điều kiện **đau lắng xuống vào sáng hôm sau**. Các ngưỡng này "được chọn theo kinh nghiệm lâm sàng của tác giả" và **chưa nghiên cứu nào so sánh chúng với ngưỡng khác** [S26].
- Silbernagel 2007 (gân gót, 38 người): nhóm vẫn chạy nhảy theo mô hình theo dõi đau **không xấu hơn** nhóm nghỉ hẳn 6 tuần đầu [S24].
- Smith 2017 (tổng quan hệ thống, đau cơ xương **mạn tính**): tập có đau cho kết quả ngắn hạn hơi tốt hơn tập không đau (mức hiệu ứng −0,27); trung hạn cũng nghiêng về tập có đau (−0,59, nhưng bằng chứng chất lượng thấp và mất ý nghĩa khi bỏ các thử nghiệm yếu); dài hạn không khác (0,01). Các thử nghiệm cho phép đau **tới 5/10**, miễn là hết vào sáng hôm sau hoặc trước buổi kế, không cứng khớp buổi sáng [S25].
- Giới hạn: tất cả là người **đã được chẩn đoán**, đau mạn tính, có kỹ thuật viên theo dõi. Người mới tự tập với một cơn đau chưa rõ nguyên nhân là hoàn cảnh khác. Vì vậy `01` mục 9.5 đã chọn ngưỡng chặt hơn (3 và 5); tài liệu này giữ hướng đó.
- Một số thử nghiệm không dùng ngưỡng số mà dùng phản ứng sau buổi: "không đau tăng kéo dài quá 24 giờ" [S26].

**Lưng dưới**

- Hướng dẫn vật lý trị liệu Mỹ 2021 [S27]: nên dùng bài tập cho đau lưng cấp và mạn (tập sức mạnh và sức bền cơ thân, tập chung); không nên giáo dục theo kiểu khuyên nằm nghỉ lâu hoặc làm người bệnh sợ; cần sàng lọc dấu hiệu cờ đỏ trước.
- NHS: giữ vận động; cờ đỏ cấp cứu là tê hoặc yếu hai chân, tê vùng kín, rối loạn tiểu tiện (`01` R84).

**Nhói, tê, lan so với âm ỉ**

- Tôi **không tìm được** nghiên cứu nào chứng minh "kiểu đau" tự báo dự đoán được tổn thương ở người tập tạ. Cách chia này là quy ước lâm sàng: tê, châm chích không hết, mất cảm giác, đau đột ngột dữ dội, khớp kẹt hoặc sụm nằm trong danh sách "đi khám sớm" của NHS cho vai, gối, lưng (`01` R84–R86). Tin cậy thấp đến vừa.

**Dấu hiệu toàn thân**

- AHA, dấu hiệu nhồi máu cơ tim [S28]: tức ngực ở giữa ngực kéo dài hơn vài phút hoặc hết rồi lại bị; khó chịu ở tay, lưng, cổ, hàm, bụng; **khó thở, có hoặc không kèm tức ngực**; vã mồ hôi lạnh, buồn nôn, **tim đập nhanh hoặc không đều**, mệt bất thường, choáng. Phụ nữ có thể có triệu chứng ít điển hình hơn (lo lắng, nôn, mệt lạ). "Gọi cấp cứu khi có bất kỳ triệu chứng nào."
- AHA 2023 [S7]: chóng mặt, khó thở quá mức, đau tức ngực, hồi hộp khi tập cần được **khám ngay**, và ngừng tập cho tới khi bác sĩ cho phép.
- ACSM [S2][S3]: các triệu chứng trên, dù ở mức nào, là lý do ngừng tập và đi khám.
- NHS, hồi hộp [S29]: gọi cấp cứu nếu hồi hộp không hết, hoặc kèm đau ngực, khó thở, choáng, ngất.
- Hướng dẫn đau ngực AHA/ACC 2021 [S30]: tôi chỉ đọc được abstract (viết cho bác sĩ); không trích con số nào từ đó.

### 4.2 Luật đề xuất

Dùng đúng năm bậc và các kiểu đau đang có ở 1.2a và 1.4b. "Vùng đó" = mọi bài dùng vùng đau.

**A. Trước buổi (1.2a)**

| Mức · kiểu | App làm gì | Nhãn |
|---|---|---|
| **Ngực**, mọi mức, mọi kiểu | Không coi là đau cơ. Sang **6.1** (khung "trước buổi") | [S2][S7][S28] |
| Nhói, buốt; tê; lan ra; mọi mức | Không tập vùng đó hôm nay, xem 6.2. Các vùng khác tập được | [D], `01` 9.5 |
| **Hơi ê 1–2**, âm ỉ | Tập bình thường, ghi lại. Không kích hoạt luật hạ nấc | Vùng "an toàn" [S26] |
| **Đau nhẹ 3–4**, âm ỉ | Tập, bài dùng vùng đó hạ một nấc tạ, biên độ ngắn hơn, không tăng tạ hôm nay | Vùng "chấp nhận được" [S26], chặt hơn [D] |
| **Đau vừa 5–6**, âm ỉ | Đổi sang bài cùng kiểu không đau (khi làm thử chỉ ở mức 0–2). Không có thì bỏ nhóm bài đó hôm nay | Mép vùng "nguy cơ cao" [S26][S25] |
| **Đau nhiều 7–8**, mọi kiểu | **Không tập vùng đó hôm nay.** Mời xem 6.2. Vùng khác vẫn tập được | [D]; trên 5 là nguy cơ cao [S26] |
| **Rất đau 9–10**, mọi kiểu | **Hôm nay nghỉ tạ** (cho chọn đi bộ nhẹ nếu vùng đau không cản), và "nên đi khám". Không tốn phép nếu chỉ nghỉ hôm nay (F19) | [D] |

Thêm ở đầu tấm 1.2a dòng hổ phách của 1.4b: "Đau ngực, chóng mặt, khó thở, tim đập loạn? **Dừng ngay**" (F6).

**B. Giữa buổi (1.4b)**

| Mức · kiểu | Làm ngay | Phần còn lại của buổi |
|---|---|---|
| **Ngực**; hoặc chóng mặt, sắp ngất, khó thở quá mức, tim đập loạn | Sang **6.1** | Kết thúc buổi |
| Nghe "rắc", sưng nhanh, khớp lệch, không chịu được lực | 6.1 nhóm ba | Dừng vùng đó; đi khám sớm |
| Nhói, buốt; tê, lan | Dừng bài, không tập vùng đó nữa, xem 6.2 | Vùng khác tập được |
| **1–2**, âm ỉ, đứng yên | Ghi lại, tập tiếp | Bình thường |
| **3–4**, âm ỉ | Chỉnh ngay: giảm tạ khoảng 20% (làm tròn xuống nấc gần nhất), xuống chậm 3 giây, biên độ ngắn hơn. Sau một set vẫn 3–4 hoặc tăng: coi như bậc 5–6 | Không tăng tạ bài đó |
| **5–6**, hoặc **đau tăng dần sau mỗi lượt** ở bất kỳ mức nào | Dừng bài. Đổi sang bài cùng kiểu không đau; không có thì bỏ | Các bài sau dùng vùng đó: hạ một nấc |
| **7–8**, mọi kiểu | Dừng bài, **không tập vùng đó nữa hôm nay**, xem 6.2 | Vùng khác tập được |
| **9–10**, mọi kiểu | Dừng bài; nút chính "Kết thúc buổi"; khuyên đi khám | Tính buổi theo luật 1.4g; không gọi là thất bại |

Giảm 20% ngay trong buổi lấy từ `01` mục 9.5 (R82: thường phải giảm nhiều hơn mình muốn). Tin cậy thấp.

**C. Sáng hôm sau**

Mọi báo đau từ 3 trở lên: lần mở app kế tiếp hỏi đúng một câu "Chỗ [vùng] hôm qua giờ sao rồi?" — Hết / Như cũ / Đau hơn.

- Hết, hoặc về mức thường ngày: tiếp tục theo mục D.
- Như cũ hoặc đau hơn (đau không lắng trong 24 giờ [S25][S26]): buổi kế hạ thêm một nấc và bớt một set cho vùng đó, hoặc giữ bài thay thế.
- Vẫn đau sau **14 ngày** dù đã chỉnh: khuyên đi khám (6.2); khoá bài nặng cho vùng đó. Bộ đếm 14 ngày **chỉ chạy ở ngày có check-in** (F14).

Trả lời câu hỏi mở của TONG-HOP: vùng đã khai ở 0.9 **không** bị hỏi lại mỗi ngày. App chỉ tự hỏi khi vùng đó có báo đau trong 14 ngày gần nhất hoặc đang có câu hỏi sáng hôm sau. Ngày thường, dòng "Đau hôm nay" ở 1.2 vẫn bấm được nhưng không bắt buộc [D].

**D. Lần sau: ghép với luật đã duyệt "hạ một nấc, 2 buổi không đau chạm đỉnh số lần mới thử lại mức cũ"**

Hai việc khác nhau, không mâu thuẫn:

- **Trong buổi đang đau:** giảm khoảng 20% và xuống chậm, để làm xong buổi mà đau không tăng.
- **Từ buổi sau** (luật đã duyệt):

| Báo đau hôm đó | Buổi sau bắt đầu ở | Về mức cũ khi | Tăng tạ lại khi |
|---|---|---|---|
| 1–2 | Mức cũ. Luật không kích hoạt | — | Bình thường |
| 3–4 | **Mức cũ trừ một nấc** | 2 buổi liền có bài đó, không đau (không báo, hoặc chỉ 1–2 không tăng), mọi set chạm đỉnh số lần | Sau khi đã về mức cũ và qua một buổi không đau |
| 5–6, hoặc đau tăng dần | Giữ **bài thay thế**. Sáng hôm sau "Hết" thì buổi kế thử lại bài gốc ở mức cũ trừ khoảng 20% (hai nấc) | Như trên, mỗi lần lên một nấc | Như trên |
| 7–10, hoặc nhói, tê, lan | Bài gốc bị khoá. Mở lại khi chọn "Hết đau" ở 5.7 hoặc "Đã đi khám"; thử lại ở khoảng một nửa mức cũ, 2 set | Mỗi buổi không đau lên một nấc | Khi về mức cũ |

- Đau lại ở mức đã hạ: hạ thêm một nấc hoặc đổi bài; không đếm tiếp "2 buổi".
- Câu ở 1.4b mức 3–4 (sửa F2): "Giảm tạ còn 10 kg và xuống chậm 3 giây. Lần sau Khăn bắt đầu thấp hơn một nấc; hai buổi không đau thì thử lại mức cũ."
- Buổi bị chi phối bởi luật này **không tính** vào bộ đếm chững (mục E).

**E. Đếm "chững"** [D, không có nguồn]

- Sửa lỗi "tuần nghỉ ốm bị tính là chững": đếm theo **lần tập bài đó**, không theo tuần lịch.
- Một lần tập được tính khi là buổi bình thường: không phải vùng đỏ, không buổi rút gọn, không tuần giảm tải, không đang hạ nấc vì đau, không phải buổi đầu sau khi vắng từ 11 ngày trễ trở lên, không ở chế độ nhẹ.
- "Chững" = **ít nhất 4 lần tập tính được liên tiếp** mà không tăng tạ và không tăng tổng số lần, **và** các lần đó trải qua **ít nhất 3 tuần có tập** (tuần nghỉ có phép, tuần 0 buổi không tính).
- Vì sao hai điều kiện: người tập bài đó 2 lần/tuần đạt 4 lần sau 2 tuần (quá sớm so với "3 tuần" đã duyệt); người tập 1 lần/tuần cần 4 tuần. Điều kiện kép giữ đúng ý "khoảng 3 tuần".
- Khoá cấu hình: `plateau.min_exposures = 4`, `plateau.min_training_weeks = 3`.
- Khi `goal = fat_loss`: giữ được tạ là đạt, không gọi là chững (`01` mục 5.3).
- Hành động sau khi chững ("giữ tạ thêm 2 buổi rồi đổi số set, số lần") là luật tập, theo `01` mục 5.3; không có lý do an toàn để đổi.

**F. Màn 6.1**

- Luật vào: **ngực ở bất kỳ mức nào**; chóng mặt, sắp ngất, khó thở quá mức, tim đập loạn ở bất kỳ mức nào; mọi nút "Dừng ngay". Không mức đau nào dẫn tới kết quả "tập bình thường" cho các dấu hiệu này.
- Nhóm đỏ (Gọi 115): giữ; thêm "**khó thở nặng, không nói hết câu**" và "**ngất**" [S28][S29].
- Nhóm hai (chóng mặt, sắp ngất, khó thở, tim đập loạn): bản mẫu ghi "Dừng, ngồi xuống nghỉ. Nghỉ mà không hết thì đi khám." Đề xuất đổi thành: "**Dừng buổi hôm nay.** Ngồi hoặc nằm nghỉ, có người ở cạnh. Kèm đau ngực, ngất, hoặc nghỉ khoảng 10 phút không đỡ: gọi 115. Đỡ rồi cũng nên đi khám trước khi tập lại." Mốc 10 phút là [D]; hướng theo [S7][S28][S29].
- Sau một lần 6.1 vì ngất, đau ngực hoặc tim đập loạn: lần mở sau chọn "Ổn rồi" thì app vẫn nói "Chủ nên đi khám trước khi tập tạ lại"; người dùng thành nhóm đỏ của mục 2.2 B cho tới khi chọn "Đã đi khám". Chóng mặt nhẹ một lần, hết nhanh, có lý do rõ (đứng dậy nhanh, đói, nóng): cho tập lại ở chế độ nhẹ 2 buổi [D].
- Thêm một dòng cho phụ nữ: "Mệt lạ, buồn nôn, khó thở bất thường cũng có thể là dấu hiệu tim" [S28].
- Số 115: chưa tra nguồn riêng (như `01` mục 9.3).

### 4.3 Cần chuyên gia xác nhận

Mọi ngưỡng trong bảng A và B; mốc 14 ngày; mốc 10 phút; cách hạ tạ ở mục D; có cần phân biệt đau mạn tính đã chẩn đoán (được phép tới 5/10) với đau mới không.

---

## 5. Q25 — Mức tạ mở đầu, học kỹ thuật, vắng lâu

### 5.1 Bằng chứng

- ACSM 2009: người mới (chưa tập, hoặc **đã nghỉ nhiều năm**) dùng tải ứng với 8–12 lần tối đa; tăng 2–10% khi làm dư 1–2 lần; 2–3 buổi/tuần [S33].
- AHA 2023: bắt đầu ở 40–60% sức tối đa; tải nặng chỉ sau 6 tháng tập đều [S7].
- Sức nâng tối đa một lần **không ổn định ở người mới**, nên không nên tính tạ theo phần trăm của nó; cách dựa trên số lần còn dư tự điều chỉnh theo từng set [S34].
- Người tập (mới hay lâu) đoán số lần còn dư kém khi còn xa điểm kiệt sức, và thường đoán thấp [S36][S37][S38]. Vì vậy app nên hỏi **ba mức bằng lời**, không hỏi con số.
- **Không có bảng mức tạ mở đầu theo giới tính và cân nặng nào được kiểm chứng về an toàn.** Các "bảng chuẩn sức mạnh" trên mạng là thống kê của người đã tập, không phải mức khởi đầu.
- Độ dài giai đoạn học kỹ thuật: không nguồn nào cho con số. ACSM chỉ định nghĩa trung cấp là "khoảng 6 tháng tập đều" [S33]; `01` mục 2.2 chọn 4–8 tuần là [D].
- Ngừng tập: sức mạnh giảm theo thời gian nghỉ, có quan hệ liều–đáp ứng; giảm nhiều hơn ở người trên 65 tuổi và người ít vận động [S22]. Sức mạnh giữ được tới khoảng 3 tuần; nghỉ 10 tuần thì lấy lại nhanh trong khoảng 5 tuần (`01` R44–R46). Con số "50–60%, 2–3 set, 2–4 tuần" là kinh nghiệm huấn luyện (`01` R37), không phải thử nghiệm.

### 5.2 Luật đề xuất

**A. Mức tạ mở đầu cho người chưa có lịch sử**

Nguyên tắc: bắt đầu ở mức **chắc chắn nhẹ**, rồi dò lên bằng câu trả lời của người tập.

1. **Mức thử** (set đầu tiên của mỗi bài, lần đầu gặp bài đó):

| Dụng cụ | Cột thấp: Nữ, "Không muốn nói", bỏ trống cân, dưới 50 kg, từ 65 tuổi, chế độ nhẹ | Cột cao: Nam từ 50 kg |
|---|---|---|
| Tạ tay, bài thân trên | 2 kg mỗi tay (hoặc cặp nhẹ nhất phòng có) | 4 kg mỗi tay |
| Tạ tay, bài chân và hông (ôm một quả) | 4–5 kg | 8 kg |
| Máy, cáp | Nấc thấp nhất | Nấc thứ hai |
| Tạ đòn | 4 tuần đầu không dùng: đổi sang bản tạ tay hoặc máy | Chỉ thanh trống, và chỉ khi thanh từ 15 kg trở xuống hoặc có thanh chắn an toàn |
| Bài trọng lượng cơ thể | Bản dễ nhất (chống đẩy kê cao, squat xuống ghế) | Bản dễ nhất |

   Tất cả là [D], không có nguồn. Giới tính và cân nặng chỉ dùng để chọn một trong hai cột. Thiếu thông tin thì luôn lấy cột thấp (đúng lời hứa của 0.5).

2. **Dò lên trong buổi 1 và 2** ("buổi làm quen"): làm 10 lần, app hỏi một câu ba lựa chọn:
   - **Nhẹ** — "còn làm được 5 lần nữa trở lên" → set sau lên một nấc;
   - **Vừa** — "còn 2–4 lần" → giữ;
   - **Nặng** — "còn 0–1 lần, hoặc động tác bị xấu đi" → set sau xuống một nấc.

   Giới hạn: mỗi bài lên tối đa 2 nấc trong một buổi; 2 buổi đầu **không để set nào rơi vào "Nặng"** (mục tiêu là còn 4–6 lần, mức 5–6 trên thang 10 [S34]); tối đa 2 set mỗi bài.
3. **Từ buổi 3:** theo `01` (8–12 lần, còn 2–3 lần, tăng theo double progression). Mức đầu tiên ghi được là **mốc gốc**, không phải kỷ lục; kỷ lục chỉ tính từ buổi 3 (khớp F11).
4. **Người chọn "Đã tập":** lần đầu gặp mỗi bài chính, hỏi "Gần đây chủ làm bài này mấy kg, mấy lần?". Bắt đầu ở mức khai trừ một nấc, buổi đầu dừng khi còn 3 lần. Không nhớ: dùng quy trình người mới với cột cao. Hỏi thêm ở 0.6: "Lần gần nhất chủ tập đều là khi nào?"; nghỉ trên 8 tuần thì áp bảng vắng lâu (mục C); **nghỉ nhiều năm thì coi là người mới**, đúng định nghĩa ACSM [S33].
5. Mọi lần **gặp một bài mới** về sau (đổi bài, đổi phòng): chạy lại bước 1–2 cho riêng bài đó trong 2 lần tập đầu.

**B. Giai đoạn học kỹ thuật** [D]

- Kết thúc khi đủ **cả hai**: 4 tuần có tập (tuần nghỉ có phép và tuần 0 buổi không tính) **và** 8 buổi tạ.
- Chưa đủ 8 buổi sau 4 tuần: tự kéo dài, không ăn mừng ở 6.8. Sau 8 tuần lịch mà vẫn chưa đủ 8 buổi: giữ luật học kỹ thuật cho tới buổi thứ 8, không khen "đã quen động tác".
- Từ 65 tuổi và chế độ nhẹ: tối thiểu 8 tuần và 12 buổi.
- Nút "Học kỹ thuật thêm 2 tuần" ở 6.8 giữ nguyên.
- Đổi trình độ giữa chừng: sang "Đã tập" thì thoát giai đoạn này, nhưng mỗi bài chính vẫn qua câu hỏi mức đang nâng (mục A.4). Sang "Mới tập" thì bắt đầu đếm lại từ đầu.
- Vì sao 8 buổi: với lịch A/B, 8 buổi nghĩa là mỗi bài được làm khoảng 4 lần, tức 2 lần dò mức và 2 lần tập thật. Đây là lập luận, không phải số liệu.

**C. Quay lại sau khi vắng**

Giữ cách tính "số ngày trễ so với lịch" của `01` mục 5.5 và chốt một con số cho mỗi dòng, để 6.4 không còn ba số khác nhau:

| Trễ lịch | Tạ | Số set | Ghi chú |
|---|---|---|---|
| 0–3 ngày | Như thuật toán | 100% | — |
| 4–10 ngày | Giữ mức buổi trước | 100% | Sức mạnh giữ được tới khoảng 3 tuần (`01` R46) |
| 11–21 ngày | **−10%** | 100%, buổi đầu dừng sớm hơn 1 lần | [D] |
| 22–56 ngày | **−25%** (làm tròn xuống nấc) | 2/3 số set trong tuần đầu | [D]; giữa hai mốc của `01` |
| 57–180 ngày | **Một nửa** mức cũ | 2 set mỗi bài; dừng khi còn 4–5 lần; 2–4 tuần lên dần | `01` R37 (kinh nghiệm huấn luyện); chiều hướng theo [S22] |
| Trên 180 ngày | Coi như người mới: chạy lại mục A với mức thử, học kỹ thuật rút gọn 4 buổi | 2 set | Định nghĩa người mới của ACSM gồm cả người nghỉ nhiều năm [S33]; mốc 180 ngày là [D] |

- Từ 65 tuổi: lùi thêm một dòng (ví dụ trễ 11–21 ngày thì dùng dòng 22–56) [D, theo S22].
- Vắng vì ốm, chấn thương hoặc mổ: lần đầu quay lại, 6.4 hỏi "Chỗ đau giờ sao rồi?" (sang 5.7) và "Từ lần trước tới giờ sức khoẻ chủ có gì thay đổi không?". Có thay đổi thì làm lại 0.8 [S4].
- Trong giai đoạn lên dần: không kỷ lục, không đếm chững, lời trên màn nhắc "nghỉ ngắn không làm mất thành quả" (`01` R45).

### 5.3 Cần chuyên gia xác nhận

Bảng mức thử (nhất là 2 kg và 4 kg); việc không cho người ở cột thấp dùng tạ đòn trong 4 tuần đầu; các phần trăm của bảng C.

---

## 6. Cần bác sĩ hoặc chuyên gia xác nhận

Mỗi dòng trả lời được bằng Đồng ý / Sửa thành…

### 6.1 Rà trước: tám mục ảnh hưởng an toàn nhiều nhất

- [ ] **Nhóm đỏ** gồm: bệnh tim; đau tức ngực, khó thở bất thường, tim đập loạn; ngất hoặc chóng mặt mất thăng bằng; bác sĩ dặn hạn chế; bệnh chưa kiểm soát; huyết áp từ 160/90 hoặc không biết. Thừa hay thiếu?
- [ ] Trong lúc chờ hỏi bác sĩ, nhóm đỏ **chỉ được đi bộ nhẹ**. Hợp lý không?
- [ ] Tiểu đường và bệnh thận **đã ổn** được tập ngay ở chế độ nhẹ khi chưa hỏi bác sĩ (ACSM khuyên hỏi trước). Chấp nhận, hay đưa lên nhóm đỏ?
- [ ] **Mang thai:** danh sách đầy đủ dấu hiệu phải dừng tập và chống chỉ định theo ACOG 804 (tôi không mở được bản gốc; mới có ba dấu hiệu: ra máu, rỉ ối, cơn gò đau đều).
- [ ] **Sau sinh:** 6–8 tuần mới tập tạ nhẹ, 12 tuần mới ra bài thường; mổ lấy thai cần bác sĩ cho phép. Đúng với thực hành ở Việt Nam không?
- [ ] **Bảng ngưỡng đau** mục 4.2 A và B: 3–4 chỉnh bài, 5–6 đổi bài, 7–8 dừng vùng đó, 9–10 nghỉ buổi; nhói, tê, lan thì dừng vùng đó ở mọi mức.
- [ ] **Màn 6.1:** lời mới của nhóm "chóng mặt, sắp ngất, khó thở, tim đập loạn", mốc 10 phút, và việc bắt buộc "đã đi khám" sau khi ngất, đau ngực hoặc tim đập loạn.
- [ ] **Chế độ nhẹ:** ngưỡng "dừng khi còn ít nhất 4 lần" và danh sách bài bị loại (tạ đòn đè lên người, đẩy tạ đòn qua đầu, deadlift từ sàn, bài nhảy, gồng giữ lâu).

### 6.2 Nếu còn thời gian

**Sàng lọc**

- [ ] Lời tiếng Việt của 8 câu ở mục 2.2 A dễ hiểu, không bỏ sót ý nào của PAR-Q+.
- [ ] Câu 3 gộp thêm khó thở bất thường và tim đập loạn: lời có dễ hiểu không, có nên tách thành câu riêng?
- [ ] Mổ: 12 tuần cho mọi loại mổ; mổ tim, thay khớp, cột sống, dây chằng theo bác sĩ mổ trong 12 tháng. Mốc nào nên đổi?
- [ ] 16–17 tuổi: các giới hạn ở mục 2.2 F đủ chưa, hay nên lấy 18?

**Mang bầu và sau sinh**

- [ ] Bỏ bài nằm ngửa từ tuần 13 (WHO) hay từ tuần 16–20?
- [ ] Danh sách bài bị loại ở mục 2.2 E có thừa, thiếu gì?
- [ ] App có nên nói thẳng "chưa có chương trình cho bà bầu, nên tập với người hướng dẫn" thay vì ra bài không?

**Chế độ nhẹ**

- [ ] 10–15 lần, nghỉ 2–3 phút, tối đa 45 phút.
- [ ] Người huyết áp cao: có bài nào cần cấm thêm (đầu thấp hơn tim, đạp đùi nặng) không?
- [ ] Người tiểu đường: có cần dòng nhắc đo đường huyết và mang đồ ngọt không?
- [ ] Người loãng xương: có cần cấm gập và xoay cột sống có tải không? (tôi chưa tra nguồn)
- [ ] Huyết áp cao đã kiểm soát được tự ra khỏi chế độ nhẹ sau 12 tuần và 24 buổi không triệu chứng. Đồng ý không?

**Đau**

- [ ] Nhói 1–2 thoáng qua có nên được tập tiếp không?
- [ ] Hạ tạ lần sau: một nấc cho 3–4; khoảng 20% cho 5–6; một nửa sau 7–10.
- [ ] Mốc 14 ngày thì khuyên đi khám, cho mọi vùng.
- [ ] Người có đau mạn tính **đã được chẩn đoán và đang tập phục hồi**: có cho ngưỡng rộng hơn (tới 5/10) theo lời kỹ thuật viên của họ không?

**Màn 6.1**

- [ ] Số cấp cứu 115 và lời dặn trong lúc chờ.

**Mức tạ và quay lại**

- [ ] Mức thử 2 kg và 4 kg mỗi tay; không tạ đòn 4 tuần đầu cho cột thấp.
- [ ] Bảng vắng lâu: −10%, −25%, một nửa, trên 180 ngày coi như mới.

### 6.3 Việc người dùng phải quyết (không phải chuyên môn)

- Tuổi tối thiểu 16 hay 18; nếu 16 thì có nhận trần 4 buổi cho 16–17 tuổi không.
- Chế độ nhẹ tự cắt buổi 90 phút xuống 45 phút: chấp nhận không.
- Luật đau từ bậc 5 trở lên ở đây chặt hơn bản mẫu đã duyệt (7–10 dừng vùng đó; bài thay thế giữ sang buổi sau): chấp nhận không.
- Có chấp nhận nhóm đỏ không được tập tạ cho tới khi tự xác nhận đã hỏi bác sĩ không (hiện 0.8a cho tập ngay).
- Mức ma sát khi tự tắt chế độ nhẹ.

---

## 7. Chỗ bằng chứng yếu hoặc trái nhau

1. **Tuổi tối thiểu:** không nguồn nào cho con số cho việc tự tập. Mọi hướng dẫn về người trẻ đều giả định có giám sát. 16 là lựa chọn sản phẩm.
2. **Trần 3 buổi và ngưỡng "còn 4 lần":** nguồn chỉ nói "nhẹ đến vừa" và "2–3 buổi cho người mới". PAR-Q+ còn cho phép 3–5 ngày/tuần (gộp cả bài tim mạch). Con số của app là phép dịch.
3. **Ai phải hỏi bác sĩ:** ACSM và PAR-Q+ **không khớp nhau**. ACSM bỏ qua huyết áp cao, xương khớp, thuốc, tuổi; PAR-Q+ hỏi cả. ACSM đưa tiểu đường chưa vận động đi hỏi bác sĩ; PAR-Q+ cho qua nếu đã kiểm soát. Tài liệu này lấy phần chặt của mỗi bên cho nhóm đỏ và phần lỏng cho nhóm vàng.
4. **Sàng lọc có cứu được ai không:** ACSM tự ghi là thiếu bằng chứng rằng đi khám trước khi tập làm giảm biến cố tim; mọi công cụ đều báo quá tay (33–68% người lớn bị đưa đi khám).
5. **Nằm ngửa và nín thở khi mang thai:** WHO và NHS khuyên tránh nằm ngửa; tổng quan hệ thống nói chưa đủ bằng chứng theo hướng nào; mốc thời gian cũng khác nhau ("sau ba tháng đầu" so với "cuối thai kỳ, quá vài phút"). Lời khuyên tránh nín thở là ý kiến chuyên gia; khảo sát trên người tập nặng không thấy hại.
6. **Sau mổ:** không có hướng dẫn chuẩn; ý kiến chuyên gia từ 2 tuần tới 6 tháng. 12 tuần là con số thận trọng tự chọn.
7. **Ngưỡng đau:** mô hình 2 và 5 do tác giả chọn theo kinh nghiệm, chưa từng được kiểm chứng so với ngưỡng khác; mọi thử nghiệm đều trên người đau mạn tính có kỹ thuật viên theo dõi. Ngưỡng 3, 5, 7 của app là [D].
8. **Nhói và âm ỉ:** không tìm được nghiên cứu ủng hộ việc dùng kiểu đau tự báo để quyết định tập hay dừng.
9. **Chóng mặt, tim đập loạn:** AHA nói "khám ngay và ngừng tập tới khi bác sĩ cho phép"; bản mẫu 6.1 đang nhẹ hơn ("nghỉ mà không hết thì đi khám"). Đề xuất theo AHA; mốc 10 phút là tự chọn.
10. **Đoán số lần còn dư:** chính xác khi gần kiệt sức, kém khi còn xa. Mà chế độ nhẹ và buổi làm quen lại yêu cầu dừng xa điểm kiệt sức. Vì vậy app hỏi ba mức bằng lời và dựa thêm vào luật tăng chậm.
11. **Bảng mức tạ mở đầu, độ dài học kỹ thuật, cách đếm chững, phần trăm khi vắng lâu:** không có nguồn có thẩm quyền. Tất cả là [D].
12. **Người từ 65 tuổi:** bằng chứng **không** ủng hộ việc coi tuổi là lý do đi khám hay mặc định chế độ nhẹ; điều này lệch nhẹ với phương án A của TONG-HOP.

### Khác với `01-programming.md` và các màn đã duyệt ở đâu

Để không có hai bộ số cùng tồn tại, khi chốt tài liệu này cần sửa các chỗ sau (tôi chưa sửa file nào khác):

| Chỗ | Đang ghi | Tài liệu này đề xuất |
|---|---|---|
| `01` mục 9.5, 9.7, 10 (`pain.stop_at`) | Từ 5 trở lên: đổi bài, một bậc duy nhất | Thêm bậc 7–8 (dừng vùng đó) và 9–10 (nghỉ buổi); thêm câu hỏi sáng hôm sau |
| `01` mục 9.7 "Trở lại" | 2 buổi ≤ 2/10 rồi tăng 5–10% mỗi buổi | Theo luật đã duyệt ở CLAUDE.md: hạ một nấc, 2 buổi không đau chạm đỉnh số lần (mục 4.2 D) |
| `01` mục 5.5 | 22–56 ngày: −20% đến −30%; trên 56 ngày: 50–60% | Chốt −25% và một nửa; thêm dòng trên 180 ngày |
| `01` mục 5.3 và CLAUDE.md "Chững từ 3 tuần" | 3 buổi liền (LP) hoặc 3–4 tuần lịch | Ít nhất 4 lần tập tính được và 3 tuần có tập |
| `01` mục 9.2 | Mọi câu "Có" đều được tập nhẹ đến vừa | Tách nhóm đỏ (chỉ đi bộ khi chờ) và nhóm vàng |
| `01` mục 9.3 và màn 6.1 | Chóng mặt, tim đập loạn: nghỉ, không hết thì đi khám | Kết thúc buổi; đi khám trước khi tập lại |
| Màn 0.8 | 7 câu, tim gộp huyết áp, mổ gộp chấn thương | 8 câu và câu phụ |
| Màn 0.8a | "Trong lúc chờ, chủ vẫn có thể tập" cho mọi trường hợp | Chỉ đúng với nhóm vàng |
| Màn 0.9, 1.2a, 1.4b | Bốn vùng; "Ngực" là một chỗ đau cơ; 5–10 âm ỉ chỉ đổi bài | Thêm "Chỗ khác"; "Ngực" sang 6.1; ngưỡng mới |
| Màn 0.5 | Tuổi 13–90 | Từ 16 |
| Màn 6.8 | Hết học kỹ thuật ở đầu tuần tập thứ 5 | Thêm điều kiện đủ 8 buổi |

---

## 8. Nguồn

Ghi chú: "toàn văn" = đã đọc toàn văn trong phiên này; "abstract" = chỉ đọc được abstract; "thứ cấp" = đọc qua nguồn khác.

**Sàng lọc**

- [S1] Riebe D và cs. Updating ACSM's Recommendations for Exercise Preparticipation Health Screening. Med Sci Sports Exerc 2015;47(11):2473–9. Abstract. https://pubmed.ncbi.nlm.nih.gov/26473759/
- [S2] Whitfield GP và cs. Applying the ACSM Preparticipation Screening Algorithm to U.S. Adults: NHANES 2001–2004. Med Sci Sports Exerc 2017. Toàn văn; chép lại thuật toán ACSM cùng mọi chú thích. https://pmc.ncbi.nlm.nih.gov/articles/PMC7059860/
- [S3] ACSM Scientific Roundtable: Updating Recommendations for Exercise Preparticipation Health Screening (bộ slide của nhóm tác giả, 2015). Toàn văn. https://uwi.edu/sport/sites/sport/files/ACSM-ReccommendationsforPHEScreening.pdf
- [S4] PAR-Q+ Collaboration. The Physical Activity Readiness Questionnaire for Everyone (PAR-Q+). Trang chính thức: https://eparmedx.com/ . Bản 2015 đã đọc: https://studenthealth.uconn.edu/wp-content/uploads/sites/1709/2020/07/PARQplus_2015.pdf . Bản in 2023 đã đọc (nằm trong một tài liệu của tỉnh Alberta): https://alis.alberta.ca/media/3tdh2e4l/fitness-and-parq2.pdf . Trang tải bản mới nhất (không tự mở được file): https://eparmedx.com/print-versions-of-par-q/
- [S5] Public Perceptions on the Use of the Physical Activity Readiness Questionnaire. Healthcare (Basel) 2024. Toàn văn. https://pmc.ncbi.nlm.nih.gov/articles/PMC11395539/
- [S6] Bull FC và cs. World Health Organization 2020 guidelines on physical activity and sedentary behaviour. Br J Sports Med 2020. Toàn văn. https://pmc.ncbi.nlm.nih.gov/articles/PMC7719906/
- [S7] Paluch AE và cs. Resistance Exercise Training in Individuals With and Without Cardiovascular Disease: 2023 Update. A Scientific Statement From the American Heart Association. Circulation 2024. Toàn văn (trừ chữ trong hình). https://pmc.ncbi.nlm.nih.gov/articles/PMC11209834/

**Mang thai, sau sinh**

- [S8] ACOG Committee Opinion No. 804: Physical Activity and Exercise During Pregnancy and the Postpartum Period. Obstet Gynecol 2020;135(4):e178–88. Abstract; toàn văn bị chặn. https://pubmed.ncbi.nlm.nih.gov/32217980/
- [S9] Gascoigne EL và cs. Physical activity and pregnancy outcomes: an expert review. Am J Obstet Gynecol MFM 2022. Toàn văn; có bảng tóm tắt ACOG 2020. https://pmc.ncbi.nlm.nih.gov/articles/PMC9772147/
- [S10] Mottola MF và cs. Is supine exercise associated with adverse maternal and fetal outcomes? A systematic review. Br J Sports Med 2019;53(2):82–9. Abstract. https://pubmed.ncbi.nlm.nih.gov/30337348/
- [S11] Prevett C và cs. Impact of heavy resistance training on pregnancy and postpartum health outcomes. Int Urogynecol J 2023;34(2):405–11. Abstract. https://pubmed.ncbi.nlm.nih.gov/36331580/
- [S12] NHS. Exercise in pregnancy. Toàn văn. https://www.nhs.uk/pregnancy/keeping-well/exercise/
- [S13] NHS. Caesarean section: recovery. Toàn văn. https://www.nhs.uk/conditions/caesarean-section/recovery/
- [S14] NHS. Your post-pregnancy body. Toàn văn. https://www.nhs.uk/conditions/baby/support-and-services/your-post-pregnancy-body/
- [S15] Mottola MF và cs. 2019 Canadian guideline for physical activity throughout pregnancy. Br J Sports Med 2018;52(21):1339–46. Abstract; không trích số liệu nào từ đây. https://pubmed.ncbi.nlm.nih.gov/30337460/

**Người trẻ, người lớn tuổi**

- [S16] Faigenbaum AD và cs. Youth resistance training: updated position statement paper from the National Strength and Conditioning Association. J Strength Cond Res 2009;23(5 Suppl):S60–79. Abstract; toàn văn bị chặn. https://pubmed.ncbi.nlm.nih.gov/19620931/
- [S17] Faigenbaum AD, Myer GD. Resistance training among young athletes: safety, efficacy and injury prevention effects. Br J Sports Med 2010. Toàn văn. https://pmc.ncbi.nlm.nih.gov/articles/PMC3483033/
- [S18] Stricker PR, Faigenbaum AD, McCambridge TM; AAP Council on Sports Medicine and Fitness. Resistance Training for Children and Adolescents. Pediatrics 2020;145(6):e20201011. Abstract: https://pubmed.ncbi.nlm.nih.gov/32457216/ . Bản tóm tắt cho phụ huynh của AAP (thứ cấp): https://www.healthychildren.org/English/news/Pages/Guidance-on-Resistance-Training-for-Children.aspx
- [S19] Lloyd RS và cs. Position statement on youth resistance training: the 2014 International Consensus. Br J Sports Med 2014;48(7):498–505. Abstract; không trích số liệu nào từ đây. https://pubmed.ncbi.nlm.nih.gov/24055781/
- [S21] Fragala MS và cs. Resistance Training for Older Adults: Position Statement From the National Strength and Conditioning Association. J Strength Cond Res 2019;33(8):2019–52. Abstract: https://pubmed.ncbi.nlm.nih.gov/31343601/ . Bản tóm tắt của L. Kravitz (thứ cấp): https://www.unm.edu/~lkravitz/Article%20folder/NSCApositionstand.html
- [S22] Bosquet L và cs. Effect of training cessation on muscular performance: a meta-analysis. Scand J Med Sci Sports 2013;23(3):e140–9. Abstract. https://pubmed.ncbi.nlm.nih.gov/23347054/

**Đau**

- [S23] Thomeé R. A comprehensive treatment approach for patellofemoral pain syndrome in young women. Phys Ther 1997;77(12):1690–703. Abstract. https://pubmed.ncbi.nlm.nih.gov/9413448/
- [S24] Silbernagel KG và cs. Continued sports activity, using a pain-monitoring model, during rehabilitation in patients with Achilles tendinopathy. Am J Sports Med 2007;35(6):897–906. Abstract. https://pubmed.ncbi.nlm.nih.gov/17307888/
- [S25] Smith BE và cs. Should exercises be painful in the management of chronic musculoskeletal pain? A systematic review and meta-analysis. Br J Sports Med 2017. Toàn văn. https://pmc.ncbi.nlm.nih.gov/articles/PMC5739826/
- [S26] Painful considerations in exercise-management for rotator cuff related shoulder pain: a scoping review on pain-related prescription parameters. BMC Musculoskelet Disord 2025. Toàn văn; mô tả ba vùng của mô hình theo dõi đau và ghi rằng các ngưỡng chưa được kiểm chứng. https://pmc.ncbi.nlm.nih.gov/articles/PMC11846222/
- [S27] George SZ và cs. Interventions for the Management of Acute and Chronic Low Back Pain: Revision 2021. J Orthop Sports Phys Ther 2021. Toàn văn. https://pmc.ncbi.nlm.nih.gov/articles/PMC10508241/
- Dùng lại từ `01-programming.md` (không đọc lại trong phiên này):
  - [R77] Keogh JW, Winwood PW. The epidemiology of injuries across the weight-training sports. Sports Med 2017. https://pubmed.ncbi.nlm.nih.gov/27328853/
  - [R82] Barbell Medicine. Lifting rehab mistakes. https://www.barbellmedicine.com/blog/lifting-rehab-mistakes/
  - [R84] NHS. Back pain. https://www.nhs.uk/conditions/back-pain/
  - [R85] NHS. Knee pain. https://www.nhs.uk/conditions/knee-pain/
  - [R86] NHS. Shoulder pain. https://www.nhs.uk/conditions/shoulder-pain/
  - [R87] NHS. Chest pain. https://www.nhs.uk/conditions/chest-pain/

**Dấu hiệu nguy hiểm**

- [S28] American Heart Association. Warning Signs of a Heart Attack. Toàn văn. https://www.heart.org/en/health-topics/heart-attack/warning-signs-of-a-heart-attack
- [S29] NHS. Heart palpitations. Toàn văn. https://www.nhs.uk/conditions/heart-palpitations/
- [S30] Gulati M và cs. 2021 AHA/ACC/ASE/CHEST/SAEM/SCCT/SCMR Guideline for the Evaluation and Diagnosis of Chest Pain. Circulation 2021;144(22):e368–454. Abstract; không trích số liệu nào từ đây. https://pubmed.ncbi.nlm.nih.gov/34709879/

**Sau mổ**

- [S31] Schaaf S và cs. Recommendations on postoperative strain and physical labor after abdominal and hernia surgery: an expert survey of attendants of the 41st EHS Annual International Congress. Hernia 2022. Toàn văn. https://pmc.ncbi.nlm.nih.gov/articles/PMC9200870/
- [S32] Güsgen C và cs. Lack of Standardized Advice on Physical Strain Following Abdominal Surgery. Dtsch Arztebl Int 2020;117(44):737–44. Abstract. https://pmc.ncbi.nlm.nih.gov/articles/PMC7878727/

**Mức tạ, số lần còn dư, ngừng tập**

- [S33] American College of Sports Medicine. Position stand: Progression models in resistance training for healthy adults. Med Sci Sports Exerc 2009;41(3):687–708. Abstract. https://pubmed.ncbi.nlm.nih.gov/19204579/
- [S34] Helms ER và cs. Application of the Repetitions in Reserve-Based Rating of Perceived Exertion Scale for Resistance Training. Strength Cond J 2016. Toàn văn. https://pmc.ncbi.nlm.nih.gov/articles/PMC4961270/
- [S35] Zourdos MC và cs. Novel Resistance Training-Specific Rating of Perceived Exertion Scale Measuring Repetitions in Reserve. J Strength Cond Res 2016;30(1):267–75. Abstract; nguồn gốc của thang trong [S34]. https://pubmed.ncbi.nlm.nih.gov/26049792/
- [S36] Hackett DA và cs. Accuracy in Estimating Repetitions to Failure During Resistance Exercise. J Strength Cond Res 2017;31(8):2162–8. Abstract. https://pubmed.ncbi.nlm.nih.gov/27787474/
- [S37] Halperin I và cs. Accuracy in Predicting Repetitions to Task Failure in Resistance Exercise: A Scoping Review and Exploratory Meta-analysis. Sports Med 2022;52(2):377–90. Abstract. https://pubmed.ncbi.nlm.nih.gov/34542869/
- [S38] Steele J và cs. Ability to predict repetitions to momentary failure is not perfectly accurate, though improves with resistance training experience. PeerJ 2017. Toàn văn. https://pmc.ncbi.nlm.nih.gov/articles/PMC5712461/
- Dùng lại từ `01-programming.md` (không đọc lại trong phiên này):
  - [R37] Nippard J. How to get your gains back after a training break. https://jeffnippard.com/blogs/news/how-to-get-your-gains-back-after-a-training-break
  - [R44] Ogasawara R và cs. Comparison of muscle hypertrophy following 6-month of continuous and periodic strength training. Eur J Appl Physiol 2013. https://pubmed.ncbi.nlm.nih.gov/23053130/
  - [R45] Halonen EJ và cs. Does taking a break matter. Scand J Med Sci Sports 2024. https://pubmed.ncbi.nlm.nih.gov/39364857/
  - [R46] McMaster DT và cs. The development, retention and decay rates of strength and power. Sports Med 2013. https://pubmed.ncbi.nlm.nih.gov/23529287/
- [S39] Objective Accuracy in Estimating Repetitions in Reserve in the Back Squat: An Analysis between Experienced vs. Novice Subjects. J Hum Kinet 2026. Toàn văn; chỉ 16 người. https://pmc.ncbi.nlm.nih.gov/articles/PMC13215226/
