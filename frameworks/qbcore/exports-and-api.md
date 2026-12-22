---
name: qbcore-exports-and-api
description: Export/API tiện ích trên QBCore ngoài player/money/inventory: Notify, xe qua qb-garages/vehicleshop của hệ QB, nhiên liệu qua resource fuel thực cài. Đọc khi cần thông báo, lấy/spawn xe hoặc tra export qb-core.
---
# QBCore — Exports & API
## Mục đích
Tra đúng export tiện ích của qb-core (notify) và các resource hệ QB (xe, fuel) theo bản cài, phân biệt lõi qb-core với resource ngoài.
## Kích hoạt
Cần notify người chơi, lấy/spawn xe, fuel, hoặc kiểm tra một export qb-core có tồn tại ở bản cài không.
## Kiến thức & quy tắc
- Lấy lõi: `local QBCore = exports['qb-core']:GetCoreObject()`. Danh sách export thật của qb-core nằm trong fxmanifest của qb-core bản cài (mảng `exports`/`server_exports`) — đối chiếu trước khi dùng export ngoài nhóm player/money/inventory/callback.
- Cách tra hàm trong source qb-core bản cài: tìm định nghĩa trong thư mục server/client của qb-core (thường gồm các file player/functions định nghĩa `QBCore.Functions.*` và method của player object — kiểm tra cấu trúc thư mục thật). Tìm đúng tên (`QBCore.Functions.<tên>`) trước khi gọi.
- Notify chuẩn QBCore: server `QBCore.Functions.Notify(src, message, type, duration)`; client `QBCore.Functions.Notify(message, type, duration)` — kiểm tra chữ ký/tham số mặc định trong source qb-core bản cài (duration tính theo mili-giây ở các bản phổ biến). Event client `QBCore:Notify` là đường truyền nội bộ tương ứng ở nhiều bản — tên event kiểm tra khi cần phát trực tiếp.
- Chữ ký Notify khác nhau theo phía chạy (server có `src` đầu tiên, client không có) — gọi sai phía thường cho lỗi khó hiểu; đối chiếu ví dụ trong file này.
- Xe: spawn/lấy/đỗ/trả xe nằm ở resource của hệ QB trong server (thường là `qb-garages` cho garage, `qb-vehicleshop` cho mua xe, cùng các resource quản lý xe khác tùy server) — **không** có một export spawn-xe chuẩn dùng chung trong lõi qb-core mọi bản. Một số bản qb-core có export spawn hỗ trợ; ⚠️ chỉ dùng khi đã tìm thấy trong fxmanifest/source qb-core bản cài, và đọc đúng chữ ký của nó. Trước khi gọi, kiểm tra fxmanifest của resource xe thực cài để biết resource nào thật sự phụ trách.
- Fuel: qua resource fuel của server (vd `qb-fuel`, `LegacyFuel` hoặc bản port) — kiểm tra export/event của chính resource đó; qb-core lõi không quản fuel.
- Tiền mua xe/công ty: trừ vào account cash/bank của player như money-and-jobs.md, hoặc qua resource boss (`qb-bossmenu`/`qb-management`...) nếu là tiền công ty — đọc resource đó.
- Gọi export của resource khác lúc boot: kiểm tra `GetResourceState(name) == 'started'` trước khi gọi, tránh lỗi dây chuyền khi thứ tự khởi động chưa xong.
- Mẫu truy cập phòng thủ: khi một hàm tiện ích có thể không có ở bản cài (export spawn hỗ trợ...), kiểm tra tồn tại bằng `if QBCore.Functions.<tên> then` trước khi gọi, thay vì gọi thẳng theo trí nhớ rồi sập lúc runtime.
- Đọc `version` trong fxmanifest của qb-core và ghi lại khi nâng cấp; nhiều export tiện ích đã đổi tên/chữ ký giữa các bản phát hành.
- Mỗi resource tự gọi `GetCoreObject()`; không có biến `QBCore` dùng chung toàn cục giữa các resource.
- Khác biệt: QBX notify bằng `lib.notify`/`ox_lib:notify`, ESX bằng `ESX.ShowNotification`/`esx:showNotification`. Trên QBCore thuần, hai mẫu kia không phải native; chỉ dùng khi server đã thay hệ thống tương ứng.
## API
`QBCore.Functions.Notify` (server/client theo chữ ký bản cài), export của resource xe/fuel thực cài trong server (kiểm tra fxmanifest từng resource).
## Ví dụ
```lua
-- server.lua: notify một người chơi bằng QBCore
local QBCore = exports['qb-core']:GetCoreObject()
QBCore.Functions.Notify(source, 'Đã đỗ xe thành công', 'success', 3000)
```
```lua
-- client.lua: notify phía client + hiển thị trạng thái từ bản copy
local QBCore = exports['qb-core']:GetCoreObject()
local pd = QBCore.Functions.GetPlayerData()
QBCore.Functions.Notify('Xin chào ' .. pd.charinfo.firstname, 'inform')
```
```lua
-- server.lua: gọi export của resource khác — kiểm tra started trước (đặc biệt lúc boot)
if GetResourceState('qb-core') == 'started' then
    local QBCore = exports['qb-core']:GetCoreObject()
    local player = QBCore.Functions.GetPlayer(source)
    print(player and player.PlayerData.citizenid)
end
```
## Lỗi thường gặp
- Gọi export spawn xe theo trí nhớ rồi báo "export không tồn tại" ở bản cài không có.
- Nhầm chữ ký Notify server (có `src` đầu tiên) với client (không có) → thông báo không hiện.
- Giả định `qb-vehicles` là resource lõi qb-core (thường là resource ngoài/bản port) mà không kiểm tra fxmanifest server.
- Giả định qb-core quản lý fuel/mua xe mà không đọc resource xe của server.
- Truyền `duration` Notify theo giây thay vì mili-giây (tùy bản) → thông báo tắt ngay.
- Gọi export lúc boot khi resource sở hữu chưa `started`.
- Cập nhật qb-core lên bản mới mà không rà lại chữ ký Notify/export tiện ích đang dùng → thông báo hoặc spawn xe hỏng lặng.
- Gọi `QBCore.Functions.Notify` phía server mà quên `src` đầu tiên → thông báo gửi sai đích hoặc không hiện.
## Checklist
- [ ] Đã đối chiếu export trong fxmanifest qb-core bản cài
- [ ] Notify đi bằng `QBCore.Functions.Notify` đúng chữ ký phía server/client
- [ ] Việc xe/fuel tra đúng resource xe/fuel thực cài của server
- [ ] Đã kiểm tra `GetResourceState` trước khi gọi export của resource khác lúc boot
## Tham chiếu
[SKILL.md](SKILL.md) · [player-management.md](player-management.md) · [callbacks-and-events.md](callbacks-and-events.md) · https://docs.qbcore.org/
