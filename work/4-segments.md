# Chặng 4 · Phân nhóm, pro user, trả lời sếp

## Định nghĩa nhóm

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---|---:|
| Ghé qua | Dưới 3 ngày hoạt động | 314 | 52,7731% |
| Đều đặn | ≥3 ngày hoạt động nhưng không đủ chủ động với AI hoặc sổ | 195 | 32,7731% |
| Chủ động | ≥3 ngày hoạt động và (≥3 tin tự viết, hoặc ≥1 ý sổ) | 86 | 14,4538% |

Đã kiểm nhóm pro không lẫn `dev`, `labcoach-k3`: tất cả 86 pro thuộc người giữ sau lọc, và cả 4 pro được đọc thuộc `AI20K Level 3-4`, không thuộc nhóm nội bộ theo `01_learners.csv`. Tuy nhiên đây là kiểm tên nhóm, không xác nhận danh tính từng học viên.

## So sánh ba tính năng giữa các nhóm

| Nhóm | Video: cặp xem đủ 80% / tổng cặp có độ dài | Trợ giảng AI: người dùng tin tự viết / tin | Sổ hiểu bài: người viết / ý viết |
|---|---|---|---|
| Ghé qua | 121/1.183 = 10,2282% | 52 người / 212 tin | 7 người / 22 ý |
| Đều đặn | 951/2.092 = 45,4589% | 33 người / 47 tin | 0 người / 0 ý |
| Chủ động | 1.024/1.675 = 61,1343% | 82 người / 827 tin | 19 người / 80 ý |

## Chân dung 4 pro user

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A đã gắn cho hội thoại | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay lấy đáp án | Chấm 5 câu trả lời AI | Người đọc |
|---|---|---|---|---|---|---|---|
| HV2F457E | 15 ngày hoạt động; học từ 10–13/11, nhiều lượt trong một buổi | API/MCP, temperature, tình huống đạt 20/20; nhiều vị trí Day 1/3/5 | 49 tin: tu_hoi 29, coc_loc 8, ngoai_bai 6, hoi_sau 2, neu_y_rieng 2, bam_nut 1, dap_ngan 1 | Có sâu ở MCP/API nhưng 14/49 tin ngoài hoặc cộc lốc; không tự động là toàn bộ sâu | 2 ai_replies; chủ yếu hỏi để hiểu; có trả lời bạn học sau khi được hỏi | T00986 đúng/rõ; T00987 đúng/rõ; T00991 đúng/rõ; T00992 đúng/rõ; T01230 đúng/rõ | Cả hai đã đọc |
| HV2CCF09 | 5 ngày hoạt động; dày trong 11/11 | Agent, trí nhớ, dữ liệu cũ, test sản phẩm, clarification | 38 tin: dap_ngan 26, neu_y_rieng 9, tu_hoi 3 | 35/38 tin ngắn hoặc trả câu AI; có ý riêng ở 9 tin, cần không gọi pro bằng nhắn nhiều | Có phản biện và ví dụ quy trình; T00994 chỉ ra lệch 20 test với production | T00978 đúng/rõ; T00981 đúng/rõ; T00994 đúng/rõ; T01002 đúng/rõ; T01005 đúng/rõ | Cả hai đã đọc |
| HV949369 | 7 ngày hoạt động; 23 tin tự viết, 23 video hoàn thành 80% | AI/ML/DL, GenAI/LLM, Transformer; T00669 và T00675 có ví dụ/so sánh | 36 tin: tu_hoi 23, neu_y_rieng 7, hoi_sau 2, bam_nut 2, dap_ngan 2 | Kết hợp hỏi tự viết, đối chiếu và ví dụ; 9 tin kiến tạo/đào sâu trong 36 tin | Ưu tiên hiểu cơ chế; T00662 và T00669 nêu ý riêng rồi xin kiểm tra | T00663 đúng/rõ; T00664 đúng/rõ; T00669 đúng/rõ; T00675 đúng/rõ; T00680 đúng/rõ | Cả hai đã đọc |
| HVFE6ABE | 15 ngày hoạt động; 19 ý sổ, 53 video hoàn thành 80% | Prompt/persona, temperature/top-p, chi phí chìm, hiệu ứng neo; hỏi ở Day 2/4/6 | 51 tin: bam_nut 28, tu_hoi 12, neu_y_rieng 6, hoi_sau 4, dap_ngan 1 | 19 ý sổ và 10 tin kiến tạo/đào sâu; nhiều nút nhưng không chỉ nhắn nhiều | Có so sánh prompt và phản biện, nhưng một vài câu hỏi ngoài bài và AI có từ chối | T00830 đúng/rõ; T00831 đúng/rõ; T00834 sai/từ chối nhầm; T00928 đúng/rõ; T00929 đúng/rõ | Cả hai đã đọc |

