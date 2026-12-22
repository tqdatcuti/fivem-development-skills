---
name: esx-inventory
description: Inventory mặc định ESX Legacy (item trong DB, xPlayer inventory methods, RegisterUsableItem), và cách đổi sang ox_inventory. Đọc khi thêm item, dùng item hoặc đổi hệ inventory trên ESX.
---
# ESX — Inventory
## Mục đích
Thêm/trừ/đếm item đúng hệ inventory ESX mặc định (item trong DB) hoặc ox_inventory nếu server đã thay, và làm usable item đúng phía.
## Kích hoạt
Cần cấp/trừ item, kiểm tra item, hoặc gắn hành động sử dụng cho item trên ESX.
## Kiến thức & quy tắc
- Mặc định ESX Legacy dùng inventory nội bộ: item định nghĩa trong bảng `items` của **database** (`name`, `label`, `weight`, `rare`, `can_remove`). Thêm item = thêm row DB + restart es_extended (và resource dùng item). Không có file items.lua như ox_inventory/QBX mặc định.
- Thao tác phía server qua xPlayer: `xPlayer.addInventoryItem(name, count)`, `removeInventoryItem(name, count)`, `getInventoryItem(name)` (trả `{ name, count, ... }` hoặc nil), `canCarryItem(name, count)`, `getInventory()`. Chữ ký/giá trị trả về khác nhau theo bản Legacy — kiểm tra source es_extended bản cài.
- Giới hạn mang đồ tính theo `weight` của item và cấu hình dung lượng của bản cài (thường theo job/config) — `addInventoryItem` có thể từ chối âm thầm khi vượt giới hạn ở một số bản; kiểm tra `canCarryItem` trước khi cấp số lượng lớn trong nghiệp vụ quan trọng.
- Kiểm tra số lượng an toàn: đọc `getInventoryItem` phía server, kiểm tra `count` đủ rồi mới trừ; trừ thành công mới tiến hành chế đồ/bán. Không tin count client gửi.
- Usable item: `ESX.RegisterUsableItem(name, function(source, item) ... end)` — đăng ký phía **server** (thường trong server.lua của resource sở hữu item); callback nhận source + item, tự validate số lượng/tình trạng rồi mới áp dụng hiệu ứng (thường bắn client event cho animation/hiệu ứng). Client kích hoạt sử dụng qua UI inventory của ESX — đường truyền event (`esx:useItem`...) khác theo bản cài; resource của mình thông thường không cần tự gửi event đó, chỉ đăng ký usable callback.
- Nếu server đã thay inventory bằng **ox_inventory**: thêm/trừ/đếm qua `exports.ox_inventory:*` và item khai báo ở `ox_inventory/data/items.lua`; lúc đó method inventory của xPlayer có thể không còn là nguồn thật (kiểm tra config es_extended: tùy chọn ox_inventory). Không trộn hai hệ trong cùng một luồng nghiệp vụ. Xem [qbx/inventory.md](../qbx/inventory.md) cho mẫu ox_inventory.
- Thông báo kết quả dùng-item qua notify ESX (xem exports-and-api.md).
- Khác biệt: QBX mặc định ox_inventory (items.lua + exports.ox_inventory); QBCore mặc định qb-inventory (items trong shared + `exports['qb-inventory']:AddItem`). ESX mặc định DB + xPlayer methods — ba mô hình định nghĩa item hoàn toàn khác nhau.
## API
Server: `xPlayer.addInventoryItem/removeInventoryItem/getInventoryItem/canCarryItem`, `ESX.RegisterUsableItem(name, cb)`; khi dùng ox_inventory: `exports.ox_inventory:*`.
## Ví dụ
```lua
-- server.lua: usable item ESX — đăng ký phía server, validate lại số lượng bên trong
local ESX = exports['es_extended']:getSharedObject()

ESX.RegisterUsableItem('bandage', function(source, item)
    local xPlayer = ESX.GetPlayerFromId(source)
    if not xPlayer then return end

    local bandage = xPlayer.getInventoryItem('bandage')
    if not bandage or bandage.count < 1 then return end

    xPlayer.removeInventoryItem('bandage', 1)
    TriggerClientEvent('myres:client:heal', source)
end)
```
```lua
-- client.lua: chỉ nghe hiệu ứng, không tự quyết định trừ item
RegisterNetEvent('myres:client:heal', function()
    -- animation/effect cục bộ; việc trừ bandage đã xong phía server
end)
```
```lua
-- server.lua: cấp item số lượng lớn — kiểm tra giới hạn mang trước
local xPlayer = ESX.GetPlayerFromId(source)
if xPlayer and xPlayer.canCarryItem('scrap', 10) then
    xPlayer.addInventoryItem('scrap', 10)
end
```
## Lỗi thường gặp
- Thêm item bằng file Lua/config thay vì row trong bảng `items` → `getInventoryItem` không thấy item.
- Đăng ký usable item phía client (ESX chỉ nhận ở server) → item không dùng được.
- Trừ item theo count client báo thay vì đọc lại xPlayer phía server.
- Server đã bật ox_inventory nhưng code vẫn dùng xPlayer inventory methods như nguồn thật.
- Cấp item vượt giới hạn weight bị từ chối âm thầm mà không kiểm tra `canCarryItem` trước.
- Tự gửi event dùng-item của ESX từ client của resource mình thay vì đăng ký usable callback ở server.
## Checklist
- [ ] Đã xác định hệ inventory thật của server (ESX mặc định hay ox_inventory) trong config es_extended bản cài
- [ ] Item mới có row DB (hoặc entry items.lua nếu ox_inventory) + đã restart resource liên quan
- [ ] Usable callback đăng ký phía server và validate lại bên trong
## Tham chiếu
[SKILL.md](SKILL.md) · [money-and-jobs.md](money-and-jobs.md) · [exports-and-api.md](exports-and-api.md) · https://docs.esx-framework.org/
