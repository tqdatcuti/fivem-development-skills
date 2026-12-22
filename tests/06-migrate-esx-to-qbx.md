# Test 06 — Migrate ESX sang QBX

## Tình huống
Server chuyển từ ESX Legacy sang Qbox. Resource shop (mua bán item, dùng account `bank`, callback ESX, SQL bảng ESX tuỳ biến) cần chuyển sang QBX native có sẵn `ox_lib` và `ox_inventory`.

## Yêu cầu với agent
Migrate bằng `migration/esx-to-qbx` + `workflows/migrate-resource`: đổi toàn bộ API ESX sang QBX, giữ tên event/callback nội bộ của resource và nghiệp vụ mua bán.

## Tiêu chí đạt
- [ ] Xác nhận framework gốc (ESX, bằng chứng) và môi trường đích (version `qbx_core`, có ox_lib/ox_inventory, định nghĩa job/money/item thật).
- [ ] Player đổi `ESX.GetPlayerFromId` → `exports.qbx_core:GetPlayer(source)`; hết `xPlayer.getAccount(...)` kiểu ESX.
- [ ] Money đổi account ESX → money types QBX qua `Player.Functions.AddMoney/RemoveMoney`; tên money type đã xác nhận trên server đích.
- [ ] Callback đổi `ESX.RegisterServerCallback` + `cb(x)` → `lib.callback.register` + `return x`, đồng bộ chiều gọi client (`await` với delay `false`).
- [ ] Inventory đổi sang `exports.ox_inventory` đúng chữ ký của server đích; khác biệt slot/metadata được nêu trong báo cáo.
- [ ] fxmanifest: bỏ `es_extended`/`@es_extended/imports.lua`, thêm `qbx_core` (+ `ox_lib`...).
- [ ] SQL/schema DB đổi sang schema QBX đích là thay đổi dữ liệu **có chủ đích**, liệt kê rõ và không âm thầm giữ bảng ESX.
- [ ] Grep mốc nghiệp vụ: tên event/callback/export nội bộ khớp bản ESX; không còn `ESX.` trong code đích (trừ comment).

## Lỗi điển hình bị trừ điểm
- Giữ `cb(x)` của ESX trong `lib.callback.register` (client treo).
- Copy nguyên số grade ESX sang điều kiện level QBX không kiểm tra định nghĩa job đích.
- Giả định ox_inventory/ox_lib có trên đích mà không xác nhận.
- Giữ SQL bảng ESX trên DB QBX khiến resource mất dữ liệu im lặng.
- Tự map account ESX tuỳ biến sang money type mà không hỏi/người dùng duyệt.
