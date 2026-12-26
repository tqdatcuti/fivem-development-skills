---
name: qbx-exports-and-api
description: Danh sách export/API tiện ích trên Qbox (qbx_core): GetPlayerData, notify qua ox_lib, spawn xe và nhiên liệu, lớp tương thích QBCore-legacy. Đọc khi cần export ngoài player/money/inventory.
---
# QBX — Exports & API
## Mục đích
Tra đúng export native của qbx_core/ox_lib cho các việc phụ trợ (thông báo, xe, fuel) và biết cách kiểm chứng danh sách export thật của bản cài.
## Kích hoạt
Cần notify người chơi, spawn/đỗ xe, fuel, hoặc thắc mắc một export `qb-core` cũ có dùng được trên QBX không.
## Kiến thức & quy tắc
- Nguồn sự thật cho export: tìm `exports('` trong source qbx_core bản đang cài trước khi dùng export ngoài nhóm đã nêu ở các file con.
- Export phía server chỉ gọi được từ server, export client chỉ từ client — gọi sai phía cho lỗi export không tồn tại khó hiểu; đối chiếu mảng export trong fxmanifest.
- Trước khi gọi export của một resource khác, kiểm tra resource đó đã `started` (`GetResourceState(name) == 'started'` phía server) — gọi export của resource chưa khởi động xong cho lỗi khó hiểu ở lúc boot.
- Client lấy PlayerData copy: `exports.qbx_core:GetPlayerData()` — chỉ để hiển thị/điều kiện UI, không làm căn cứ logic tiền/item.
- Notify native là **ox_lib**: client `lib.notify({ title = ..., description = ..., type = 'success'|'error'|'warning'|'info' })` (`'inform'` là tên cũ ở lớp wrapper QBCore/QBX, không phải type ox_lib hiện hành); server gửi xuống bằng `TriggerClientEvent('ox_lib:notify', src, data)` hoặc `exports.qbx_core:Notify(src, text, type)` — kiểm tra tên event notify trong ox_lib bản cài (tên này đã ổn định lâu nhưng vẫn thuộc ox_lib, không thuộc qbx_core). Ox_lib tự render notify của nó, không tự chuyển sang hệ notify framework.
- Xe: spawn/điều khiển xe trên QBX tùy resource vehicles/garage của server cài (thường là nhánh qbx_* hoặc qb-* đã port). ⚠️ Export dạng `exports.qbx_core:SpawnVehicle(...)` chỉ dùng nếu bản qbx_core cài thật sự export nó — kiểm tra trong fxmanifest/source của bản cài; chữ ký (source/model/coords/warp) thay đổi giữa các bản. Fuel tương tự: qua resource fuel thực cài (vd nhánh qbx của LegacyFuel/qb-fuel...) — kiểm tra export của resource fuel đó, không giả định qbx_core quản fuel.
- Gọi export tùy chọn theo kiểu phòng thủ: kiểm tra `GetResourceState` của resource sở hữu export trước, và chỉ gọi khi đã đối chiếu tên trong fxmanifest của resource đó — tránh sập resource lúc boot vì dependency chưa sẵn sàng.
- Lớp compat QBCore-legacy (`exports['qb-core']`, `QBCore.Functions.*`, event `QBCore:...`): qbx_core thường cung cấp để script QBCore cũ chạy tạm. Compat không được coi là API native: có thể thiếu hàm, đổi chữ ký, hoặc biến mất ở bản mới. Code mới trên QBX không dùng compat; chỉ giữ lại khi migrate dở một resource QBCore cũ và đã kiểm chứng từng hàm trong source qbx_core bản cài.
- Đọc `version` trong fxmanifest của qbx_core/ox_lib và ghi lại khi nâng cấp framework — nhiều lỗi "tự nhiên hỏng" sau upgrade thực chất là export đã đổi tên.
- Export gọi sai phía (server export gọi từ client và ngược lại) cho lỗi mơ hồ; khi gặp "export not found", bước đầu tiên là đối chiếu phía chạy với mảng export trong fxmanifest.
- Khác biệt: ESX thông báo bằng `ESX.ShowNotification`/`esx:showNotification` còn QBCore bằng `QBCore.Functions.Notify` và event `QBCore:Notify` — trên QBX native đó là mẫu compat, mẫu chuẩn là `lib.notify`/`ox_lib:notify`.
## API
`exports.qbx_core:GetPlayerData` (client), `lib.notify` / `ox_lib:notify` (ox_lib), export xe/fuel của resource tương ứng trong server (kiểm tra fxmanifest từng resource).
## Ví dụ
```lua
-- server.lua: notify xuống một người chơi bằng ox_lib
TriggerClientEvent('ox_lib:notify', source, {
    title = 'Garage',
    description = 'Đã đỗ xe thành công',
    type = 'success',
})
```
```lua
-- client.lua: notify trực tiếp + đọc PlayerData để hiển thị (không quyết định logic)
lib.notify({ title = 'Garage', description = 'Đã lấy xe', type = 'info' })

local pd = exports.qbx_core:GetPlayerData()
if pd then print(pd.metadata) end -- chưa load xong thì pd là nil: guard trước khi index
```
```lua
-- server.lua: gọi export của resource khác — kiểm tra started trước để boot không sập
if GetResourceState('qbx_core') == 'started' then
    local player = exports.qbx_core:GetPlayer(source) -- đã đối chiếu tên trong fxmanifest qbx_core
    print(player and player.PlayerData.citizenid)
end
```
## Lỗi thường gặp
- Gọi `exports.qbx_core:SpawnVehicle` theo trí nhớ một bản khác → export không tồn tại ở bản cài.
- Dùng `QBCore.Functions.Notify` trên QBX cho code mới rồi mất thông báo khi bản qbx_core bỏ compat.
- Giả định qbx_core quản lý fuel/xe garage mà không đọc dependency của server thực tế.
- Gọi export server từ client (hoặc ngược lại) và kết luận "export hỏng".
- Gọi export lúc boot trước khi resource sở hữu `started` → lỗi khởi động dây chuyền.
- Cập nhật qbx_core lên bản mới mà không rà lại các chỗ đang dùng compat QBCore → hàm compat bị bỏ/đổi chữ ký gây lỗi runtime.
- Viết lại tên export theo tài liệu trực tuyến của bản mới nhất trong khi server đang chạy bản cũ hơn.
## Checklist
- [ ] Đã đối chiếu export thật trong source (`exports('`) của qbx_core/ox_lib + resource xe/fuel bản cài (fxmanifest không chứa mảng export của chúng)
- [ ] Notify mới dùng ox_lib native, không dùng QBCore compat
- [ ] Export compat QBCore chỉ tồn tại trong code migrate dở và đã được kiểm chứng từng hàm
- [ ] Đã kiểm tra `GetResourceState` trước khi gọi export của resource khác (đặc biệt lúc boot)
## Tham chiếu
[SKILL.md](SKILL.md) · [player-management.md](player-management.md) · [callbacks-and-events.md](callbacks-and-events.md) · https://docs.qbox.re/ · https://overextended.dev/ox_lib (ox_lib docs)
