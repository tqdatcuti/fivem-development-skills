---
name: framework-detection
description: Nhận diện resource thuộc QBX, ESX hay QBCore từ fxmanifest và mẫu code, chấm điểm bằng chứng file:dòng. Dùng đầu mọi task FiveM trước khi sửa code.
---
# Framework Detection
## Mục đích
Xác định đúng framework đích/gốc bằng bằng chứng, không suy đoán theo cảm tính. Sai framework = sai toàn bộ API phía sau.
## Kích hoạt
Đầu mọi task đụng vào resource lạ, khi người dùng không nêu framework, hoặc khi code trộn dấu hiệu nhiều framework.
## Kiến thức & quy tắc
### Bảng dấu hiệu
| Dấu hiệu | QBX (qbx_core) | ESX (es_extended) | QBCore (qb-core) |
|---|---|---|---|
| Dependency trong fxmanifest | `qbx_core` | `es_extended` | `qb-core` |
| Khởi tạo | `exports.qbx_core:GetPlayer(src)` / `@qbx_core/...` | `ESX = exports['es_extended']:getSharedObject()` | `QBCore = exports['qb-core']:GetCoreObject()` |
| Lấy player | `exports.qbx_core:GetPlayer(source)` | `ESX.GetPlayerFromId(source)` | `QBCore.Functions.GetPlayer(source)` |
| Event đặc trưng | `qbx_core:server:onPlayerLoaded`, `qbx_core:client:onJobUpdate`, `QBCore:Server:OnPlayerLoaded` (compat) | `esx:playerLoaded`, `esx:setJob`, `esx:addAccountMoney` | `QBCore:Server:OnPlayerLoaded`, `QBCore:Client:OnJobUpdate` |
| Callback mặc định | `lib.callback` (ox_lib) | `ESX.RegisterServerCallback` | `QBCore.Functions.CreateCallback` |
|fxmanifest script @ | `@qbx_core/imports/player.lua` | `@es_extended/imports.lua` | `@qb-core/shared/...` (tuỳ bản) |
### Quy tắc chấm điểm
- Mỗi dấu hiệu khớp một framework: +điểm theo độ tin cậy (dependency/init code: cao; chuỗi event: trung bình; tên biến `QBCore`/`ESX` mơ hồ: thấp).
- Chạy script trước khi kết luận bằng tay: `python scripts/detect_framework.py <resource>` — script in JSON + text, exit code khác 0 khi xung đột mạnh.
- Xung đột mạnh (ví dụ dependency `qb-core` nhưng code toàn `ESX.`) → **dừng và hỏi người dùng**, có thể là bridge/compat layer đang bật.
- Bridge/compat: QBX có lớp tương thích `qb-core` một phần (vẫn load được nhiều resource QBCore), ESX có bản fork... Resource "chạy được" không đồng nghĩa "viết cho framework đó". Ưu tiên API native của framework được chấm cao nhất.
- Resource dùng cả hai (adapter nhiều framework): ghi rõ resource hỗ trợ đa framework, chọn nhánh theo framework server thực tế đang chạy — hỏi người dùng nếu không rõ đích.
- Không suy từ tên thư mục (`resources/qb-...`) hay tên resource — nhiều pack đổi tên.
## Quy trình
1. Chạy `scripts/detect_framework.py` trên resource (hoặc thư mục chứa nhiều resource). Đọc điểm + bằng chứng file:dòng.
2. Mở fxmanifest xác nhận dependency thật; mở 1–2 file init code đối chiếu.
3. Exit code 0 + một framework thắng rõ → kết luận, ghi bằng chứng vào báo cáo.
4. Xung đột mạnh/điểm hoà → liệt kê bằng chứng hai phía, hỏi người dùng chọn framework đích. Không tự chọn.
5. Ghi vào báo cáo cuối: framework, bằng chứng (file:dòng), điểm số, mức chắc chắn, phần chưa xác minh được.
## API
`exports.qbx_core`, `exports['es_extended']:getSharedObject()`, `exports['qb-core']:GetCoreObject()`, các event trong bảng trên.
## Ví dụ
```lua
-- QBX: dependency qbx_core + (thường) ox_lib
exports.qbx_core:GetPlayer(source)          -- điểm cao cho QBX
lib.callback.register('myres:server:buy', function(src) return true end)

-- ESX:
ESX = exports['es_extended']:getSharedObject()
local xPlayer = ESX.GetPlayerFromId(source) -- điểm cao cho ESX

-- QBCore:
QBCore = exports['qb-core']:GetCoreObject()
local Player = QBCore.Functions.GetPlayer(source) -- điểm cao cho QBCore
```
## Lỗi thường gặp
- Thấy `QBCore:Server:OnPlayerLoaded` trên server QBX (compat) mà kết luận QBCore → dùng sai API biên.
- Chỉ đọc fxmanifest, bỏ qua code thật (dependency thừa/không dùng).
- Thấy cả `lib.callback` lẫn `ESX.*Callback` là "mâu thuẫn" — thực ra resource đa framework hoặc dùng ox_lib cho phần riêng.
- Kết luận không kèm bằng chứng file:dòng — không kiểm chứng lại được.
## Checklist
- [ ] Đã chạy detect_framework.py và đọc bằng chứng file:dòng
- [ ] Framework kết luận kèm điểm số + mức chắc chắn
- [ ] Xung đột mạnh thì đã hỏi người dùng, không tự chọn
- [ ] Đã phân biệt "chạy qua bridge" vs "viết native cho framework này"
## Tham chiếu
[esx-to-qbx](../esx-to-qbx/SKILL.md) · [esx-to-qbcore](../esx-to-qbcore/SKILL.md) · [qbcore-to-qbx](../qbcore-to-qbx/SKILL.md) · [compatibility](../../development/compatibility/SKILL.md) · script `../../scripts/detect_framework.py`
