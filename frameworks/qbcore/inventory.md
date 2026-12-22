---
name: qbcore-inventory
description: Inventory mặc định QBCore là qb-inventory: định nghĩa item trong QBCore.Shared.Items, AddItem/RemoveItem có slot và info, CreateUseableItem. Đọc khi thêm item hoặc làm đồ dùng được trên QBCore.
---
# QBCore — Inventory (qb-inventory)
## Mục đích
Thêm/trừ/đếm item đúng hệ qb-inventory mặc định của QBCore và làm usable item bằng `CreateUseableItem`.
## Kích hoạt
Cần cấp/trừ item, kiểm tra item, hoặc gắn hành động sử dụng cho item trên QBCore.
## Kiến thức & quy tắc
- Mặc định QBCore dùng **qb-inventory**. Item định nghĩa tập trung trong `QBCore.Shared.Items` (shared của qb-core: `shared/items.lua` bản mới, `shared.lua` bản cũ — kiểm tra cấu trúc bản cài): mỗi item có `name`, `label`, `weight`, `type` (vd `item`/`weapon`), `unique`, `useable`, `shouldClose`, `combinable`, `description`... Thêm item = thêm entry vào shared items rồi restart qb-core/resource liên quan.
- Các cờ trong định nghĩa item ảnh hưởng cách AddItem xếp chồng: `unique` = mỗi instance riêng (kèm `info`), `combinable` liên quan gộp item khi kéo-thả trong UI — đọc entry item thật trong shared trước khi suy luận hành vi đếm/trừ.
- Thao tác phía server qua export của qb-inventory: `exports['qb-inventory']:AddItem(source, item, amount, slot, info)`, `RemoveItem(source, item, amount, slot)`. ⚠️ Chữ ký (thứ tự slot/info, giá trị trả về) thay đổi giữa các bản qb-inventory — kiểm tra source/export của qb-inventory bản cài trước khi dùng; `info` là bảng dữ liệu gắn thêm cho item (độ bền, serial...), phải khớp logic khi remove/đếm theo info.
- Đếm/kiểm tra: dùng export tra cứu của qb-inventory bản cài (kiểm tra tên trong source, các bản khác nhau đặt tên khác nhau) hoặc tự đếm từ dữ liệu phía server; trừ thành công mới tiến hành bước tiếp theo.
- Usable item: `QBCore.Functions.CreateUseableItem(itemName, function(source, item) ... end)` — đăng ký phía **server**; callback phải validate lại (item còn trong túi, trạng thái player) rồi mới trừ/áp dụng hiệu ứng. Điều kiện cho phép dùng (chết đội, bị còng...) nằm trong logic callback/inventory bản cài — kiểm tra.
- Hiển thị nhận item phía client của qb-inventory qua event itembox (`inventory:client:ItemBox` ở các bản phổ biến) — kiểm tra tên event trong qb-inventory bản cài trước khi phát từ client.
- Nếu server QBCore đã thay bằng ox_inventory thì ngược lại: dùng `exports.ox_inventory:*` + items.lua (xem [qbx/inventory.md](../qbx/inventory.md)) và không dùng `CreateUseableItem` kiểu qb-inventory.
- Đọc entry item trong `QBCore.Shared.Items` trước khi cấp số lượng lớn: `weight`/`unique` trong entry quyết định túi có chứa được và cách item xếp chồng.
- Khác biệt: QBX mặc định ox_inventory (metadata gắn qua AddItem(src,name,count,metadata), item ở `data/items.lua`); ESX mặc định item trong DB + method xPlayer. Trên QBCore thuần, bộ ba khái niệm slot/info + `Shared.Items` + `CreateUseableItem` là của qb-inventory/qb-core.
## API
`exports['qb-inventory']:AddItem/RemoveItem` (server), `QBCore.Functions.CreateUseableItem(name, cb)` (server), `QBCore.Shared.Items` (shared).
## Ví dụ
```lua
-- server.lua: usable item QBCore — đăng ký phía server, trừ sau khi validate
local QBCore = exports['qb-core']:GetCoreObject()

QBCore.Functions.CreateUseableItem('bandage', function(source, item)
    local player = QBCore.Functions.GetPlayer(source)
    if not player then return end
    -- validate lại phía server: còn bandage trong túi hay không (export tra cứu của qb-inventory bản cài)
    if not exports['qb-inventory']:RemoveItem(source, 'bandage', 1) then return end
    TriggerClientEvent('myres:client:heal', source)
end)

-- cấp item (slot/info bỏ qua khi dùng mặc định)
exports['qb-inventory']:AddItem(source, 'bandage', 1)
```
```lua
-- client.lua: chỉ nghe hiệu ứng; trừ item đã chốt phía server
RegisterNetEvent('myres:client:heal', function()
    -- animation/effect cục bộ
end)
```
```lua
-- server.lua: cấp item kèm info (vd thẻ có serial) — info nằm ở đối số cuối theo bản cài
exports['qb-inventory']:AddItem(source, 'id_card', 1, nil, { serial = 'SN-12345' })
```
## Lỗi thường gặp
- Thêm item ở `ox_inventory/data/items.lua` trên server QBCore vẫn dùng qb-inventory → item không tồn tại.
- Nhầm thứ tự đối số slot/info giữa hai bản qb-inventory → item vào sai ô hoặc mất info.
- Đăng ký `CreateUseableItem` phía client → không bao giờ được gọi.
- Không validate lại trong usable callback → dùng được item đã bị trừ bởi luồng khác.
- Giả định item `unique` cộng dồn vào một slot như item thường khi chưa đọc cờ trong shared.
- Truyền `info` cho item không `unique` rồi kỳ vọng các instance khác nhau vẫn giữ info riêng biệt (hành vi tùy cơ chế xếp chồng của bản cài).
- Đăng ký usable item ở resource load trước qb-core/qb-inventory mà không khai báo dependency → callback có thể chưa đăng ký kịp khi player dùng item.
## Checklist
- [ ] Đã xác định hệ inventory thật (qb-inventory mặc định hay ox_inventory đã thay) + kiểm tra chữ ký export bản cài
- [ ] Item mới vào `QBCore.Shared.Items` đúng shared path của bản cài, đã restart liên quan
- [ ] Usable callback ở server và tự validate bên trong
## Tham chiếu
[SKILL.md](SKILL.md) · [money-and-jobs.md](money-and-jobs.md) · [callbacks-and-events.md](callbacks-and-events.md) · https://docs.qbcore.org/
