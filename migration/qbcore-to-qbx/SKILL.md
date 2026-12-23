---
name: qbcore-to-qbx
description: Chuyển resource QBCore (qb-core) sang Qbox (qbx_core) — ưu tiên API QBX native và lib.callback, không dựa vào lớp tương thích qb-core một phần. Dùng khi migrate QBCore sang QBX.
---
# Migrate QBCore → QBX
## Mục đích
Đưa resource từ API QBCore sang **API QBX native**, giữ nguyên behavior gameplay. QBX giữ lớp tương thích `qb-core` một phần nhưng **không hoàn toàn** — dựa vào compat là nợ kỹ thuật, không phải đích đến.
## Kích hoạt
Resource gốc dùng `qb-core`/`QBCore.Functions.*`, đích là `qbx_core`. Đã đọc [framework-detection](../framework-detection/SKILL.md).
## Kiến thức & quy tắc
- Lớp compat: server QBX thường vẫn expose `qb-core` export/event (`QBCore:Server:OnPlayerLoaded`...) để resource QBCore cũ chạy tạm. Resource "chạy được" qua compat ≠ đã migrate xong. Mục tiêu: code đích gọi `exports.qbx_core` và (khi có ox_lib) `lib.callback`.
- Callback: đích QBX chuẩn là **ox_lib** — `lib.callback.register` (server, `return`) / `lib.callback.await` (client). Nếu server đích không có ox_lib thì mới giữ `QBCore.Functions.CreateCallback` qua compat và ghi rõ nợ này trong báo cáo.
- Player/money/job API phần lớn tương đồng hình dáng (`PlayerData`, `Functions.AddMoney`, money types `cash`/`bank`) vì QBX kế thừa mô hình QBCore — nhưng tên hàm lấy player khác: `exports.qbx_core:GetPlayer(src)` thay `QBCore.Functions.GetPlayer(src)`.
- Job grade: cả hai đều mô hình có `level`; vẫn phải kiểm tra định nghĩa job trên server đích, không copy điều kiện grade nguyên vẹn khi bản core khác nhau.
- Inventory: nhiều server QBX dùng ox_inventory thay qb-inventory — đổi lời gọi `AddItem` theo inventory server đích thật, slot/metadata khác model cũ là thay đổi dữ liệu phải báo.
- Database: schema QBX/qbx_core khác QBCore ở một số bảng/cột (vehicles, players...). Kiểm tra schema đích; giữ SQL QBCore nguyên vẹn chỉ khi đã xác nhận bảng tương ứng tồn tại.
- Event framework: `QBCore:Server:OnPlayerLoaded` phía QBX compat vẫn phát, nhưng code mới nên nghe `qbx_core:server:onPlayerLoaded` (và kiểm tra tên chính xác theo bản qbx_core trên server đích trong skill frameworks/qbx).
## Quy trình
1. Chụp mốc behavior-preservation bản QBCore (event/export/callback/item/job/config/SQL).
2. Xác nhận server đích: version qbx_core, có ox_lib/ox_inventory không, định nghĩa job/item/money thật, compat qb-core có bật không.
3. Áp dụng bảng mapping — ưu tiên cột "QB X native". Hạng mục giữ compat phải có lý do ghi trong báo cáo.
4. fxmanifest: `qb-core` → `qbx_core` (+ `ox_lib` nếu dùng lib.callback/notify), bỏ script `@qb-core/...` cũ.
5. Đối chiếu mốc: event/export nội bộ của resource khớp bản QBCore; khác biệt framework API liệt kê rõ.
6. Checklist validate; báo cáo phần chưa kiểm chứng (đặc biệt nếu còn giữ compat).
## Bảng mapping bắt buộc
| Khía cạnh | QBCore (gốc) | QBX (đích) | Lưu ý khác biệt dữ liệu |
|---|---|---|---|
| Player object | `QBCore.Functions.GetPlayer(src)` | `exports.qbx_core:GetPlayer(src)` | Object tương đồng `.PlayerData`/`.Functions` |
| Lấy money | `Player.PlayerData.money.cash` | `Player.PlayerData.money.cash` | Money types giữ nguyên hình dáng — vẫn kiểm tra tồn tại |
| Cộng/trừ tiền | `Player.Functions.AddMoney('cash', n)` | `Player.Functions.AddMoney('cash', n)` qua object QBX | Giữ nguyên nếu object lấy từ qbx_core |
| Job | `Player.PlayerData.job.name`, `.job.grade.level` | `Player.PlayerData.job.name`, `.job.grade.level` (kiểm tra bản đích) | Định nghĩa job đích quyết định level; không copy mù |
| Inventory | `Player.Functions.AddItem(name, amount, slot, info)` (qb-inventory) | `exports.ox_inventory:AddItem(src, name, amount, metadata)` nếu ox_inv; ngược lại giữ Functions.* | Slot/arg thứ 3–4 đổi ý nghĩa giữa hai inventory |
| Callback | `QBCore.Functions.CreateCallback` + `cb(x)` | `lib.callback.register` + `return x` (ưu tiên); compat mới giữ CreateCallback | Đổi cả hai phía cùng lúc; `cb()` → `return` |
| Notification | `Player.Functions.Notify(msg, type)` | `lib.notify({ title=..., description=msg, type=... })` nếu có ox_lib | Kiểu notify là tham số khác hình dáng |
| Database | Schema `players`/`player_vehicles` QBCore qua oxmysql | Schema qbx_core tương ứng (kiểm tra tồn tại) | Một số bảng/cột khác tên — map có chủ đích, báo rõ |
| Usable item | `QBCore.Functions.CreateUseableItem(name, fn)` | Đăng ký qua framework (`exports.qbx_core:CreateUseableItem`) hoặc `server.export` trong `items.lua` của ox_inventory | Giữ tên item; chọn API theo server đích |
| Vehicle | QBCore vehicle API + `player_vehicles` | qbx_core vehicle API + garage đích | Kiểm tra schema sở hữu xe phía đích |
## API (đích)
`exports.qbx_core:GetPlayer`, `Player.Functions.*` (từ object QBX), `lib.callback.*`, `lib.notify`, `exports.ox_inventory:*` khi có.
## Ví dụ
```lua
-- QBCore gốc:
QBCore.Functions.CreateCallback('shop:server:balance', function(src, cb)
    local Player = QBCore.Functions.GetPlayer(src)
    cb(Player.PlayerData.money.cash)
end)

-- QBX đích (ưu tiên native + ox_lib):
lib.callback.register('shop:server:balance', function(src)
    local Player = exports.qbx_core:GetPlayer(src)
    return Player and Player.PlayerData.money.cash or 0
end)
-- client: local cash = lib.callback.await('shop:server:balance', false)
```
## Adapter khi không có tương đương
- API QBCore bản đích không có (hàm tiện ích riêng từng fork): viết adapter nội bộ dựa trên QBX/ox sẵn có, giữ chữ ký gọi cũ trong resource, ghi rõ trong báo cáo.
- Chưa kịp chuyển callback sang lib.callback (server đích thiếu ox_lib): giữ compat `qb-core` tạm thời, **ghi nợ kỹ thuật trong báo cáo** kèm điều kiện chuyển tiếp (cài ox_lib), không trình bày như đã migrate xong.
## Lỗi thường gặp
- Thấy resource chạy trên QBX qua compat là xong — thực ra chưa đổi dòng API nào, nợ compat còn nguyên.
- Đổi callback một phía sang lib.callback, phía kia giữ `cb()` → treo.
- Copy điều kiện `job.grade.level` từ QBCore sang mà không kiểm tra định nghĩa job QBX → sai phân quyền.
- Giả định ox_inventory có trên server đích → `AddItem` sai chữ ký slot/metadata.
## Checklist
- [ ] Đã xác nhận version qbx_core + ox_lib/ox_inventory + compat trên server đích
- [ ] Code đích gọi `exports.qbx_core`; callback đã sang lib.callback (hoặc đã báo nợ compat)
- [ ] Không còn `QBCore.Functions.`/`qb-core` dependency (trừ mục nợ đã báo)
- [ ] Event/export nội bộ khớp mốc QBCore; khác biệt schema đã báo
- [ ] Phần chưa kiểm chứng nêu rõ
## Tham chiếu
[framework-detection](../framework-detection/SKILL.md) · [esx-to-qbx](../esx-to-qbx/SKILL.md) · [esx-to-qbcore](../esx-to-qbcore/SKILL.md) · [migrate-resource workflow](../../workflows/migrate-resource/SKILL.md) · framework [qbx](../../frameworks/qbx/SKILL.md)
