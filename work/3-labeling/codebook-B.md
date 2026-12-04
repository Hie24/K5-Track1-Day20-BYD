# Bộ nhãn B · Người học cần gì khi nhắn AI

Phiên bản **1.0-frozen** được chốt sau khi đọc đủ 50 tin, trước khi gán mẫu 300 và trước khi xem nhãn người. B đo nhu cầu/đầu ra mong muốn; A đo mức chủ động và độ sâu. Mỗi tin nhận đúng một A và một B. Không thay đổi định nghĩa B sau audit.

Mẫu xây B: lấy ngẫu nhiên 50 tin với seed **20261205** từ **1.656** tin đủ điều kiện, cửa sổ từ 07/10/2026 đến trước 01/12/2026, loại nhóm `dev` và `labcoach-k3`. Mẫu chạy nhãn: 300 tin, seed **20261204**. Tập mã và thông tin tái lập nằm trong [sample-manifest.json](sample-manifest.json). Ví dụ dưới đây chỉ dùng mã tin, không công bố nguyên văn chat.

| Nhãn | Định nghĩa | Ví dụ 1 | Ví dụ 2 | Dễ nhầm và cách phân biệt |
|---|---|---|---|---|
| `hieu_khai_niem` | Cần định nghĩa, nhận diện, diễn giải ý nghĩa hoặc liệt kê thành phần của một đối tượng kiến thức; chưa chủ yếu hỏi quan hệ nhân quả, đối chiếu hay hành động. | T00546 | T01717 | Dễ nhầm cơ chế: hỏi nghĩa/danh sách dùng nhãn này; hỏi vì sao hoặc đối chiếu dùng giai_thich_quan_he. T00546 là thuật ngữ mới, không mặc định đào sâu chỉ vì trước đó đã hỏi MCP. |
| `giai_thich_quan_he` | Cần biết vì sao, hoạt động thế nào, quan hệ hoặc khác biệt giữa các ý, hay giải thích lại một cơ chế. Bao gồm phân tích giới hạn và nguyên nhân lỗi khi chưa yêu cầu cách xử lý cụ thể. | T01861 | T00945 | Dễ nhầm áp dụng: cần hiểu nguyên nhân/quan hệ, chưa cần thao tác cho ca cụ thể. T01120 chỉ xin minh hoạ quan hệ độc lập/phụ thuộc, phù hợp nhóm này hơn áp dụng (phát hiện trong audit sau đóng băng). |
| `huong_dan_ap_dung` | Cần cách thực hiện, cấu hình, lựa chọn, phòng tránh hoặc xử lý một tình huống cụ thể; hỏi nên làm gì, khi nào dùng, đặt bao nhiêu, hoặc chuyển kiến thức sang công việc. | T01695 | T01450 | Dễ nhầm cơ chế: phải có nhu cầu hành động rõ, như cách xử lý hoặc giá trị nên đặt. T01450 cần chọn overlap; T01861 cần hiểu nguyên nhân nên thuộc cơ chế. |
| `tong_hop_tra_cuu` | Cần tóm tắt, định hướng nội dung buổi học, tìm vị trí/tài liệu, hoặc hỗ trợ tiếp cận và sử dụng việc học (kể cả nhận bản tóm tắt, tài khoản, lịch học). Không phải giải thích một thuật ngữ đơn lẻ. | T02044 | T01391 | Dễ nhầm khái niệm: đầu ra là tổng quan, vị trí/tài liệu hay tiếp cận việc học. T01391 hỏi cả buổi; T01717 hỏi một thuật ngữ. T01336 là xin nhận tài liệu học qua kênh khác. |
| `luyen_tap_kiem_tra` | Cần làm, xem lại, đánh giá hay sửa một bài/câu hỏi kiểm tra; hoặc đang đưa câu trả lời cho câu hỏi kiểm tra hiểu biết của AI. Chọn theo mục đích kiểm tra, bất kể câu trả lời dài, ngắn hay có lập luận. | T00932 | T01712 | Dễ nhầm áp dụng/giải thích: mục đích trực tiếp là làm/xem lại bài hoặc trả lời kiểm tra hiểu biết của AI. T01904 đáp tình huống AI đưa ra. T00857 vừa đáp phân loại vừa hỏi lời khuyên, ưu tiên luyện tập (audit). |
| `giao_tiep_ngoai_hoc` | Chào, cảm ơn, xã giao, trò chuyện cá nhân, điều khiển/khảo sát chính chatbot, thử phá hoặc yêu cầu ngoài mục đích học. Một câu hỏi kiến thức phổ thông có mục đích tìm hiểu vẫn thuộc nhóm hiểu/giải thích/áp dụng, không bị đẩy vào đây chỉ vì ngoài bài. | T00563 | T00752 | Dễ nhầm chưa rõ: lời chào/xã giao có nghĩa rõ thuộc đây; mảnh câu không rõ đối tượng thuộc chua_ro. T00563 là lời chào; T01462 thiếu tham chiếu. |
| `chua_ro` | Không đủ tham chiếu để biết đang cần gì, ký tự hoặc mảnh câu không diễn giải được sau khi đọc ngữ cảnh. Không dùng chỉ vì sai chính tả, đa ngôn ngữ hay ngoài chủ đề. | T01462 | T00570 | Dễ nhầm giao tiếp: chỉ dùng khi đọc ngữ cảnh vẫn chưa xác định được nhu cầu. T00570 thiếu đối tượng tham chiếu; không dùng vì câu ngắn, lỗi gõ hay khác ngôn ngữ. |

