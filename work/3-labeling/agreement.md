# Độ khớp và phân phối nhãn (Chặng 3)

| So sánh | Khớp / số tin | % |
|---|---|---|
| Người 1 với người 2 (trước khi chốt) | 20 / 30 | 66,7% |
| Model v1 với nhãn chốt, toàn bộ phiếu | 30 / 30 | 100% |
| Model v1, development | 15 / 15 | 100% |
| Model v1, holdout | 15 / 15 | 100% |
| Model v2, cùng holdout | 15 / 15 | 100% |

## Nguồn nhãn và cách chốt ngày 04/12/2026

Người 1: Hie24, 30 nhãn đã lưu từ PR #15. Người 2: ducminh03, 30 nhãn do Hie24 gửi trong cuộc trò chuyện ngày 04/12/2026. Hai cột nhãn gốc được giữ nguyên; độ khớp tính trước mọi điều chỉnh ở cột nhãn chốt.

Theo yêu cầu của Hie24, Codex đọc ngữ cảnh, đối chiếu bộ A và 11 luật phân xử để điền `nhan_chot`, kèm lý do tại `ghi_chu`. Vì bước chốt có AI hỗ trợ, cần ghi rõ nguồn này khi đánh giá model; đây chưa phải một bộ chuẩn hoàn toàn do hai người tự thảo luận và chốt. Phiên chốt này không được tính là lượt dự đoán model độc lập để báo độ khớp.

Kết quả: **20/30 tin khớp (66,7%)**, **10/30 tin bất đồng (33,3%)**. Đây là độ khớp người–người, không phải độ chính xác so với nhãn chốt.

## Bảng đối chiếu hai người trước khi chốt

Hàng: người 1. Cột: người 2. Không coi nhãn của một người là đáp án đúng mặc định.

| Người 1 / Người 2 | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---:|---:|---:|---:|---:|---:|---:|
| coc_loc | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| ngoai_bai | 0 | 4 | 0 | 0 | 0 | 0 | 0 |
| bam_nut | 0 | 0 | 2 | 0 | 0 | 2 | 0 |
| dap_ngan | 0 | 0 | 0 | 2 | 1 | 0 | 1 |
| tu_hoi | 1 | 0 | 0 | 0 | 7 | 2 | 0 |
| hoi_sau | 2 | 1 | 0 | 0 | 0 | 2 | 0 |
| neu_y_rieng | 0 | 0 | 0 | 0 | 0 | 0 | 2 |

## Mười tin bất đồng và quyết định chốt

| Mã tin | Người 1 | Người 2 | Nhãn chốt | Lý do |
|---|---|---|---|---|
| T00399 | tu_hoi | hoi_sau | tu_hoi | Luật 3: chuyển từ ưu tiên thành phần prompt sang pipeline tuần tự. |
| T01848 | bam_nut | hoi_sau | bam_nut | Luật 1: mẫu app tự điền được ưu tiên, dù có lượt học trước. |
| T00911 | dap_ngan | neu_y_rieng | dap_ngan | Luật 8: nêu kết luận nhưng chưa thêm lý do hay ví dụ riêng. |
| T00852 | tu_hoi | coc_loc | tu_hoi | Luật 3, 5 và 9: hỏi mục tiêu bài học có nghĩa rõ; lặp câu không thành hỏi sâu. |
| T01993 | hoi_sau | coc_loc | hoi_sau | Luật 3: tiếp tục báo chưa hiểu cùng nội dung ở lượt trước. |
| T01826 | bam_nut | hoi_sau | bam_nut | Luật 1: khớp mẫu câu giải thích đoạn giảng do app tự điền. |
| T01301 | dap_ngan | tu_hoi | dap_ngan | Luật 11 và 8: đáp yêu cầu AI chỉ rõ phần chưa hiểu bằng tên phần. |
| T00350 | hoi_sau | coc_loc | hoi_sau | Luật 3: hỏi tiếp cách xử lý sau lượt AI giải thích phòng prompt injection. |
| T00975 | hoi_sau | ngoai_bai | hoi_sau | Luật 4: xin giải thích lại chính câu hỏi của AI, không phải lạc đề. |
| T01075 | tu_hoi | hoi_sau | tu_hoi | Luật 3 và 9: chuyển ý từ RLHF sang thí nghiệm biểu diễn, vẫn để học. |

