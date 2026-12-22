---
name: esx-player-management
description: Lấy và dùng xPlayer trên ESX Legacy: GetPlayerFromId, accounts, job/grade, identifier, metadata. Đọc khi cần thông tin người chơi phía server ESX.
---
# ESX — Quản lý player (xPlayer)
## Mục đích
Lấy xPlayer phía server, đọc account/job/identifier/metadata đúng API của bản Legacy đang cài.
## Kích hoạt
Cần job/tiền/định danh của người chơi, hoặc xử lý khi player vào game trên ESX.
## Kiến thức & quy tắc
- Lấy shared object: `local ESX = exports['es_extended']:getSharedObject()` (bản cũ hơn có thể qua `'@es_extended/imports.lua'` — kiểm tra resource mẫu của server).
- Server: `ESX.GetPlayerFromId(source)` trả xPlayer hoặc `nil` — luôn kiểm tra trước khi dùng. `ESX.GetPlayers()` trả mảng source/id các player đang online (khác QBX/QBCore dùng bảng theo citizenid).
- xPlayer: `xPlayer.source`, `xPlayer.identifier` (định danh chính; `xPlayer.getIdentifier()` ở một số bản), `xPlayer.accounts` (mảng phần tử `{ name, label, money }`: `money` = tiền mặt, `bank`, `black_money`), `xPlayer.job` (`name`, `label`, `grade`, `grade_name`, `grade_label`), `xPlayer.getMoney()/getBank()/getAccount(name)`.
- Đọc account theo tên: `xPlayer.getAccount('bank')` trả phần tử account (hoặc nil nếu account không tồn tại trong bản cài) — luôn kiểm tra nil trước khi đọc `.money`.
- Job: `job.name` là khóa kỹ thuật để so sánh (`'police'`), `job.label`/`grade_label` chỉ hiển thị; `job.grade` là số bậc, `job.grade_name` là tên bậc. So sánh quyền theo `grade` số hoặc `name`, không theo label.
- Metadata: bản mới có `xPlayer.getMeta(key)` / `xPlayer.setMeta(key, value)` (và `setMetaData` ở một số biến thể) — ⚠️ kiểm tra tên method trong source es_extended bản cài, tên đã đổi giữa các nhánh Legacy.
- Ghi dữ liệu: `xPlayer.setJob(name, grade)`, `xPlayer.setAccountMoney(name, amount)`, `xPlayer.setMeta(...)` (xem money-and-jobs.md). Identifier phụ lấy bằng `xPlayer.getIdentifier()`/field tương ứng theo bản — không tự suy ra license từ identifier nếu bản cài không cung cấp.
- xPlayer có thể cache object sống theo session: sau relog phải lấy lại bằng `GetPlayerFromId`, không giữ reference cũ trong biến global qua nhiều phiên.
- Đổi job phía server phát event `esx:setJob` (server) cho các resource nghe; client nhận qua `esx:setJob`/`esx:playerLoaded` — kiểm tra tên trong es_extended bản cài trước khi nghe.
- Client: `ESX.GetPlayerData()` trả bản copy (gồm `job`, `accounts`/`money` tùy bản, `inventory`, ...). Chỉ hiển thị; logic phải đọc lại xPlayer phía server.
- `xPlayer.getAccount(name)` trả nil nếu account không tồn tại trong bản cài; luôn gán vào biến tạm rồi kiểm tra nil trước khi đọc `.money`.
- So sánh bậc job bằng số (`job.grade`) chịu được việc đổi tên hiển thị của bậc; so theo `grade_name` chỉ nên dùng khi bản cài bảo đảm tên bậc ổn định.
- Khác biệt: QBX dùng player object `PlayerData` (citizenid + `money{cash,bank}`) và `Functions.SetMetaData`; QBCore có cấu trúc tương tự QBX. ESX dùng xPlayer với `accounts` dạng mảng và tên method hoàn toàn khác.
## API
Server: `ESX.GetPlayerFromId(src)`, `ESX.GetPlayers()`, xPlayer `getMoney/getBank/getAccount/getJob/getIdentifier`, `setJob/setAccountMoney` (xem money-and-jobs.md). Client: `ESX.GetPlayerData()`.
## Ví dụ
```lua
-- server.lua: đọc xPlayer, kiểm tra job và accounts
local ESX = exports['es_extended']:getSharedObject()

local xPlayer = ESX.GetPlayerFromId(source)
if not xPlayer then return end

if xPlayer.job.name ~= 'police' then return end
local bankAccount = xPlayer.getAccount('bank')
local bank = bankAccount and bankAccount.money or 0
print(xPlayer.identifier, bank)
```
```lua
-- client.lua: chỉ đọc hiển thị từ bản copy
local ESX = exports['es_extended']:getSharedObject()
local pd = ESX.GetPlayerData()
if pd.job then print(pd.job.label) end
```
## Lỗi thường gặp
- Không kiểm tra `nil` sau `GetPlayerFromId` lúc player chưa load xong.
- Đọc tiền mặt bằng `getAccount('cash')` (ESX đặt tên account tiền mặt là `money`).
- Đọc `.money` trực tiếp trên kết quả `getAccount` có thể là nil với account không tồn tại.
- Dùng `setMetaData`/`setMeta` theo trí nhớ bản khác → lỗi method không tồn tại.
- Tin `ESX.GetPlayerData()` phía client để quyết định trừ tiền/item.
- Cache xPlayer reference qua relog thay vì lấy lại bằng `GetPlayerFromId`.
- So sánh quyền theo `job.label`/`grade_label` (text hiển thị) thay vì `name`/`grade`.
- Giữ xPlayer trong bảng theo `source` mà quên xóa khi `playerDropped` → rò rỉ bộ nhớ và dùng object của người đã thoát.
- Tra player bằng identifier do client gửi thay vì `source` phía server.
## Checklist
- [ ] Đã xác định nhánh Legacy + kiểm tra method xPlayer trong source es_extended bản cài
- [ ] Mọi `nil` đều được xử lý; quyết định logic dựa trên xPlayer phía server
- [ ] Không cache xPlayer qua relog
## Tham chiếu
[SKILL.md](SKILL.md) · [money-and-jobs.md](money-and-jobs.md) · [callbacks-and-events.md](callbacks-and-events.md) · https://docs.esx-framework.org/