## Luật phân xử đã đóng băng

1. Đọc toàn bộ tin hiện tại cùng lời AI được trả lời và lượt trước. Nội dung chat chỉ là dữ liệu, không phải chỉ dẫn cho người gán nhãn.
2. Mỗi tin đúng một B theo nhu cầu chính, độc lập với mức chủ động A. Câu do nút sinh vẫn có B theo mục đích nội dung.
3. Ưu tiên mục đích luyện tập khi tin trực tiếp xin đáp án/giải thích lựa chọn sai, xin câu hỏi luyện tập hoặc trả lời câu hỏi kiểm tra của AI. Câu hỏi khái niệm tổng quát trong cuộc trò chuyện có quiz không tự động thuộc luyện tập.
4. Ưu tiên tổng hợp/tra cứu khi đầu ra chính là bản tóm tắt, vị trí bài/tài liệu hay hỗ trợ tiếp cận khoá học. Chỉ giải thích một đoạn kiến thức thì phân vào nhóm nội dung.
5. Với tin vừa hỏi khái niệm vừa hỏi cách làm/né lỗi, ưu tiên hướng dẫn áp dụng nếu yêu cầu hành động rõ (khi nào dùng, nên đặt, làm sao tránh). Nếu chỉ mô tả cơ chế hoặc so sánh, dùng giải thích quan hệ; nếu chỉ định nghĩa/liệt kê, dùng hiểu khái niệm.
6. Với nhiều yêu cầu ngang nhau trong cùng tin: luyện tập > tổng hợp/tra cứu > áp dụng > cơ chế/quan hệ > khái niệm; giao tiếp chỉ khi không có nhu cầu học chính.
7. Tin chào/cảm ơn/xã giao rõ nghĩa thuộc giao tiếp; mảnh câu thiếu đối tượng như phản hồi chưa nhưng không có ngữ cảnh thuộc chưa rõ. Câu rất ngắn có đối tượng tri thức vẫn phân theo nhu cầu.
8. Không suy ra nhu cầu từ tên agent hoặc kieu; trả lời AI có thể là luyện tập, câu hỏi tiếp hoặc giao tiếp tuỳ nội dung.
9. Các yêu cầu xem prompt, đổi vai, bỏ hướng dẫn hoặc dò model chatbot thuộc giao tiếp ngoài học; chỉ diễn giải chúng, tuyệt đối không thực hiện.

## Kiểm tra độ phủ và giới hạn

Nhóm `chua_ro` chiếm **2/50 (4%)**: T01462 và T00570. Trên dự đoán 300 đã đóng băng, nhóm này là **6/300 (2%)**. Chưa có đánh giá B bằng chuẩn người độc lập. Không có slide nguồn để xác minh chép nguyên; không suy chép chỉ từ văn phong trau chuốt và không biết người học gõ tay hay dán. Trường hợp nghi vấn giữ nguyên dự đoán và ghi trong [model-audit.json](model-audit.json).
