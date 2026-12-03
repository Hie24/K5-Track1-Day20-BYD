# Chặng 1 · Hiểu sản phẩm

Bài tổng hợp của **@Hie24 và @ducminh03**, thuộc [issue #2](https://github.com/Hie24/K5-Track1-Day20-BYD/issues/2). Gate 1 được chốt theo xác nhận cuối cùng của @Hie24 cho nhóm và việc rà soát bài, ảnh minh chứng, bản đồ dấu vết cùng số liệu nhịp học.

## Trải nghiệm trực tiếp của @ducminh03 — bài ngày 10

Mình học bài ngày 10 về ước lượng tỷ lệ và khoảng tin cậy. Điều mình muốn hiểu không chỉ là cách áp dụng công thức, mà là vì sao xuất hiện công thức
$\sigma = \sqrt{\frac{p(1-p)}{n}}$ và con số $1{,}96$.

Khi hỏi Snoop, mình nhận được hai phần hữu ích:

- Snoop giúp mình phân biệt $0{,}78$ là một ước lượng với ngưỡng $0{,}8$, rồi hướng dẫn nhìn cả khoảng tin cậy $0{,}71$–$0{,}85$. Vì khoảng này chứa $0{,}8$, kết luận phù hợp là chưa đủ bằng chứng để nói tỷ lệ khác ngưỡng.
- Snoop giải thích sai số chuẩn được tính từ $\sqrt{\frac{p(1-p)}{n}}$; với $p \approx 0{,}78$ và $n = 120$ thì ra khoảng $0{,}038$, sau đó nhân $1{,}96$ để lập khoảng tin cậy 95%.

Tuy nhiên, khi mình hỏi nguồn gốc và điều kiện áp dụng của công thức, Snoop cho biết bài mới chỉ nêu tên công thức chứ chưa giảng kỹ từng bước. Ở lượt hỏi về điều kiện áp dụng, Snoop chưa trả lời chắc được. Vì vậy câu trả lời giúp mình hiểu cách đọc kết quả và vai trò của $1{,}96$, nhưng chưa giải quyết được câu hỏi sâu hơn: công thức xuất phát từ xấp xỉ phân phối nào và vì sao dùng được trong trường hợp này. Mình cần quay lại phần bài giảng hoặc hỏi giảng viên để hoàn tất chỗ đó.

Ba ảnh dưới là bằng chứng cho riêng trao đổi Snoop của mình; chúng không được dùng để khẳng định các bước khác trong checklist Gate 1 như thời lượng xem video, trả lời quiz, tương tác bạn học AI hay Sổ hiểu bài.

**Xác nhận hoàn tất Gate 1:** nhóm đã xác nhận hoàn thành các bước trải nghiệm theo Bước 1 của đề. Trạng thái này dựa trên xác nhận cuối cùng của @Hie24 cho nhóm, không suy ra từ ba ảnh Snoop.

### Câu hỏi Snoop và câu trả lời của @ducminh03

![So sánh ước lượng 0,78 với ngưỡng 0,8](./img/ducminh03-day10-snoop-01.png)
![Giải thích sai số chuẩn và hệ số 1,96](./img/ducminh03-day10-snoop-02.png)
![Giới hạn của câu trả lời khi hỏi nguồn gốc công thức](./img/ducminh03-day10-snoop-03.png)

## Trải nghiệm trực tiếp của @Hie24

@Hie24 xác nhận đã xem hơn 3 phút, có câu hỏi xuất hiện, đã hỏi AI Tutor và đã dùng các tính năng đề yêu cầu. Đối chiếu 9 ảnh nguồn trong `Img/`, chụp ngày **03/12/2026**, có các bằng chứng dưới đây. Người học đã xác nhận ba nội dung đã học: **Day 1 AI & LLM Foundation**, **Day 2 Xác định bài toán cho AI**, **Day 3 Prompt Engineering & Tool Calling**; đồng thời xác nhận nhận xét về Snoop trong bài đúng trải nghiệm của mình. Tên ngày học lấy từ xác nhận này; mốc Phần 1, 2, 3, 6 là vị trí Snoop dẫn trong ảnh, không tự đồng nhất với Day 1, 2, 3.

| Nội dung cần ghi nhận | Bằng chứng/nhận xét của @Hie24 |
|---|---|
| Nội dung học, ngày trải nghiệm, thời lượng | Đã học **Day 1 AI & LLM Foundation**, **Day 2 Xác định bài toán cho AI**, **Day 3 Prompt Engineering & Tool Calling** theo xác nhận của @Hie24. Ảnh trải nghiệm chụp ngày 03/12/2026; người học xác nhận đã xem >3 phút. Ảnh hỏi đáp liên quan prompt, system prompt, tham số sinh, Eval Plan và agent ReAct; Snoop dẫn tới Phần 1, 2, 3, 6. |
| Câu hỏi bật lên | Người học xác nhận có câu hỏi, đã dùng AI Tutor và các chức năng yêu cầu. Ảnh hiện có không ghi đầy đủ đề quiz/lựa chọn/đáp án đúng, nên không báo đã trả lời đúng hay số điểm. |
| Tự hỏi Snoop | Hỏi “@Snoop prompt dài có tốt không”. Snoop phân biệt độ cụ thể với độ dài, giải thích chữ thừa tăng chi phí/độ trễ và gợi ý bắt đầu từ Task/Format. Ảnh dưới giữ nguyên câu hỏi và câu trả lời. |
| Giá trị và giới hạn của câu trả lời | @Hie24 xác nhận nhận xét sau đúng trải nghiệm: câu trả lời giúp làm rõ tiêu chí cải thiện prompt là nhiệm vụ/đầu ra và thông tin cần thiết, thay vì thêm chữ; có ví dụ và mốc để quay lại bài. Ảnh chưa thể hiện lượt người học tự giải thích/vận dụng sau câu trả lời, nên xác nhận cảm nhận hữu ích chưa đủ chứng minh đã hiểu vững. |
| Tương tác bạn học AI | Có ảnh gọi Naveen hỏi về model; Naveen hỏi ngược cách so hai model khi prompt giống nhau. Ảnh nguồn 16:16 còn thể hiện người học trả lời Ducky về suy luận và hành động trong vòng lặp; Snoop phản hồi rằng cần bổ sung trí nhớ. Chỉ tóm tắt, không chép dài lời học viên. |
| Sổ hiểu bài | Ảnh hiển thị sổ `1/4`. Người học viết: “đủ context và đưa ra yêu cầu cụ thể cho Agent trong prompt”. Snoop ghi ý đúng, đồng thời nhắc còn thiếu phần trả lời việc viết dài có cần thiết không, và gợi ý thông tin cụ thể cần bổ sung. |
| Hỏi từ gợi ý slide | Ảnh nguồn có mẫu hỏi được tự điền về system prompt và lỗi ReAct; người học xác nhận đã dùng các chức năng. Mẫu câu phù hợp thao tác bấm hỏi, nhưng chỉ từ chữ chat không thể chứng minh người học tự gõ, dán hay bấm nút; cần xác nhận thao tác thay vì suy mức chủ động. |

### Ảnh hỏi Snoop và câu trả lời — bắt buộc

![Câu hỏi của Hie24 về prompt dài và câu trả lời Snoop](./img/hie24-snoop-prompt.png)

**Nhận xét đã được @Hie24 xác nhận đúng trải nghiệm:** câu trả lời đi đúng thắc mắc, nêu vì sao độ dài chưa bảo đảm chất lượng và đưa cách làm cụ thể. Đây là bằng chứng AI có khả năng hỗ trợ giải thích; chưa là bằng chứng người học đạt kết quả sau khi đọc.

### Ảnh Sổ hiểu bài và tương tác Naveen

![Bản viết một ý của Hie24 và nhận xét đúng/cần sửa của Snoop](./img/hie24-notebook-feedback.png)

![Hie24 gọi Naveen và nhận câu hỏi gợi mở](./img/hie24-naveen.png)

Ba ảnh đưa vào bài là bản sao nguyên vẹn từ `Img/`; không tạo hoặc chỉnh sửa nội dung ảnh. Các nội dung học viên được trích trong bài đều dưới 20 chữ. Những ảnh còn lại được đọc để đối chiếu tại máy, không tự động đưa toàn bộ thư mục nguồn lên repo.

## Bản đồ dấu vết (Bước 1)

Bảng này đối chiếu **các thao tác đề yêu cầu** với schema và dữ liệu xuất ngày 30/11/2026. Thao tác nào @Hie24 đã làm cụ thể được xác nhận ở mục trên. Thao tác thực hiện sau ngày xuất sẽ không xuất hiện trong bộ CSV hiện có.

| Thao tác | File và sự kiện/bản ghi | Cột quan trọng | Nói được gì và giới hạn |
|---|---|---|---|
| Mở Lớp học AI | `02_app_sessions.csv`: `view_opened`; phiên app là `session_started` | `ma_hv`, `thoi_diem_vn`, `man_hinh`, `thiet_bi` | `man_hinh = classroom` cho biết đã mở màn lớp. Chưa biết người học xem bài hay nhận giá trị. Một phiên không tương đương một ngày học. |
| Mở hoặc xem tiếp video | `04_video_events.csv`: `video_opened`; danh mục tại `03_videos.csv` | `video`, `ngay_hoc`, `mo_tu_giay`; `do_dai_giay` ở 03 | Biết video và điểm bắt đầu. Mở từ giây 0 hay xem tiếp đều chưa chứng minh đã xem hết. |
| Xem ít nhất 3 phút, dừng/tua/chuyển tab | 04: `video_segments_flushed`, `video_seeked`, `video_ended` | `cac_doan_da_xem`, `ly_do_ghi`, `so_lan_dung`, `so_lan_chuyen_tab`, `toc_do_phat`, `tua_tu_giay`, `tua_den_giay` | Hợp các đoạn phát cho biết độ phủ nội dung, không cộng trùng đoạn xem lại. Ba phút nội dung phát không luôn là ba phút thực khi đổi tốc độ. `ended` có thể do tua tới cuối; log không biết người học đang chú ý hay hiểu. |
| Trả lời câu hỏi bật lên trong video | **Không có bản ghi trả lời/đúng sai chuyên biệt trong bản xuất này** | 04 có `tua_qua_cau_hoi`; 05 đôi khi có `dang_lam_bai` | Cờ tua chỉ cho biết vượt qua câu hỏi; trạng thái làm bài trong chat chỉ có khi có tin hỏi. Không suy đã trả lời hoặc trả lời đúng từ hai cột đó. |
| Tự hỏi Snoop, đọc câu trả lời | `05_tutor_chat.csv`: một dòng tin học viên kèm trả lời AI, không phải event `chat_sent` | `ma_tin`, `ma_hv`, `thoi_diem_vn`, `kenh`, `kieu`, `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `agent_tra_loi`, `do_tre_ms` | Biết đã gửi gì và AI trả lời gì. Có trả lời không đồng nghĩa đã đọc/hiểu; không có xác nhận người học hiểu sau trả lời. |
| Thấy lời của Ducky/Naveen/Cụt/Dino | `06_ai_classmate_messages.csv`: một lần lời AI hiện ra cho một người học | `ma_hv`, `agent`, `loi_ai_ma`, `vi_tri_trong_video_giay`, `thoi_diem_vn` | Đo được lời đã hiện, không chứng minh học viên đọc. Cùng lời có thể xuất hiện nhiều lần khi xem lại. |
| Phản hồi hoặc gọi một bạn học AI | 05: `kenh = video_discussion_reply`, `kieu = reply/mention` khi phù hợp | `agent_duoc_goi`, `agent_tra_loi`, `dang_tra_loi_loi_ai_ma`, `loi_ai_dang_duoc_tra_loi` | Nối mã lời đang trả lời với `loi_ai_ma` ở 06, kèm người học/ngữ cảnh thời gian để tránh nhân bản do lời hiện lại. Trả lời ngắn có thể theo khuôn, chưa là nêu ý riêng. |
| Bôi đen chữ trên slide rồi bấm hỏi | 05 lưu câu hỏi do app tự điền; không có event bôi đen riêng trong data | `cau_hoc_vien_viet`, `kenh`, `kieu` | Câu có mẫu tự điền cần tách khỏi tự viết theo nhãn `bam_nut`. Log không luôn phân biệt gõ tay, dán nguyên văn và bấm nút; không suy chủ động chỉ từ số tin. |
| Mở Sổ hiểu bài, viết lại một ý | `08_notebook_events.csv`: `so_hieu_bai_opened`; `07_notebook_entries.csv`: bản ý đã lưu | 08: `module`, `so_y_da_viet`; 07: `y_chinh`, `che_do`, `hoc_vien_viet`, `tao_luc_vn`, `cap_nhat_luc_vn` | Mở tab khác với có viết. 07 chỉ có bản cuối, không có toàn bộ bản nháp hay lịch sử sửa để chứng minh tiến bộ qua từng lần. |
| Nhờ Snoop nhận xét, nghe lại, ôn tập | 08: `so_hieu_bai_reviewed`, `so_hieu_bai_nghe_lai`, `so_hieu_bai_on_tap_shown/clicked`; nội dung nhận xét tại 07 | `lan_nho_nhan_xet`, `so_giay`; 07: `snoop_nhan_xet`, `so_lan_nho_nhan_xet`, `tra_loi_khi_on_tap`, `snoop_nhan_xet_on_tap` | Biết hệ thống đã nhận xét/người học bấm nghe hoặc ôn. Bấm ôn chưa là đã trả lời đúng; AI nhận xét tích cực cũng cần người kiểm nội dung. |
| Tự giải thích lại được sau câu trả lời; chuẩn bị xong trước giờ lớp | **Chưa có event đo trực tiếp và chưa có lịch buổi lớp** | Có thể đọc định tính phần viết/ôn trong 07 và lượt tiếp theo ở 05 | Chỉ là bằng chứng gần: không có đánh giá hiểu độc lập, không biết thời điểm lớp để chứng minh “trước buổi lớp”. Cần bổ sung tracking/đánh giá ở chặng sau. |

**Chú ý khi nối dữ liệu:** `video` trong 05 là tên bản lời giảng, khác ID ở 03/04. Chặng này chỉ đối chiếu theo `ngay_hoc`; đây là mức ngày học, không được coi là cùng một video cụ thể. Mốc bắt đầu ghi từng nguồn khác nhau: 05 từ 16/09, 02 từ 25/09, 04 từ 06/10, 06 từ 07/10 và 08 từ 17/11. Thiếu event ở một nguồn chưa đủ kết luận không dùng sản phẩm.

## Core Action Card (Bước 2)

**Core job:** Người học cần nắm được ý chính và biết chỗ mình chưa hiểu trong phần bài sắp học, để theo kịp buổi lớp và đặt được câu hỏi có ích. Nếu không có Preclass, nhu cầu này vẫn tồn tại: họ phải tự học tài liệu/video và tìm người giải đáp.

Trong bảng dưới, “core value event” là bằng chứng mong muốn khi giá trị tới tay học viên. Khi dữ liệu chỉ có dấu vết gần đúng, ghi rõ giới hạn thay vì đặt tên một event chưa có trong CSV.

| Phạm vi | Core action: ai · làm gì · đối tượng · thế nào là xong | Core value event và mức quan sát được | Vì sao gắn với giá trị |
|---|---|---|---|
| **Cả Preclass** | Người học chuẩn bị một ý chính của bài sắp học: học phần liên quan, giải quyết chỗ vướng nếu có, rồi tự giải thích lại bằng lời mình. Xong khi nêu đúng ý và có một ví dụ hoặc áp dụng đúng vào một câu kiểm tra ngắn. Không bắt buộc dùng đủ cả ba tính năng mới được tính có giá trị. | Mong muốn: bản giải thích/vận dụng của người học được đánh giá đúng. Hiện có thể đọc 07 và ngữ cảnh 05 làm bằng chứng gần; chưa có thang điểm hiểu độc lập và lịch lớp để xác nhận kết quả trước giờ học. | Một lượt mở app không làm thay đổi khả năng giải thích. Tiêu chí xong nằm ở việc học viên làm được, không ở lượng nội dung AI sinh ra. |
| **Video** | Người học xem phần giảng cho một ý mục tiêu, dừng/tua lại khi cần, rồi tự tóm tắt đúng ý đó và nêu ví dụ. Xong khi bản tóm tắt/ví dụ đúng nội dung, không chỉ tới giây cuối. | Mong muốn: trả lời đúng câu hiểu/vận dụng sau đoạn xem. 03/04 chỉ đo nội dung đã phát/độ phủ; hoàn thành video là proxy hành vi, chưa đo hiểu. Ngưỡng xem hết sẽ so hai phương án ở N3, không chốt tùy tiện tại đây. | Gắn việc xem với một ý đã hiểu. Tua tới cuối hoặc để video phát ở tab khác có thể tăng lượt xem mà không có kết quả này. |
| **Trợ giảng AI** | Người học mang một thắc mắc cụ thể về bài tới Snoop hoặc trao đổi với bạn học AI, đọc và làm rõ, rồi tự diễn đạt lại điểm vừa hiểu hoặc giải được tình huống liên quan. Xong khi điểm vướng được xử lý bằng câu trả lời của chính người học có thể kiểm. | Mong muốn: lượt phản hồi tiếp theo cho thấy hiểu/vận dụng đúng. 05 có nội dung trước/sau để đọc định tính, nhưng thiếu xác nhận hiểu chuẩn hóa. Chưa thể coi `cau_ai_tra_loi` khác rỗng là hoàn tất giá trị. | Số tin tăng có thể vì AI trả lời sai hoặc chưa đúng ý; phản hồi học viên mới giúp đánh giá câu trả lời có ích hay không. |
| **Sổ hiểu bài** | Người học tự viết một ý chính bằng lời mình, xem nhận xét, sửa chỗ sai khi cần và giải thích đúng ý đó. Xong khi bản viết thể hiện đúng ý; một lượt ôn sau đó đúng là bằng chứng bền hơn. | 07 có bản cuối, nhận xét Snoop và câu ôn; 08 có `so_hieu_bai_reviewed`. Có thể kiểm định tính tính đúng của bản viết/ôn. Chưa có chấm độc lập và bản viết từng phiên để đo cải thiện trước–sau. | Viết và sửa một ý buộc người học tạo ra lời giải thích. Mở tab sổ hoặc nhận được một nhận xét tự động chỉ phản ánh hoạt động. |

## Kết luận nhịp (Bước 3)

> Với người học Preclass, việc chuẩn bị một ý chính có thể diễn ra theo từng đợt học hoặc ôn nội dung, không nhất thiết mỗi ngày. Nhóm chốt dùng **cửa sổ 7 ngày** làm nhịp đo tạm thời dựa trên dữ liệu hiện tại, kèm số ngày có hoạt động trong tuần; chưa đủ cơ sở khẳng định lịch học cố định của từng lớp. DAU vẫn có thể theo dõi vận hành, nhưng chưa nên dùng việc quay lại hàng ngày làm tiêu chuẩn thành công của người học.

### Phạm vi và cách tính để kiểm chứng

- Nguồn 02: **25/09–30/11/2026**; mọi event trong file được dùng để dò nhịp truy cập. Nguồn 04: chỉ `video_opened`, **06/10–30/11/2026**, dùng đối chiếu nhịp mở nội dung. Hai nguồn báo riêng, không chia tử/mẫu giữa hai cửa sổ này.
- Mẫu thăm dò gồm 6 nhóm có tên lớp: `AI20K Level 3-4`, `AI20K Level 2`, `3A`, `3B`, `2A`, `2B`: **2.036 tài khoản**. Tạm để ngoài `dev`, `labcoach-k3`, `(không ghi)`: **79 tài khoản**. Đây là phạm vi khám phá nhịp, **chưa phải luật lọc N1 cuối cùng**; không kết luận mọi tài khoản không ghi nhóm đều là test. Issue #5 cần kiểm hành vi và so độ nhạy.
- Một ngày có hoạt động: có ít nhất một event thuộc nguồn đang xét trong ngày Việt Nam; gộp trùng theo người × ngày. Khoảng cách là số ngày lịch giữa hai ngày hoạt động liên tiếp của cùng người.
- Một “người–tuần có hoạt động”: một người trong một tuần lịch thứ Hai–Chủ nhật có ít nhất một ngày có event; chỉ thống kê những tuần có hoạt động. Tuần biên có thể thiếu ngày. Đây **không phải tỷ lệ retention**, không bao gồm các tuần không hoạt động và không chứng minh đã thực hiện core action.

### Quan sát thực tế

| Quan sát | Kết quả và mẫu số | Ý nghĩa/giới hạn |
|---|---|---|
| Ngày quay lại trong 02, mẫu 6 lớp | **390/601** người có event ở từ 2 ngày trở lên trong cửa sổ 02. Trong **1.352** khoảng giữa hai ngày liên tiếp, **641 (47,4%)** là 1 ngày, **711 (52,6%)** dài hơn 1 ngày; trung vị **2 ngày**. | Có nhiều lượt quay lại không theo ngày. Đây là phân bố khoảng, người quay lại nhiều đóng góp nhiều khoảng; không có nghĩa mỗi học viên đều quay lại mỗi 2 ngày. |
| Số ngày truy cập trong một tuần có hoạt động | **1.027/1.128 người–tuần (91,0%)** có 1–3 ngày có event; trung vị **1 ngày**; chỉ **4/1.128** có đủ 7 ngày. | Dùng yêu cầu daily streak làm chuẩn có thể bỏ sót người học theo đợt. Tuần biên và việc bỏ tuần không hoạt động làm phân bố này không đủ để kết luận retention. |
| Đối chiếu riêng hoạt động mở video | **584 người**, **9.661** lần mở. Trong **1.350** khoảng giữa ngày mở video liên tiếp, **695 (51,5%)** là 1 ngày; trung vị **1 ngày**. **969/1.079 người–tuần (89,8%)** có 1–3 ngày mở video. | Nhịp khác theo nguồn; không chọn nhịp chỉ từ trung vị 02. Một phần học liên tục, phần lớn tuần có mở video vẫn không phủ cả tuần. Mở video chưa là học xong. |
| Nội dung một ngày học được mở trên nhiều ngày lịch | Nội dung `ngay_hoc = 1`: **489 người**, **2.534** lần mở trên **27 ngày lịch**, từ **03/11 đến 30/11**. Nội dung `ngay_hoc = 4`: **247 người**, **994** lần mở trên **45 ngày lịch**, từ **06/10 đến 30/11**. | `ngay_hoc` là thứ tự bài, không phải ngày lịch hay giờ lên lớp. Có thể do lớp/nhịp bắt đầu khác nhau hoặc ôn lại; chưa phân biệt được các lý do đó. |
| Giờ mở video | **1.552/9.661 lần mở (16,1%)** vào giờ 09; giờ 23 có **734**, giờ 22 có **699** lần. | Có hoạt động buổi tối, nhưng đây là số lần mở, không là số người hay thời gian học. Chưa thể kết luận lịch lớp hoặc giờ học tối ưu. |

**Kiểm độ nhạy đơn giản:** nếu giữ toàn bộ tài khoản có event trong 02, có **611 người**, **1.396** khoảng quay lại, trung vị vẫn **2 ngày**; **1.043/1.149 người–tuần (90,8%)** có 1–3 ngày hoạt động. Kết luận thăm dò không đổi ở so sánh này. Việc lọc sâu test/UAT và cửa sổ đủ theo dõi vẫn phải làm ở Chặng 2.

**Quyết định chuyển sang Chặng 2:** nhóm chốt so engagement theo cửa sổ tuần; thiết kế retention theo các cửa sổ 7 ngày tính từ một mốc bắt đầu được định nghĩa rõ ở issue #5, cùng hành vi quay lại có giá trị và cohort đủ thời gian quan sát. Tuần lịch dùng khám phá ở đây khác với cửa sổ tuần theo mốc cá nhân; không lấy các tỷ lệ trên làm retention. Nếu sau này có lịch lớp, kiểm lại nhịp theo buổi học.

### Tái lập số liệu

Chạy từ thư mục gốc repo trên PowerShell:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File ./work/1-product-cadence.ps1
```

Script chỉ đọc 01/02/04 và ghi [bằng chứng tổng hợp](./1-product-cadence.json). Đầu ra không có mã học viên hay chữ chat, gồm phạm vi, thống kê nhịp, số người theo ngày, số lần mở theo giờ và nội dung ngày học. Không thay đổi file trong `data/`.

## Khác biệt app hiện tại và dữ liệu xuất

Ảnh trải nghiệm ngày 03/12 muộn hơn bản xuất 30/11 nên không tìm cách nối cuộc trao đổi mới của @Hie24 vào một mã học viên ẩn danh hay mã tin cũ. App có câu hỏi giữa bài theo xác nhận người học, nhưng bản xuất không có bảng câu trả lời quiz/điểm đúng sai. Đây là **khoảng trống của tracking xuất**, chưa đủ chứng minh quiz là tính năng mới sau 30/11.

Ảnh Sổ hiểu bài thể hiện nhận xét “Ý đúng/Cần sửa” và nút nghe lại đoạn liên quan, phù hợp với mô tả 07/08. Chưa xác nhận được một tính năng mới ngoài phạm vi từ điển; không suy tính năng mới chỉ từ thời điểm chụp ảnh muộn hơn.

## Tự kiểm Gate 1

- [x] Bản đồ 11 thao tác; ghi rõ dữ liệu không có trả lời quiz, xác nhận hiểu và lịch lớp.
- [x] Core job và Core Action Card đủ cả sản phẩm + 3 tính năng; có tiêu chí xong và phân biệt giá trị với output.
- [x] Nhịp đề xuất có số liệu, phạm vi, mẫu số, hạn chế và script tái lập.
- [x] @Hie24 xác nhận dùng thử và ba nội dung Day 1–3 đã học; đã đính kèm ảnh Snoop, Sổ hiểu bài và tương tác Naveen.
- [x] @Hie24 xác nhận nhận xét về Snoop trong bài đúng trải nghiệm của mình.
- [x] Đã bổ sung trải nghiệm @ducminh03 và rà soát bản tổng hợp theo xác nhận cuối cùng của @Hie24 cho nhóm.
- [x] Chốt core action hướng tới tự giải thích/vận dụng đúng và nhịp đo tạm thời 7 ngày theo xác nhận, ủy quyền của @Hie24; đã cập nhật AI Support Log và thông qua Gate 1.
