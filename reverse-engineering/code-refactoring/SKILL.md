---
name: code-refactoring
description: Refactor Lua FiveM an toàn — đổi tên, tách hàm, local hoá — mà giữ nguyên event, export, item, job và schema DB. Dùng khi code chạy đúng nhưng khó đọc/khó bảo trì.
---
# Code Refactoring
## Mục đích
Cải thiện cấu trúc/độ đọc được **không đổi hành vi quan sát được**. Mọi thay đổi có diff review được.
## Kích hoạt
Code hoạt động nhưng: tên biến vô nghĩa, hàm dài 200+ dòng, lặp logic tiền/item, biến toàn cục tràn lan, file một cục.
## Kiến thức & quy tắc
- Bất biến khi refactor: tên event/callback/export, tên item/job/gang, giá trị config, schema/câu SQL, thứ tự thông điệp gửi client, giá trị trả về của callback (`cb(...)`/`return`).
- Được đổi tự do: tên biến **local**, tên hàm local, thứ tự khai báo local, tách hàm con nội bộ, gom hằng số lặp thành local, thêm comment.
- Không được đổi: tên hàm toàn cục/`exports['x']` mà resource khác gọi, key của bảng config đã có file khác đọc, tên cột DB, chuỗi SQL.
- Tách function: tham số truyền vào phải là dữ liệu, không để hàm con tự đọc `source`/biến toàn cục ngầm → dễ sai ngữ cảnh khi tái sử dụng.
- local hoá: `local AddMoney = ...` chỉ khi API ổn định; hàm lấy từ framework object (`ESX`, `QBCore`, `exports.qbx_core`) lấy một lần ở đầu file thay vì gọi lặp trong vòng lặp thì được, nhưng phải lấy lại object khi resource framework restart (theo dõi `onResourceStart` của framework hoặc lấy lại trong handler) — funcref/object cache từ trước restart có thể trỏ vào state cũ (xem exports-and-dependencies).
- Mỗi đợt refactor chỉ một loại thay đổi (rename **hoặc** tách hàm **hoặc** local hoá). Trộn nhiều loại → diff không review nổi, không rollback gọn được.
- Sau mỗi đợt: grep đối chiếu danh sách bất biến trước/sau (xem behavior-preservation). Lệch một dòng là dừng, tìm nguyên nhân.
## Quy trình
1. Chụp "trước": danh sách event/export/callback/item/job + toàn bộ config + SQL. Lưu làm mốc đối chiếu.
2. Chọn một đợt nhỏ (một file, một loại thay đổi). Viết mục tiêu 1 dòng trước khi sửa.
3. Sửa trong phạm vi đã chốt. Không "tiện tay" sửa logic/backup event name.
4. Diff review toàn bộ thay đổi: từng dòng phải thuộc loại đã chốt; dòng nào ngoài phạm vi thì revert ngay.
5. Đối chiếu với mốc: grep lại danh sách bất biến, so từng mục. Báo cáo mục nào không đối chiếu được và vì sao.
6. Nếu phát hiện bug trong lúc refactor: **không sửa trong cùng đợt**. Tách thành việc riêng (fix-resource) để behavior thay đổi có chủ đích và kiểm chứng riêng.
## API
Không thêm API mới khi refactor. Chỉ dùng lại đúng API sẵn có trong code gốc.
## Ví dụ
```lua
-- Trước: tên vô nghĩa, gọi exports lặp trong handler
RegisterNetEvent('shop:server:buy', function(A0)
    local L1 = exports.qbx_core:GetPlayer(A0)
    L1.Functions.AddMoney('cash', -500)
end)

-- Sau (rename + local hoá, event/giá/API giữ nguyên):
local QBX = exports.qbx_core
RegisterNetEvent('shop:server:buy', function(src)
    local player = QBX:GetPlayer(src)
    player.Functions.AddMoney('cash', -500)
end)
```
```lua
-- Tách hàm thuần: giá tính riêng, handler chỉ còn validate + áp dụng
local function calcTotal(price, qty) return price * qty end
```
## Lỗi thường gặp
- Đổi tên biến toàn cục `Config` mà file khác đang đọc → nil lúc chạy.
- Tách hàm nhưng để hàm con tự lấy `source` → sai người chơi khi gọi từ thread khác.
- "Tối ưu" luôn cả `Wait(0)` trong vòng lặp khi chưa đo — đổi nhịp xử lý thành đổi behavior.
- Refactor + sửa bug + đổi config trong một đợt → không biết thay đổi nào gây lỗi.
- Đổi thứ tự `TriggerClientEvent` trước/sau khi trừ tiền — client thấy tiền chưa trừ.
## Checklist
- [ ] Mốc "trước" đã chụp (event/export/config/SQL)
- [ ] Mỗi đợt một loại thay đổi; diff chỉ chứa thay đổi đã chốt
- [ ] Grep bất biến trước–sau trùng khớp 100%
- [ ] Bug phát hiện được tách việc riêng, chưa sửa trá hình trong đợt này
## Tham chiếu
[behavior-preservation](../behavior-preservation/SKILL.md) · [lua-deobfuscation](../lua-deobfuscation/SKILL.md) · [refactor-resource workflow](../../workflows/refactor-resource/SKILL.md) · [lua-development](../../core/lua-development/SKILL.md)
