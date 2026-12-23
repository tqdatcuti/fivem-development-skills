---
name: qbx
description: Tổng quan Qbox Framework (qbx_core): nhận diện, nền tảng ox_lib, API native exports.qbx_core và lớp tương thích QBCore. Đọc khi resource dùng qbx_core hoặc nhắc tới QBX/Qbox.
---
# QBX — Qbox Framework (qbx_core)
## Mục đích
Điểm vào cho mọi việc trên server chạy Qbox: phân biệt API QBX native với lớp compat QBCore-legacy, tránh gọi nhầm hệ.
## Kích hoạt
Có `qbx_core` trong dependency, `exports.qbx_core`, `lib.*` (ox_lib), hoặc người dùng nói "QBX"/"Qbox".
## Nhận diện
- fxmanifest: `dependency 'qbx_core'` và thường thêm `'ox_lib'`, `'ox_inventory'`; đọc `version` trong fxmanifest của chính qbx_core trước khi dùng API mới.
- Code: `exports.qbx_core:GetPlayer(source)` (server), `exports.qbx_core:GetPlayerData()` (client), `lib.callback`, `lib.notify`, `exports.ox_inventory`.
- Kiểm tra nhanh bằng tìm chuỗi trong source resource: có `exports.qbx_core`/`lib.callback` là QBX native; chỉ có `exports['qb-core']`/`QBCore.Functions.*` là script QBCore đang chạy qua compat (xem exports-and-api.md).
- Jobs/gangs định nghĩa trong shared của qbx_core (thường `shared/jobs.lua`, `shared/gangs.lua` — kiểm tra cấu trúc bản cài, không giả định đường dẫn).
- ⚠️ Resource cũ dùng `exports['qb-core']:GetCoreObject()` / `QBCore.Functions.*` / event `QBCore:Server:...` trên server QBX thường là **lớp compat** do qbx_core cung cấp để chạy script QBCore cũ. Compat có thể thiếu một số hàm hoặc đổi chữ ký: ưu tiên API native `exports.qbx_core:...`, chỉ dùng compat khi resource đích thật sự là script QBCore chưa migrate.
- Kiểm tra export thật của bản cài bằng cách tìm `exports('` trong source qbx_core (qbx_core khai báo export trong code, không phải mảng trong fxmanifest).
## Kiến thức & quy tắc
- QBX xây trên **ox_lib**: callback, notify, menu, zone, table... dùng `lib.*` trước khi nghĩ tới API framework riêng.
- Inventory mặc định là **ox_inventory**; item định nghĩa ở ox_inventory (`data/items.lua`), không nằm trong qbx_core.
- Player object chỉ tồn tại phía server; client chỉ có bản copy qua `GetPlayerData()` — quyết định về tiền/item/job luôn đọc lại phía server.
- Tên event/callback native của QBX thường dạng `qbx_core:...`; dạng `QBCore:...` là compat. Giữ nguyên tên đã có trong resource đang sửa, không tự đổi hàng loạt.
- Resource QBX thường khai báo dependency `ox_lib` để FiveM start đúng thứ tự; thiếu dependency này là lỗi khởi động phổ biến khi tạo resource mới.
- Resource QBX mới nên khai báo `dependency` gồm `qbx_core` và (nếu dùng `lib.*`) `ox_lib` để FiveM bảo đảm thứ tự khởi động.
- Khi một API không rõ có tồn tại ở bản cài hay không, tìm định nghĩa của nó trong thư mục source của `qbx_core`/`ox_lib` thay vì đoán theo tài liệu bản khác.
- Đọc `version` trong fxmanifest của `qbx_core` và ghi lại khi nâng cấp; sau mỗi lần nâng cấp framework nên rà lại các export đã dùng trong resource của mình.
- Khác biệt nhanh: ESX lấy object bằng `getSharedObject()` và xPlayer; QBCore lấy bằng `GetCoreObject()` — cả hai đều KHÔNG đúng trên QBX native (trừ khi qua lớp compat).
## API
`exports.qbx_core:GetPlayer/GetPlayerByCitizenId/GetPlayerByUserId` (server), `exports.qbx_core:GetPlayerData` (client), `lib.callback`, `lib.notify`, `exports.ox_inventory:*`. Chi tiết ở các file con.
## File con
| File | Đọc khi |
|---|---|
| [player-management.md](player-management.md) | Lấy player object, đọc/ghi PlayerData, metadata |
| [money-and-jobs.md](money-and-jobs.md) | Tiền (cash/bank), SetJob/SetGang, trừ tiền an toàn |
| [inventory.md](inventory.md) | ox_inventory mặc định, usable item |
| [callbacks-and-events.md](callbacks-and-events.md) | `lib.callback` hai chiều, event native vs compat |
| [exports-and-api.md](exports-and-api.md) | Notify, spawn xe, danh sách export, lớp compat QBCore |
## Ví dụ
```lua
-- server.lua: lấy player QBX native, không qua lớp compat
local player = exports.qbx_core:GetPlayer(source)
if not player then return end
local jobName = player.PlayerData.job.name
```
```lua
-- client.lua: thông báo bằng ox_lib, không dùng QBCore.Functions.Notify
lib.notify({ title = 'Thông báo', description = 'Đã nhận việc', type = 'success' })
```
## Lỗi thường gặp
- Dùng `exports['qb-core']:GetCoreObject()` cho tính năng mới trên QBX rồi gặp hàm không tồn tại/đổi chữ ký ở lớp compat.
- Gọi `GetPlayer`/`AddMoney` phía client (chỉ có phía server).
- Sửa item trong shared của qbx_core thay vì ox_inventory (`data/items.lua`).
- Tin số tiền đọc được từ `GetPlayerData()` phía client để quyết định thưởng/phạt.
- Kết luận framework chỉ bằng tên thư mục resource chứa chữ "qb" mà không đọc fxmanifest/dependency thật.
- Viết code mới theo mẫu QBCore rồi chạy qua compat mà không ghi chú migrate dở → khi bản qbx_core mới đổi hành vi compat là hỏng lặng.
## Checklist
- [ ] Đã đọc `version` + danh sách export trong fxmanifest của qbx_core bản cài
- [ ] Tính năng mới dùng `exports.qbx_core` + `lib.*`, không dùng compat QBCore
- [ ] Dependency `ox_lib` đã khai báo trong fxmanifest khi dùng `lib.*`
- [ ] Đã xác định các file con cần đọc theo bảng trên
## Tham chiếu
[events-and-callbacks](../../core/events-and-callbacks/SKILL.md) · [exports-and-dependencies](../../core/exports-and-dependencies/SKILL.md) · [esx](../esx/SKILL.md) · [qbcore](../qbcore/SKILL.md) · https://docs.qbox.re/
