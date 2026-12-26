---
name: esx
description: Tổng quan ESX Legacy (es_extended): nhận diện phiên bản Legacy, getSharedObject, xPlayer, khác biệt giữa các bản 1.9/1.10/legacy. Đọc khi resource dùng es_extended hoặc nhắc tới ESX.
---
# ESX — ESX Legacy (es_extended)
## Mục đích
Điểm vào cho mọi việc trên server chạy ESX Legacy: nhận diện đúng bản Legacy đang cài trước khi dùng bất kỳ API nào, vì API đã khác nhau rõ rệt giữa các bản.
## Kích hoạt
Có `es_extended` trong dependency, `getSharedObject`, `ESX.*`, xPlayer, hoặc người dùng nói "ESX".
## Nhận diện
- fxmanifest: `dependency 'es_extended'`; đọc `version` trong fxmanifest của **es_extended bản cài** (vd dòng 1.9.x, 1.10.x hay nhánh `legacy` cộng đồng) — quyết định API nào tồn tại (xem cảnh báo version bên dưới).
- Code: `local ESX = exports['es_extended']:getSharedObject()` (cả client lẫn server đều lấy shared object như vậy ở bản mới; bản rất cũ lấy qua import `'@es_extended/imports.lua'` — kiểm tra resource mẫu trong server).
- Event/xPlayer mang dấu ESX: `esx:setJob`, phương thức `xPlayer.getJob()`, `ESX.RegisterServerCallback`, `ESX.ShowNotification`, jobs nạp từ **database** (bảng `jobs`, `job_grades`).
- Kiểm tra nhanh bằng tìm chuỗi trong source resource: có `getSharedObject()`/`ESX.GetPlayerFromId`/`xPlayer.` là ESX; có `QBCore.Functions.`/`exports.qbx_core` là framework khác — đừng suy từ tên thư mục.
- ⚠️ **Cảnh báo version:** ESX Legacy có nhiều nhánh không tương thích hoàn toàn (1.8.5/1.9.x/1.10.x/`legacy`). Một số API/method mới (`ESX.AwaitServerCallback`, xPlayer trả boolean, `setMeta`) chỉ có ở bản mới; một số pattern cũ (event client callback, export) đã bỏ/đổi ở bản mới. Không bê API từ tài liệu bản khác sang. Đối chiếu bằng chính source `es_extended` + resource mẫu kèm bản cài đó.
## Kiến thức & quy tắc
- es_extended 1.16.3 phụ thuộc **`esx_lib`** (khai báo trong `dependencies`; callback của ESX chạy qua `xLib.callback`). `esx_lib` phải được cài và start trước es_extended. Bản cũ hơn không có: đọc fxmanifest của bản đang cài.
- Bản 1.16 yêu cầu **OneSync ở chế độ infinity** (`onesync on`) và server build tối thiểu ghi trong docs bản cài (từ chối kết nối nếu thiếu) — kiểm tra server.cfg trước khi kết luận resource "tự nhiên hỏng" sau nâng cấp.
- ⚠️ Resource nạp `@es_extended/imports.lua` nhận **static proxy** `ESX.Player(src)`: chỉ method (`getJob()`, `addAccountMoney()`...) chạy qua, field thô (`player.job`, `player.name`) không tồn tại trên proxy — indexing mọi key đều trả về hàm. Resource dùng `getSharedObject()` lấy object thật thì field/method đều dùng được. Đừng trộn hai cách lấy object trong cùng một resource mà không phân biệt.
- Player object phía server là **xPlayer** (`ESX.GetPlayerFromId(src)`): tiền nằm trong `xPlayer.accounts` (mảng theo `name`: `money` = tiền mặt, `bank`, `black_money`), job trong `xPlayer.job`, item qua phương thức của xPlayer.
- Client có bản copy qua `ESX.GetPlayerData()` — chỉ hiển thị; quyết định về tiền/item/job phải đọc lại xPlayer phía server.
- Event của framework thường có prefix `esx:` (vd `esx:setJob`, `esx:playerLoaded`) — khi nghe một event cụ thể, kiểm tra tên chính xác trong es_extended bản cài, các nhánh fork có thể đổi tên.
- Inventory mặc định là inventory của ESX (item định nghĩa trong bảng `items` của DB). Nếu server đã thay bằng ox_inventory thì thao tác item qua `exports.ox_inventory`, và một số method inventory của xPlayer có thể bị tắt/đổi hành vi — kiểm tra config `es_extended` bản cài.
- Notify chuẩn ESX: client `ESX.ShowNotification(...)`; server gửi bằng `TriggerClientEvent('esx:showNotification', src, ...)`. Kiểm tra event này trong es_extended bản cài trước khi dùng (một số bản fork đổi đường truyền).
- Tiền xã hội (society) nằm ở `esx_society` (event/export riêng của resource đó), không nằm trong xPlayer.accounts.
- Khác biệt: QBX lấy player qua `exports.qbx_core:GetPlayer` với `player.Functions.*`; QBCore qua `QBCore.Functions.GetPlayer` với `player.Functions.AddMoney(type,...)`. ESX dùng xPlayer với method kiểu `addAccountMoney('bank', n)` — ba hệ không hoán đổi cho nhau.
## API
`exports['es_extended']:getSharedObject()`, `ESX.GetPlayerFromId/GetPlayers`, xPlayer methods, `ESX.RegisterServerCallback`, `ESX.RegisterUsableItem`. Chi tiết ở các file con.
## File con
| File | Đọc khi |
|---|---|
| [player-management.md](player-management.md) | Lấy xPlayer, accounts, job, metadata trên ESX |
| [money-and-jobs.md](money-and-jobs.md) | Tiền theo account, black_money, society, jobs+grades trong DB |
| [inventory.md](inventory.md) | Inventory mặc định ESX, usable item, khi đã thay ox_inventory |
| [callbacks-and-events.md](callbacks-and-events.md) | `RegisterServerCallback`, chiều client callback theo version |
| [exports-and-api.md](exports-and-api.md) | Notify, xe/garage của hệ ESX, export của es_extended |
## Ví dụ
```lua
-- server.lua: lấy shared object theo cách chuẩn ESX hiện hành
local ESX = exports['es_extended']:getSharedObject()

local xPlayer = ESX.GetPlayerFromId(source)
if not xPlayer then return end
print(xPlayer.job.name, xPlayer.getAccount('bank').money)
```
```lua
-- client.lua: hiển thị job từ bản copy local
local ESX = exports['es_extended']:getSharedObject()
local pd = ESX.GetPlayerData()
print(pd.job and pd.job.label)
```
## Lỗi thường gặp
- Dùng API của bản 1.10 (vd `ESX.AwaitServerCallback`, method trả boolean) trên bản legacy cũ → lỗi hàm nil lúc runtime.
- Nhầm tiền mặt là account `cash` (ESX dùng tên `money` cho tiền mặt).
- Sửa job trong code/config thay vì DB, hoặc sửa DB xong không restart es_extended.
- Nghe event theo tên đoán (`esx:...`) mà không kiểm tra es_extended bản cài có phát event đó không.
- Dùng tên event/export của QBCore (`QBCore:Server:...`) trên server ESX.
## Checklist
- [ ] Đã đọc `version` trong fxmanifest es_extended bản cài và ghi rõ nhánh Legacy
- [ ] Mọi API dùng đều đối chiếu với source es_extended (hoặc resource mẫu) của chính bản đó
- [ ] Đã xác định các file con cần đọc theo bảng trên
## Tham chiếu
[events-and-callbacks](../../core/events-and-callbacks/SKILL.md) · [qbx](../qbx/SKILL.md) · [qbcore](../qbcore/SKILL.md) · https://docs.esx-framework.org/ (đối chiếu đúng nhánh Legacy đang cài)
