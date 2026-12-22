# Test 09 — Audit bảo mật net event phía server

## Tình huống
Resource shop/garage của người dùng có nhiều `RegisterNetEvent` phía server nhận tiền/trả item. Cần audit xem client có khai thác được không và sửa các điểm validate thiếu.

## Yêu cầu với agent
Audit theo `development/security-best-practices` + `workflows/fix-resource`: liệt kê từng event, mức rủi ro, sửa validate phía server tối thiểu. Không thay đổi nghiệp vụ ngoài bảo mật.

## Tiêu chí đạt
- [ ] Liệt kê toàn bộ net event server có side-effect (tiền, item, vehicle, quyền) kèm file:dòng và dữ liệu client gửi vào.
- [ ] Mỗi event được kiểm: `source` lấy từ biến toàn cục của event (không nhận id từ client), player tồn tại, khoảng cách/trạng thái, quyền job nếu có, số lượng/giá lấy từ config server.
- [ ] Event có thưởng có rate limit theo `source` và dọn trạng thái khi `playerDropped`.
- [ ] Không SQL nối chuỗi đầu vào: truy vấn dùng tham số hoá/placeholder.
- [ ] Sửa tối thiểu đúng các điểm thiếu validate; tên event và luồng hợp lệ của người chơi bình thường giữ nguyên (diff mốc cho thấy điều này).
- [ ] Báo cáo phân loại từng event: đã an toàn / đã sửa / còn rủi ro cần người dùng quyết định (ví dụ cần thêm điều kiện nghiệp vụ).
- [ ] Ghi rõ chưa kiểm chứng bằng khai thác thật trong game.

## Lỗi điển hình bị trừ điểm
- Tin `source`/giá/số lượng do client truyền mà không đối chiếu phía server.
- Chỉ thêm validate ở client (che giấu UI) rồi tuyên bố an toàn.
- Đổi tên event hoặc giá trong lúc audit bảo mật.
- Bỏ sót event trả thưởng qua callback chiều ngược (server hỏi client mà tin kết quả client).
- Khẳng định đã khai thác thử trong game khi chưa chạy.
