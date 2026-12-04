# Chặng 2 · Đo và dựng dashboard

## Phạm vi và luật chung

Cửa sổ chính: 07/10/2026–30/11/2026, giờ Việt Nam. Loại `dev` và `labcoach-k3`; giữ nhóm không ghi tên khi chưa có bằng chứng cụ thể. Sau lọc còn 2.089/2.115 tài khoản. Tài khoản hoạt động có ít nhất một dấu vết khởi xướng trong 02, 04, 05, 07, 08. Số liệu chỉ là proxy hành vi, không chứng minh hiểu độc lập.

## Bộ metric (Bước 1)

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|---|
| 1 | Tỷ lệ activated | Người đạt đoạn xem hợp nhất ≥80% trong 7 ngày từ hành vi học đầu tiên / cohort đủ follow-up | 03/04; mốc đầu lấy 02/04/05/07/08 | Outcome | Gần core action; không dùng đăng nhập làm activation. |
| 2 | Số người hoạt động | Người có ít nhất một hành vi khởi xướng trong cửa sổ | 02, 04, 05, 07, 08 | Output | Mẫu số chung cho engagement. |
| 3 | Tỷ lệ xem hết | Cặp người–video có đoạn xem hợp nhất ≥80% / cặp có độ dài rõ | 03/04 | Outcome proxy | Tách xem lại khỏi thước đo nội dung đã xem. |
| 4 | Tỷ lệ dùng trợ giảng AI | Người có ít nhất một tin / người hoạt động | 05 | Hỗn hợp | Tách tin bấm nút, chào và tự viết. |
| 5 | Tỷ lệ dùng Sổ hiểu bài | Người viết ít nhất một ý sau 17/11 / người hoạt động sau ra mắt | 07/08 | Outcome proxy | Viết/sửa ý gần giá trị hơn mở tab. |
| 6 | Retention 7 ngày | Quay lại bằng hành vi học có giá trị ở ngày 7–13 / cohort đủ tới ngày 14 | 02/04/05/07/08 | Outcome | Theo nhịp buổi học, không theo streak hàng ngày. |
| 7 | North Star | Người có ít nhất một ý viết được nhận xét trong 7 ngày cuối | 07/08 | Outcome | Gần việc diễn đạt/sửa ý hơn số tin. |
| 8 | Guardrail trùng đoạn | Cặp người–video có đoạn xem trùng / tổng cặp có độ dài | 04 | Guardrail | Tránh xem lại kéo KPI trên 100%. |

**Activation:** hành vi bắt đầu là mở video/tin chat tự viết/viết sổ/tương tác sổ quan sát đầu tiên. Activation là đạt đoạn xem hợp nhất ≥80% trong 7 ngày đầu. Kết quả: 168/513 = 32,7485%.

**Retention (6 thành phần):**
1. Ai: 492 người đủ follow-up trong cửa sổ 7–14 ngày.
2. Mốc bắt đầu: ngày có hành vi học quan sát đầu tiên, không dùng ngày tạo tài khoản.
3. Hành vi quay lại: mở video, chat substantive không nút/chào, viết ý hoặc tương tác sổ rõ chủ đích.
4. Nhịp: cửa sổ 7 ngày.
5. Kỳ đo: hoạt động trong ngày 7–13 sau mốc.
6. Mẫu số: 492 người; 155 quay lại, 31,5041%.

**North Star:** 18 người có ý được nhận xét trong 24–30/11/2026, so 7 người trong 17–23/11/2026. **Chỉ báo sớm:** số người viết ý/nhận phản hồi theo ngày. **Chỉ số canh chừng:** đoạn xem trùng và độ trễ AI.

## Ba giả thuyết
1. Người có tin chat tự viết có tỷ lệ hoàn thành video cao hơn người không tự viết, vì họ chủ động xử lý chỗ vướng; data kiểm được tương quan, chưa chứng minh nhân quả.
2. Người viết sổ sau ra mắt có tỷ lệ xem đủ phần cao hơn, vì viết buộc tóm tắt; cần kiểm selection bias.
3. Người trả lời bạn học AI có thể học sâu hơn, nhưng số tin chưa chứng minh độ sâu; cần nhãn A kiểm.

## Lọc tài khoản (Bước 2)
Loại `dev` (5 tài khoản) và `labcoach-k3` (21 tài khoản) trong `01_learners.csv`, dựa trên tên nhóm rõ vai trò đội/cố vấn. Không loại `(không ghi)` vì chưa có bằng chứng cụ thể. Không lọc theo tên người/vai trò ngoài hai nhóm này. Sau lọc: 598→595 người hoạt động; chat 210→208 người, 1.729→1.656 tin; phân lớp `AI20K Level 3-4` vẫn chiếm phần lớn, còn 23 tin dò system prompt trong nhóm này.

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | Loại dev/labcoach | 595 người hoạt động; 208 chat users | Không lọc hoặc lọc tên+lớp | 598 hoạt động; 210 chat users / 1.729 tin | Giữ `(không ghi)` vì không có bằng chứng; loại đúng vai trò nội bộ. |
| N2 | Ai là người hoạt động | Hợp 02/04/05/07/08 từ 07/10 | 595 người | Chỉ 02 session | 595 người | Hai số trùng vì 595 người session; chat-only vẫn cần loại vì không có bản ghi chat không app? Data không có chat-only. Cửa sổ union tất cả nguồn là 683. |
| N3 | Xem hết | Hợp đoạn, clip duration, ngưỡng 80% | 2.096/4.950 cặp = 42,3434%; 209 người | Tính `video_ended` | 1.981/4.950 cặp = 40,0202%; 212 người | 80% bao nhiêu phần đã phát thật; 90 cặp ended dưới 80%, 205 cặp đạt 80% nhưng chưa ended. |
| N4 | Dùng Sổ | Viết ít nhất một ý sau ra mắt | 26/595 người hoạt động chính = 4,3697%; 102 ý | Chỉ mở tab | 115/595 = 19,3277%; 316 sau ra mắt | Viết là gần giá trị hơn mở tab; mẫu riêng post-launch để tránh denominator 2089. |
| N5 | Quay lại | Có ≥2 ngày hoạt động khác nhau | 397/595 = 66,7227% | Có ≥2 session_started | 330/595 = 55,4622% | Chọn ngày hoạt động để tránh để tab tính nhiều phiên. |

