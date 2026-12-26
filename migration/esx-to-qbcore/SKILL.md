---
name: esx-to-qbcore
description: Chuyển resource ESX (es_extended) sang QBCore (qb-core) — bảng mapping player, tiền, job, inventory, callback, notify, DB, usable item, vehicle. Dùng khi migrate ESX sang QBCore.
---
# Migrate ESX → QBCore
## Mục đích
Đổi API ESX sang API QBCore native, giữ nguyên behavior gameplay của resource (event nội bộ, giá, item, job).
## Kích hoạt
Resource gốc dùng `es_extended`/`ESX.`, đích là `qb-core`. Đã đọc [framework-detection](../framework-detection/SKILL.md).
## Kiến thức & quy tắc
- ESX `xPlayer` (từ `ESX.GetPlayerFromId`) ↔ QBCore `Player` (từ `QBCore.Functions.GetPlayer(source)`), có `.PlayerData` và `.Functions.*`. Không giữ method ESX như `xPlayer.getInventoryItem` trên object QBCore.
- Tiền: ESX accounts (`getAccount('bank')`, `addAccountMoney`) ↔ QBCore money types qua `Player.Functions.AddMoney('bank', n)`, `Player.PlayerData.money.bank`. Account tuỳ chỉnh phía ESX không tự động tồn tại phía QBCore — phải xác nhận money types server đích.
- Job/grade: ESX `job.grade` (số) + `grade_name` ↔ QBCore `Player.PlayerData.job.grade` là **bảng** `{name=..., level=...}` trong nhiều bản QBCore. So sánh grade phải đọc `job.grade.level`, không so sánh trực tiếp với bảng.
- Inventory: ESX item count theo tên ↔ QBCore mặc định qb-inventory (`Player.Functions.AddItem(name, amount, slot, info)`) hoặc ox_inventory nếu server thay. Slot/info là điểm khác biệt dữ liệu chính — item có metadata ở ESX thường mất khi sang qb-inventory mặc định.
- Callback: giữ hệ QBCore nếu không có ox_lib: `QBCore.Functions.CreateCallback` + `TriggerCallback` với `cb(...)`. Chỉ đổi sang `lib.callback` khi server đích thật sự có ox_lib và áp dụng đồng bộ hai phía.
- Database: bảng ESX (`users`, `owned_vehicles`, `user_accounts`...) ↔ schema QBCore (`players`, `player_vehicles`...). Map bảng/cột là thay đổi dữ liệu có chủ đích — phải liệt kê trong báo cáo, được người dùng duyệt, không âm thầm giữ SQL cũ.
## Quy trình
1. Chụp mốc behavior-preservation bản ESX (event/export/callback/item/job/config/SQL).
2. Xác nhận server đích: version qb-core, inventory mặc định hay ox_inventory, định nghĩa job/money/item thật.
3. Áp dụng bảng mapping; API không có tương đương → adapter nội bộ giữ chữ ký cũ, ghi rõ trong báo cáo.
4. fxmanifest: `es_extended` → `qb-core`, bỏ `@es_extended/imports.lua`, thêm dependency thật sự dùng.
5. Đổi mọi lời gọi/event ESX trong resource sang QBCore; event nội bộ giữ nguyên tên.
6. Đối chiếu mốc và chạy checklist; báo cáo phần chưa kiểm chứng được.
## Bảng mapping bắt buộc
| Khía cạnh | ESX (gốc) | QBCore (đích) | Lưu ý khác biệt dữ liệu |
|---|---|---|---|
| Player object | `ESX.GetPlayerFromId(src)` | `QBCore.Functions.GetPlayer(src)` | QBCore object: `.PlayerData` + `.Functions.*` |
| Lấy money | `xPlayer.getAccount('bank').money` | `Player.PlayerData.money.bank` | ESX account tuỳ chỉnh vs QBCore money types cố định |
| Cộng/trừ tiền | `addAccountMoney/removeAccountMoney` | `Player.Functions.AddMoney/RemoveMoney` | Kiểm tra money type tồn tại trên server đích |
| Job | `xPlayer.job.name`, `.job.grade`, `.job.grade_name` | `Player.PlayerData.job.name`, `.job.grade.level` | Grade ESX số vs grade QBCore là bảng có level |
| Inventory | `addInventoryItem(name,n)`, `getInventoryItem(name).count` | `Player.Functions.AddItem(name, amount, slot, info)` / ox_inventory nếu có | Slot + info khác model ESX; metadata dễ mất |
| Callback | `ESX.RegisterServerCallback` + `cb(x)` | `QBCore.Functions.CreateCallback` + `cb(x)` | Giữ `cb()`; chỉ đổi sang lib.callback khi đồng bộ hai phía |
| Notification | `ESX.ShowNotification` / `esx:showNotification` | `Player.Functions.Notify(msg, type)` hoặc event notify của server đích | Kiểm tra cơ chế notify bản đích đang dùng |
| Database | Bảng ESX qua oxmysql/mysql-async | Schema QBCore qua oxmysql | Map bảng/cột, báo rõ thay đổi có chủ đích |
| Usable item | `ESX.RegisterUsableItem(name, fn)` | `QBCore.Functions.CreateUseableItem(name, fn)` | Giữ tên item; đổi hàm đăng ký |
| Vehicle | `owned_vehicles` + `ESX.Game.SpawnVehicle` (API **phía client**) | `player_vehicles` + API vehicle/garage của server đích | Schema chủ sở hữu khác; không copy nguyên bảng |
## API (đích)
`QBCore.Functions.GetPlayer`, `Player.Functions.AddMoney/RemoveMoney/AddItem/RemoveItem/Notify`, `QBCore.Functions.CreateCallback/CreateUseableItem`.
## Ví dụ
```lua
-- ESX gốc:
ESX.RegisterServerCallback('shop:server:canBuy', function(src, cb, price)
    local xPlayer = ESX.GetPlayerFromId(src)
    local account = xPlayer.getAccount('money') -- tiền mặt trên ESX mặc định tên là 'money', không phải 'cash'
    cb(account ~= nil and account.money >= price)
end)

-- QBCore đích:
QBCore.Functions.CreateCallback('shop:server:canBuy', function(src, cb, price)
    local Player = QBCore.Functions.GetPlayer(src)
    cb(Player and Player.PlayerData.money.cash >= price)
end)
```
## Adapter khi không có tương đương
- Tiện ích ESX riêng (`ESX.Game.*`, `ESX.MakeS...`) không có bên QBCore: tự viết hàm nội bộ bằng native sẵn có, giữ chữ ký cũ để các chỗ gọi không phải đổi hàng loạt.
- Account ESX đặc thù không có money type QBCore tương ứng: hỏi người dùng map sang money type nào, ghi vào báo cáo — không tự chọn.
## Lỗi thường gặp
- So sánh `job.grade == 2` trên QBCore (grade là bảng) → luôn false, mất quyền âm thầm.
- Giữ `getAccount('money')` ESX trên QBCore (money type là `cash`/`bank`) → nil/error.
- Mất metadata item khi chuyển ESX → qb-inventory mặc định mà không báo.
- Đổi một phía callback sang lib.callback, phía kia vẫn QBCore → treo vĩnh viễn.
## Checklist
- [ ] Đã xác nhận version qb-core + inventory + job/money định nghĩa trên server đích
- [ ] Mọi hàng bảng mapping đã áp dụng hoặc có adapter ghi rõ
- [ ] Không còn `ESX.`/`es_extended` trong code đích (trừ comment)
- [ ] Event/export nội bộ khớp mốc ESX; thay đổi schema DB đã báo rõ
- [ ] Phần chưa kiểm chứng được nêu trong báo cáo
## Tham chiếu
[framework-detection](../framework-detection/SKILL.md) · [esx-to-qbx](../esx-to-qbx/SKILL.md) · [migrate-resource workflow](../../workflows/migrate-resource/SKILL.md) · [behavior-preservation](../../reverse-engineering/behavior-preservation/SKILL.md) · framework [qbcore](../../frameworks/qbcore/SKILL.md)
