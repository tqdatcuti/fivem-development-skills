---
name: ox-inventory
description: Give/take/đếm item, metadata, usable item, stash, shop bằng ox_inventory. Đọc khi code đụng tới túi đồ kiểu ox (QBX mặc định).
---
# ox_inventory

## Mục đích

Quản lý đồ của người chơi phía server: cộng/trừ/đếm item, mở kho riêng và shop, đăng ký item dùng được — một điểm duy nhất, không tự sửa túi đồ bằng event phía client.

## Kích hoạt

- **Dấu hiệu nhận diện**: `ensure ox_inventory` trong server.cfg; gọi bằng `exports.ox_inventory:`; item khai báo trong `ox_inventory/data/items.lua` trên server đích.
- **Không giả định luôn có sẵn**: đây là inventory rời, mặc định của QBX nhưng QBCore/ESX cũng có thể cài thay thế. Kiểm tra `GetResourceState('ox_inventory')` và dạng dữ liệu túi đồ thực tế trên server trước khi code.

## Kiến thức & quy tắc

- Mọi thao tác cộng/trừ item **phải ở server** qua export. Client gửi yêu cầu (event/callback) kèm tên item/số lượng là gợi ý; server tự kiểm tra số lượng hiện có qua `GetItemCount` rồi mới `RemoveItem` (chống dup bằng cách trừ trước, cộng sau và kiểm tra giá trị trả về).
- **Metadata** là bảng gắn theo từng item cụ thể (vd giấy tờ có tên người ký): truyền khi `AddItem`, đọc lại qua `Search`/`GetPlayerInventory`. Metadata phải là dữ liệu serialisable, không chứa function.
- Usable item khai báo trong `data/items.lua` của ox_inventory: mục `consume` (số lượng trừ khi dùng, `false`-ish tuỳ version cho không trừ) và `client = { event = '...' }` để bắn event client khi dùng, hoặc `server = { export = 'resource.function' }` để server chạy handler `(event, item, inventory, slot, data)`. Kiểm tra khai báo đúng cú pháp trong bản ox_inventory cài trên server.
- Stash: khai báo bằng `RegisterStash(...)` phía server (hoặc bảng stash có sẵn trong ox_inventory) rồi mở bằng `OpenInventory` loại `'stash'`; người chơi chỉ mở được stash hợp lệ khoảng cách trong ox_inventory kiểm tra phía server.
- Shop: bản mới khai báo bằng `RegisterShop({...})` phía server (giá, tiền tệ, nhóm nghề); bản cũ chỉ khai trong `data/shops.lua` của ox_inventory. Kiểm tra bản đang cài hỗ trợ cách nào.
- Event phía client/export dùng kèm: `ox_inventory:usedItem` (client, khi dùng item) và `ox_inventory:forceOpenInventoryControl` — kiểm tra tham số trong source ox_inventory của version cài, không giả định cố định.
- **Item hooks server**: cơ chế hook đăng ký phía server (vd qua export đăng ký hook trong source) đổi theo version và không có một export `ServerItems` chuẩn thống nhất ở mọi bản — kiểm tra `registerHook`/hook trong source ox_inventory đang cài trước khi dựa vào.

## API

`exports.ox_inventory:AddItem(source, name, count, metadata?, slot?)`, `RemoveItem(source, name, count, metadata?, slot?)`, `GetItemCount(source, name, metadata?)`, `Search(source, searchType, items?)`, `GetPlayerInventory(source)`, `OpenInventory(source, type, id?, data?)`, `RegisterStash(...)`, `RegisterShop({...})`. Tham số chính xác từng hàm: đối chiếu `exports.lua`/`server.lua` trong ox_inventory version trên server.

## Ví dụ

```lua
-- server.lua: bán nước — server tự quyết giá và số lượng, client chỉ xin
RegisterNetEvent('myres:server:buyWater', function(amount)
    local src = source
    if type(amount) ~= 'number' or amount < 1 or amount > 20 then return CancelEvent() end

    local price = 50 * amount -- giá khai trong config server của resource này
    if exports.ox_inventory:GetItemCount(src, 'water') + amount > 999 then return end

    local removed = exports.ox_inventory:RemoveItem(src, 'money', price)
    if not removed then return end -- không đủ tiền: không cộng item

    local ok = exports.ox_inventory:AddItem(src, 'water', amount, { fromShop = GetGameTimer() })
    if not ok then -- hoàn tiền khi cộng thất bại, tránh mất tiền oan
        exports.ox_inventory:AddItem(src, 'money', price)
    end
end)

-- server.lua: đăng ký stash riêng cho đồn cảnh sát
exports.ox_inventory:RegisterStash('policeLocker', 'Tủ đồ đồn', 60, 500000, false, { police = 0 })

-- server.lua: mở stash (kiểm tra chữ ký OpenInventory trong version cài; truyền kèm id stash)
exports.ox_inventory:OpenInventory(src, 'stash', 'policeLocker')
```

Khai báo usable item (`ox_inventory/data/items.lua` trên server bạn quản lý):

```lua
['painkillers'] = {
    label = 'Thuốc giảm đau',
    weight = 10,
    consume = 1,
    client = { event = 'myres:client:usePainkillers' },
},
```

## Lỗi thường gặp

- Cộng item trước rồi mới trừ tiền → lỗi giữa chừng là dup đồ.
- Tin `amount` client gửi mà không giới hạn biên (âm, số lẻ, số cực lớn).
- Dùng tên item suy đoán thay vì đọc `data/items.lua` của đúng server đang chạy.
- Mở stash bằng tên tự chế không qua `RegisterStash`/khai báo có sẵn.
- Trộn qb-inventory và ox_inventory trong cùng server (hai mô hình dữ liệu khác nhau) mà không qua adapter — xem [compatibility](../../development/compatibility/SKILL.md).

## Checklist

- [ ] Mọi thao tác item ở server, kiểm tra giá trị trả về  - [ ] Validate amount/khoảng cách/quyền trước khi trừ
- [ ] Hoàn nguyên khi cộng/trừ thất bại giữa chừng  - [ ] Item name/metadata đối chiếu đúng bản cài

## Tham chiếu

[qb-inventory](../qb-inventory/SKILL.md) · [security](../../development/security-best-practices/SKILL.md) · [compatibility](../../development/compatibility/SKILL.md)