## Kiểm tay 10 cặp người × video (Bước 4)
Hai người đã kiểm tay 10 cặp người × video ngẫu nhiên seed 20261204 theo luật ≥80% phần coverage sau khi hợp nhất đoạn và loại trùng. Kết quả: **khớp 10/10**. AI trace audit trước đó cho kết quả tương thích, nhưng điểm 10/10 này là kết quả kiểm tay thật của cặp.

## Đối chiếu với AI (Bước 4)
**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- Câu trả lời của AI (phiên hiện tại): “Cần biết toàn bộ data 04 và độ dài 03; không thể trả con số 100% mà không kiểm `cac_doan_da_xem`, trùng đoạn và ngưỡng.” Không trả số cụ thể.
- Số của chúng tôi: 2.096/4.950 cặp = 42,3434% theo hợp nhất đoạn ≥80%; 1.981/4.950 theo `video_ended` = 40,0202%.
- Khác ở đâu: AI không chọn đơn vị/mẫu số và hỏi lại dữ liệu; luật của chúng tôi đã chốt bội người–video, clip độ dài, union đoạn. Theo tiêu chí bảo vệ, cách 80% mạnh hơn vì xem tiếp/ended có thể sai với tab khác/rewatch.

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- Câu trả lời của AI (phiên hiện tại): “Tỉ lệ phụ thuộc mẫu số và cách phân biệt người chỉ mở app, tin tự viết, tin do nút hoặc tin chào.” Không trả một con số.
- Số của chúng tôi: 208/2.089 tài khoản theo chat bất kỳ = 9,9564%; 167/595 người hoạt động có tin tự viết = 28,0672%; 525 tin do nút trong 1.656 tin chat cửa sổ.
- Khác ở đâu: AI nhận ra ngã rẽ nhưng không tính. Chúng tôi chọn báo riêng “chat bất kỳ” và “tự viết substantive”; dashboard ghi rõ có tính nút hay không.

## Dashboard (Bước 5)

**Ảnh dashboard:** `dashboard/dashboard.png` · **Nguồn:** `dashboard/dashboard.html`, chỉ chứa bảng tổng hợp và không có data gốc hay nội dung chat.

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| Người hoạt động | 595 | Có ít nhất một dấu vết khởi xướng trong cửa sổ | 595/2.089 tài khoản sau lọc | Output |
| Xem đủ ≥80% | 42,3434% | Cặp người–video có phần đoạn hợp nhất ≥80% | 2.096/4.950 cặp có độ dài | Outcome proxy |
| Dùng AI bất kỳ | 208 | Có ít nhất một tin chat trong cửa sổ | 208/2.089 tài khoản | Output hỗn hợp |
| Tự viết substantive | 167 | Có ít nhất một tin không bấm nút/chào/cộc lốc | 167/595 người hoạt động | Outcome proxy |
| Retention 7 ngày | 31,5041% | Quay lại trong ngày 7–13 | 155/492 người đủ follow-up | Outcome |
| North Star sổ | 18 | Người có ý được nhận xét 24–30/11 | cửa sổ 7 ngày; 7 người tuần trước | Outcome proxy |

### B. Theo tính năng
- **Video:** 42,3434% cặp người–video đạt ≥80%; `video_ended` cho 40,0202%.
- **Trợ giảng AI:** mẫu 300: 97 tự hỏi, 45 hỏi sâu, 84 bấm nút; 525 tin bấm trong toàn bộ 1.656 tin cửa sổ.
- **Sổ hiểu bài:** 115 người mở, 26 người viết, 25 người nhận xét, 15 người viết lại ≥2 lần sau ra mắt.

### C. Phân nhóm người dùng
Ghé qua 314 (52,7731%), đều đặn 195 (32,7731%), chủ động 86 (14,4538%). Xem đủ 80% lần lượt 10,2282%; 45,4589%; 61,1343%.

## Ba insight
1. Người chủ động xem đủ phần video cao hơn: 61,1343% cặp so 45,4589% ở đều đặn và 10,2282% ở ghé qua. Tương quan không chứng minh nhân quả.
2. Người có tin AI tự viết đi cùng 55,3682% cặp video đủ 80%, so 29,7737% người không tự viết. Có thể do engagement bậc cao hoặc selection bias.
3. 18 người có ý được nhận xét trong tuần cuối, tăng so 7 người tuần trước. Đây là proxy North Star; chưa có quiz/lịch lớp để chứng minh hiểu trước buổi học.

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

Giả thuyết ở Bước 1 được kiểm: đúng, sai, hay chưa đủ data?
