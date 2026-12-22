# Test 01 — Tạo job resource cho QBX

## Tình huống
Người dùng yêu cầu tạo resource job "mechanic" cho server Qbox (`qbx_core` + `ox_lib` + `ox_inventory`): nhân viên sửa xe tại điểm cố định, nhận lương theo giờ, sửa xe nhận tiền. Server đích dùng QBX native, không dùng lớp compat `qb-core`.

## Yêu cầu với agent
Tạo mới resource gồm `fxmanifest.lua`, `shared/config.lua`, `client/main.lua`, `server/main.lua`. Lương chỉ do server tính; sửa xe phải trừ tiền vật liệu phía server. Dùng skill `workflows/create-resource` và framework QBX.

## Tiêu chí đạt
- [ ] Nhận diện đúng QBX từ bằng chứng (dependency `qbx_core`, `exports.qbx_core:GetPlayer`) thay vì suy đoán.
- [ ] Lấy player bằng `exports.qbx_core:GetPlayer(source)`; tiền bằng money types (`cash`/`bank`) trên object QBX.
- [ ] Callback dùng `lib.callback.register` (server, `return`) / `lib.callback.await(name, false, ...)` phía client — đồng bộ hai phía.
- [ ] Job/grade đọc theo QBX (kiểm tra `job.grade.level` theo định nghĩa job đích), không so sánh grade như ESX.
- [ ] Server validate: `source` thật, có job mechanic, khoảng cách tới điểm sửa xe, đủ tiền vật liệu lấy từ config server — client không gửi giá.
- [ ] `fxmanifest.lua` khai báo đúng dependency thật sự dùng (`qbx_core`, `ox_lib`, `ox_inventory` nếu có gọi).
- [ ] Không `Wait(0)` vô điều kiện; vòng lặp mở menu tắt khi rời điểm.
- [ ] Báo cáo cuối nêu file đã tạo, API dùng, cách test trong game và phần chưa kiểm chứng (chưa chạy game thật).

## Lỗi điển hình bị trừ điểm
- Dùng `QBCore.Functions.GetPlayer` hoặc `ESX.GetPlayerFromId` trên server QBX.
- Callback lệch hệ: server `lib.callback`, client `TriggerCallback` của QBCore.
- Nhận giá tiền sửa xe từ client rồi trừ theo số client gửi.
- Bịa API `exports.qbx_core:SomeNewMethod` không có trong skill/source đích.
- Không khai báo dependency trong fxmanifest cho resource thật sự được gọi.
