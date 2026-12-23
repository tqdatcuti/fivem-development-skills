---
name: esx-to-qbx
description: Chuyển resource ESX (es_extended) sang Qbox (qbx_core) — bảng mapping player, tiền, job, inventory, callback, notify, DB, usable item, vehicle. Dùng khi migrate ESX sang QBX.
---
# Migrate ESX → QBX
## Mục đích
Đổi toàn bộ API ESX sang API QBX native, giữ nguyên behavior gameplay (giá, item, job, event nội bộ của resource).
## Kích hoạt
Resource gốc dùng `es_extended`/`ESX.`, đích là `qbx_core`. Đã đọc [framework-detection](../framework-detection/SKILL.md).
## Kiến thức & quy tắc
- ESX `xPlayer`/`GetPlayerFromId` ↔ QBX `exports.qbx_core:GetPlayer(source)` trả player object kiểu QBCore (`PlayerData`, `Functions.*`). Đừng giữ biến tên `xPlayer` rồi gọi method ESX — lỗi runtime đầu tiên.
- Tiền: ESX dùng **accounts** (`bank`, `cash`/`money`, `black_money`...) qua `xPlayer.getAccount('bank').money`, `addAccountMoney`. QBX/QBCore dùng **money types** (`cash`, `bank`, `crypto`...) qua `Functions.AddMoney('cash', n)`. Ánh xạ theo tên account đã cấu hình trong ESX của server gốc — không tự đoán `money` ESX = `cash` QBX nếu server đặt tên khác.
- Job: ESX job có `grade` (số) + `grade_name`; QBX job có `grade` với `level` trong định nghĩa job (`jobData.grade.level`... tuỳ bản qbx_core). Kiểm tra định nghĩa job trên server đích trước khi map điều kiện `job.grade == 2`.
- Inventory: ESX mặc định item theo tên + count, slot mơ hồ; nếu đích dùng ox_inventory thì item có slot/metadata rõ ràng. Kiểm tra server đích dùng ox_inventory hay qb-inventory trước khi viết `AddItem`.
- Callback: ESX `RegisterServerCallback`/`TriggerServerCallback` với `cb(...)` → QBX ưu tiên `lib.callback.register`/`.await` với `return`. Giữ cùng hệ hai phía; không trộn `cb()` của ESX vào `lib.callback`.
- Database: ESX hay dùng `users`, `owned_vehicles`... QBX/qbx_core dùng schema riêng (`players`, `player_vehicles`... tuỳ core). **Không** giữ nguyên tên bảng ESX trên server QBX nếu schema đích khác — phải map bảng/cột và ghi rõ thay đổi này trong báo cáo (đây là thay đổi behavior dữ liệu, cần người dùng duyệt).
## Quy trình
1. Chụp mốc behavior-preservation của bản ESX (event/export/callback/item/job/config/SQL).
2. Xác nhận trên server đích: version qbx_core, có ox_lib/ox_inventory không, định nghĩa job/item/money types thật.
3. Map từng API theo bảng dưới; phần không có tương đương viết adapter nhỏ (hàm nội bộ) thay vì gọi API bịa.
4. Đổi fxmanifest: dependency `es_extended` → `qbx_core` (+ `ox_lib` nếu dùng lib.callback), bỏ `@es_extended/imports.lua`.
5. Đổi mọi `TriggerEvent('esx:...')`/hàm ESX trong resource sang QBX; event nội bộ của chính resource giữ nguyên tên.
6. Đối chiếu mốc: event/export/callback của resource phải khớp bản ESX; khác biệt framework API là chủ đích và liệt kê trong báo cáo.
7. Validate theo checklist; báo cáo phần chưa kiểm chứng (chưa chạy trong game, chưa có DB QBX thật...).
## Bảng mapping bắt buộc
| Khía cạnh | ESX (gốc) | QBX (đích) | Lưu ý khác biệt dữ liệu |
|---|---|---|---|
| Player object | `ESX.GetPlayerFromId(src)` | `exports.qbx_core:GetPlayer(src)` | QBX object có `.PlayerData`, `.Functions.*` |
| Lấy money | `xPlayer.getAccount('bank').money` | `Player.PlayerData.money.bank` | ESX account tuỳ chỉnh; QBX money types cố định theo core |
| Cộng/trừ tiền | `xPlayer.addAccountMoney('bank', n)` / `removeAccountMoney` | `Player.Functions.AddMoney('bank', n)` / `RemoveMoney` | Tham số ESX là account name; kiểm tra tồn tại trên server đích |
| Job | `xPlayer.job.name`, `xPlayer.job.grade` | `Player.PlayerData.job.name`, `.job.grade.level` (tuỳ bản) | Grade ESX (số) vs level QBX — map theo định nghĩa job đích, không copy nguyên số |
| Inventory | `xPlayer.getInventoryItem(name).count`, `addInventoryItem(name, n)` | `exports.ox_inventory:AddItem(src, name, n)` (nếu ox_inv) hoặc `Player.Functions.AddItem` | Slot model khác nhau; metadata chỉ có ở ox |
| Callback | `ESX.RegisterServerCallback(n, function(src, cb, ...) cb(x) end)` | `lib.callback.register(n, function(src, ...) return x end)` | Đổi `cb(x)` → `return x`; chiều gọi client đổi theo |
| Notification | `ESX.ShowNotification(msg)` / `TriggerEvent('esx:showNotification')` | `lib.notify({ description = msg })` hoặc `Player.Functions.Notify` (cần kiểm tra bản core) | Chọn đúng cơ chế thông báo server đích đang dùng |
| Database | `MySQL.query('SELECT ... FROM users ...')` (tuỳ resource) | oxmysql với schema QBX (`players`, `player_vehicles`...) | Map tên bảng/cột; **không** giữ bảng ESX trên DB QBX |
| Usable item | `ESX.RegisterUsableItem(name, function(src) ... end)` | Đăng ký qua framework (`exports.qbx_core:CreateUseableItem`) hoặc `server.export` trong `items.lua` của ox_inventory | Kiểm tra API usable-item bản đích; giữ tên item |
| Vehicle | `ESX.Game.SpawnVehicle` / `owned_vehicles` ESX | `qbx_core` vehicle API / `player_vehicles` + garage resource đích | Chủ sở hữu lưu khác schema; không copy bảng owned_vehicles sang nguyên trạng |
## API (đích)
`exports.qbx_core:GetPlayer`, `Player.Functions.AddMoney/RemoveMoney/GetMoney`, `lib.callback.*`, `lib.notify`, `exports.ox_inventory:*` (khi có).
## Ví dụ
```lua
-- ESX gốc:
ESX.RegisterServerCallback('garage:server:getCars', function(src, cb)
    local xPlayer = ESX.GetPlayerFromId(src)
    cb(xPlayer.getAccount('bank').money)
end)

-- QBX đích (ox_lib đã có trên server đích):
lib.callback.register('garage:server:getCars', function(src)
    local Player = exports.qbx_core:GetPlayer(src)
    if not Player then return 0 end
    return Player.PlayerData.money.bank or 0
end)
-- client: local bank = lib.callback.await('garage:server:getCars', false)
```
## Adapter khi không có tương đương
- Hàm ESX không có bên QBX (ví dụ tiện ích `ESX.Game.*` riêng): viết hàm nội bộ dùng native/QBX sẵn có, giữ nguyên chữ ký gọi cũ trong resource để giảm diff; ghi trong báo cáo đây là adapter tự viết.
- Account ESX tuỳ chỉnh không có money type tương ứng trên QBX: map sang money type gần nhất **chỉ khi người dùng xác nhận**, ghi rõ trong báo cáo — không tự quyết.
## Lỗi thường gặp
- Quên đổi chiều callback: giữ `cb(x)` trong `lib.callback.register` → client chờ mãi không có kết quả.
- Copy nguyên số grade ESX sang điều kiện level QBX → sai phân quyền âm thầm.
- Giữ SQL bảng ESX trên DB QBX → resource im lặng không có dữ liệu.
- Giả định server đích có ox_inventory/ox_lib mà không đọc fxmanifest đích.
## Checklist
- [ ] Đã xác nhận version qbx_core + ox_lib/ox_inventory trên server đích
- [ ] Mọi hàng bảng mapping đã áp dụng hoặc có adapter ghi rõ
- [ ] Event/export/callback nội bộ của resource khớp mốc ESX
- [ ] Không còn chuỗi `es_extended`/`ESX.` trong code đích (trừ comment lịch sử)
- [ ] Báo cáo nêu rõ thay đổi schema DB và phần chưa kiểm chứng
## Tham chiếu
[framework-detection](../framework-detection/SKILL.md) · [qbcore-to-qbx](../qbcore-to-qbx/SKILL.md) · [migrate-resource workflow](../../workflows/migrate-resource/SKILL.md) · [behavior-preservation](../../reverse-engineering/behavior-preservation/SKILL.md) · framework [qbx](../../frameworks/qbx/SKILL.md)
