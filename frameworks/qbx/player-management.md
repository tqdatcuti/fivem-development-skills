---
name: qbx-player-management
description: Lấy player object và PlayerData trong Qbox (qbx_core): GetPlayer, GetPlayerByCitizenId, GetPlayerByUserId, metadata, charinfo. Chỉ phía server mới có player object.
---
# QBX — Quản lý player
## Mục đích
Lấy đúng player object theo source/citizenid, đọc PlayerData, ghi metadata đúng phía chạy.
## Kích hoạt
Cần job/gang/tiền/identifier của một người chơi, hoặc xử lý khi player load vào server.
## Kiến thức & quy tắc
- Server: `exports.qbx_core:GetPlayer(source)` trả player object hoặc `nil` (chưa load xong/chưa vào game) — luôn kiểm tra `nil` trước khi đọc tiếp.
- Tra theo định danh: `GetPlayerByCitizenId(cid)`, `GetPlayerByUserId(userId)`, `GetPlayerByPhone(number)`.
- `player.PlayerData` gồm: `citizenid`, `license`, `job` (`name`, `label`, `grade` gồm `name`/`level`, `payment`, `onduty`), `gang` (cấu trúc tương tự job), `money` (`cash`, `bank`, ...), `metadata`, `charinfo` (`firstname`, `lastname`, `birthdate`, `nationality`, `gender`, ...). Danh sách money type/metadata key tùy config bản cài — kiểm tra shared config, không liệt kê cứng.
- `job.grade.level` là số bậc dùng cho so sánh quyền/lương; `job.grade.name` là tên bậc; `job.label` chỉ để hiển thị. Đừng so chuỗi theo `label` (UI text có thể đổi).
- Client chỉ có bản copy: `exports.qbx_core:GetPlayerData()` trả `QBX.PlayerData` — giá trị này **chỉ đúng khi resource nạp module `@qbx_core/modules/playerdata.lua`** ở client_scripts (cách khuyến nghị hiện hành là dùng trực tiếp biến `QBX.PlayerData` sau khi import module, thay vì gọi export lặp lại). Chưa load nhân vật → trả `nil`: mọi ví dụ đọc `.charinfo`/`.money` đều phải guard nil trước. Bản copy có thể stale 1 nhịp; data tiền/item/job để quyết định logic phải lấy lại phía server.
- Ghi metadata: `exports.qbx_core:SetMetadata(source, key, value)` (dạng chuẩn hiện hành, nhận cả citizenid); đọc: `player.PlayerData.metadata[key]` hoặc `exports.qbx_core:GetMetadata(source, key)`. Dạng `player.Functions.SetMetaData(key, value)` là compat deprecated. Key tự đặt khác metadata hệ thống (`hunger`, `thirst`, ...): xem shared config qbx_core.
- Player object sống theo session: player logout/relog thì object cũ không còn hợp lệ — không cache object theo source ở biến global rồi dùng lại qua nhiều phiên; lấy lại bằng `GetPlayer(source)` trong từng handler.
- Sự kiện player loaded: qbx_core phát event khi load xong — tên event native dạng `qbx_core:...`; tên dạng `QBCore:Server:PlayerLoaded` là compat. Kiểm tra tên chính xác trong source qbx_core bản cài, không đoán.
- `GetPlayerData()` phía client cập nhật theo sự kiện đồng bộ của qbx_core; giá trị vừa thay đổi phía server có thể chưa phản ánh ngay ở client — UI nhạy cảm nên chờ tín hiệu cập nhật thay vì poll liên tục.
- Tra cứu theo citizenid/account dùng cho các luồng admin/tra cứu; tra cứu theo `source` dùng cho mọi handler net event (người gửi là `source`).
- Metadata do resource mình đặt nên đặt prefix rõ ràng (vd `myres_flag`) để tránh đụng metadata hệ thống của qbx_core (`hunger`, `thirst`, ...).
- Khác biệt: ESX dùng `ESX.GetPlayerFromId(src)` trả xPlayer với `getJob()`/`accounts`; QBCore gói vào `QBCore.Functions.GetPlayer(src)` — QBX native không có hai API đó (chỉ có qua lớp compat, khi chạy trên QBX).
## API
Server: `exports.qbx_core:GetPlayer(source)`, `GetPlayerByCitizenId(cid)`, `GetPlayerByUserId(userId)`, `player.Functions.SetMetaData(k, v)`.
Client: `exports.qbx_core:GetPlayerData()`.
## Ví dụ
```lua
-- server.lua: tra player theo citizenid rồi đọc job + ghi metadata
local player = exports.qbx_core:GetPlayerByCitizenId(cid)
if not player then return end -- chưa online

local pd = player.PlayerData
if pd.job.name ~= 'police' then return end

player.Functions.SetMetaData('myresFlag', true) -- key tự đặt, value bất kỳ JSON-safe
```
```lua
-- client.lua: chỉ đọc hiển thị, không quyết định logic bằng giá trị này
local pd = exports.qbx_core:GetPlayerData()
if not pd then return end -- chưa load xong / chưa nạp module playerdata
print(pd.charinfo and pd.charinfo.firstname, pd.money and pd.money.cash)
-- hiển thị job/gang từ bản copy:
print(pd.job.label, pd.gang and pd.gang.label)
```
## Lỗi thường gặp
- Không kiểm tra `nil` sau `GetPlayer` → lỗi index nil khi player chưa load.
- Đọc `metadata` phía client rồi gửi lại server như bằng chứng (client sửa được).
- Nhầm `license` với `citizenid` khi lưu DB: nhân vật dùng `citizenid`, tài khoản dùng license.
- Dùng tên export tra theo account id từ bản qbx_core khác mà bản cài không có.
- Cache player object theo source qua relog, dùng object của phiên cũ đã logout.
- So sánh quyền theo `job.label` (text hiển thị) thay vì `job.name`/`job.grade.level`.
- Đọc `PlayerData.money` phía client ngay sau khi server vừa trừ tiền rồi kết luận trừ thất bại (bản copy client có thể chậm một nhịp).
- Ghi metadata bằng value chứa function/userdata (không JSON-serialize được) → lỗi lưu trữ hoặc mất dữ liệu khi relog.
- Tra player bằng citizenid do client gửi lên thay vì lấy từ `source` phía server (client giả mạo được citizenid của người khác).
## Checklist
- [ ] Mọi lần lấy player đều kiểm tra `nil`
- [ ] Quyết định tiền/job/item chỉ dựa trên player object phía server
- [ ] Không cache player object qua các phiên relog
- [ ] Đã kiểm tra tên export + event loaded trong qbx_core bản cài
## Tham chiếu
[SKILL.md](SKILL.md) · [money-and-jobs.md](money-and-jobs.md) · [events-and-callbacks](../../core/events-and-callbacks/SKILL.md) · https://docs.qbox.re/
