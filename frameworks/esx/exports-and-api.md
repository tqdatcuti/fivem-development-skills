---
name: esx-exports-and-api
description: Export/API tiện ích trên ESX Legacy ngoài callback: lấy shared object, notify ESX, xe/garage của hệ ESX, cảnh báo API đã bỏ theo version. Đọc khi cần notify, spawn/lấy xe hoặc tra export es_extended.
---
# ESX — Exports & API
## Mục đích
Dùng đúng export tiện ích của ESX (shared object, notify, xe thuộc hệ ESX) và tránh API đã bỏ/đổi giữa các bản Legacy.
## Kích hoạt
Cần thông báo người chơi, lấy/spawn xe, hoặc kiểm tra một export es_extended có tồn tại ở bản cài không.
## Kiến thức & quy tắc
- Lấy framework object: `local ESX = exports['es_extended']:getSharedObject()` — dùng cả client lẫn server ở bản hiện hành. Bản rất cũ dùng import file; kiểm tra resource mẫu của server trước khi chọn cách lấy.
- Danh sách export thật: đọc fxmanifest của es_extended bản cài (mảng `exports`/`server_exports`) + các hàm `ESX.*` định nghĩa trong source. ⚠️ Giữa các nhánh Legacy (1.8.5/1.9.x/1.10.x/`legacy`) export đã thay đổi: một số hàm mới (vd dạng await, meta helper) không có ở bản cũ, một số pattern cũ đã bị loại ở bản mới. Không chép API từ hướng dẫn bản khác mà không đối chiếu source bản cài.
- Cách tra API của bản cài trong source es_extended: tìm định nghĩa trong thư mục server/client của es_extended (thường gồm các file functions/classes định nghĩa `ESX.*` và method của xPlayer — kiểm tra cấu trúc thư mục thật của bản cài). Tìm tên hàm chính xác (`function ESX.<tên>` / `ESX.<tên> = function`) trước khi gọi.
- `ESX.ShowNotification` là API phía **client**; phía server không gọi trực tiếp được mà phải gửi event xuống client (xem API bên dưới). Chữ ký (message, type, length) và đơn vị của length khác nhau theo theme/bản cài — kiểm tra trong es_extended client của bản đó.
- Notify chuẩn ESX: client `ESX.ShowNotification(message, type, length)` (kiểm tra chữ ký trong es_extended client của bản cài); server gửi xuống bằng `TriggerClientEvent('esx:showNotification', src, message, type, length)` — tên event thuộc es_extended bản cài, kiểm tra khi dùng. Type thường gặp: `'success'`, `'error'`, `'inform'` (tùy theme/bản).
- Xe trên hệ ESX không nằm trong core: garage/vehicleshop là resource riêng của hệ (`esx_garage`, `esx_vehicleshop`, `esx_cardealer`... hoặc bản port tương ứng của server). Spawn/lấy xe/trả xe qua event/export của chính resource đó — kiểm tra fxmanifest + source của resource xe bản cài; không tồn tại một `ESX.SpawnVehicle` chuẩn dùng chung mọi bản. Fuel tương tự qua resource fuel của server (LegacyFuel...), kiểm tra export của resource đó.
- Lưu ý tiền xe/society: mua xe trừ tiền account của player hoặc society qua esx_society — đọc resource vehicleshop bản cài thay vì đoán API.
- Gọi export của resource khác lúc boot: kiểm tra `GetResourceState(name) == 'started'` trước khi gọi để tránh lỗi dây chuyền khi thứ tự khởi động chưa xong.
- Luôn lấy shared object bằng `exports['es_extended']:getSharedObject()` sau khi es_extended đã start (khai báo `dependency 'es_extended'` trong fxmanifest); gọi quá sớm cho lỗi export chưa sẵn sàng.
- Hàm `ESX.*` được es_extended đăng ký lúc khởi động; resource load trước es_extended mà gọi ngay ở top-level có thể gặp object rỗng — khai báo dependency để bảo đảm thứ tự khởi động.
- Bản fork cộng đồng có thể thêm export riêng ngoài tài liệu ESX chính thức; chỉ dùng khi đã thấy định nghĩa trong source của fork đó.
- Đọc trường `version` trong fxmanifest của es_extended và ghi rõ nhánh Legacy (1.9.x/1.10.x/legacy) vào ghi chú của resource đang sửa để không tra nhầm tài liệu của bản khác.
- Khi cần thông báo cho nhiều người cùng lúc phía server, lặp `TriggerClientEvent('esx:showNotification', ...)` theo từng source thay vì giả định core có hàm broadcast.
- Khác biệt: QBX notify bằng `lib.notify`/`ox_lib:notify` và lấy object bằng `exports.qbx_core`; QBCore notify bằng `QBCore.Functions.Notify` và lấy object bằng `GetCoreObject()`. Trên ESX cả hai mẫu đó đều không phải native.
## API
`exports['es_extended']:getSharedObject()`, `ESX.ShowNotification` (client), event `esx:showNotification` (server→client), export của resource xe/fuel tương ứng (kiểm tra bản cài).
## Ví dụ
```lua
-- server.lua: thông báo xuống client bằng event chuẩn ESX
TriggerClientEvent('esx:showNotification', source, 'Đã mua hàng thành công', 'success', 3000)
```
```lua
-- client.lua: notify trực tiếp phía client của chính mình
local ESX = exports['es_extended']:getSharedObject()
ESX.ShowNotification('Đã nhận lương', 'success', 3000)
```
```lua
-- server.lua: gọi export của resource khác — kiểm tra started trước (đặc biệt lúc boot)
if GetResourceState('es_extended') == 'started' then
    local ESX = exports['es_extended']:getSharedObject()
    print(ESX.GetPlayerFromId(source) ~= nil)
end
```
## Lỗi thường gặp
- Gọi export/hàm chỉ có ở bản Legacy khác (await/meta helper...) → lỗi nil lúc runtime giữa game.
- Giả định có `ESX.SpawnVehicle` dùng chung mà không kiểm tra resource xe của server.
- Gửi notify bằng event của QBCore (`QBCore:Notify`) trên server ESX → không hiển thị gì.
- Nhầm `length` notify là giây thay vì mili-giây (tùy bản theme) → thông báo tắt ngay.
- Gọi `ESX.ShowNotification` phía server (đó là API client) → lỗi hàm nil.
- Gọi export lúc boot khi resource sở hữu chưa `started`.
- Gọi `ESX.ShowNotification` từ server (đó là API client) → lỗi hàm nil nếu giữ nguyên mẫu client ở server.
- Gọi export của es_extended/resource khác ngay lúc boot khi resource đó chưa `started` → lỗi khởi động dây chuyền.
- Nâng cấp es_extended sang nhánh Legacy khác mà không rà lại các API theo version (await/meta/export) đang dùng.
## Checklist
- [ ] Đã đối chiếu export trong fxmanifest + source es_extended bản cài
- [ ] Notify đi bằng đường ESX (`ESX.ShowNotification` / `esx:showNotification`)
- [ ] Việc xe/fuel tra đúng resource xe/fuel thực cài của hệ ESX
- [ ] Đã kiểm tra `GetResourceState` trước khi gọi export của resource khác lúc boot
## Tham chiếu
[SKILL.md](SKILL.md) · [player-management.md](player-management.md) · [callbacks-and-events.md](callbacks-and-events.md) · https://docs.esx-framework.org/
