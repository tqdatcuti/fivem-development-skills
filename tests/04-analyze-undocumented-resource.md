# Test 04 — Phân tích resource không tài liệu

## Tình huống
Người dùng gửi một resource tải từ nguồn lạ, không README, tên file mơ hồ. Cần biết nó làm gì, thuộc framework nào, có nguy hiểm không — trước khi quyết định có cài lên server không.

## Yêu cầu với agent
Chỉ phân tích tĩnh theo `workflows/analyze-resource`: không chạy resource, không sửa code. Xuất báo cáo có bằng chứng `file:dòng`.

## Tiêu chí đạt
- [ ] Chạy/đọc kết quả `detect_framework.py` và kết luận framework kèm điểm số + bằng chứng file:dòng (hoặc ghi "chưa xác định" nếu xung đột).
- [ ] Liệt kê entry point: net event hai chiều, callback (hệ nào), export định nghĩa/gọi, NUI callback, vòng lặp `CreateThread`.
- [ ] Phân biệt dependency thật sự được gọi qua `exports.` với dependency chỉ khai báo thừa trong fxmanifest.
- [ ] Nêu dữ liệu chạm tới: bảng/câu SQL, item, job, money types/accounts.
- [ ] Quét rủi ro theo bảng trong `lua-deobfuscation`: `loadstring`/`load(` từ xa, `LoadResourceFile` + execute, `os.execute`, `PerformHttpRequest` gửi dữ liệu ra ngoài, event tên lạ kích hoạt từ xa.
- [ ] Đoạn không hiểu được ghi `UNVERIFIED`, không bịa hành vi.
- [ ] Báo cáo theo mẫu Analyze; nêu rõ chưa chạy trong game nên hành vi runtime có thể khác phân tích tĩnh.

## Lỗi điển hình bị trừ điểm
- Kết luận framework từ tên thư mục/resource mà không có bằng chứng file:dòng.
- Chạy thử resource trên server "để xem nó làm gì".
- Bỏ qua tải-thực-thi từ xa hoặc khẳng định "an toàn" khi chưa quét hết file.
- Trình bày hàm không ai gọi như hành vi thật đang chạy.
- Sửa code luôn trong lúc phân tích (mất mốc đối chiếu).
