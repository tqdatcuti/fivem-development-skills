# API Reference — Tra nhanh tối thiểu theo framework

Tài liệu tham chiếu (không phải skill): mỗi ô là API đúng của framework đó. Chi tiết từng framework ở `../frameworks/<name>/`. Chỉ dùng các API dưới đây khi chưa kiểm chứng sâu hơn; chữ ký có thể khác theo version — đối chiếu source đang cài (xem [official-documentation.md](official-documentation.md)).

## Bảng tra nhanh

| Thao tác | QBX (`qbx_core`) | ESX (`es_extended`) | QBCore (`qb-core`) |
|---|---|---|---|
| Khởi tạo object | `exports.qbx_core:GetPlayer(src)` | `ESX = exports['es_extended']:getSharedObject()` rồi `ESX.GetPlayerFromId(src)` | `QBCore = exports['qb-core']:GetCoreObject()` rồi `QBCore.Functions.GetPlayer(src)` |
| Lấy player từ source | `exports.qbx_core:GetPlayer(source)` | `ESX.GetPlayerFromId(source)` | `QBCore.Functions.GetPlayer(source)` |
| Đọc tiền | `Player.PlayerData.money.cash` / `.bank` | `xPlayer.getAccount('bank').money` | `Player.PlayerData.money.cash` / `.bank` |
| Cộng tiền | `exports.qbx_core:AddMoney(src, 'cash', n, reason)` (dạng mới; `player.Functions.AddMoney` là compat đã deprecated) | `xPlayer.addAccountMoney('money', n)` — tiền mặt trên ESX mặc định tên là `money`, không phải `cash` (đối chiếu `Config.Accounts` bản cài) | `Player.Functions.AddMoney('cash', n, reason)` |
| Trừ tiền (kiểm tra đủ) | `exports.qbx_core:RemoveMoney(src, 'cash', n, reason)` — kiểm tra giá trị trả về | Tự kiểm tra `getAccount('money').money >= n` rồi `removeAccountMoney('money', n)` | `Player.Functions.RemoveMoney('cash', n, reason)` — kiểm tra giá trị trả về |
| Đọc job | `Player.PlayerData.job.name`, `.job.grade.level` | `xPlayer.job.name`, `xPlayer.job.grade`, `.job.grade_name` | `Player.PlayerData.job.name`, `.job.grade.level` |
| Đọc/ghi metadata | Đọc `Player.PlayerData.metadata.<key>`; ghi `exports.qbx_core:SetMetadata(src, key, v)` | `xPlayer.getMeta(key)` / `xPlayer.setMeta(key, v)` (kiểm tra bản ESX) | `Player.PlayerData.metadata.<key>`; ghi qua `Player.Functions.SetMetaData(key, v)` |
| Callback server đăng ký | `lib.callback.register(name, function(src, ...) return ... end)` | `ESX.RegisterServerCallback(name, function(src, cb, ...) cb(...) end)` | `QBCore.Functions.CreateCallback(name, function(src, cb, ...) cb(...) end)` |
| Callback client gọi | `lib.callback.await(name, false, ...)` | `ESX.TriggerServerCallback(name, cb, ...)` (hoặc `ESX.AwaitServerCallback`) | `QBCore.Functions.TriggerCallback(name, cb, ...)` |
| Usable item | Theo server đích: Đăng ký qua framework (`exports.qbx_core:CreateUseableItem`) hoặc `server.export` trong `items.lua` của ox_inventory | `ESX.RegisterUsableItem(name, function(src) ... end)` | `QBCore.Functions.CreateUseableItem(name, function(src, item) ... end)` |
| Notify | `lib.notify({ description = msg })` (khi có ox_lib; ox_lib tự render, không tự chuyển sang notify framework) / `exports.qbx_core:Notify(src, msg, type)` từ server | Client: `ESX.ShowNotification(msg)`; server gửi xuống: `TriggerClientEvent('esx:showNotification', src, msg, type, length)` | `Player.Functions.Notify(msg, type)` (server: kèm `src` đầu tiên) |
| Thêm item | `exports.ox_inventory:AddItem(src, name, count, metadata)` nếu ox_inv; ngược lại qua hàm inventory bản core | `xPlayer.addInventoryItem(name, count)` | `Player.Functions.AddItem(name, amount, slot, info)` (qb-inventory) / ox_inventory nếu thay thế |
| Xoá item | `exports.ox_inventory:RemoveItem(src, name, count)` nếu ox_inv | `xPlayer.removeInventoryItem(name, count)` | `Player.Functions.RemoveItem(name, amount, slot)` / ox_inventory nếu thay thế |
| Đếm item | `exports.ox_inventory:GetItemCount(src, name)` nếu ox_inv | `xPlayer.getInventoryItem(name).count` | `Player.Functions.GetItemByName(name)` (qb-inventory) |

## Ghi chú bắt buộc

- **Callback không trộn hệ**: đăng ký và gọi phải cùng hệ và cùng chiều trả kết quả (`return` cho ox_lib, `cb()` cho ESX/QBCore).
- `lib.callback.await` phía client đối số thứ 2 là **delay** (`false`), phía server gọi client đối số thứ 2 là server id.
- ESX account tên tuỳ chỉnh theo server; money types QBX/QBCore cố định theo core. Không tự đoán tên account/money type.
- Grade ESX là số; grade QBCore/QBX thường là bảng có `level` — đọc `job.grade.level` thay vì so sánh trực tiếp.
- Bảng này là tối thiểu tra nhanh. Trước khi dùng trong code thật, mở skill `frameworks/qbx/`, `frameworks/esx/` hoặc `frameworks/qbcore/` tương ứng và đối chiếu version.

## Tham chiếu nội bộ

- [official-documentation.md](official-documentation.md) — nguồn docs + quy tắc version
- [common-errors.md](common-errors.md) — lỗi điển hình quanh các API trên
- [compatibility-matrix.md](compatibility-matrix.md) — inventory/ox_lib/target theo framework
- [events-and-callbacks](../core/events-and-callbacks/SKILL.md) — quy tắc callback chi tiết
