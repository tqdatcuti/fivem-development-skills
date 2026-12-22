---
name: qbcore
description: Tổng quan QBCore Framework (qb-core): nhận diện qua GetCoreObject, PlayerData, shared Items/Jobs, inventory qb-inventory mặc định. Đọc khi resource dùng qb-core hoặc nhắc tới QBCore.
---
# QBCore — QB Framework (qb-core)
## Mục đích
Điểm vào cho mọi việc trên server chạy QBCore: lấy lõi bằng `GetCoreObject()`, phân biệt rõ với API QBX native (dù bề mặt rất giống nhau).
## Kích hoạt
Có `qb-core` trong dependency, `GetCoreObject`, `QBCore.Functions.*`, `QBShared`, hoặc người dùng nói "QBCore".
## Nhận diện
- fxmanifest: `dependency 'qb-core'` (thường kèm `qb-inventory`, `qb-target`...). Đọc `version` trong fxmanifest của qb-core bản cài trước khi dùng API mới (qb-core đã thay đổi một số hàm qua các bản phát hành).
- Code: `local QBCore = exports['qb-core']:GetCoreObject()`; `QBCore.Functions.GetPlayer(source)`; `QBCore.Shared.Items` / `QBCore.Shared.Jobs`; `QBCore.Functions.Notify(...)`; `exports['qb-inventory']:AddItem(...)`.
- Kiểm tra nhanh bằng tìm chuỗi trong source resource: có `GetCoreObject()`/`QBCore.Functions.`/`QBShared` là QBCore; có `exports.qbx_core`/`lib.callback` là QBX. Đừng kết luận chỉ bằng tên thư mục chứa chữ "qb".
- Item định nghĩa trong shared của qb-core (`shared/items.lua` ở bản mới tách file, `shared.lua` ở bản cũ — kiểm tra cấu trúc bản cài); jobs/gangs trong `QBCore.Shared.Jobs`/`QBCore.Shared.Gangs` (shared).
- ⚠️ Trên server **QBX**, chuỗi `exports['qb-core']`/event `QBCore:...` có thể vẫn chạy vì đó là lớp compat của qbx_core — thấy dấu này không đồng nghĩa server đang chạy qb-core thật. Nhận diện bằng resource `qb-core` trong dependency + fxmanifest của nó, không chỉ bằng cú pháp code.
## Kiến thức & quy tắc
- Player object phía server qua `QBCore.Functions.GetPlayer(source)`; `player.PlayerData` tương tự QBX (citizenid, license, money{cash,bank,crypto...}, job, gang, metadata, charinfo) nhưng là object của qb-core, method qua `player.Functions.*`.
- Client chỉ có copy: `QBCore.Functions.GetPlayerData()` — chỉ hiển thị, quyết định tiền/item/job đọc lại phía server.
- Inventory mặc định là **qb-inventory** (không phải ox_inventory trừ khi server đã thay): thêm/trừ qua `exports['qb-inventory']:AddItem/RemoveItem` (server), item định nghĩa ở shared của qb-core.
- Callback hệ QBCore: `QBCore.Functions.CreateCallback` (server, kết thúc bằng `cb(...)`) / `TriggerCallback` (client) — khác hẳn `lib.callback` return-value của QBX/ox_lib.
- Notify chuẩn: `QBCore.Functions.Notify` (server: kèm source; client: không kèm) và event `QBCore:Notify` phía client — kiểm tra chữ ký trong qb-core bản cài.
- Mỗi resource tự lấy lõi bằng `GetCoreObject()`; biến global không chia sẻ giữa các resource (mỗi resource một Lua state riêng).
- Resource QBCore mới nên khai báo `dependency 'qb-core'` để FiveM bảo đảm qb-core khởi động trước; gọi `GetCoreObject()` khi qb-core chưa sẵn sàng cho lỗi khởi động.
- Đọc `version` trong fxmanifest của qb-core và ghi lại khi nâng cấp; một số hàm tiện ích đã đổi tên/chữ ký giữa các bản phát hành.
- Khác biệt cốt lõi với QBX: QBX native không có `GetCoreObject`/`QBCore.Shared`/qb-inventory làm mặc định; bề mặt `AddMoney(type, amt, reason)` giống nhau nhưng thuộc framework khác, object lấy từ nguồn khác. Cũng đừng nhầm với ESX (xPlayer + accounts + job trong DB).
## API
`exports['qb-core']:GetCoreObject()`, `QBCore.Functions.GetPlayer/GetPlayers/GetQBPlayers/GetPlayerByCitizenId`, `QBCore.Shared.Items/Jobs/Gangs`, `QBCore.Functions.Notify/CreateCallback/TriggerCallback/CreateUseableItem`.
## File con
| File | Đọc khi |
|---|---|
| [player-management.md](player-management.md) | Lấy player object, PlayerData, metadata QBCore |
| [money-and-jobs.md](money-and-jobs.md) | AddMoney/RemoveMoney theo type, SetJob/SetGang, shared Jobs |
| [inventory.md](inventory.md) | qb-inventory mặc định, CreateUseableItem, slot/info |
| [callbacks-and-events.md](callbacks-and-events.md) | CreateCallback/TriggerCallback và chiều client-callback |
| [exports-and-api.md](exports-and-api.md) | Notify, xe/garage/fuel của hệ QB, export tiện ích |
## Ví dụ
```lua
-- server.lua: lấy lõi QBCore rồi lấy player
local QBCore = exports['qb-core']:GetCoreObject()

local player = QBCore.Functions.GetPlayer(source)
if not player then return end
print(player.PlayerData.job.name, player.PlayerData.money.cash)
```
```lua
-- client.lua: chỉ đọc hiển thị từ bản copy local
local QBCore = exports['qb-core']:GetCoreObject()
local pd = QBCore.Functions.GetPlayerData()
print(pd.charinfo.firstname)
```
## Lỗi thường gặp
- Thấy `exports['qb-core']` trên server QBX (compat) rồi kết luận server chạy QBCore thật.
- Khai báo item trong `ox_inventory/data/items.lua` trên server QBCore chưa thay inventory.
- Dùng mẫu `lib.callback` (handler return) với `CreateCallback` của QBCore (handler phải `cb(...)`) → callback treo.
- Kết luận framework chỉ bằng tên thư mục mà không đọc dependency/fxmanifest thật.
- Viết code theo mẫu QBX (`lib.callback`, `exports.qbx_core`) trên server QBCore thuần → export/hàm không tồn tại.
## Checklist
- [ ] Đã xác nhận resource `qb-core` thật trong dependency + đọc version trong fxmanifest của nó
- [ ] Đã ghi rõ hệ này là QBCore khi viết code, không lẫn API QBX native
- [ ] Đã xác định các file con cần đọc theo bảng trên
## Tham chiếu
[events-and-callbacks](../../core/events-and-callbacks/SKILL.md) · [qbx](../qbx/SKILL.md) · [esx](../esx/SKILL.md) · https://docs.qbcore.org/