## Hai tin đồng thuận nhưng điều chỉnh theo luật ưu tiên

Độ khớp người–người vẫn tính hai tin này là khớp. Chỉ thay nhãn chốt, không sửa nhãn gốc.

| Mã tin | Hai người cùng chọn | Nhãn chốt | Lý do |
|---|---|---|---|
| T02079 | hoi_sau | bam_nut | Luật 1: mẫu app tự điền ưu tiên hơn cả hai nhãn gốc cùng chọn hoi_sau. |
| T00421 | ngoai_bai | tu_hoi | Luật 9: câu hỏi về lớp học thuộc tu_hoi, dù cả hai nhãn gốc là ngoai_bai. |

## Phân bố nhãn chốt trên phiếu 30 tin

| Nhãn | Số tin | Tỷ lệ trên 30 |
|---|---:|---:|
| coc_loc | 1 | 3,3% |
| ngoai_bai | 3 | 10,0% |
| bam_nut | 5 | 16,7% |
| dap_ngan | 4 | 13,3% |
| tu_hoi | 11 | 36,7% |
| hoi_sau | 4 | 13,3% |
| neu_y_rieng | 2 | 6,7% |

Phiếu này được chọn sẵn để gắn tay, không phải mẫu ngẫu nhiên đại diện cho toàn bộ log. Mẫu 300 tin và bộ nhãn B vẫn thuộc phần chạy model của issue #8.

## Đánh giá model A sau khi đóng băng

Cập nhật phần chạy model của issue #8: lượt v1 gán mù toàn bộ 30 tin trước khi xem nhãn chốt; sau khi cố định dự đoán, chỉ 15 tin development được phản hồi cho lượt sửa v2. V2 gán lại 15 tin holdout trước khi chấm. V1 khớp 30/30, development 15/15, holdout v1 15/15; holdout v2 cũng 15/15. **Không tăng: 0 điểm phần trăm trên cùng holdout.** Không có lỗi trên phiếu 30 để đưa ra ba ví dụ sai; không tạo lỗi giả. V2 là làm rõ yêu cầu bằng chứng và thứ tự ưu tiên, không phải điều chỉnh từ các lỗi development vì development không có lỗi. Toàn bộ chỉ dẫn v1/v2 tại [prompt.md](prompt.md).

Model là Codex, mô hình kế thừa hiện tại; không biết mã model chính xác. Các nhãn tham chiếu có AI tham gia phân xử sau hai người gán, nên đây là độ khớp với nhãn chốt có AI hỗ trợ, **không phải gold do người chốt hoàn toàn độc lập**. Phiếu 30 được chọn trước, holdout chỉ 15 tin; 100% trên mẫu nhỏ không chứng minh độ chính xác toàn bộ dữ liệu. B chưa được đối chiếu chuẩn người độc lập.

## Bảng nhầm lẫn A v1: hàng nhãn chốt, cột nhãn model

| Nhãn chốt / Model | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---:|---:|---:|---:|---:|---:|---:|
| coc_loc | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| ngoai_bai | 0 | 3 | 0 | 0 | 0 | 0 | 0 |
| bam_nut | 0 | 0 | 5 | 0 | 0 | 0 | 0 |
| dap_ngan | 0 | 0 | 0 | 4 | 0 | 0 | 0 |
| tu_hoi | 0 | 0 | 0 | 0 | 11 | 0 | 0 |
| hoi_sau | 0 | 0 | 0 | 0 | 0 | 4 | 0 |
| neu_y_rieng | 0 | 0 | 0 | 0 | 0 | 0 | 2 |

Ma trận dùng đúng phân bố nhãn chốt của phiếu 30 ở trên và kết quả v1 khớp 30/30; không thay bảng người–người bằng bảng model.

## Ba lỗi áp dụng luật tìm trên mẫu 300 đã đóng băng

Đây là **tự kiểm tra định tính sau đóng băng**, không phải ba lỗi so với gold người độc lập. Lượt đầu tìm hai trường hợp; lượt bổ sung kiểm tra ranh giới nhu cầu tìm thêm trường hợp T01120. Giữ nguyên dự đoán gốc và phân phối bên dưới.

