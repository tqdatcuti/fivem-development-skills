---
name: behavior-preservation
description: Nguyên tắc giữ nguyên hành vi khi refactor, deobfuscate, migrate — danh sách bất biến và quy trình grep kiểm chứng trước/sau. Dùng trong mọi task đụng vào code đang chạy.
---
# Behavior Preservation
## Mục đích
Đảm bảo thay đổi **chỉ** là những gì yêu cầu. Ngoài phạm vi đó, resource phải hoạt động y như trước.
## Kích hoạt
Mọi task refactor/deobfuscate/migrate/sửa file có sẵn. Đọc trước khi sửa bất kỳ dòng nào.
## Kiến thức & quy tắc
### Bất biến (không tự ý đổi)
1. Tên net event hai chiều (`RegisterNetEvent`, `TriggerServerEvent`, `TriggerClientEvent`, `TriggerEvent`).
2. Tên callback + hệ thống callback đang dùng (ox_lib/ESX/QBCore) và cách trả kết quả (`cb()` vs `return`).
3. Tên export: định nghĩa (`exports('x', ...)`) và mọi lời gọi `exports['res']:x(...)`.
4. Tên item, job, gang, account/grade, tên biến metadata đã lưu trong DB.
5. Giá trị config: giá, tiền thưởng, item nhận, thời gian chờ, keymap mặc định.
6. Schema DB: tên bảng/cột, kiểu dữ liệu, câu SQL và thứ tự tham số.
7. `exports` của framework và mọi hằng số gameplay (tốc độ, khoảng cách validate).
### Khi không chắc → giữ nguyên + ghi chú
- Thấy đoạn code "có vẻ thừa/sai" mà không chứng minh được là thừa → giữ nguyên, thêm comment `UNCHANGED: chưa rõ mục đích, giữ nguyên behavior`.
- Hai nguồn mâu thuẫn (config 500 vs code 1000) → không chọn thay; liệt kê cả hai, hỏi người dùng.
- Tên biến toàn cục không chắc có resource khác dùng → không đổi tên, chỉ thêm alias nếu cần và báo rõ.
- Thứ tự các thao tác có side-effect (trừ tiền → trao item → thông báo) là một phần của behavior: giữ đúng thứ tự trừ khi yêu cầu sửa.
## Quy trình kiểm chứng trước/sau
1. **Trước khi sửa**, chạy grep chụp mốc:
   - Event: `RegisterNetEvent|TriggerServerEvent|TriggerClientEvent|AddEventHandler`
   - Callback: `callback\.register|RegisterServerCallback|CreateCallback|TriggerCallback|TriggerServerCallback`
   - Export: `exports\(|exports\[|exports\.`
   - Item/job literal: các chuỗi truyền vào API tiền/item/job (ghi file:dòng).
   - SQL: `MySQL\.|exports\.oxmysql|prepare|query|insert|update`
   - Config: mọi số/chuỗi trong bảng `Config`.
2. Sửa trong phạm vi đã chốt (xem workflow tương ứng).
3. **Sau khi sửa**, chạy lại đúng các lệnh grep đó, diff hai danh sách. Mỗi mục lệch phải giải thích được bằng yêu cầu gốc; lệch không giải thích = lỗi, revert phần đó.
4. Báo cáo trong kết quả cuối: mục nào đã đối chiếu khớp, mục nào chưa đối chiếu được (thiếu quyền chạy game, thiếu DB...) — không được nói "đã test" khi chưa chạy.
## API
Công cụ chính là grep văn bản trên toàn resource (mọi file `.lua`, kể cả shared/client/server). Không có API runtime nào thay được việc đối chiếu tĩnh này.
## Ví dụ
```powershell
# Mốc trước/sau (PowerShell) — lưu hai file rồi so sánh.
# Bắt buộc đệ quy toàn cây: -Path *.lua chỉ quét thư mục gốc, bỏ sót client/ server/ shared/ (PASS giả).
Get-ChildItem -Recurse -Filter *.lua | Select-String -Pattern 'RegisterNetEvent|TriggerServerEvent|TriggerClientEvent|exports\(|exports\[|CreateCallback|RegisterServerCallback' |
  ForEach-Object { "$($_.Path):$($_.LineNumber) $($_.Line.Trim())" } | Sort-Object > before.txt
# ... sửa code ...
Get-ChildItem -Recurse -Filter *.lua | Select-String -Pattern 'RegisterNetEvent|TriggerServerEvent|TriggerClientEvent|exports\(|exports\[|CreateCallback|RegisterServerCallback' |
  ForEach-Object { "$($_.Path):$($_.LineNumber) $($_.Line.Trim())" } | Sort-Object > after.txt
Compare-Object (Get-Content before.txt) (Get-Content after.txt)  # lệch dòng nào là phải giải thích được
```
## Lỗi thường gặp
- Chỉ grep file vừa sửa, quên file shared/client khác gọi event đó.
- Đổi tên event "cho đẹp theo convention mới" — phá mọi resource khác đang nghe.
- Sửa luôn giá trị config "cho hợp lý" trong lúc refactor.
- Báo PASS dựa trên cảm tính thay vì diff mốc grep.
- Coi việc thêm/xoá `Wait` là vô hại — đổi nhịp, đổi thời điểm callback trả lời.
## Checklist
- [ ] Mốc grep trước/sau đã chụp cho cả 6 nhóm bất biến
- [ ] Diff mốc: mọi lệch đều có giải thích thuộc yêu cầu gốc
- [ ] Đoạn không chắc được giữ nguyên + comment `UNCHANGED:`
- [ ] Báo cáo nêu rõ phần chưa kiểm chứng được (chưa chạy game/DB)
## Tham chiếu
[code-refactoring](../code-refactoring/SKILL.md) · [lua-deobfuscation](../lua-deobfuscation/SKILL.md) · [code-reconstruction](../code-reconstruction/SKILL.md) · [migrate-resource workflow](../../workflows/migrate-resource/SKILL.md)
