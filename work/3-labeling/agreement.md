# Độ khớp (Chặng 3)

| So sánh | Khớp / 30 | % |
|---|---|---|
| Người 1 với người 2 (trước khi chốt) | 20 / 30 | 66,7% |
| Model (prompt v1) với nhãn chốt | Chưa chạy | — |
| Model (prompt v2) với nhãn chốt | Chưa chạy | — |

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

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

Chưa có kết quả model v1 để điền bảng này. Không dùng bảng người–người ở trên thay cho đánh giá model.

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | | | | | | | |
| ngoai_bai | | | | | | | |
| bam_nut | | | | | | | |
| dap_ngan | | | | | | | |
| tu_hoi | | | | | | | |
| hoi_sau | | | | | | | |
| neu_y_rieng | | | | | | | |

## Ba tin model gắn sai
| Mã tin | Nhãn chốt | Model gắn | Vì sao sai (định nghĩa mơ hồ, thiếu ngữ cảnh, bị câu trong tin lái…) |
|---|---|---|---|
| | | | |

## Phân bố nhãn trên toàn bộ (hoặc mẫu)
