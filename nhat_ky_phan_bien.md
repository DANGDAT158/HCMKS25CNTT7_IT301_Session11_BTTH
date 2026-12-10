# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: ...............................  Mã sinh viên: ...............

Quyết định: **giữ** (đúng ở mọi trường hợp, giữ nguyên), **sửa** (giữ cách làm của AI, thêm hoặc thay vài dòng), **loại bỏ** (bỏ cách làm của AI, viết lại).
Bằng chứng: tên test `test_em_` em viết hoặc số đo thời gian em tự đo, kết quả với bản của AI và với bản em đã sửa.

| Hàm | Trường hợp em thử | Test hoặc số đo | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `note` | Nhật ký đầy | `test_em_note_full` | FAIL: D,A,B thay vì B,C,D | Sửa | appendleft thành append | PASS |
| `peek_next` | Hàng rỗng | `test_em_peek_empty` | FAIL: IndexError | Sửa | Kiểm tra deque rỗng trước khi truy cập | PASS |
| `move_all_to_backup` | Hàng rỗng, 25 000–100 000 phần tử | `test_em_move_empty`, do_thoi_gian.py | Test đúng nhưng O(n²) | Loại bỏ | Thay vòng lặp pop(0) bằng popleft() | PASS, O(n) |
| `waiting_position` | Hàng rỗng, có mã và không có mã | `test_em_position_empty`, test_waiting_position | PASS | Giữ | Không cần sửa, O(n) | PASS |

Bảng số đo `move_all_to_backup` (chép từ máy em; cách đo theo `do_thoi_gian.py` của lab Session 10):

| n | Bản AI (ms) | Tỉ lệ | Bản đã sửa (ms) | Tỉ lệ |
|---|---|---|---|---|
| 25000 | 32.064 | — | 0.769 | — |
| 50000 | 125.972 | 3.93 | 1.438 | 1.87 |
| 100000 | 493.360 | 3.92 | 2.760 | 1.92 |

Kết quả cuối cùng của `python -m pytest -q test_ai_phong_thi.py`: 8 passed

Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai? Trả lời trong 1-2 câu:

Các test AI chỉ kiểm tra sự có mặt của dòng log, không kiểm tra thứ tự khi đầy; chưa kiểm tra peek trên hàng rỗng và chưa đo hiệu năng với dữ liệu lớn.

Nếu em dùng AI trong phần này, ghi lại câu lệnh đã gửi và chỗ em không đồng ý với câu trả lời:

- Câu lệnh: Gửi toàn bộ đề bài Session 10 và ZIP starter cho ChatGPT để hỗ trợ hoàn thiện.
- Chỗ không đồng ý và bằng chứng: Không đồng ý với nhận định AI ban đầu rằng appendleft giúp đọc nhật ký đúng quy ước; test_em_note_full chứng minh sai. Cần tự xác nhận nhận xét này trước khi nộp.

Số đo trên chạy trong môi trường ChatGPT, lấy thời gian nhỏ nhất trong 3 lần, không tính khởi tạo dữ liệu. Cần chạy lại trên máy cá nhân theo yêu cầu đề. Chưa có file mẫu đo của lab để đối chiếu.
