---
name: qbcore-player-management
description: Lấy và dùng player object QBCore: GetPlayer theo source, GetPlayerByCitizenId, GetPlayers/GetQBPlayers, PlayerData và metadata. Chỉ phía server mới có player object.
---
# QBCore — Quản lý player
## Mục đích
Lấy đúng player object QBCore theo source/citizenid, đọc PlayerData, ghi metadata đúng phía.
## Kích hoạt
Cần job/gang/tiền/định danh của người chơi, hoặc xử lý khi player load trên QBCore.
## Kiến thức & quy tắc
- Lấy lõi: `local QBCore = exports['qb-core']:GetCoreObject()` (mỗi resource tự lấy, không chia sẻ global giữa resource).
- Server: `QBCore.Functions.GetPlayer(source)` trả player object hoặc `nil`; `GetPlayerByCitizenId(cid)` tra theo citizenid; `GetPlayers()` trả mảng source đang online; `GetQBPlayers()` trả bảng các QBPlayer object (key theo source ở nhiều bản — kiểm tra cách duyệt trong source qb-core bản cài trước khi dùng).
- `player.PlayerData`: `citizenid`, `license`, `job` (`name`, `label`, `payment`, `onduty`, `grade` gồm `name`/`level`), `gang` (tương tự job), `money` (`cash`, `bank`, `crypto`... tùy cấu hình bản cài), `metadata` (vd `hunger`, `thirst`, `handcuffed`, `isdead`...), `charinfo` (`firstname`, `lastname`, `birthdate`, `nationality`, `gender`), `position`. Danh sách money type/metadata key mặc định khác nhau theo bản/config — kiểm tra config qb-core, không liệt kê cứng.
- Đọc job để hiển thị/so sánh: khóa kỹ thuật là `job.name`, bậc số là `job.grade.level`, `job.label`/`job.grade.name` để hiển thị; đừng so quyền theo label.
- `job.onduty` cho biết đang trong ca hay không (ảnh hưởng lương ở nhiều resource job) — cơ chế bật/tắt duty nằm trong handler job của bản cài; kiểm tra resource job đó trước khi dựa vào giá trị này.
- `position` trong PlayerData được cập nhật định kỳ phía server; không dùng nó làm bằng chứng vị trí chính xác tuyệt đối cho logic chống gian lận (đọc tọa độ ped server-side khi cần).
- Client: `QBCore.Functions.GetPlayerData()` trả bản copy — chỉ hiển thị. Quyết định tiền/item/job phải đọc lại player object phía server.
- Ghi metadata: `player.Functions.SetMetaData(key, value)` — một số bản còn gắn kèm lý do log; kiểm tra chữ ký trong source qb-core bản cài.
- Event player load: qb-core phát event khi vào game (dạng `QBCore:Server:PlayerLoaded` phía server / `QBCore:Client:OnPlayerLoaded` phía client ở các bản phổ biến) — ⚠️ kiểm tra tên chính xác trong qb-core bản cài, tên đã thay đổi giữa các bản.
- Khác biệt: QBX lấy bằng `exports.qbx_core:GetPlayer(source)` (không qua GetCoreObject); ESX dùng `ESX.GetPlayerFromId` trả xPlayer với accounts dạng mảng. Ba cách lấy object hoàn toàn khác nhau dù PlayerData của QBCore và QBX gần giống nhau.
## API
Server: `QBCore.Functions.GetPlayer(src)`, `GetPlayerByCitizenId(cid)`, `GetPlayers()`, `GetQBPlayers()`, `player.Functions.SetMetaData(k, v)`. Client: `QBCore.Functions.GetPlayerData()`.
## Ví dụ
```lua
-- server.lua: tra theo citizenid, kiểm tra job rồi ghi metadata
local QBCore = exports['qb-core']:GetCoreObject()

local player = QBCore.Functions.GetPlayerByCitizenId(cid)
if not player then return end -- nhân vật không online

if player.PlayerData.job.name ~= 'police' then return end
player.Functions.SetMetaData('myresFlag', true)
```
```lua
-- client.lua: chỉ đọc hiển thị
local QBCore = exports['qb-core']:GetCoreObject()
local pd = QBCore.Functions.GetPlayerData()
print(pd.job.label, pd.money.cash)
```
```lua
-- server.lua: duyệt mọi player đang online bằng GetPlayers (mảng source)
local QBCore = exports['qb-core']:GetCoreObject()
for _, src in ipairs(QBCore.Functions.GetPlayers()) do
    local p = QBCore.Functions.GetPlayer(src)
    if p and p.PlayerData.job.name == 'police' then
        print('On duty:', p.PlayerData.job.onduty)
    end
end
```
## Lỗi thường gặp
- Không kiểm tra `nil` sau `GetPlayer` → lỗi index khi player chưa load.
- Duyệt kết quả `GetQBPlayers()` theo giả định key là citizenid trong khi bản cài key theo source (hoặc ngược lại).
- Tin metadata/money từ `GetPlayerData()` phía client làm căn cứ logic.
- Nghe event player-loaded theo tên của bản khác mà bản cài không phát.
- So sánh quyền theo `job.label` thay vì `job.name`/`job.grade.level`.
- Dùng `PlayerData.position` làm bằng chứng vị trí tuyệt đối cho logic nhạy cảm.
## Checklist
- [ ] Mọi lần lấy player đều kiểm tra `nil`
- [ ] Cách lấy (source/citizenid/GetQBPlayers) đã đối chiếu source qb-core bản cài
- [ ] Quyết định tiền/job/item dựa trên player object phía server
## Tham chiếu
[SKILL.md](SKILL.md) · [money-and-jobs.md](money-and-jobs.md) · [callbacks-and-events.md](callbacks-and-events.md) · https://docs.qbcore.org/