## So với số đông

Người chủ động có 61,1343% cặp xem ≥80%, cao hơn 45,4589% ở nhóm đều đặn và 10,2282% ở nhóm ghé qua. Tuy nhiên đây là khác biệt hành vi quan sát, chưa chứng minh nhãn sâu nhân quả. Mẫu 300 còn cho thấy 84/300 tin là `bam_nut` và 45/300 là `hoi_sau`; không thể gọi toàn bộ người dùng nhiều là pro learner. Thiết kế nên giữ khả năng đặt câu hỏi sâu, hiện gợi ý tiếp theo và dùng nhận xét sổ để khóa ý chính.

## Insight
1. **Thông tin sổ đi kèm mức chủ động cao:** 19/86 pro có viết sổ; họ có 53 cặp video xem đủ, cao hơn 1.024/1.675 cặp của toàn nhóm chủ động. Hai mã dẫn chứng: T00972 (phản biện về agent tác động thế giới vật lý) và T00994 (chỉ ra giới hạn 20 test case). Cần xem thêm đánh giá hiểu vì số viết không chứng minh độ đúng.
2. **Pro không chỉ nhắn nhiều:** HV949369 vừa tự nêu ví dụ về temperature (`T00669`) vừa hỏi causal mask; HV2CCF09 phản biện giới hạn test case (`T00994`) và làm rõ cách hỏi lại (`T01004`). Đây là ít nhất hai người có theo vết sâu. Tuy vậy nhiều tin cộc lốc hoặc bấm nút vẫn hiện trong cùng profile.

**Đề xuất cho sản phẩm:** Thêm “nhìn lại ý đã hỏi – câu trả lời – phản hồi tiếp” sau mỗi lượt học AI; tăng gợi ý sâu và yêu cầu người học tự giải thích ngắn, đồng thời không ghi điểm theo số tin.

**Sự kiện còn thiếu:** Điểm hiểu độc lập sau video/sổ, kết quả quiz, lịch buổi lớp, và nhãn đúng/sai của AI; log hiện chỉ có proxy hành vi và phản hồi tự phát.

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận:** Chưa đủ chứng cứ để kết luận cả hai; có dấu hiệu hành vi tích cực nhưng thiếu outcome hiểu độc lập và lịch lớp.

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| 42,3434% | Cặp người–video xem được ≥80% đoạn hợp nhất | 2.096/4.950 cặp có độ dài |
| 31,5041% | Quay lại trong ngày 7–13 sau hành vi học đầu tiên | 155/492 người đủ follow-up |
| 61,1343% | Cặp xem đủ 80% trong nhóm chủ động | 1.024/1.675 cặp |

**Một đề xuất cho đội sản phẩm:** Đầu tư AI theo chất lượng lượt hỏi sâu và khả năng người học tự giải thích, không theo tổng tin; nối AI với quiz/sổ và follow-up hiểu sau lượt trao đổi.

**Một điều tracking còn thiếu:** Thêm kết quả hiểu chuẩn hóa sau video/sổ và thời gian buổi lớp để xác định hiệu quả “trước buổi”.
