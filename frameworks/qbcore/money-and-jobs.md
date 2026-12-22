---
name: qbcore-money-and-jobs
description: Tiền theo type và job/gang trên QBCore: AddMoney/RemoveMoney(type, amount, reason), SetJob(job, grade), QBCore.Shared.Jobs/Items. Đọc khi đụng tới cash/bank/crypto hoặc đổi nghề trên QBCore.
---
# QBCore — Tiền, Job & Gang
## Mục đích
Thao tác tiền/job/gang đúng API QBCore, trừ tiền an toàn và đối chiếu định nghĩa job trong shared trước khi đổi.
## Kích hoạt
Cộng/trừ tiền, trả lương, đổi job/gang, hoặc validate job lựa chọn từ client trên QBCore.
## Kiến thức & quy tắc
- Tiền nằm trong `player.PlayerData.money` theo **type** định nghĩa trong config qb-core (thường `cash`, `bank`, `crypto` — danh sách/đơn vị tùy bản cài, kiểm tra config).
- API: `player.Functions.AddMoney(type, amount, reason)`, `RemoveMoney(type, amount, reason)`, `GetMoney(type)`, `SetMoney(type, amount, reason)`. Giá trị trả về của Add/Remove (boolean thành công ở nhiều bản) — kiểm tra source qb-core bản cài trước khi dựa vào; chưa chắc thì tự kiểm tra số dư trước và trừ trước cấp sau.
- An toàn: validate `amount` nguyên dương phía server; chỉ cấp item/thưởng khi trừ thành công; luôn truyền `reason` ngắn cho log. `SetMoney` đặt thẳng số dư — chỉ dùng cho admin/reset, nghiệp vụ thường dùng Add/Remove.
- `player.Functions.SetJob(jobName, grade)`: grade truyền level (số) hoặc tên bậc tùy bản/config job — kiểm tra định nghĩa job trong `QBCore.Shared.Jobs` (shared của qb-core: `shared/jobs.lua` bản mới tách file hoặc `shared.lua` bản cũ) và chữ ký `SetJob` trong source bản cài. Tương tự `SetGang(gangName, grade)` với `QBCore.Shared.Gangs`.
- Đọc định nghĩa shared để validate phía server khi client chọn job: đối chiếu tồn tại + requirement của resource, không tin client.
- Lương mặc định theo `job.payment` của bậc hiện tại và thường chỉ trả khi `job.onduty` đúng trạng thái ca của hệ thống job — kiểm tra handler job/lương của server bản cài thay vì giả định core tự trả.
- Tiền chung công ty: qb-core core không quản lý account công ty; nghiệp vụ qua `qb-bossmenu`/`qb-management` của server (tên export/event tùy resource đó) — kiểm tra resource boss thực cài.
- Kiểm tra số dư bằng `GetMoney(type)` rồi trừ bằng `RemoveMoney` trong cùng một handler phía server là mẫu an toàn, kể cả khi giá trị trả về của hàm trừ khác nhau giữa các bản.
- Khác biệt: bề mặt `AddMoney(type, amount, reason)` giống QBX nhưng object phải lấy qua `QBCore.Functions.GetPlayer` và job định nghĩa ở `QBCore.Shared.Jobs`; ESX dùng account (`money` = cash) với `addAccountMoney` và job trong DB. Cấm bê API QBX (`lib.*`, `exports.qbx_core`) sang QBCore thuần.
## API
Server: `player.Functions.AddMoney/RemoveMoney/GetMoney/SetMoney/SetJob/SetGang`; định nghĩa: `QBCore.Shared.Jobs`, `QBCore.Shared.Gangs` (shared của qb-core).
## Ví dụ
```lua
-- server.lua: trừ tiền trước, cấp item sau khi trừ thành công
local QBCore = exports['qb-core']:GetCoreObject()
local PRICE, ITEM = 250, 'bread'

local player = QBCore.Functions.GetPlayer(source)
if not player then return end

local moneyType = player.Functions.GetMoney('cash') >= PRICE and 'cash' or 'bank'
if player.Functions.GetMoney(moneyType) < PRICE then
    QBCore.Functions.Notify(source, 'Không đủ tiền', 'error')
    return
end

if not player.Functions.RemoveMoney(moneyType, PRICE, 'shop-buy-bread') then return end
exports['qb-inventory']:AddItem(source, ITEM, 1)
```
```lua
-- client.lua: hiển thị số dư từ bản copy (chỉ UI)
local QBCore = exports['qb-core']:GetCoreObject()
QBCore.Functions.Notify('Số dư: $' .. QBCore.Functions.GetPlayerData().money.bank, 'inform')

-- client.lua: xin đổi job qua server — server validate rồi mới SetJob
TriggerServerEvent('myres:server:requestJob', 'mechanic')
```
## Lỗi thường gặp
- Cấp item trước/không kiểm tra kết quả `RemoveMoney` → nhân bản khi trừ thất bại.
- Dùng money type không có trong config bản cài (vd `crypto` khi config đã bỏ).
- Truyền grade sai kiểu cho `SetJob` theo bản khác → lỗi hoặc sai bậc lương.
- Nhầm shared path giữa `shared.lua` (bản cũ) và `shared/jobs.lua` (bản mới).
- Dùng `SetMoney` cho nghiệp vụ thường ngày làm mất dấu vết reason/log giao dịch.
- Tin `job.payment` là lương luôn được core tự trả bất kể trạng thái duty (handler lương nằm ngoài core).
- Dùng `SetMoney` để trả lương/thưởng thay vì `AddMoney` → mất dấu vết reason trong log giao dịch.
- Đổi job/gang cho player offline mà không kiểm tra object nil trước khi gọi SetJob/SetGang.
## Checklist
- [ ] Đã kiểm tra money type + `QBCore.Shared.Jobs/Gangs` và chữ ký hàm trong qb-core bản cài
- [ ] Mọi thao tác tiền ở server: amount nguyên dương, kiểm tra kết quả trừ trước khi cấp
## Tham chiếu
[SKILL.md](SKILL.md) · [player-management.md](player-management.md) · [inventory.md](inventory.md) · https://docs.qbcore.org/
