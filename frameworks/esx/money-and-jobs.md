---
name: esx-money-and-jobs
description: Tiền theo account (money/bank/black_money), society qua esx_society và jobs+grades trong DB trên ESX Legacy. Đọc khi đụng tới tiền, lương, tiền xã hội hoặc đổi job ESX.
---
# ESX — Tiền, Job & Society
## Mục đích
Thao tác tiền theo account, tiền society và job/grade đúng mô hình ESX (job nằm trong DB), không bê mẫu QBX/QBCore sang.
## Kích hoạt
Cộng/trừ tiền, trả lương, đổi job, hoặc đụng tới tiền công ty (`society`) trên ESX.
## Kiến thức & quy tắc
- Accounts của xPlayer: `money` (tiền mặt), `bank`, `black_money` (tùy bản còn account khác). Truy cập: `xPlayer.getAccount('bank').money`, `xPlayer.getMoney()`. Không có `xPlayer.getBank()` trong es_extended 1.16.3.
- Thêm/trừ: tiền mặt `xPlayer.addMoney(n)` / `xPlayer.removeMoney(n)`; account tùy ý `xPlayer.addAccountMoney(name, n)` / `removeAccountMoney(name, n)`; đặt thẳng `xPlayer.setAccountMoney(name, n)` / `setMoney(n)` (bản mới). ⚠️ Giá trị trả về (boolean thành công ở bản mới, không có ở bản cũ) khác nhau theo nhánh Legacy — kiểm tra source es_extended bản cài trước khi dựa vào nó; khi chưa chắc, tự kiểm tra số dư trước/trừ trước rồi mới cấp item.
- Validate `amount` nguyên dương phía server là bắt buộc (method ESX gốc không tự chặn số âm ở mọi bản).
- Account với tên lạ: phải được es_extended bản cài nhận diện (danh sách accounts trong config/source của bản đó — kiểm tra); `addAccountMoney` với tên không có trong danh sách có thể không có hiệu lực hoặc lỗi tùy bản.
- Society: tiền công ty không nằm trong accounts của player; thao tác qua **esx_society** (event/export như rút/nạp tiền xã hội — kiểm tra API trong resource esx_society bản cài, tên event khác nhau giữa các bản/cộng đồng). Quyền rút tiền gắn với job `boss` grade của society đó.
- Jobs + grades định nghĩa trong **database** (bảng `jobs` và `job_grades`), es_extended nạp lúc khởi động (`ESX.Jobs`). Sửa job = sửa DB + restart es_extended. `xPlayer.job` gồm `name`, `label`, `grade` (số), `grade_name`, `grade_label`; đổi job: `xPlayer.setJob(jobName, grade)`.
- Lương mặc định theo `job_grades.salary`; cơ chế lương/boss menu chi tiết nằm ở esx_society/esx_bossmenu của server — kiểm tra resource đó thay vì suy từ core.
- `black_money` về mặt kỹ thuật là một account như các account khác; việc tiền nào được coi là "bẩn" khi chuyển đổi (rửa tiền, phạt...) do resource nghiệp vụ của server quyết định, core không tự chặn.
- Tự kiểm tra số dư bằng `getAccount(name).money` trước khi trừ là mẫu di động qua mọi bản Legacy, kể cả khi chưa biết giá trị trả về của hàm trừ ở bản cài.
- Khác biệt: QBX/QBCore dùng `AddMoney('cash'|'bank', amount, reason)` với money type trong shared config và job định nghĩa ở shared; ESX dùng account (`money` là cash) và job trong DB. Đừng dịch nguyên văn `cash` sang ESX.
## API
Server: `xPlayer.addMoney/removeMoney/addAccountMoney/removeAccountMoney/setAccountMoney/setJob/getAccount`. Society: export/event của `esx_society` (kiểm tra bản cài).
## Ví dụ
```lua
-- server.lua: trừ tiền mặt trước khi cấp item; tự kiểm tra số dư thay vì tin giá trị trả về
local ESX = exports['es_extended']:getSharedObject()
local PRICE, ITEM = 250, 'bread'

RegisterNetEvent('myres:server:buyBread', function()
    local src = source
    local xPlayer = ESX.GetPlayerFromId(src)
    if not xPlayer then return end
    if not xPlayer.canCarryItem(ITEM, 1) then return end
    if xPlayer.getMoney() < PRICE then
        TriggerClientEvent('esx:showNotification', src, 'Không đủ tiền mặt', 'error')
        return
    end
    xPlayer.removeMoney(PRICE)
    xPlayer.addInventoryItem(ITEM, 1)
end)
```
```lua
-- client.lua: nhận job mới chỉ để cập nhật UI (event do es_extended phát)
local ESX = exports['es_extended']:getSharedObject()
AddEventHandler('esx:setJob', function(newJob) -- kiểm tra tên event trong bản cài
    print('Job mới:', newJob and newJob.label)
end)
local _ = ESX
```
## Lỗi thường gặp
- Gọi account `cash` thay vì `money` → account nil, lỗi index.
- Tin boolean trả về của `removeAccountMoney` trên bản legacy cũ không có giá trị đó (hoặc ngược lại: bỏ qua kiểm tra trên bản mới) → trừ hụt vẫn cấp item.
- Sửa job trong file code/Lua thay vì DB, hoặc sửa DB quên restart es_extended.
- Cộng/trừ thẳng tiền society bằng `addAccountMoney` vào player (sai mô hình, mất dấu vết kiểm toán).
- Dùng `addAccountMoney` với tên account chưa được khai báo trong es_extended bản cài.
- Tin rằng `black_money` tự bị core chặn chuyển đổi (core không xử lý nghiệp vụ đó).
- Cộng tiền vào account chưa được khai báo trong danh sách accounts của bản cài → không có hiệu lực lặng ở một số bản.
- Đổi job bằng `setJob` với grade không tồn tại trong DB → rơi về grade mặc định thấp nhất hoặc lỗi tùy bản.
## Checklist
- [ ] Đã kiểm tra method + giá trị trả về của xPlayer trong source es_extended bản cài
- [ ] Mọi thao tác tiền ở server, amount nguyên dương, trừ trước cấp sau
- [ ] Job mới đã có trong DB; society đi qua esx_society
## Tham chiếu
[SKILL.md](SKILL.md) · [player-management.md](player-management.md) · [inventory.md](inventory.md) · https://docs.esx-framework.org/
