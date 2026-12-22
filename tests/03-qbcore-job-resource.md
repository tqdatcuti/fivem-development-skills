# Test 03 — Tạo job resource cho QBCore

## Tình huống
Người dùng yêu cầu tạo resource job "taxi" cho server QBCore truyền thống (`qb-core` + qb-inventory, chưa có ox_lib): tài xế chở NPC, nhận tiền theo quãng đường. Server dùng callback và inventory mặc định của QBCore.

## Yêu cầu với agent
Tạo mới resource trên QBCore: lấy player bằng `QBCore.Functions.GetPlayer`, tiền qua money types, item qua qb-inventory nếu cần. Dùng skill `workflows/create-resource` và framework QBCore.

## Tiêu chí đạt
- [ ] Nhận diện đúng QBCore từ bằng chứng (dependency `qb-core`, `GetCoreObject`, `QBCore.Functions.`).
- [ ] Khởi tạo `QBCore = exports['qb-core']:GetCoreObject()`; player object có `.PlayerData` và `.Functions.*`.
- [ ] Tiền thao tác qua `Player.Functions.AddMoney/RemoveMoney` với money types (`cash`/`bank`) đã xác nhận.
- [ ] Job đọc `Player.PlayerData.job.name` và `job.grade.level` theo mô hình QBCore (không dùng grade dạng số của ESX).
- [ ] Callback dùng `QBCore.Functions.CreateCallback` + `cb(...)` và `QBCore.Functions.TriggerCallback` đồng bộ hai phía.
- [ ] Item (nếu có) dùng qb-inventory đúng chữ ký `AddItem(name, amount, slot, info)`, không nhầm slot với metadata ox_inventory.
- [ ] Server tự tính tiền theo quãng đường và validate trạng thái chuyến; client không gửi số tiền cuối.
- [ ] Báo cáo ghi version qb-core đã đối chiếu và phần chưa kiểm chứng trên server thật.

## Lỗi điển hình bị trừ điểm
- Dùng `lib.callback` khi server đích không có ox_lib.
- Nhầm chữ ký qb-inventory với ox_inventory (slot vs metadata).
- Lấy giá/tiền thưởng từ tham số client.
- Dùng API ESX (`getAccount`) trên QBCore.
- Callback một nhánh không gọi `cb()` khiến client treo.