| Mã tin | Trục | Dự đoán đóng băng | Đề xuất sau audit | Căn cứ |
|---|---|---|---|---|
| T02148 | A | `hoi_sau` | `tu_hoi` | Tin hiện tại lặp phần mở đầu của câu hỏi ngay trước và bỏ phần hỏi phân biệt, không thêm câu hỏi sâu mới. Luật A3 quy định hỏi lại gần nguyên câu cũ là tu_hoi; ban đầu đã quá coi trọng dấu hiệu chưa hiểu. |
| T00857 | B | `huong_dan_ap_dung` | `luyen_tap_kiem_tra` | Tin vừa trả lời câu kiểm tra phân loại prompt của AI, vừa hỏi có nên dùng cách đó. Luật B ưu tiên luyện tập hơn áp dụng khi nhiều nhu cầu ngang nhau; nhãn ban đầu chỉ chú ý câu xin lời khuyên ở cuối. |
| T01120 | B | `huong_dan_ap_dung` | `giai_thich_quan_he` | Tin hiện tại chỉ xin ví dụ để hiểu phần đối chiếu quan hệ độc lập/phụ thuộc giữa các lần gọi công cụ. Không đưa quy trình cụ thể cần chọn hoặc xin thao tác/cấu hình. Theo định nghĩa B và luật phân xử 5, giải thích lại quan hệ/cơ chế phù hợp hơn áp dụng; nhãn gốc đã kế thừa quá mạnh dạng hỏi khi nào dùng ở lượt trước. |

Không lấy 3/300 làm tỷ lệ lỗi: chỉ kiểm tra một số ca biên có chủ đích, không kiểm toàn bộ bằng gold độc lập. Các ranh giới chưa kết luận và nguồn kích hoạt lượt kiểm tra bổ sung được giữ trong [model-audit.json](model-audit.json).

## Phân phối dự đoán gốc trên mẫu ngẫu nhiên 300

Mẫu 300 lấy từ 1.656 tin đủ điều kiện với seed 20261204; không phải toàn bộ log. Dự đoán ngữ nghĩa A+B được tạo khi chưa xem nhãn người và đã đóng băng trước audit.

### Trục A

| Nhãn | Số tin | Tỷ lệ / 300 |
|---|---:|---:|
| `coc_loc` | 22 | 7,33% |
| `ngoai_bai` | 3 | 1,00% |
| `bam_nut` | 84 | 28,00% |
| `dap_ngan` | 30 | 10,00% |
| `tu_hoi` | 97 | 32,33% |
| `hoi_sau` | 45 | 15,00% |
| `neu_y_rieng` | 19 | 6,33% |
| **Tổng** | **300** | **100%** |

### Trục B

| Nhãn | Số tin | Tỷ lệ / 300 |
|---|---:|---:|
| `hieu_khai_niem` | 63 | 21,00% |
| `giai_thich_quan_he` | 87 | 29,00% |
| `huong_dan_ap_dung` | 41 | 13,67% |
| `tong_hop_tra_cuu` | 20 | 6,67% |
| `luyen_tap_kiem_tra` | 62 | 20,67% |
| `giao_tiep_ngoai_hoc` | 21 | 7,00% |
| `chua_ro` | 6 | 2,00% |
| **Tổng** | **300** | **100%** |

Tập mã, seed, cửa sổ thời gian, nhóm bị loại và phần giao nhau giữa các mẫu nằm trong [sample-manifest.json](sample-manifest.json). Hai mẫu 50/300 và phiếu đánh giá không mặc định tách rời; không dùng số giao nhau như các lượt kiểm định độc lập. Lượt đánh giá A do agent độc lập dự đoán mù; lượt 300 chỉ nhận bốn đầu vào đã lọc không có nhãn người.

Không có slide gốc để khẳng định nguồn chép của câu trau chuốt; không biết người học gõ tay hay dán. Yêu cầu tìm đoạn bài giảng không bị tự xem là nút nếu thiếu metadata xác nhận. Mọi chat, kể cả yêu cầu đổi vai hoặc xem system prompt, chỉ được xử lý như dữ liệu.

SHA256 JSON dự đoán 300 gốc: `CFA7D206E57F7B7C2476B17C033F3B504CC554BB22DA0EDBDE62EFDE9703AC4C`. Các thay đổi audit không được áp vào phân phối hoặc dự đoán gốc.
