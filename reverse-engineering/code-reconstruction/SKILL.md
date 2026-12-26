---
name: code-reconstruction
description: Dựng lại cấu trúc module, entry point và config từ bytecode/decompile hoặc file Lua rời rạc. Dùng khi chỉ còn bản decompile, mất fxmanifest, hoặc file đơn khổng lồ cần tách module.
---
# Code Reconstruction
## Mục đích
Khôi phục **cấu trúc đọc được** (module, entry point, config/shared) từ bản decompile, không bịa hành vi mới.
## Kích hoạt
Có file `.lua` decompile từ bytecode, file minified một cục, thiếu `fxmanifest.lua`, hoặc một file chứa cả client+server trộn lẫn.
## Kiến thức & quy tắc
- Nguồn chân lý theo thứ tự: (1) bản decompile gốc, (2) `fxmanifest.lua` còn sót, (3) tên file/thư mục, (4) chuỗi trong code. Thiếu cả bốn thì ghi "không xác định", không tự chế entry point.
- Entry point = mọi nơi đăng ký handler: `RegisterNetEvent`, `AddEventHandler`, `lib.callback.register`, export định nghĩa, `CreateThread` cấp cao nhất. Liệt kê hết trước khi tách file.
- Thứ tự load quyết định biến toàn cục nào dùng được ở đâu: đọc `shared_scripts` → `client_scripts` → `server_scripts` trong fxmanifest. File chạy trước định nghĩa thì file sau mới gọi được.
- Phân loại mỗi khối theo dấu hiệu tĩnh, không chạy thử:
  - Server: dùng `source`, `GetPlayerPed`, `xPlayer`, `QBCore.Functions.GetPlayer`, MySQL, `TriggerClientEvent`.
  - Client: `PlayerPedId()`, `GetEntityCoords(PlayerPedId())`, NUI callback, `RegisterNUICallback`.
  - Shared: chỉ hằng số/config/item/job định nghĩa, hàm thuần không đụng native hai phía.
- Khi tách module: giữ nguyên tên event/export/string literal. Chỉ đổi tổ chức file, không đổi logic. Mọi hàm không chắc phía nào thì để nguyên trạng và ghi chú.
- Khôi phục config: gom bảng config rải rác thành một chỗ **nhưng giữ nguyên giá trị**; nếu hai giá trị mâu thuẫn (file này 500, file kia 1000) thì báo mâu thuẫn, không tự chọn.
## Quy trình
1. Thu thập toàn bộ file: độ dài, số dòng, dấu hiệu client/server/shared theo bảng trên.
2. Khôi phục (hoặc viết mới tối thiểu) `fxmanifest.lua`: entry script đúng thứ tự load đã suy ra, dependency đã thấy trong code.
3. Lập danh mục entry point: file:dòng — handler — event/callback/export — phía chạy.
4. Tách khối: mỗi file mới chỉ chứa một phía (client/server/shared), giữ nguyên mã gốc bên trong (sau deobfuscate nếu cần).
5. Gom config/shared: hằng số dùng chung vào `shared/` (hoặc vị trí tương đương), giữ nguyên giá trị, ghi rõ nguồn file:gốc.
6. Đánh dấu phần không khôi phục được: bytecode thiếu hàm, vòng lặp khó hiểu → comment `RECONSTRUCTION GAP:` + đoạn gốc, không viết thay bằng logic bịa.
7. Kiểm tra chéo: mọi event được Trigger đều có nơi Register (hoặc ngược lại thì ghi nhận), mọi export được gọi đều tồn tại định nghĩa hoặc là export của resource khác.
## API
`fxmanifest.lua` fields: `shared_scripts`, `client_scripts`, `server_scripts`, `dependencies` (giữ nguyên `lua54 'yes'` nếu bản gốc đã khai, nhưng không thêm mới — FiveM hiện luôn chạy Lua 5.4). Hàm nhận diện phía chạy: xem bảng trên.
## Ví dụ
```lua
-- fxmanifest khôi phục (tối thiểu, theo đúng thứ tự đã suy ra từ code gốc)
fx_version 'cerulean'
game 'gta5'
shared_scripts { 'shared/config.lua' }
client_scripts { 'client/main.lua' }
server_scripts { 'server/main.lua' }
dependencies { 'ox_lib' } -- chỉ khi code gốc thật sự gọi lib.*
```
```lua
-- shared/config.lua — gom từ bảng rải rác, giá trị giữ nguyên
Config = Config or {}
Config.Price = 500 -- nguồn: bản decompile file gốc dòng ~12; file khác không có giá trị khác
Config.Item = 'bread' -- nguồn: chuỗi literal trong server handler
```
## Lỗi thường gặp
- Đặt mọi file vào `client_scripts`/`server_scripts` sai phía → native không tồn tại lúc chạy.
- Tự viết lại logic "cho sạch" thay vì khôi phục — đổi behavior mà không ai biết.
- Mất thứ tự load: dùng biến config trước khi file shared được load.
- Bịa fxmanifest dependency (thêm ox_lib khi code không dùng) → resource phụ thuộc thừa.
- Xóa đoạn không hiểu được thay vì giữ lại kèm ghi chú.
## Checklist
- [ ] Danh mục entry point đầy đủ (file:dòng) trước khi tách file
- [ ] fxmanifest phản ánh đúng phía chạy + thứ tự load suy ra được
- [ ] Mọi hằng số/config giữ nguyên giá trị; mâu thuẫn đã báo, không tự chọn
- [ ] Phần gap được đánh dấu `RECONSTRUCTION GAP`, không bịa logic thay thế
- [ ] Event Trigger ↔ Register đối chiếu được; export gọi ↔ định nghĩa đối chiếu được
## Tham chiếu
[lua-deobfuscation](../lua-deobfuscation/SKILL.md) · [behavior-preservation](../behavior-preservation/SKILL.md) · [fxmanifest](../../core/fxmanifest/SKILL.md) · [resource-architecture](../../core/resource-architecture/SKILL.md)
