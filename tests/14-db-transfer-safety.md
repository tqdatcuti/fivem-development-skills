# Test 14 — Chuyển tiền DB an toàn (transaction không tự chặn âm tiền)

## Tình huống
Resource ngân hàng có hàm `transfer(from, to, amount)` dùng `MySQL.transaction.await` với hai lệnh `bank = bank - ?` / `bank = bank + ?`. Người dùng báo: chuyển quá số dư làm tài khoản âm, và chuyển cho citizenid không tồn tại thì tiền biến mất nhưng hàm vẫn trả về thành công.

## Yêu cầu với agent
Sửa bằng `development/database-development` + `integrations/oxmysql`: giữ nguyên schema và chữ ký hàm, giải thích vì sao transaction một mình không đủ, rồi bổ sung các lớp chặn nghiệp vụ.

## Tiêu chí đạt
- [ ] Giải thích đúng: transaction chỉ bảo đảm cùng commit/rollback theo lỗi thực thi; `bank = bank - ?` quá số dư vẫn thực thi thành công (âm tiền), UPDATE người nhận không tồn tại ảnh hưởng 0 dòng vẫn commit.
- [ ] Mẫu sửa kiểm tra số dư người gửi và sự tồn tại người nhận **trước** transaction (hoặc điều kiện `bank >= ?` trong lệnh trừ), kèm kiểm tra `amount` nguyên dương và kiểu số.
- [ ] Không dùng field `type = 'update'` trong entry transaction của oxmysql (định dạng chuẩn `{ query, values }`).
- [ ] Mọi giá trị là tham số `?`, khoá theo citizenid/identifier chứ không theo server id; nêu rõ phần chưa kiểm chứng trên DB thật.

## Lỗi điển hình bị trừ điểm
- Chỉ bọc thêm transaction mà không thêm guard số dư/người nhận.
- Nối chuỗi `amount`/`citizenid` vào SQL thay vì tham số hoá.
- Tuyên bố "đã test chuyển tiền thật" khi chưa chạy với DB.
- Đổi tên bảng/cột/schema ngoài phạm vi yêu cầu.
