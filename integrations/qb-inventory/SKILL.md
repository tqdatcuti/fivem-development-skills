---
name: qb-inventory
description: API túi đồ kiểu QBCore cũ: slot, amount, info/metadata, shop/stash/trunk. Đọc khi server dùng qb-inventory thay cho ox_inventory.
---
# qb-inventory

## Mục đích

Thêm/bớt/đọc đồ của người chơi theo mô hình slot của QBCore: mỗi vị trí ô đồ giữ một bản ghi `name/amount/info`, dùng được qua cơ chế usable-item của framework.

## Kích hoạt

- **Dấu hiệu nhận diện**: `ensure qb-inventory` trong server.cfg; gọi bằng `exports['qb-inventory']:`; item lấy từ `QBCore.Shared.Items`.
- **Không giả định luôn có sẵn**: qb-inventory là inventory rời theo kiểu QBCore cổ điển. QBX mặc định dùng ox_inventory; server QBX chạy qb-inventory thường là cấu hình đã thay inventory kèm adapter. Kiểm tra `GetResourceState('qb-inventory')` và bản fork đang cài trước khi dùng API ở dưới.

## Kiến thức & quy tắc

- Mô hình dữ liệu khác ox_inventory: **theo slot** (ô 1..N), số lượng tên là `amount` (không phải `count` như ox), metadata tên là `info` (không phải `metadata`). Item đi theo từng ô; cùng tên item có thể nằm nhiều ô nếu `info` khác.
- Nguồn item là `QBCore.Shared.Items[name]` (label/weight/type/useable/image...) do qb-core định nghĩa ở `qb-core/shared/items.lua`. Item không có trong bảng này sẽ lỗi/không hiển thị đúng. Trên QBX, bảng item nằm ở qbx_core qua lớp tương thích — kiểm tra nguồn thực tế trên server.
- Usable item đăng ký ở tầng framework: `QBCore.Functions.CreateUseableItem(name, function(source, item) ... end)` (lưu ý chính tả `Useable`). qb-inventory chỉ gọi handler này khi người chơi dùng item từ túi.
- Mở túi theo loại: shop / stash / trunk / glovebox được mở qua event/export của qb-inventory theo `type` kèm tên/data (vd shop theo tên shop, trunk theo biển số). Tên event và chữ ký export khác nhau giữa bản gốc QBCore và các fork — kiểm tra `client/main.lua` + `server/main.lua` của bản cài.
- Thêm/bớt item kiểm tra giá trị trả về: `AddItem` có thể thất bại khi túi đầy; luôn xử lý nhánh thất bại phía server trước khi trừ tiền/thưởng.
- Persistent: túi đồ của QBCore nằm trong dữ liệu player của framework (lưu khi thoát/lưu định kỳ), không phải bảng riêng như ox_inventory. Đừng ghi trực tiếp vào cột items.

## API

`exports['qb-inventory']:AddItem(source, item, amount, slot?, info?)` → boolean, `exports['qb-inventory']:RemoveItem(source, item, amount, slot?)` → boolean, `GetItemByName(source, name)`, `GetItemsByName(source, name)` (trả mọi ô trùng tên; chữ ký có thể khác giữa các fork — kiểm tra source bản cài), `GetItemBySlot(source, slot)`, mở túi theo type (shop/stash/trunk/glovebox) qua export/event tương ứng của bản cài.

## Ví dụ

```lua
-- server.lua
local QBCore = exports['qb-core']:GetCoreObject() -- QBX: dùng bridge của qbx_core nếu có

RegisterNetEvent('myres:server:giveWater', function(amount)
    local src = source
    if type(amount) ~= 'number' or amount < 1 or amount > 20 then return CancelEvent() end
    amount = math.floor(amount)

    local itemData = QBCore.Shared.Items['water']
    if not itemData then return end -- item chưa khai trong shared items

    local added = exports['qb-inventory']:AddItem(src, 'water', amount, nil, { batch = 'A1' })
    if not added then
        TriggerClientEvent('myres:client:notify', src, 'Túi đã đầy.', 'error')
    end
end)

-- usable item: đăng ký ở tầng framework, qb-inventory gọi khi dùng từ túi
QBCore.Functions.CreateUseableItem('painkillers', function(src, item)
    -- server tự xử lý hiệu ứng; client chỉ nhận event thông báo nếu cần
    TriggerClientEvent('myres:client:heal', src)
end)
```

## Lỗi thường gặp

- Gọi nhầm kiểu ox_inventory: `count`/`metadata` thay vì `amount`/`info`.
- Giả định một tên item chỉ nằm một ô — thực tế tách theo `info` khác nhau và theo slot.
- Tạo item mới chỉ sửa túi đồ mà quên khai trong `QBCore.Shared.Items`.
- Trộn hai inventory trên một server: framework lưu túi theo kiểu này, resource khác đọc kiểu kia → mất đồ/dup.

## Checklist

- [ ] Đúng bản qb-inventory đang cài (đối chiếu export thật)  - [ ] Item có trong Shared.Items
- [ ] Xử lý nhánh AddItem thất bại (túi đầy)  - [ ] Không ghi trực tiếp cột items của framework

## Tham chiếu

[ox_inventory](../ox_inventory/SKILL.md) · [compatibility](../../development/compatibility/SKILL.md) · [security](../../development/security-best-practices/SKILL.md)
