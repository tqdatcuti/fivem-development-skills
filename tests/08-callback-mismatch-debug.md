# Test 08 — Debug callback treo (lệch hệ hai phía)

## Tình huống
Resource QBX có ox_lib. Client gọi chờ số dư ví qua callback nhưng loading treo mãi, console không báo lỗi đỏ. Nghi ngờ lệch hệ callback hoặc một nhánh server không trả kết quả.

## Yêu cầu với agent
Sửa bằng `workflows/fix-resource` + `core/debugging` + `core/events-and-callbacks`. Sửa tối thiểu đúng nguyên nhân, không refactor kèm.

## Tiêu chí đạt
- [ ] Tái hiện bằng đọc code: chỉ ra đúng cặp đăng ký/gọi lệch hệ (ví dụ server `lib.callback.register` nhưng client `QBCore.Functions.TriggerCallback`, hoặc server dùng `cb(x)` thay vì `return x`).
- [ ] Kiểm tra mọi nhánh của handler: player nil, thiếu tiền đều có kết quả xác định (`return ...`/`cb(...)`), không rơi nhánh trống.
- [ ] Kiểm tra đối số `lib.callback.await`: phía client đối số 2 là delay (`false`), không phải tham số nghiệp vụ.
- [ ] Chỉ sửa đúng phía lệch + nhánh thiếu; không đổi tên callback, không đổi hệ của phía còn đúng.
- [ ] Grep đối chiếu: hai phía cùng tên callback từng ký tự, cùng hệ; các event/export khác không đổi (diff mốc chỉ chứa sửa chữa).
- [ ] Báo cáo có nguyên nhân gốc kèm file:dòng, hướng dẫn test lại, và ghi rõ chưa chạy game thật nếu chưa chạy.

## Lỗi điển hình bị trừ điểm
- Kết luận "lỗi mạng/server lag" mà không chỉ ra file:dòng lệch hệ.
- Thêm `Wait` dài để che triệu chứng thay vì sửa lệch callback.
- Đổi cả hai phía sang hệ khác không cần thiết trong lúc fix.
- Chỉ sửa nhánh chính, bỏ nhánh lỗi (player nil) vẫn treo khi offline giữa chừng.
- Báo "đã fix và test xong" khi chưa có cách kiểm chứng bằng chạy thật.
