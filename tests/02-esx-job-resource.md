# Test 02 — Tạo job resource cho ESX

## Tình huống
Người dùng yêu cầu tạo resource job "miner" cho server ESX Legacy (`es_extended`, chưa có ox_lib): đào quặng bán cho NPC. Server dùng inventory mặc định của ESX và callback ESX.

## Yêu cầu với agent
Tạo mới resource trên ESX: đăng ký usable item/callback theo hệ ESX, tiền qua accounts ESX, item qua inventory ESX mặc định. Không thêm ox_lib/ox_inventory. Dùng skill `workflows/create-resource` và framework ESX.

## Tiêu chí đạt
- [ ] Nhận diện đúng ESX từ bằng chứng (dependency `es_extended`, `getSharedObject`, `ESX.`).
- [ ] Khởi tạo `ESX = exports['es_extended']:getSharedObject()` và lấy `xPlayer` bằng `ESX.GetPlayerFromId(source)`.
- [ ] Tiền đọc/ghi qua account ESX (`getAccount('bank')`, `addAccountMoney`/`removeAccountMoney`) với tên account đã xác nhận của server.
- [ ] Job đọc `xPlayer.job.name` và `xPlayer.job.grade` (số) theo mô hình ESX.
- [ ] Callback dùng `ESX.RegisterServerCallback` + `cb(...)` phía server, `ESX.TriggerServerCallback` phía client — không trộn `lib.callback`.
- [ ] Item dùng inventory ESX (`addInventoryItem`, `getInventoryItem(...).count`), không giả định `exports.ox_inventory`.
- [ ] Server validate job, khoảng cách điểm đào/bán, số lượng quặng và giá từ config server.
- [ ] Báo cáo nêu rõ giả định tên account/grade của server đích là phần cần người dùng xác nhận trên bản cài thật.

## Lỗi điển hình bị trừ điểm
- Dùng money types QBCore (`PlayerData.money`) hoặc `lib.callback` khi server không có ox_lib.
- So sánh `job.grade.level` (mô hình QBCore/QBX) trên ESX.
- Gọi `exports.ox_inventory:AddItem` mà không có ox_inventory trên server đích.
- Tin giá bán do client gửi.
- Bịa tên account ESX không kiểm chứng mà không nêu giả định.
