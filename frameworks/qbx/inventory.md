---
name: qbx-inventory
description: Inventory trên Qbox — mặc định ox_inventory: định nghĩa item trong data/items.lua, AddItem/RemoveItem, usable item. Đọc khi thêm item, kiểm tra/trừ item hoặc làm đồ dùng được.
---
# QBX — Inventory (ox_inventory)
## Mục đích
Thêm/trừ/đếm item đúng hệ inventory mặc định của QBX là ox_inventory, và làm usable item đúng cách.
## Kích hoạt
Cần cấp item, kiểm tra người chơi có item không, trừ item khi chế đồ/bán đồ, hoặc gắn hành động "sử dụng" cho item.
## Kiến thức & quy tắc
- Inventory mặc định của QBX là **ox_inventory**. Item định nghĩa tập trung ở `ox_inventory/data/items.lua` (mỗi item: `name`, `label`, `weight`, `stack`, `close`, `description`, có thể có `consume`, `client`/`server` export...). Thêm item = thêm entry ở đó rồi restart ox_inventory; **không** khai báo item trong qbx_core.
- Thao tác item phía server qua `exports.ox_inventory`: `AddItem(src, name, count, metadata)`, `RemoveItem(src, name, count, metadata)`, đếm/kiểm tra bằng export tương ứng của bản ox_inventory cài (`GetItemCount`/`Search` — kiểm tra tài liệu ox_inventory đúng phiên bản, tên export đã đổi qua các bản).
- `AddItem`/`RemoveItem` ở các bản ox_inventory gần đây trả boolean thành công — kiểm tra trong source ox_inventory bản cài trước khi dựa vào giá trị trả về; chưa chắc thì đếm lại số lượng sau thao tác.
- Metadata là bảng tùy ý gắn vào item (vd độ bền, serial) — so sánh/remove theo metadata phải khớp chính xác; item thường bỏ qua metadata. Item khai báo `unique` (không chồng chất) thì mỗi instance có metadata riêng, đếm theo tên thô sẽ sai nghĩa.
- Resource dùng trực tiếp ox_inventory nên khai báo dependency trong fxmanifest để FiveM start ox_inventory trước, tránh lỗi export chưa sẵn sàng lúc khởi động.
- Usable item: với ox_inventory thuần, khai báo callback trong chính entry item ở `items.lua` (export phía client/server). QBX có thể expose `exports.qbx_core:CreateUseableItem(name, cb)` dạng tương thích QBCore — ⚠️ **kiểm tra trong source qbx_core bản cài trước khi dùng** (tìm định nghĩa export này); nếu không có, dùng cơ chế items.lua của ox_inventory, không tự bịa. Server callback của usable item vẫn phải validate lại (số lượng, trạng thái) phía server.
- Mở giao diện inventory/stash phía client qua export của ox_inventory (`exports.ox_inventory:openInventory(...)` — kiểm tra chữ ký bản cài); quyền mở stash đặt phía server khi đăng ký stash.
- Thứ tự khởi động: ox_inventory phải `started` trước khi resource mình gọi export của nó; khai báo `dependency 'ox_inventory'` trong fxmanifest thay vì tự `Wait` phỏng đoán.
- `weight` của item trong items.lua ảnh hưởng tổng trọng lượng mang theo; cấp item số lượng lớn không kiểm tra giới hạn có thể bị ox_inventory từ chối.
- Đặt tên item theo quy ước `snake_case` nhất quán giữa items.lua và mọi chỗ gọi AddItem/RemoveItem trong các resource.
- Hành vi đóng/mở UI khi dùng item (`close` trong entry item) chỉ là trải nghiệm client; việc trừ item vẫn chốt phía server.
- Khi đổi `weight`/metadata mặc định của item trong items.lua, restart ox_inventory và kiểm tra lại các instance đã tồn tại trong túi người chơi (instance cũ giữ metadata cũ).
- Khác biệt: ESX mặc định dùng phương thức xPlayer (`addInventoryItem`) và item định nghĩa trong DB; QBCore mặc định qb-inventory với `exports['qb-inventory']:AddItem(source, item, amount, slot, info)` — trên QBX cả hai cách kia đều sai trừ khi server đã thay inventory.
## API
`exports.ox_inventory:AddItem/RemoveItem/GetItemCount/Search/openInventory` (server/client theo export), entry item trong `ox_inventory/data/items.lua`.
## Ví dụ
```lua
-- server.lua: kiểm tra rồi trừ item, trừ thành công mới cho hiệu ứng qua client event
local NEED = 'scrap'

local count = exports.ox_inventory:GetItemCount(source, NEED) -- kiểm tra tên export theo bản ox_inventory
if type(count) ~= 'number' or count < 2 then return end

if not exports.ox_inventory:RemoveItem(source, NEED, 2) then return end
TriggerClientEvent('myres:client:craftDone', source)
```
```lua
-- server.lua: cấp item kèm metadata (vd giấy tờ có serial)
exports.ox_inventory:AddItem(source, 'id_card', 1, { serial = 'SN-12345' })

-- client.lua: mở stash đã đăng ký phía server (kiểm tra chữ ký export bản cài)
exports.ox_inventory:openInventory('stash', 'myres_stash')
```
## Lỗi thường gặp
- Khai báo item ở resource của mình rồi restart mà ox_inventory không biết → item không tồn tại.
- Dùng tên export đếm item của bản ox_inventory khác → lỗi "export not found".
- Tin metadata client gửi lên để trừ item "đúng loại" thay vì đọc lại phía server.
- Giả định `CreateUseableItem` tồn tại mà không kiểm tra qbx_core bản cài.
- Không khai báo dependency ox_inventory trong fxmanifest → export chưa sẵn sàng khi resource khởi động cùng lúc.
- Đếm item `unique` theo tên mà bỏ qua metadata → tính nhầm số lượng instance.
- Cấp item vào túi đã đầy/không đủ chỗ trống mà không kiểm tra kết quả AddItem → người chơi mất tiền nhưng không nhận được item.
- Dùng tên item hoa/thường lệch với entry trong items.lua (tên item phân biệt hoa thường) → export không tìm thấy item.
- Đếm item bằng số lượng do client gửi lên thay vì từ ox_inventory phía server → gian lận số lượng.
## Checklist
- [ ] Item mới đã thêm vào `ox_inventory/data/items.lua` và restart ox_inventory
- [ ] fxmanifest đã khai báo dependency ox_inventory nếu dùng trực tiếp
- [ ] Trừ item phía server, kiểm tra kết quả trước khi cấp kết quả
- [ ] Usable item: đã kiểm chứng cơ chế (items.lua hay `CreateUseableItem`) trong source bản cài
## Tham chiếu
[SKILL.md](SKILL.md) · [money-and-jobs.md](money-and-jobs.md) · [callbacks-and-events.md](callbacks-and-events.md) · https://docs.qbox.re/ · ox_inventory docs (phiên bản cài)
