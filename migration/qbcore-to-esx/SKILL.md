---
name: qbcore-to-esx
description: Bảng mapping khi chuyển resource từ QBCore (qb-core) sang ESX Legacy (es_extended) — chiều ngược của esx-to-qbcore. Đọc khi server đích chạy ESX mà resource gốc viết cho QBCore.
---
# Migration: QBCore → ESX Legacy
## Mục đích
Chuyển resource QBCore sang chạy trên ESX Legacy đích bằng bảng mapping có sẵn, giữ nghiệp vụ (giá, item, job, luồng) và báo rõ mọi thay đổi dữ liệu có chủ đích. Đây là chiều ngược của [esx-to-qbcore](../esx-to-qbcore/SKILL.md) — đọc cả hai file để đối chiếu, nhưng chỉ áp dụng chiều QBCore→ESX ở đây.
## Kích hoạt
Người dùng yêu cầu port resource QBCore sang server ESX, hoặc workflow migrate-resource chọn đích `es_extended`.
## Kiến thức & quy tắc
- Xác nhận đích trước khi sửa: version `es_extended` bản cài (nhánh Legacy 1.9/1.10/1.16...), `esx_lib` có không, `ox_lib`/`ox_inventory` có không, định nghĩa job/account/item thật trên server ESX đích (jobs nằm trong DB `jobs`/`job_grades`, item trong bảng `items`, money theo account). Thiếu thông tin đích → dừng ở Plan hỏi người dùng, không đoán theo mặc định QBCore.
- Event/callback/export **nội bộ của resource** giữ nguyên tên; chỉ API framework được phép đổi và phải liệt kê vào báo cáo.
- Callback: đổi cả hai phía trong cùng một đợt. ESX đích không có ox_lib thì dùng `cb()` hai phía như bản gốc; chỉ đổi sang `lib.callback` khi server đích thật sự có ox_lib **và** đã đổi phía còn lại.
- Inventory là thay đổi mô hình dữ liệu (slot/info của qb-inventory → count của ESX mặc định, hoặc → ox_inventory nếu server ESX đích đã thay): phải nêu trong báo cáo, không trình bày là tương thích vô hình.
## Bảng mapping QBCore → ESX
| Nhóm | QBCore (gốc) | ESX (đích) | Ghi chú |
|---|---|---|---|
| Khởi tạo | `exports['qb-core']:GetCoreObject()` | `exports['es_extended']:getSharedObject()` | Mỗi resource tự lấy; không có core object toàn cục chia sẻ |
| Player object | `QBCore.Functions.GetPlayer(src)` | `ESX.GetPlayerFromId(src)` | Trả `nil` khi chưa load — luôn kiểm tra |
| Lấy money | `Player.PlayerData.money.bank` / `.cash` | `xPlayer.getAccount('bank').money` / `getAccount('money').money` | ⚠️ Tiền mặt ESX tên account là **`money`**, không phải `cash` (đối chiếu `Config.Accounts` bản cài) |
| Cộng/trừ tiền | `Player.Functions.AddMoney/RemoveMoney(type, n, reason)` | `xPlayer.addAccountMoney/removeAccountMoney(name, n)` (tiền mặt: `addMoney/removeMoney`) | Kiểm tra money type/account tồn tại ở đích; validate amount nguyên dương phía server |
| Job/gang | `job.name`, `job.grade.level`, `job.grade.name` (shared `QBCore.Shared.Jobs`) | `xPlayer.job.name`, `job.grade` (số), `job.grade_name` (DB `jobs`/`job_grades`) | Grade ESX là số; gang QBCore không có tương đương core trên ESX — gang thường map sang job phụ/adapter, phải hỏi người dùng |
| Metadata | `Player.Functions.SetMetaData(key, v)` | `xPlayer.setMeta(key, v)` / `getMeta(key)` (kiểm tra method trong source bản cài) | Tên method đã đổi giữa các nhánh Legacy |
| Inventory | `Player.Functions.AddItem(name, amount, slot, info)` / qb-inventory | Mặc định: `xPlayer.addInventoryItem(name, n)`, `getInventoryItem(name).count`; ox_inventory nếu đích đã thay | `info` QBCore không có chỗ chứa trong inventory ESX mặc định — mất metadata phải báo rõ |
| Callback | `CreateCallback` + `cb(x)` / `TriggerCallback` | `ESX.RegisterServerCallback` + `cb(x)` / `ESX.TriggerServerCallback` | Giữ mẫu `cb()` nếu đích không có ox_lib; đồng bộ hai phía |
| Notification | `QBCore.Functions.Notify(msg, type)` / `QBCore:Notify` | Client: `ESX.ShowNotification(msg, type, length)`; server: `TriggerClientEvent('esx:showNotification', src, ...)` | Đừng giữ `TriggerEvent('esx:showNotification')` phía server |
| Usable item | `QBCore.Functions.CreateUseableItem(name, fn)` | `ESX.RegisterUsableItem(name, fn)` | Đăng ký phía server; giữ tên item |
| Vehicle | `player_vehicles` + API garage của hệ QB | `owned_vehicles` + `ESX.Game.SpawnVehicle` (client) / resource garage của hệ ESX | Schema chủ sở hữu khác; không copy nguyên bảng |
| Database | Schema QBCore qua oxmysql | Bảng ESX (`users`, `owned_vehicles`...) qua oxmysql của bản cài | Map bảng/cột có chủ đích, liệt kê trong báo cáo |
## API (đích)
`exports['es_extended']:getSharedObject()`, `ESX.GetPlayerFromId`, xPlayer `getAccount/addAccountMoney/removeAccountMoney/getJob/setJob/setMeta`, `ESX.RegisterServerCallback/RegisterUsableItem`. Chi tiết: [frameworks/esx](../../frameworks/esx/SKILL.md).
## Ví dụ
```lua
-- QBCore gốc:
QBCore.Functions.CreateCallback('shop:server:canBuy', function(src, cb, price)
    local Player = QBCore.Functions.GetPlayer(src)
    cb(Player and Player.PlayerData.money.cash >= price)
end)

-- ESX đích:
local ESX = exports['es_extended']:getSharedObject()
ESX.RegisterServerCallback('shop:server:canBuy', function(src, cb, price)
    local xPlayer = ESX.GetPlayerFromId(src)
    local cash = xPlayer and xPlayer.getAccount('money') -- 'money' là tiền mặt ESX, không phải 'cash'
    cb(cash ~= nil and cash.money >= price)
end)
```
## Lỗi thường gặp
- Giữ `PlayerData.money.cash` / `job.grade.level` kiểu QBCore trên ESX → nil/index lỗi.
- Dịch account tiền mặt thành `'cash'` trên ESX → account không tồn tại (nil hoặc throw tùy bản).
- Đổi callback một phía sang ox_lib trong khi đích không có ox_lib, phía kia vẫn `cb()` sai hệ → treo.
- Âm thầm giữ bảng `player_vehicles` của QBCore trên DB ESX, hoặc mất `info` của qb-inventory mà không báo.
- Coi gang QBCore là có sẵn trên ESX core — ESX không có gang core tương đương, phải adapter/hỏi người dùng.
## Checklist
- [ ] Đã xác nhận version es_extended + esx_lib/ox_lib/ox_inventory + job/account/item thật trên server ESX đích
- [ ] Mọi hàng bảng mapping đã áp dụng hoặc có adapter ghi rõ
- [ ] Không còn `QBCore.`/`qb-core` trong code đích (trừ comment)
- [ ] Thay đổi schema DB và mất mát dữ liệu (metadata/gang) đã liệt kê trong báo cáo
## Tham chiếu
[esx-to-qbcore](../esx-to-qbcore/SKILL.md) · [esx-to-qbx](../esx-to-qbx/SKILL.md) · [frameworks/esx](../../frameworks/esx/SKILL.md) · [workflows/migrate-resource](../../workflows/migrate-resource/SKILL.md)
