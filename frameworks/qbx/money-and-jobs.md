---
name: qbx-money-and-jobs
description: Tiền, job và gang trong Qbox (qbx_core): AddMoney/RemoveMoney/GetMoney/SetMoney, SetJob/SetGang, định nghĩa jobs/gangs ở shared config. Đọc khi đụng tới cash/bank hoặc đổi nghề/băng.
---
# QBX — Tiền, Job & Gang
## Mục đích
Thao tác tiền/job/gang đúng API native, trừ tiền an toàn (kiểm tra số dư + kết quả trừ trước khi cấp vật phẩm).
## Kích hoạt
Cần cộng/trừ tiền, trả lương, đổi job/gang, đọc định nghĩa job để validate lựa chọn của người chơi.
## Kiến thức & quy tắc
- Tiền nằm trong `player.PlayerData.money` với các loại tiền định nghĩa trong shared config của qbx_core (thường có `cash`, `bank`; có thể thêm loại tiền khác tùy bản cài — kiểm tra config, không giả định đủ 2 loại).
- API chuẩn hiện hành là export **source-first** của qbx_core: `exports.qbx_core:AddMoney(source, type, amount, reason)`, `:RemoveMoney(source, type, amount, reason)`, `:GetMoney(source, type)`, `:SetMoney(source, type, amount, reason)` — tất cả trả boolean/number và nhận cả citizenid thay cho source. Dạng qua player object (`player.Functions.AddMoney(type, amount, reason)`...) vẫn tồn tại nhưng đã bị đánh dấu `@deprecated` trong source qbx_core (đặc biệt `SetJob`): chỉ dùng khi giữ tương thích script QBCore cũ, code mới ưu tiên dạng export.
- Quy tắc an toàn: validate `amount` là số nguyên dương phía server; trừ tiền **trước**, chỉ cấp thưởng/item khi trừ thành công; truyền `reason` ngắn gọn để log/debug.
- `SetJob(jobName, grade)` và `SetGang(gangName, grade)`: job/gang và bậc phải tồn tại trong định nghĩa shared (`shared/jobs.lua`, `shared/gangs.lua` của qbx_core bản cài — kiểm tra đường dẫn thật); grade truyền theo level hoặc tên tùy phiên bản, kiểm tra source bản cài.
- Đọc định nghĩa job/gang để validate phía server (client đưa jobName lên): đối chiếu với shared config/requirement của resource, không tin client.
- `SetMoney` đặt thẳng số dư — chỉ dùng khi thật cần đặt lại (admin, reset); nghiệp vụ thường ngày dùng Add/Remove để có log kèm reason.
- Lương mặc định theo `job.payment` của bậc hiện tại; cơ chế trả lương riêng (company/society) nằm ở resource ngoài qbx_core — kiểm tra resource đó, không thuộc core.
- Trạng thái duty (`job.onduty`) ảnh hưởng việc trả lương ở nhiều hệ thống job; cơ chế bật/tắt duty và handler của nó nằm ở resource job của server — kiểm tra resource đó thay vì suy từ core.
- Số dư đọc bằng `GetMoney(type)` phía server là nguồn tin cậy tại thời điểm gọi; mẫu kiểm-tra-rồi-trừ trong cùng một handler phía server là đủ an toàn cho nghiệp vụ thường ngày.
- Khác biệt: ESX tách theo account (`addAccountMoney('bank', n)`, cash là account `money`); QBCore dùng đúng mẫu `AddMoney(type, amount, reason)` nhưng lấy player qua `QBCore.Functions.GetPlayer` — trên QBX phải lấy qua `exports.qbx_core:GetPlayer`.
## API
Server: `exports.qbx_core:AddMoney/RemoveMoney/GetMoney/SetMoney/SetJob/SetGang` (source/citizenid đứng đầu; `player.Functions.*` là dạng deprecated tương đương). Client: chỉ đọc qua `exports.qbx_core:GetPlayerData()` (kiểm tra nil — xem player-management). Quyền hạn: `IsPlayerAceAllowed(source, 'admin')`, không dùng `HasPermission` nữa.
## Ví dụ
```lua
-- server.lua: bán hàng — trừ tiền trước, cấp item sau khi trừ thành công
local PRICE, ITEM = 250, 'bread'

local player = exports.qbx_core:GetPlayer(source)
if not player then return end
if player.Functions.GetMoney('cash') < PRICE and player.Functions.GetMoney('bank') < PRICE then
    TriggerClientEvent('ox_lib:notify', source, { title = 'Cửa hàng', description = 'Không đủ tiền', type = 'error' })
    return
end

local moneyType = exports.qbx_core:GetMoney(source, 'cash') >= PRICE and 'cash' or 'bank'
if not exports.qbx_core:RemoveMoney(source, moneyType, PRICE, 'shop-buy-bread') then return end
exports.ox_inventory:AddItem(source, ITEM, 1)
```
```lua
-- client.lua: hiển thị số dư từ bản copy local (chỉ để UI).
-- GetPlayerData() có thể nil trước khi nhân vật load / khi chưa nạp module playerdata — luôn guard:
local pd = exports.qbx_core:GetPlayerData()
if pd and pd.money then print(('Tiền mặt: $%s'):format(pd.money.cash)) end

-- client.lua: đổi job luôn qua server event, server validate rồi mới SetJob
TriggerServerEvent('myres:server:requestJob', 'mechanic')
```
## Lỗi thường gặp
- Cộng tiền trước rồi mới trừ (hoặc không kiểm tra kết quả RemoveMoney) → nhân bản item khi trừ thất bại.
- Nhận `amount` từ client mà không ép nguyên dương → amount âm thành cộng tiền.
- Gọi `SetJob` với grade sai kiểu mà bản cài không chấp nhận → lỗi hoặc về grade mặc định.
- Nhầm tên money type không có trong config bản cài (vd `crypto` khi config chỉ có cash/bank).
- Dùng `SetMoney` cho nghiệp vụ thường ngày làm mất dấu vết reason/log giao dịch.
- Gọi `SetJob`/`SetGang` cho player đã offline (không kiểm tra object nil trước).
- Trừ tiền `cash` khi điều kiện nghiệp vụ yêu cầu `bank` (hoặc ngược lại) vì chỉ kiểm tra tổng hai loại mà không chốt loại tiền sẽ trừ.
- Dùng `SetMoney` để trả lương/thưởng thay vì `AddMoney` → mất dấu vết reason trong log giao dịch.
## Checklist
- [ ] Đã kiểm tra danh sách money type + jobs/gangs trong shared config bản cài
- [ ] Mọi thao tác tiền đều ở server, validate amount > 0, kiểm tra kết quả trừ
- [ ] Client chỉ dùng tiền để hiển thị; đổi job/gang qua server validate
## Tham chiếu
[SKILL.md](SKILL.md) · [player-management.md](player-management.md) · [inventory.md](inventory.md) · https://docs.qbox.re/
