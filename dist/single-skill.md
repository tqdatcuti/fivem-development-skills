---
name: fivem-development-skills
description: Phiên bản gộp 1 file của bộ FiveM Development Skills (QBX, ESX Legacy, QBCore). Được sinh bởi scripts/build_single_skill.py từ cấu trúc thư mục đầy đủ.
---
# FiveM Development Skills (single file)

## Mục lục

- [core/client-server-communication/SKILL.md](#core-client-server-communication-skill)
- [core/debugging/SKILL.md](#core-debugging-skill)
- [core/events-and-callbacks/SKILL.md](#core-events-and-callbacks-skill)
- [core/exports-and-dependencies/SKILL.md](#core-exports-and-dependencies-skill)
- [core/fivem-fundamentals/SKILL.md](#core-fivem-fundamentals-skill)
- [core/fxmanifest/SKILL.md](#core-fxmanifest-skill)
- [core/lua-development/SKILL.md](#core-lua-development-skill)
- [core/resource-architecture/SKILL.md](#core-resource-architecture-skill)
- [frameworks/esx/SKILL.md](#frameworks-esx-skill)
- [frameworks/esx/callbacks-and-events.md](#frameworks-esx-callbacks-and-events)
- [frameworks/esx/exports-and-api.md](#frameworks-esx-exports-and-api)
- [frameworks/esx/inventory.md](#frameworks-esx-inventory)
- [frameworks/esx/money-and-jobs.md](#frameworks-esx-money-and-jobs)
- [frameworks/esx/player-management.md](#frameworks-esx-player-management)
- [frameworks/qbcore/SKILL.md](#frameworks-qbcore-skill)
- [frameworks/qbcore/callbacks-and-events.md](#frameworks-qbcore-callbacks-and-events)
- [frameworks/qbcore/exports-and-api.md](#frameworks-qbcore-exports-and-api)
- [frameworks/qbcore/inventory.md](#frameworks-qbcore-inventory)
- [frameworks/qbcore/money-and-jobs.md](#frameworks-qbcore-money-and-jobs)
- [frameworks/qbcore/player-management.md](#frameworks-qbcore-player-management)
- [frameworks/qbx/SKILL.md](#frameworks-qbx-skill)
- [frameworks/qbx/callbacks-and-events.md](#frameworks-qbx-callbacks-and-events)
- [frameworks/qbx/exports-and-api.md](#frameworks-qbx-exports-and-api)
- [frameworks/qbx/inventory.md](#frameworks-qbx-inventory)
- [frameworks/qbx/money-and-jobs.md](#frameworks-qbx-money-and-jobs)
- [frameworks/qbx/player-management.md](#frameworks-qbx-player-management)
- [integrations/illenium-appearance/SKILL.md](#integrations-illenium-appearance-skill)
- [integrations/mysql-async/SKILL.md](#integrations-mysql-async-skill)
- [integrations/ox_inventory/SKILL.md](#integrations-ox-inventory-skill)
- [integrations/ox_lib/SKILL.md](#integrations-ox-lib-skill)
- [integrations/ox_target/SKILL.md](#integrations-ox-target-skill)
- [integrations/oxmysql/SKILL.md](#integrations-oxmysql-skill)
- [integrations/pma-voice/SKILL.md](#integrations-pma-voice-skill)
- [integrations/qb-inventory/SKILL.md](#integrations-qb-inventory-skill)
- [integrations/qb-target/SKILL.md](#integrations-qb-target-skill)
- [development/compatibility/SKILL.md](#development-compatibility-skill)
- [development/database-development/SKILL.md](#development-database-development-skill)
- [development/performance-optimization/SKILL.md](#development-performance-optimization-skill)
- [development/resource-development/SKILL.md](#development-resource-development-skill)
- [development/security-best-practices/SKILL.md](#development-security-best-practices-skill)
- [development/ui-nui-development/SKILL.md](#development-ui-nui-development-skill)
- [reverse-engineering/behavior-preservation/SKILL.md](#reverse-engineering-behavior-preservation-skill)
- [reverse-engineering/code-reconstruction/SKILL.md](#reverse-engineering-code-reconstruction-skill)
- [reverse-engineering/code-refactoring/SKILL.md](#reverse-engineering-code-refactoring-skill)
- [reverse-engineering/lua-deobfuscation/SKILL.md](#reverse-engineering-lua-deobfuscation-skill)
- [migration/esx-to-qbcore/SKILL.md](#migration-esx-to-qbcore-skill)
- [migration/esx-to-qbx/SKILL.md](#migration-esx-to-qbx-skill)
- [migration/framework-detection/SKILL.md](#migration-framework-detection-skill)
- [migration/qbcore-to-esx/SKILL.md](#migration-qbcore-to-esx-skill)
- [migration/qbcore-to-qbx/SKILL.md](#migration-qbcore-to-qbx-skill)
- [workflows/analyze-resource/SKILL.md](#workflows-analyze-resource-skill)
- [workflows/create-resource/SKILL.md](#workflows-create-resource-skill)
- [workflows/fix-resource/SKILL.md](#workflows-fix-resource-skill)
- [workflows/migrate-resource/SKILL.md](#workflows-migrate-resource-skill)
- [workflows/refactor-resource/SKILL.md](#workflows-refactor-resource-skill)
- [references/api-reference.md](#references-api-reference)
- [references/common-errors.md](#references-common-errors)
- [references/compatibility-matrix.md](#references-compatibility-matrix)
- [references/official-documentation.md](#references-official-documentation)

---

<a id="skill"></a>

# FiveM Development Skills (router)

## Mục đích
Điểm vào duy nhất. File này quyết định **đọc gì tiếp**, không chứa kiến thức chi tiết. Chỉ đọc module cần cho task.

## Kích hoạt
Mọi task liên quan resource FiveM.

## Tự kiểm tra cập nhật (1 lần đầu phiên, trước yêu cầu chính)
1. Xác định thư mục chứa bộ skill này (thư mục chứa `SKILL.md` này; fallback: `.opencode/skills/fivem-development-skills`, rồi `%USERPROFILE%\.config\opencode\skills\fivem-development-skills`). Không tìm thấy, không có `.git`, hoặc `@{upstream}` không tồn tại → bỏ qua âm thầm, làm việc chính tiếp.
2. Chạy:
   ```powershell
   git -C "<ĐƯỜNG_DẪN_SKILL>" fetch --quiet
   git -C "<ĐƯỜNG_DẪN_SKILL>" rev-list --left-right --count HEAD...@{upstream}
   git -C "<ĐƯỜNG_DẪN_SKILL>" status --porcelain -uno
   ```
   `fetch` lỗi/offline → bỏ qua âm thầm, làm việc chính tiếp.
3. Đọc kết quả "ahead behind" từ `rev-list`:
   - `behind = 0` → bỏ qua âm thầm.
   - `behind > 0`, `ahead = 0`, `status` rỗng → báo ngắn cho người dùng rằng bộ skill đã có bản mới, hỏi có muốn chạy `git -C "<ĐƯỜNG_DẪN_SKILL>" pull --ff-only` không. Chỉ pull khi người dùng đồng ý; pull xong nhắc mở lại phiên/nạp lại `SKILL.md` (bản đã nạp trong context vẫn là bản cũ). Nếu thư mục skill có `scripts/validate.py`, có thể chạy `python scripts/validate.py .` để kiểm tra sau pull.
   - `behind > 0` nhưng `status` không rỗng (đang sửa local) → báo không tự pull, liệt kê file đã sửa, chờ người dùng commit/stash thủ công. Không ghi đè.
   - `ahead > 0` và `behind > 0` (diverged) → báo phân kỳ, không pull.

## 7 luật bất biến
1. **Nhận diện framework trước khi sửa** (`migration/framework-detection/SKILL.md`). Không chắc thì hỏi.
2. **Không bịa API.** Chỉ dùng API có trong bộ skill này hoặc đã thấy trong source đang cài trên server. Source trên máy người dùng thắng tài liệu này.
3. **Kiểm tra phiên bản** (`version` trong fxmanifest của dependency) trước khi dùng API mới.
4. **Server là nguồn chân lý** cho tiền, item, job, quyền, giá, phần thưởng.
5. **Giữ nguyên behavior** ngoài phạm vi yêu cầu: tên event, export, callback, item, job, bảng DB, config.
6. **Không giả định** server có ox_lib / ox_inventory / target. Đọc dependency.
7. **Nói rõ cái chưa kiểm chứng.** Chưa chạy trong game thì không được báo là đã test.

## Quy trình
Analyze → Plan → Develop → Validate → Report. Chọn workflow:

| Yêu cầu | Đọc |
|---|---|
| Phân tích resource lạ | `workflows/analyze-resource/SKILL.md` |
| Tạo mới | `workflows/create-resource/SKILL.md` |
| Sửa lỗi | `workflows/fix-resource/SKILL.md` + `core/debugging/SKILL.md` |
| Refactor / deobfuscate | `workflows/refactor-resource/SKILL.md` + `reverse-engineering/` |
| Đổi framework | `workflows/migrate-resource/SKILL.md` + `migration/` |

## Bản đồ module
- `core/`: fivem-fundamentals, lua-development, resource-architecture, fxmanifest, client-server-communication, events-and-callbacks, exports-and-dependencies, debugging
- `frameworks/{qbx,esx,qbcore}/`: SKILL.md rồi file con theo chủ đề
- `integrations/`: ox_lib, ox_inventory, qb-inventory, oxmysql, mysql-async, ox_target, qb-target, illenium-appearance, pma-voice
- `development/`: resource-development, ui-nui-development, database-development, performance-optimization, security-best-practices, compatibility
- `references/`: official-documentation (nguồn + phiên bản), api-reference, common-errors, compatibility-matrix
- `scripts/`: `detect_framework.py`, `validate.py`, `build_single_skill.py`
- `tests/`: 14 kịch bản đánh giá Agent

## Validation trước khi trả lời
- [ ] Đã xác định framework và có bằng chứng (file:dòng)
- [ ] Mọi API đã gọi đều có trong skill hoặc source dự án
- [ ] Mọi `RegisterNetEvent` phía server đã validate (`development/security-best-practices`)
- [ ] `python scripts/detect_framework.py <resource>` không báo mâu thuẫn
- [ ] Báo cáo theo mẫu ở workflow

## Tham chiếu
`references/official-documentation.md`


---

<a id="core-client-server-communication-skill"></a>

<!-- src: core/client-server-communication/SKILL.md -->

# Client–Server Communication
## Mục đích
Chọn đúng kênh và không tin client.
## Kích hoạt
Thiết kế tính năng cần cả hai phía.
## Kiến thức & quy tắc
| Nhu cầu | Dùng |
|---|---|
| Báo một việc, không cần trả lời | net event |
| Cần kết quả | callback |
| Trạng thái nhiều người cùng đọc | statebag / GlobalState |
| Cùng phía, khác resource | export hoặc local event |

- Client gửi **ý định** (`buy`, itemId), server tự tính giá, khoảng cách, job, số dư.
- Không broadcast `-1` khi chỉ một người cần. Payload lớn dùng `TriggerLatentClientEvent`.
- Không gửi theo frame.
## API
`TriggerServerEvent`, `TriggerClientEvent`, `RegisterNetEvent`, `lib.callback`.
## Ví dụ
```lua
-- server: client chỉ gửi mã hàng
local Shop = {
    coords = vec3(25.7, -1347.3, 29.5),
    prices = { water = 10, bread = 15 },
}

---@return boolean
local function canBuy(src, itemName)
    if type(itemName) ~= 'string' or not Shop.prices[itemName] then return false end
    local ped = GetPlayerPed(src)
    return ped ~= 0 and #(GetEntityCoords(ped) - Shop.coords) <= 3.0
end
```
## Lỗi thường gặp
`TriggerServerEvent('pay', 5000)` — client tự chọn số tiền.
## Checklist
- [ ] Không có tham số giá/phần thưởng từ client  - [ ] Đúng kênh  - [ ] Target tối thiểu
## Tham chiếu
[events-and-callbacks](#core-events-and-callbacks-skill) · [security](#development-security-best-practices-skill)


---

<a id="core-debugging-skill"></a>

<!-- src: core/debugging/SKILL.md -->

# Debugging
## Mục đích
Tìm nguyên nhân gốc trước khi sửa.
## Kích hoạt
Lỗi console, hành vi sai, resource im lặng.
## Kiến thức & quy tắc
1. Lấy nguyên văn lỗi: server console **và** client F8.
2. Xác định phía và `@resource/file:line`.
3. Lần ngược: ai tạo giá trị nil? Thiếu import, sai framework, player chưa load, restart resource?
4. Sửa nguyên nhân; không bọc `if x then` để giấu lỗi.
5. Lệnh: `refresh`, `ensure name`, `resmon 1` (F8), `profiler record 500` → `profiler view`, `neteventlog` khi nghi spam (nếu build hỗ trợ).

| Triệu chứng | Kiểm tra |
|---|---|
| `attempt to index a nil value (global 'ESX'/'QBCore')` | chưa lấy object/import |
| `No such export` | resource chưa start, sai tên, sai phía |
| `event X was not safe for net` | thiếu `RegisterNetEvent` phía nhận |
| Callback không bao giờ trả | tên lệch, sai hệ callback; ESX/QBCore: quên `cb()` một nhánh; ox_lib: `await` throw khi timeout/chưa đăng ký (kiểm tra `ox:callbackTimeout`) — thiếu `return` chỉ trả nil/false chứ không treo ox_lib |
| Chỉ lỗi sau khi restart | chỉ init trong `OnPlayerLoaded`, thiếu nhánh đã đăng nhập |
## API
`print`, `lib.print.debug`, `json.encode`, `Citizen.Trace`.
## Ví dụ
```lua
local DEBUG = GetConvarInt('myres_debug', 0) == 1
local function dbg(fmt, ...)
    if DEBUG then print(('[%s] ' .. fmt):format(GetCurrentResourceName(), ...)) end
end
```
## Lỗi thường gặp
Đoán sửa khi chưa có log; để `print` trong vòng lặp.
## Checklist
- [ ] Tái hiện được  - [ ] Giải thích được nguyên nhân  - [ ] Test cả restart resource khi đang online
## Tham chiếu
[common-errors](#references-common-errors)


---

<a id="core-events-and-callbacks-skill"></a>

<!-- src: core/events-and-callbacks/SKILL.md -->

# Events & Callbacks
## Mục đích
Đăng ký đúng, không trùng, không treo.
## Kích hoạt
Có `RegisterNetEvent`, `TriggerServerEvent`, callback.
## Kiến thức & quy tắc
- `RegisterNetEvent` = gọi được từ mạng. Event chỉ nội bộ dùng `AddEventHandler` (không net-register).
- Server đọc người gửi từ `source`, **không** nhận id từ tham số.
- Tên: `resource:side:action`. Giữ nguyên tên có sẵn.
- Callback: một phía đăng ký đúng một lần; mọi nhánh phải trả lời; phía chờ phải xử lý `nil`/`false`. Lưu ý cơ chế failure khác nhau theo hệ: ESX/QBCore quên gọi `cb()` ở một nhánh là client treo thật; ox_lib bọc handler bằng `pcall` nên thiếu `return` chỉ trả `nil`, handler lỗi trả `false` — treo/throw chỉ xảy ra khi callback chưa đăng ký hoặc quá timeout (`ox:callbackTimeout`), lúc đó `await` ném lỗi nên phía gọi phải `pcall`.
- Không trộn: callback đăng ký bằng hệ nào thì gọi bằng hệ đó.

| Hệ | Đăng ký (server) | Gọi (client) | Handler |
|---|---|---|---|
| ox_lib (QBX) | `lib.callback.register(n, f)` | `lib.callback.await(n, false, ...)` | `f(source, ...)` → **return** |
| ESX | `ESX.RegisterServerCallback(n, f)` | `ESX.TriggerServerCallback(n, cb, ...)` / `ESX.AwaitServerCallback(n, ...)` | `f(source, cb, ...)` → **cb()** |
| QBCore | `QBCore.Functions.CreateCallback(n, f)` | `QBCore.Functions.TriggerCallback(n, cb, ...)` | `f(source, cb, ...)` → **cb()** |

Chiều ngược (server hỏi client): kết quả đến từ client nên vẫn **không đáng tin**.
## API
`lib.callback`, `ESX.*Callback`, `QBCore.Functions.*Callback`, `TriggerEvent`, `CancelEvent`.
## Ví dụ
```lua
-- server: rate limit theo người chơi
local last = {}
local function throttled(src, ms)
    local now = GetGameTimer()
    if last[src] and now - last[src] < ms then return true end
    last[src] = now
    return false
end

RegisterNetEvent('myres:server:collect', function()
    local src = source
    if throttled(src, 1500) then return end
    -- validate trạng thái/khoảng cách rồi mới thưởng
end)

AddEventHandler('playerDropped', function() last[source] = nil end)
```
## Lỗi thường gặp
- `lib.callback.register` nhưng viết `cb(x)` thay vì `return x`.
- `lib.callback.await(name, arg)` — đối số thứ 2 phía client là **delay** (`false`), không phải tham số.
- Server gọi `lib.callback.await(name, src, ...)`: đối số 2 là server id.
- QBCore: callback phía client được lưu theo **tên**, gọi song song cùng tên sẽ đè nhau.
## Checklist
- [ ] Cùng hệ hai phía  - [ ] Mọi nhánh trả lời  - [ ] Không đăng ký trùng  - [ ] Rate limit event có thưởng
## Tham chiếu
[ox_lib](#integrations-ox-lib-skill) · framework `callbacks-and-events.md`


---

<a id="core-exports-and-dependencies-skill"></a>

<!-- src: core/exports-and-dependencies/SKILL.md -->

# Exports & Dependencies
## Mục đích
Gọi chéo resource an toàn.
## Kích hoạt
`exports`, `dependency`, resource tùy chọn.
## Kiến thức & quy tắc
- Cú pháp: `exports.resource:Name(args)` hoặc `exports['qb-core']:Name(args)`. Dấu `:` bắt buộc.
- Gọi export của resource chưa start → lỗi. Phụ thuộc cứng: khai báo `dependencies`. Tùy chọn: `GetResourceState(n) == 'started'`.
- Object lấy qua export bị copy/funcref; dữ liệu có thể cũ sau khi resource kia restart.
- Export server nhạy cảm: kiểm `GetInvokingResource()` nếu cần giới hạn.
- `provide` khiến một resource đóng giả tên khác (QBX → `qb-core`).
## API
`exports('Name', fn)`, `GetInvokingResource`, `GetResourceMetadata`.
## Ví dụ
```lua
local function optionalNotify(src, message)
    if GetResourceState('ox_lib') == 'started' then
        TriggerClientEvent('ox_lib:notify', src, { description = message })
    else
        TriggerClientEvent('chat:addMessage', src, { args = { message } })
    end
end

exports('IsBusy', function(src)
    return Player(src).state.busy == true
end)

local oxVersion = GetResourceMetadata('ox_lib', 'version', 0)
```
## Lỗi thường gặp
`exports.qb-core` (cú pháp sai: là phép trừ); dùng `.` thay `:`.
## Checklist
- [ ] Dependency khai báo  - [ ] Resource tùy chọn có kiểm tra  - [ ] Không đổi chữ ký export cũ
## Tham chiếu
[fxmanifest](#core-fxmanifest-skill)


---

<a id="core-fivem-fundamentals-skill"></a>

<!-- src: core/fivem-fundamentals/SKILL.md -->

# FiveM Fundamentals
## Mục đích
Tránh lỗi do hiểu sai mô hình runtime: nhiều máy client, một server, mỗi resource một Lua state.
## Kích hoạt
Code dùng native, entity, thread, statebag, lifecycle.
## Kiến thức & quy tắc
- Mỗi resource có state riêng: biến global **không** chia sẻ giữa resource; dùng export/event.
- Native có phía chạy: client, server hoặc shared. Tra https://docs.fivem.net/natives/ trước khi dùng ở server.
- **Server ID ≠ player index.** `GetPlayerPed(src)` (server) nhận server ID; client dùng `GetPlayerFromServerId(id)` rồi `GetPlayerPed(idx)`.
- **Entity handle là cục bộ** từng máy. Truyền qua mạng bằng net ID: `NetworkGetNetworkIdFromEntity` / `NetworkGetEntityFromNetworkId`; kiểm tra `NetworkDoesEntityExistWithNetworkId` ở client vì entity có thể ngoài tầm stream.
- Model phải `RequestModel` + chờ `HasModelLoaded` + `SetModelAsNoLongerNeeded` (hoặc `lib.requestModel`).
- Statebag: `Entity(e).state`, `Player(src).state`, `GlobalState`. Giá trị replicated có thể bị **client chủ sở hữu ghi**, không dùng làm bằng chứng quyền hạn nếu chưa chặn/validate.
- Lifecycle: `onResourceStart`, `onResourceStop` (dọn prop, blip, zone, NUI focus), `playerDropped` (server, dọn state theo `source`).
- Kết nối vào server: `playerConnecting` (server) là điểm chặn/chấp nhận kết nối — dùng `deferrals.present()`/`update(msg)` khi cần kiểm tra lâu (whitelist, queue, DB) rồi `deferrals.done(reason?)` để cho vào hoặc từ chối kèm lý do hiển thị cho client. Đừng chặn bằng sleep dài trong handler mà không deferral.
- Routing bucket (instance): `SetPlayerRoutingBucket(playerId, bucket)` + `SetEntityRoutingBucket(entity, bucket)` tách lobby/phòng/mission thành các thế giới vắng nhau; nghe thay đổi bằng `onPlayerBucketChange`/`onEntityBucketChange`. Bucket mặc định là một không gian chung toàn server.
- OneSync & ownership: entity có một owner chịu trách nhiệm đồng bộ (thường client tạo ra entity; server sở hữu entity tạo phía server). Chỉ thao tác trực tiếp entity của mình; muốn điều khiển entity người khác phải xin quyền (`NetworkHasControlOfEntity` kiểm tra, `RequestControlOfEntity` xin — bất đồng bộ, phải chờ) hoặc làm qua owner. Entity ngoài tầm stream/culling ở client thì handle không tồn tại dù net ID đúng.
- Định danh & quyền: khoá DB theo identifier bền vững lấy bằng `GetPlayerIdentifiers(src)` / `GetPlayerIdentifierByType(src, 'license')` (license/discord/fivem...), không khoá theo server id hay tên hiển thị. Quyền admin dùng ACE: `IsPlayerAceAllowed(source, 'command.xxx')` / `IsPlayerAceAllowed(source, 'group.admin')` — khai trong server.cfg (`add_ace`), không tự chế hệ quyền riêng khi ACE đã đủ.
- Server id (`source`) là **tạm thời theo phiên kết nối**: đổi mỗi lần vào lại, không dùng làm khoá DB, không cache qua `playerDropped`. Dọn mọi bảng-rate-limit/state theo source trong `playerDropped`.
## API
`CreateThread`, `Wait`, `SetTimeout`, `AddStateBagChangeHandler`, `GetCurrentResourceName`, `GetResourceState`, `cache` (ox_lib), `NetworkHasControlOfEntity`, `RequestControlOfEntity`, `SetPlayerRoutingBucket`, `GetPlayerIdentifiers`, `GetPlayerIdentifierByType`, `IsPlayerAceAllowed`.
## Ví dụ
```lua
-- client: dọn entity khi resource dừng
local spawned = {}

local function spawnProp(model, coords)
    local hash = joaat(model)
    if not IsModelInCdimage(hash) then return end
    RequestModel(hash)
    local deadline = GetGameTimer() + 5000
    while not HasModelLoaded(hash) do
        if GetGameTimer() > deadline then
            SetModelAsNoLongerNeeded(hash) -- nhả request ngay cả khi timeout, tránh rò model request
            return
        end
        Wait(0) -- chờ load ngắn, có timeout
    end
    local obj = CreateObject(hash, coords.x, coords.y, coords.z, false, false, false)
    SetModelAsNoLongerNeeded(hash)
    spawned[#spawned + 1] = obj
    return obj
end

AddEventHandler('onResourceStop', function(res)
    if res ~= GetCurrentResourceName() then return end
    for i = 1, #spawned do
        if DoesEntityExist(spawned[i]) then DeleteEntity(spawned[i]) end
    end
    SetNuiFocus(false, false)
end)
```
## Lỗi thường gặp
- Cache `PlayerPedId()` một lần rồi dùng mãi (ped đổi khi respawn/đổi model).
- Quên lọc `res` trong `onResourceStop`.
- Gửi entity handle qua event.
## Checklist
- [ ] Native đúng phía  - [ ] Có dọn dẹp khi stop/drop  - [ ] Load model/anim có timeout
## Tham chiếu
[events](#core-events-and-callbacks-skill) · [performance](#development-performance-optimization-skill) · https://docs.fivem.net/


---

<a id="core-fxmanifest-skill"></a>

<!-- src: core/fxmanifest/SKILL.md -->

# fxmanifest
## Mục đích
Manifest đúng là điều kiện để mọi thứ khác chạy.
## Kích hoạt
Tạo resource, thêm file, lỗi load, đổi dependency.
## Kiến thức & quy tắc
- Bắt buộc `fx_version 'cerulean'` và `game 'gta5'`.
- Load theo thứ tự khai báo. Import thư viện trước code dùng nó.
- `dependencies` chặn start khi thiếu; hỗ trợ ràng buộc `'/server:NNNN'`, `'/onesync'`.
- `files` chỉ cần cho thứ client tải về qua packfile: NUI (`ui_page` + assets), file đọc bằng `LoadResourceFile`/`require`. Script khai qua `client_scripts` không cần (và không nên) đưa vào `files` — đưa vào là tải thừa xuống mọi client.
- Manifest `exports { 'tên' }` / `server_exports { 'tên' }` chỉ export được **hàm global** cùng phía; export runtime bằng `exports('tên', fn)` linh hoạt hơn (hàm local cũng được).
- `ensure` trong server.cfg: oxmysql → ox_lib → framework → target/inventory → resource của bạn (theo hướng dẫn framework đang dùng).
- Resource mã hóa (escrow, file `.fxap`): **không giải mã/bypass**. Chỉ làm việc với phần `escrow_ignore`.
## API
`shared_script(s)`, `client_script(s)`, `server_script(s)`, `files`, `ui_page`, `dependencies`, `provide`, `escrow_ignore`.
## Ví dụ
```lua
fx_version 'cerulean'
game 'gta5'

version '1.0.0'

shared_scripts {
    '@ox_lib/init.lua',
    'config/shared.lua',
}
client_script 'client/main.lua'
server_scripts {
    '@oxmysql/lib/MySQL.lua',
    'config/server.lua',
    'server/main.lua',
}

dependencies { 'ox_lib', 'oxmysql' }
```
ESX thêm `'@es_extended/imports.lua'` vào `shared_scripts`.
## Lỗi thường gặp
- Sai hoa/thường trong đường dẫn (Linux).
- Quên `@oxmysql/lib/MySQL.lua` → `MySQL` là nil.
- Khai `exports {}` trong manifest nhưng triển khai hàm `local` → phía gọi nhận "No such export" (dạng manifest chỉ thấy hàm global).
- Dùng `@ox_lib/init.lua` mà không khai báo dependency.
- `client/**` thiếu đuôi `*.lua`.
## Checklist
- [ ] Mọi path tồn tại  - [ ] Thứ tự import  - [ ] `files` đủ cho NUI/require
## Tham chiếu
https://docs.fivem.net/docs/scripting-reference/resource-manifest/


---

<a id="core-lua-development-skill"></a>

<!-- src: core/lua-development/SKILL.md -->

# Lua Development
## Mục đích
Code nhất quán, không rò global, không crash vì nil.
## Kích hoạt
Viết/sửa/review Lua.
## Kiến thức & quy tắc
- FiveM chỉ còn **Lua 5.4**; 5.3 đã bị loại bỏ, `lua54 'yes'` không còn tác dụng (giữ nếu file cũ đang có, không cần thêm).
- CfxLua mở rộng: `vec3()`, `#(a - b)` tính khoảng cách, backtick `` `adder` `` = joaat, `+=`, `obj?.field` (safe navigation). `?.` và `+=` **không** phải Lua chuẩn: `luac` thường sẽ báo lỗi.
- `local` mặc định. Global chỉ cho `Config` hoặc bảng namespace.
- camelCase cho biến/hàm, PascalCase cho bảng config/class, UPPER cho hằng.
- `source` là global tạm: gán `local src = source` ở **dòng đầu** handler, trước mọi `Wait`/await.
- Early return. Chỉ `pcall` quanh ranh giới ngoài (export resource khác, JSON từ ngoài).
- `ipairs`/`for i = 1, #t` chỉ cho mảng liên tục; bảng thưa dùng `pairs`.
## API
`type`, `math.type`, `pcall`, `table.unpack`, `json.encode/decode`.
## Ví dụ
```lua
---@param value any
---@param min integer
---@param max integer
---@return integer?
local function toInteger(value, min, max)
    if type(value) ~= 'number' then return end
    if value ~= value or value % 1 ~= 0 then return end -- NaN, số lẻ, vô cực
    if value < min or value > max then return end
    return math.tointeger(value)
end
```
## Lỗi thường gặp
- `if amount > 0` khi `amount` do client gửi có thể là string/nil → lỗi runtime.
- Dùng `#` trên bảng có key không liên tục.
- Sau 5.4, `10 / 2` là float `5.0`; dùng `//` nếu cần integer cho item count.
## Checklist
- [ ] Không global ngoài ý muốn  - [ ] `local src = source`  - [ ] Kiểm nil cho player/entity/kết quả DB
## Tham chiếu
https://www.lua.org/manual/5.4/


---

<a id="core-resource-architecture-skill"></a>

<!-- src: core/resource-architecture/SKILL.md -->

# Resource Architecture
## Mục đích
Tách trách nhiệm, không lộ dữ liệu server.
## Kích hoạt
Tạo mới, refactor lớn, hỗ trợ đa framework.
## Kiến thức & quy tắc
```text
my_resource/
├── fxmanifest.lua
├── config/shared.lua      # tải về client: KHÔNG chứa bí mật
├── config/server.lua      # giá thưởng, webhook
├── client/main.lua
├── server/main.lua
├── bridge/                # chỉ khi thật sự hỗ trợ >1 framework
│   ├── server/{qbx,esx,qb}.lua
│   └── client/{qbx,esx,qb}.lua
├── locales/
└── web/                   # NUI
```
- Webhook, token, công thức phần thưởng: chỉ ở server script (không nằm trong `files`/`shared_scripts`).
- Bridge: một interface nhỏ (`Bridge.getPlayer`, `Bridge.addMoney`...), mỗi adapter tự `return` nếu framework của nó không chạy — nhưng kiểm tra `started` **tại thời điểm gọi** (hoặc khai `dependency` cứng), không `return` ngay lúc nạp file: lúc nạp framework có thể còn `starting`, `return` sớm làm adapter không bao giờ tồn tại. Không tạo bridge cho resource chỉ chạy một framework.
- Một resource không đọc trực tiếp bảng DB do resource khác sở hữu nếu có export.
- Không đổi tên thư mục resource đang chạy: export/event/NUI URL phụ thuộc tên.
## API
`shared_scripts`, `server_scripts`, `files`, `LoadResourceFile`, `require` (chỉ có qua ox_lib).
## Ví dụ
```lua
-- bridge/server/esx.lua: kiểm tra started lúc gọi + lấy object lười, không return lúc nạp
Bridge = Bridge or {}
local ESX = nil
function Bridge.getJobName(src)
    if GetResourceState('es_extended') ~= 'started' then return nil end
    ESX = ESX or exports.es_extended:getSharedObject()
    local xPlayer = ESX.GetPlayerFromId(src)
    return xPlayer and xPlayer.getJob().name or nil
end
```
Lưu ý: Qbox khai báo `provide 'qb-core'` nên adapter `qb` phải kiểm tra `qbx_core` **trước**.
## Lỗi thường gặp
Đặt `Config.Webhook` trong shared; bridge phình thành framework thứ hai.
## Checklist
- [ ] Không bí mật ở client  - [ ] Thứ tự load đúng  - [ ] Chỉ một adapter active
## Tham chiếu
[fxmanifest](#core-fxmanifest-skill) · [compatibility](#development-compatibility-skill)


---

<a id="frameworks-esx-skill"></a>

<!-- src: frameworks/esx/SKILL.md -->

# ESX — ESX Legacy (es_extended)
## Mục đích
Điểm vào cho mọi việc trên server chạy ESX Legacy: nhận diện đúng bản Legacy đang cài trước khi dùng bất kỳ API nào, vì API đã khác nhau rõ rệt giữa các bản.
## Kích hoạt
Có `es_extended` trong dependency, `getSharedObject`, `ESX.*`, xPlayer, hoặc người dùng nói "ESX".
## Nhận diện
- fxmanifest: `dependency 'es_extended'`; đọc `version` trong fxmanifest của **es_extended bản cài** (vd dòng 1.9.x, 1.10.x hay nhánh `legacy` cộng đồng) — quyết định API nào tồn tại (xem cảnh báo version bên dưới).
- Code: `local ESX = exports['es_extended']:getSharedObject()` (cả client lẫn server đều lấy shared object như vậy ở bản mới; bản rất cũ lấy qua import `'@es_extended/imports.lua'` — kiểm tra resource mẫu trong server).
- Event/xPlayer mang dấu ESX: `esx:setJob`, phương thức `xPlayer.getJob()`, `ESX.RegisterServerCallback`, `ESX.ShowNotification`, jobs nạp từ **database** (bảng `jobs`, `job_grades`).
- Kiểm tra nhanh bằng tìm chuỗi trong source resource: có `getSharedObject()`/`ESX.GetPlayerFromId`/`xPlayer.` là ESX; có `QBCore.Functions.`/`exports.qbx_core` là framework khác — đừng suy từ tên thư mục.
- ⚠️ **Cảnh báo version:** ESX Legacy có nhiều nhánh không tương thích hoàn toàn (1.8.5/1.9.x/1.10.x/`legacy`). Một số API/method mới (`ESX.AwaitServerCallback`, xPlayer trả boolean, `setMeta`) chỉ có ở bản mới; một số pattern cũ (event client callback, export) đã bỏ/đổi ở bản mới. Không bê API từ tài liệu bản khác sang. Đối chiếu bằng chính source `es_extended` + resource mẫu kèm bản cài đó.
## Kiến thức & quy tắc
- es_extended 1.16.3 phụ thuộc **`esx_lib`** (khai báo trong `dependencies`; callback của ESX chạy qua `xLib.callback`). `esx_lib` phải được cài và start trước es_extended. Bản cũ hơn không có: đọc fxmanifest của bản đang cài.
- Bản 1.16 yêu cầu **OneSync ở chế độ infinity** (`onesync on`) và server build tối thiểu ghi trong docs bản cài (từ chối kết nối nếu thiếu) — kiểm tra server.cfg trước khi kết luận resource "tự nhiên hỏng" sau nâng cấp.
- ⚠️ Resource nạp `@es_extended/imports.lua` nhận **static proxy** `ESX.Player(src)`: chỉ method (`getJob()`, `addAccountMoney()`...) chạy qua, field thô (`player.job`, `player.name`) không tồn tại trên proxy — indexing mọi key đều trả về hàm. Resource dùng `getSharedObject()` lấy object thật thì field/method đều dùng được. Đừng trộn hai cách lấy object trong cùng một resource mà không phân biệt.
- Player object phía server là **xPlayer** (`ESX.GetPlayerFromId(src)`): tiền nằm trong `xPlayer.accounts` (mảng theo `name`: `money` = tiền mặt, `bank`, `black_money`), job trong `xPlayer.job`, item qua phương thức của xPlayer.
- Client có bản copy qua `ESX.GetPlayerData()` — chỉ hiển thị; quyết định về tiền/item/job phải đọc lại xPlayer phía server.
- Event của framework thường có prefix `esx:` (vd `esx:setJob`, `esx:playerLoaded`) — khi nghe một event cụ thể, kiểm tra tên chính xác trong es_extended bản cài, các nhánh fork có thể đổi tên.
- Inventory mặc định là inventory của ESX (item định nghĩa trong bảng `items` của DB). Nếu server đã thay bằng ox_inventory thì thao tác item qua `exports.ox_inventory`, và một số method inventory của xPlayer có thể bị tắt/đổi hành vi — kiểm tra config `es_extended` bản cài.
- Notify chuẩn ESX: client `ESX.ShowNotification(...)`; server gửi bằng `TriggerClientEvent('esx:showNotification', src, ...)`. Kiểm tra event này trong es_extended bản cài trước khi dùng (một số bản fork đổi đường truyền).
- Tiền xã hội (society) nằm ở `esx_society` (event/export riêng của resource đó), không nằm trong xPlayer.accounts.
- Khác biệt: QBX lấy player qua `exports.qbx_core:GetPlayer` với `player.Functions.*`; QBCore qua `QBCore.Functions.GetPlayer` với `player.Functions.AddMoney(type,...)`. ESX dùng xPlayer với method kiểu `addAccountMoney('bank', n)` — ba hệ không hoán đổi cho nhau.
## API
`exports['es_extended']:getSharedObject()`, `ESX.GetPlayerFromId/GetPlayers`, xPlayer methods, `ESX.RegisterServerCallback`, `ESX.RegisterUsableItem`. Chi tiết ở các file con.
## File con
| File | Đọc khi |
|---|---|
| [player-management.md](#frameworks-esx-player-management) | Lấy xPlayer, accounts, job, metadata trên ESX |
| [money-and-jobs.md](#frameworks-esx-money-and-jobs) | Tiền theo account, black_money, society, jobs+grades trong DB |
| [inventory.md](#frameworks-esx-inventory) | Inventory mặc định ESX, usable item, khi đã thay ox_inventory |
| [callbacks-and-events.md](#frameworks-esx-callbacks-and-events) | `RegisterServerCallback`, chiều client callback theo version |
| [exports-and-api.md](#frameworks-esx-exports-and-api) | Notify, xe/garage của hệ ESX, export của es_extended |
## Ví dụ
```lua
-- server.lua: lấy shared object theo cách chuẩn ESX hiện hành
local ESX = exports['es_extended']:getSharedObject()

local xPlayer = ESX.GetPlayerFromId(source)
if not xPlayer then return end
print(xPlayer.job.name, xPlayer.getAccount('bank').money)
```
```lua
-- client.lua: hiển thị job từ bản copy local
local ESX = exports['es_extended']:getSharedObject()
local pd = ESX.GetPlayerData()
print(pd.job and pd.job.label)
```
## Lỗi thường gặp
- Dùng API của bản 1.10 (vd `ESX.AwaitServerCallback`, method trả boolean) trên bản legacy cũ → lỗi hàm nil lúc runtime.
- Nhầm tiền mặt là account `cash` (ESX dùng tên `money` cho tiền mặt).
- Sửa job trong code/config thay vì DB, hoặc sửa DB xong không restart es_extended.
- Nghe event theo tên đoán (`esx:...`) mà không kiểm tra es_extended bản cài có phát event đó không.
- Dùng tên event/export của QBCore (`QBCore:Server:...`) trên server ESX.
## Checklist
- [ ] Đã đọc `version` trong fxmanifest es_extended bản cài và ghi rõ nhánh Legacy
- [ ] Mọi API dùng đều đối chiếu với source es_extended (hoặc resource mẫu) của chính bản đó
- [ ] Đã xác định các file con cần đọc theo bảng trên
## Tham chiếu
[events-and-callbacks](#core-events-and-callbacks-skill) · [qbx](#frameworks-qbx-skill) · [qbcore](#frameworks-qbcore-skill) · https://docs.esx-framework.org/ (đối chiếu đúng nhánh Legacy đang cài)


---

<a id="frameworks-esx-callbacks-and-events"></a>

<!-- src: frameworks/esx/callbacks-and-events.md -->

# ESX — Callbacks & Events
## Mục đích
Đăng ký/gọi callback ESX đúng mẫu `cb(...)`, biết mẫu nào chỉ có ở bản Legacy mới, và xử lý trường hợp callback không bao giờ trả lời.
## Kích hoạt
Có `ESX.RegisterServerCallback` / `TriggerServerCallback`, hoặc cần server chờ kết quả từ client trên ESX.
## Kiến thức & quy tắc
- Mẫu cổ điển (mọi bản Legacy): server `ESX.RegisterServerCallback(name, function(source, cb, ...) cb(result) end)`; client `ESX.TriggerServerCallback(name, function(result) ... end, ...)`. Handler bắt buộc kết thúc bằng `cb(...)` ở **mọi** nhánh — nhánh lỗi cũng gọi `cb(nil/false)`.
- Mẫu mới hơn (chỉ một số bản 1.9+/1.10, ⚠️ kiểm tra source es_extended bản cài): `ESX.AwaitServerCallback(name, ...)` phía client trả kết quả trực tiếp (không cần hàm cb) và có thể có timeout. Không dùng mẫu await trên bản cũ không có hàm này.
- Resource cần chạy được nhiều bản Legacy có thể viết fallback: kiểm tra `ESX.AwaitServerCallback` có tồn tại không, có thì dùng await, không thì dùng `TriggerServerCallback` cổ điển (xem ví dụ). Đây là cách an toàn khi chưa xác định được nhánh cài.
- `TriggerServerCallback` cổ điển **không có timeout**: nếu server không bao giờ gọi `cb` (lỗi sớm return mà quên cb), phía client treo vô hạn. Mọi return sớm trong handler phải kèm `cb(...)` trước đó.
- Chiều ngược (server hỏi client): bản 1.16 có đủ `ESX.RegisterClientCallback` (client đăng ký, handler `function(cb, ...)`), `ESX.TriggerClientCallback(playerId, name, cb, ...)` và `ESX.AwaitClientCallback(playerId, name, ...)` phía server (chữ ký **playerId đứng trước tên** — khác thứ tự QBCore). Bản cũ không có chiều này thì dùng net event + chờ bằng biến trạng thái phía server, kèm timeout tự đặt.
- Net event: `RegisterNetEvent` phía nhận; server đọc người gửi từ `source`. Event của framework (`esx:setJob`, `esx:playerLoaded`, `esx:showNotification`...) phát từ es_extended — kiểm tra tên trong bản cài trước khi nghe. Tên tự đặt của resource giữ nguyên khi sửa.
- Callback phía client giữ theo cơ chế của resource đăng ký; gọi trùng tên song song có thể ghi đè nhau tùy bản — tránh gọi chồng cùng một callback trong lúc chờ.
- Khác biệt: QBX native dùng `lib.callback` với handler **return** (không có cb); QBCore dùng `CreateCallback`/`TriggerCallback` với `cb(...)` giống ESX nhưng qua `QBCore.Functions.*` — trên ESX không có hai API kia.
## API
`ESX.RegisterServerCallback`, `ESX.TriggerServerCallback`, `ESX.AwaitServerCallback` (bản mới, kiểm tra), chiều client-callback nếu bản cài có.
## Ví dụ
```lua
-- server.lua: mọi nhánh đều kết thúc bằng cb(...)
local ESX = exports['es_extended']:getSharedObject()

ESX.RegisterServerCallback('myres:getCount', function(source, cb, itemName)
    local xPlayer = ESX.GetPlayerFromId(source)
    if not xPlayer or type(itemName) ~= 'string' then
        return cb(0) -- nhánh lỗi vẫn trả lời
    end
    local item = xPlayer.getInventoryItem(itemName)
    cb(item and item.count or 0)
end)
```
```lua
-- client.lua: gọi bằng TriggerServerCallback (mẫu chạy được mọi bản Legacy)
local ESX = exports['es_extended']:getSharedObject()

ESX.TriggerServerCallback('myres:getCount', function(count)
    if type(count) ~= 'number' then count = 0 end
    print('Số item:', count)
end, 'bandage')
```
```lua
-- client.lua: fallback theo version — dùng await khi bản cài có, ngược lại dùng Trigger cổ điển
if ESX.AwaitServerCallback then
    local count = ESX.AwaitServerCallback('myres:getCount', 'bandage') -- chỉ chạy ở bản hỗ trợ
    print('Số item (await):', count or 0)
else
    ESX.TriggerServerCallback('myres:getCount', function(count)
        print('Số item (trigger):', count or 0)
    end, 'bandage')
end
```
## Lỗi thường gặp
- Return sớm trong handler mà quên gọi `cb` → client treo vĩnh viễn ở lần gọi đó.
- Dùng `ESX.AwaitServerCallback` trên bản legacy cũ không có hàm → lỗi nil.
- Viết handler theo kiểu ox_lib (`return x`) trong `RegisterServerCallback` → cb không được gọi.
- Server chờ kết quả client bằng callback tự chế không timeout → treo thread/resource.
- Gọi chồng cùng tên callback phía client trong lúc đang chờ → handler bị ghi đè tùy bản.
## Checklist
- [ ] Đã kiểm tra bản Legacy cài và mẫu callback nào bản đó hỗ trợ (Trigger vs Await)
- [ ] Mọi nhánh handler đều gọi `cb(...)`; phía client xử lý được nil/0
- [ ] Chiều server-hỏi-client có timeout hoặc dùng API client-callback của đúng bản đó
## Tham chiếu
[SKILL.md](#frameworks-esx-skill) · [../../core/events-and-callbacks/SKILL.md](#core-events-and-callbacks-skill) · [player-management.md](#frameworks-esx-player-management) · https://docs.esx-framework.org/


---

<a id="frameworks-esx-exports-and-api"></a>

<!-- src: frameworks/esx/exports-and-api.md -->

# ESX — Exports & API
## Mục đích
Dùng đúng export tiện ích của ESX (shared object, notify, xe thuộc hệ ESX) và tránh API đã bỏ/đổi giữa các bản Legacy.
## Kích hoạt
Cần thông báo người chơi, lấy/spawn xe, hoặc kiểm tra một export es_extended có tồn tại ở bản cài không.
## Kiến thức & quy tắc
- Lấy framework object: `local ESX = exports['es_extended']:getSharedObject()` — dùng cả client lẫn server ở bản hiện hành. Bản rất cũ dùng import file; kiểm tra resource mẫu của server trước khi chọn cách lấy.
- Danh sách export thật: tìm `exports(` và các hàm `ESX.*` trong source es_extended bản cài (không chỉ đọc fxmanifest). API khác nhau giữa các nhánh Legacy.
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
[SKILL.md](#frameworks-esx-skill) · [player-management.md](#frameworks-esx-player-management) · [callbacks-and-events.md](#frameworks-esx-callbacks-and-events) · https://docs.esx-framework.org/


---

<a id="frameworks-esx-inventory"></a>

<!-- src: frameworks/esx/inventory.md -->

# ESX — Inventory
## Mục đích
Thêm/trừ/đếm item đúng hệ inventory ESX mặc định (item trong DB) hoặc ox_inventory nếu server đã thay, và làm usable item đúng phía.
## Kích hoạt
Cần cấp/trừ item, kiểm tra item, hoặc gắn hành động sử dụng cho item trên ESX.
## Kiến thức & quy tắc
- Mặc định ESX Legacy dùng inventory nội bộ: item định nghĩa trong bảng `items` của **database** (`name`, `label`, `weight`, `rare`, `can_remove`). Thêm item = thêm row DB + restart es_extended (và resource dùng item). Không có file items.lua như ox_inventory/QBX mặc định.
- Thao tác phía server qua xPlayer: `xPlayer.addInventoryItem(name, count)`, `removeInventoryItem(name, count)`, `getInventoryItem(name)` (trả `{ name, count, ... }` hoặc nil), `canCarryItem(name, count)`, `getInventory()`. Chữ ký/giá trị trả về khác nhau theo bản Legacy — kiểm tra source es_extended bản cài.
- Giới hạn mang đồ tính theo `weight` của item và cấu hình dung lượng của bản cài (thường theo job/config) — `addInventoryItem` có thể từ chối âm thầm khi vượt giới hạn ở một số bản; kiểm tra `canCarryItem` trước khi cấp số lượng lớn trong nghiệp vụ quan trọng.
- Kiểm tra số lượng an toàn: đọc `getInventoryItem` phía server, kiểm tra `count` đủ rồi mới trừ; trừ thành công mới tiến hành chế đồ/bán. Không tin count client gửi.
- Usable item: `ESX.RegisterUsableItem(name, function(source, item) ... end)` — đăng ký phía **server** (thường trong server.lua của resource sở hữu item); callback nhận source + item, tự validate số lượng/tình trạng rồi mới áp dụng hiệu ứng (thường bắn client event cho animation/hiệu ứng). Client kích hoạt sử dụng qua UI inventory của ESX — đường truyền event (`esx:useItem`...) khác theo bản cài; resource của mình thông thường không cần tự gửi event đó, chỉ đăng ký usable callback.
- Nếu server đã thay inventory bằng **ox_inventory**: thêm/trừ/đếm qua `exports.ox_inventory:*` và item khai báo ở `ox_inventory/data/items.lua`; lúc đó method inventory của xPlayer có thể không còn là nguồn thật (kiểm tra config es_extended: tùy chọn ox_inventory). Không trộn hai hệ trong cùng một luồng nghiệp vụ. Xem [qbx/inventory.md](#frameworks-qbx-inventory) cho mẫu ox_inventory.
- Thông báo kết quả dùng-item qua notify ESX (xem exports-and-api.md).
- Khác biệt: QBX mặc định ox_inventory (items.lua + exports.ox_inventory); QBCore mặc định qb-inventory (items trong shared + `exports['qb-inventory']:AddItem`). ESX mặc định DB + xPlayer methods — ba mô hình định nghĩa item hoàn toàn khác nhau.
## API
Server: `xPlayer.addInventoryItem/removeInventoryItem/getInventoryItem/canCarryItem`, `ESX.RegisterUsableItem(name, cb)`; khi dùng ox_inventory: `exports.ox_inventory:*`.
## Ví dụ
```lua
-- server.lua: usable item ESX — đăng ký phía server, validate lại số lượng bên trong
local ESX = exports['es_extended']:getSharedObject()

ESX.RegisterUsableItem('bandage', function(source, item)
    local xPlayer = ESX.GetPlayerFromId(source)
    if not xPlayer then return end

    local bandage = xPlayer.getInventoryItem('bandage')
    if not bandage or bandage.count < 1 then return end

    xPlayer.removeInventoryItem('bandage', 1)
    TriggerClientEvent('myres:client:heal', source)
end)
```
```lua
-- client.lua: chỉ nghe hiệu ứng, không tự quyết định trừ item
RegisterNetEvent('myres:client:heal', function()
    -- animation/effect cục bộ; việc trừ bandage đã xong phía server
end)
```
```lua
-- server.lua: cấp item số lượng lớn — kiểm tra giới hạn mang trước
local xPlayer = ESX.GetPlayerFromId(source)
if xPlayer and xPlayer.canCarryItem('scrap', 10) then
    xPlayer.addInventoryItem('scrap', 10)
end
```
## Lỗi thường gặp
- Thêm item bằng file Lua/config thay vì row trong bảng `items` → `getInventoryItem` không thấy item.
- Đăng ký usable item phía client (ESX chỉ nhận ở server) → item không dùng được.
- Trừ item theo count client báo thay vì đọc lại xPlayer phía server.
- Server đã bật ox_inventory nhưng code vẫn dùng xPlayer inventory methods như nguồn thật.
- Cấp item vượt giới hạn weight bị từ chối âm thầm mà không kiểm tra `canCarryItem` trước.
- Tự gửi event dùng-item của ESX từ client của resource mình thay vì đăng ký usable callback ở server.
## Checklist
- [ ] Đã xác định hệ inventory thật của server (ESX mặc định hay ox_inventory) trong config es_extended bản cài
- [ ] Item mới có row DB (hoặc entry items.lua nếu ox_inventory) + đã restart resource liên quan
- [ ] Usable callback đăng ký phía server và validate lại bên trong
## Tham chiếu
[SKILL.md](#frameworks-esx-skill) · [money-and-jobs.md](#frameworks-esx-money-and-jobs) · [exports-and-api.md](#frameworks-esx-exports-and-api) · https://docs.esx-framework.org/


---

<a id="frameworks-esx-money-and-jobs"></a>

<!-- src: frameworks/esx/money-and-jobs.md -->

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
[SKILL.md](#frameworks-esx-skill) · [player-management.md](#frameworks-esx-player-management) · [inventory.md](#frameworks-esx-inventory) · https://docs.esx-framework.org/


---

<a id="frameworks-esx-player-management"></a>

<!-- src: frameworks/esx/player-management.md -->

# ESX — Quản lý player (xPlayer)
## Mục đích
Lấy xPlayer phía server, đọc account/job/identifier/metadata đúng API của bản Legacy đang cài.
## Kích hoạt
Cần job/tiền/định danh của người chơi, hoặc xử lý khi player vào game trên ESX.
## Kiến thức & quy tắc
- Lấy shared object: `local ESX = exports['es_extended']:getSharedObject()` (bản cũ hơn có thể qua `'@es_extended/imports.lua'` — kiểm tra resource mẫu của server).
- Server: `ESX.GetPlayerFromId(source)` trả xPlayer hoặc `nil` — luôn kiểm tra trước khi dùng. `ESX.GetPlayers()` trả mảng source/id các player đang online (khác QBX/QBCore dùng bảng theo citizenid).
- xPlayer: `xPlayer.source`, `xPlayer.identifier` (định danh chính; `xPlayer.getIdentifier()` ở một số bản), `xPlayer.accounts` (mảng phần tử `{ name, label, money }`: `money` = tiền mặt, `bank`, `black_money`), `xPlayer.job` (`name`, `label`, `grade`, `grade_name`, `grade_label`), `xPlayer.getMoney()/getAccount(name)`.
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
Server: `ESX.GetPlayerFromId(src)`, `ESX.GetPlayers()`, xPlayer `getMoney/getAccount/getJob/getIdentifier`, `setJob/setAccountMoney` (xem money-and-jobs.md). Client: `ESX.GetPlayerData()`.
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
[SKILL.md](#frameworks-esx-skill) · [money-and-jobs.md](#frameworks-esx-money-and-jobs) · [callbacks-and-events.md](#frameworks-esx-callbacks-and-events) · https://docs.esx-framework.org/


---

<a id="frameworks-qbcore-skill"></a>

<!-- src: frameworks/qbcore/SKILL.md -->

# QBCore — QB Framework (qb-core)
## Mục đích
Điểm vào cho mọi việc trên server chạy QBCore: lấy lõi bằng `GetCoreObject()`, phân biệt rõ với API QBX native (dù bề mặt rất giống nhau).
## Kích hoạt
Có `qb-core` trong dependency, `GetCoreObject`, `QBCore.Functions.*`, `QBShared`, hoặc người dùng nói "QBCore".
## Nhận diện
- fxmanifest: `dependency 'qb-core'` (thường kèm `qb-inventory`, `qb-target`...). Đọc `version` trong fxmanifest của qb-core bản cài trước khi dùng API mới (qb-core đã thay đổi một số hàm qua các bản phát hành).
- Code: `local QBCore = exports['qb-core']:GetCoreObject()`; `QBCore.Functions.GetPlayer(source)`; `QBCore.Shared.Items` / `QBCore.Shared.Jobs`; `QBCore.Functions.Notify(...)`; `exports['qb-inventory']:AddItem(...)`.
- Kiểm tra nhanh bằng tìm chuỗi trong source resource: có `GetCoreObject()`/`QBCore.Functions.`/`QBShared` là QBCore; có `exports.qbx_core`/`lib.callback` là QBX. Đừng kết luận chỉ bằng tên thư mục chứa chữ "qb".
- Item định nghĩa trong shared của qb-core (`shared/items.lua` ở bản mới tách file, `shared.lua` ở bản cũ — kiểm tra cấu trúc bản cài); jobs/gangs trong `QBCore.Shared.Jobs`/`QBCore.Shared.Gangs` (shared).
- ⚠️ Trên server **QBX**, chuỗi `exports['qb-core']`/event `QBCore:...` có thể vẫn chạy vì đó là lớp compat của qbx_core — thấy dấu này không đồng nghĩa server đang chạy qb-core thật. Nhận diện bằng resource `qb-core` trong dependency + fxmanifest của nó, không chỉ bằng cú pháp code.
## Kiến thức & quy tắc
- Player object phía server qua `QBCore.Functions.GetPlayer(source)`; `player.PlayerData` tương tự QBX (citizenid, license, money{cash,bank,crypto...}, job, gang, metadata, charinfo) nhưng là object của qb-core, method qua `player.Functions.*`.
- Client chỉ có copy: `QBCore.Functions.GetPlayerData()` — chỉ hiển thị, quyết định tiền/item/job đọc lại phía server.
- Inventory mặc định là **qb-inventory** (không phải ox_inventory trừ khi server đã thay): thêm/trừ qua `exports['qb-inventory']:AddItem/RemoveItem` (server), item định nghĩa ở shared của qb-core.
- Callback hệ QBCore: `QBCore.Functions.CreateCallback` (server, kết thúc bằng `cb(...)`) / `TriggerCallback` (client) — khác hẳn `lib.callback` return-value của QBX/ox_lib.
- Notify chuẩn: `QBCore.Functions.Notify` (server: kèm source; client: không kèm) và event `QBCore:Notify` phía client — kiểm tra chữ ký trong qb-core bản cài.
- Mỗi resource tự lấy lõi bằng `GetCoreObject()`; biến global không chia sẻ giữa các resource (mỗi resource một Lua state riêng).
- Resource QBCore mới nên khai báo `dependency 'qb-core'` để FiveM bảo đảm qb-core khởi động trước; gọi `GetCoreObject()` khi qb-core chưa sẵn sàng cho lỗi khởi động.
- Đọc `version` trong fxmanifest của qb-core và ghi lại khi nâng cấp; một số hàm tiện ích đã đổi tên/chữ ký giữa các bản phát hành.
- Khác biệt cốt lõi với QBX: QBX native không có `GetCoreObject`/`QBCore.Shared`/qb-inventory làm mặc định; bề mặt `AddMoney(type, amt, reason)` giống nhau nhưng thuộc framework khác, object lấy từ nguồn khác. Cũng đừng nhầm với ESX (xPlayer + accounts + job trong DB).
## API
`exports['qb-core']:GetCoreObject()`, `QBCore.Functions.GetPlayer/GetPlayers/GetQBPlayers/GetPlayerByCitizenId`, `QBCore.Shared.Items/Jobs/Gangs`, `QBCore.Functions.Notify/CreateCallback/TriggerCallback/CreateUseableItem`.
## File con
| File | Đọc khi |
|---|---|
| [player-management.md](#frameworks-qbcore-player-management) | Lấy player object, PlayerData, metadata QBCore |
| [money-and-jobs.md](#frameworks-qbcore-money-and-jobs) | AddMoney/RemoveMoney theo type, SetJob/SetGang, shared Jobs |
| [inventory.md](#frameworks-qbcore-inventory) | qb-inventory mặc định, CreateUseableItem, slot/info |
| [callbacks-and-events.md](#frameworks-qbcore-callbacks-and-events) | CreateCallback/TriggerCallback và chiều client-callback |
| [exports-and-api.md](#frameworks-qbcore-exports-and-api) | Notify, xe/garage/fuel của hệ QB, export tiện ích |
## Ví dụ
```lua
-- server.lua: lấy lõi QBCore rồi lấy player
local QBCore = exports['qb-core']:GetCoreObject()

local player = QBCore.Functions.GetPlayer(source)
if not player then return end
print(player.PlayerData.job.name, player.PlayerData.money.cash)
```
```lua
-- client.lua: chỉ đọc hiển thị từ bản copy local
local QBCore = exports['qb-core']:GetCoreObject()
local pd = QBCore.Functions.GetPlayerData()
print(pd.charinfo.firstname)
```
## Lỗi thường gặp
- Thấy `exports['qb-core']` trên server QBX (compat) rồi kết luận server chạy QBCore thật.
- Khai báo item trong `ox_inventory/data/items.lua` trên server QBCore chưa thay inventory.
- Dùng mẫu `lib.callback` (handler return) với `CreateCallback` của QBCore (handler phải `cb(...)`) → callback treo.
- Kết luận framework chỉ bằng tên thư mục mà không đọc dependency/fxmanifest thật.
- Viết code theo mẫu QBX (`lib.callback`, `exports.qbx_core`) trên server QBCore thuần → export/hàm không tồn tại.
## Checklist
- [ ] Đã xác nhận resource `qb-core` thật trong dependency + đọc version trong fxmanifest của nó
- [ ] Đã ghi rõ hệ này là QBCore khi viết code, không lẫn API QBX native
- [ ] Đã xác định các file con cần đọc theo bảng trên
## Tham chiếu
[events-and-callbacks](#core-events-and-callbacks-skill) · [qbx](#frameworks-qbx-skill) · [esx](#frameworks-esx-skill) · https://docs.qbcore.org/


---

<a id="frameworks-qbcore-callbacks-and-events"></a>

<!-- src: frameworks/qbcore/callbacks-and-events.md -->

# QBCore — Callbacks & Events
## Mục đích
Đăng ký/gọi callback QBCore đúng mẫu `cb(...)`, tránh treo và tránh ghi đè callback khi gọi chồng.
## Kích hoạt
Có `QBCore.Functions.CreateCallback` / `TriggerCallback`, hoặc cần server chờ kết quả từ client trên QBCore.
## Kiến thức & quy tắc
- Mẫu chuẩn: server `QBCore.Functions.CreateCallback(name, function(source, cb, ...) cb(result) end)`; client `QBCore.Functions.TriggerCallback(name, function(result) ... end, ...)`. Handler kết thúc bằng `cb(...)` ở **mọi** nhánh — nhánh lỗi cũng gọi `cb(nil/false)`. Viết `return x` kiểu ox_lib là sai mẫu cho hệ này.
- Callback phía client của QBCore được lưu theo **tên**: gọi hai lần cùng tên trong lúc lần đầu chưa trả lời sẽ ghi đè handler của lần đầu, lần đầu có thể không bao giờ nhận kết quả. Tránh gọi chồng cùng tên; nếu cần, dùng hàng đợi/flag phía client (xem [core/events-and-callbacks](#core-events-and-callbacks-skill)).
- Chiều ngược (server hỏi client): qb-core hiện hành có `QBCore.Functions.CreateClientCallback` (client) và `QBCore.Functions.TriggerClientCallback(name, source, cb?, ...)` phía server — không truyền `cb` thì hàm await luôn trong coroutine và trả trực tiếp giá trị client trả về; có `cb` thì chạy kiểu callback. Server build cũ không có thì dùng net event + biến trạng thái kèm timeout tự đặt. Kết quả từ client vẫn không đáng tin cho tiền/item.
- Timeout tự đặt cho chiều net-event: lưu `promise`/biến chờ kèm mốc thời gian, một thread kiểm tra quá hạn thì dọn trạng thái và coi như thất bại — tránh treo thread server vĩnh viễn khi client không trả lời.
- Net event: `RegisterNetEvent` phía nhận; server đọc người gửi từ `source`, không nhận id từ tham số. Event framework (`QBCore:Server:PlayerLoaded`, `QBCore:Client:OnPlayerLoaded`, `QBCore:Notify`...) kiểm tra tên trong qb-core bản cài, tên đã đổi giữa các bản.
- Không trộn hệ: callback đăng ký bằng `CreateCallback` thì gọi bằng `TriggerCallback`; không gọi chéo sang `lib.callback` của ox_lib nếu server là QBCore thuần (ngược lại, trên QBX là chuyện khác — xem file QBX tương ứng).
- Rate limit event/callback có thưởng: xem core/events-and-callbacks.
- Khác biệt: QBX native dùng `lib.callback` với handler **return**; ESX dùng `RegisterServerCallback`/`TriggerServerCallback` với `cb(...)` giống QBCore nhưng qua object `ESX` lấy bằng `getSharedObject()`. Trên QBCore, object là `QBCore` qua `GetCoreObject()` và `QBCore.Functions.*`.
## API
`QBCore.Functions.CreateCallback`, `QBCore.Functions.TriggerCallback`; chiều client-callback nếu bản cài hỗ trợ (kiểm tra source).
## Ví dụ
```lua
-- server.lua: mọi nhánh đều gọi cb(...)
local QBCore = exports['qb-core']:GetCoreObject()

QBCore.Functions.CreateCallback('myres:getGarage', function(source, cb, plate)
    local player = QBCore.Functions.GetPlayer(source)
    if not player or type(plate) ~= 'string' then
        return cb(false) -- nhánh lỗi vẫn trả lời
    end
    -- ... validate quyền sở hữu xe phía server ...
    cb(true)
end)
```
```lua
-- client.lua: gọi một lần, không gọi chồng cùng tên khi chưa có kết quả
local QBCore = exports['qb-core']:GetCoreObject()

QBCore.Functions.TriggerCallback('myres:getGarage', function(ok)
    if ok ~= true then
        QBCore.Functions.Notify('Không lấy được xe', 'error')
    end
end, 'ABC12345')
```
```lua
-- server.lua: chiều net-event chờ client trả lời — bắt buộc có timeout tự đặt
local pending = {} -- [key] = { src = source, deadline = GetGameTimer() + 5000 }
-- nhận kết quả từ client, đối chiếu pending[key] và xóa; thread riêng quét quá hạn để dọn pending
```
## Lỗi thường gặp
- Return sớm trong handler mà quên `cb` → client treo vô hạn (hệ này không có timeout hệ thống ở mẫu cổ điển).
- Viết handler `return x` theo mẫu ox_lib/QBX trong `CreateCallback` → callback không trả lời.
- Gọi chồng hai `TriggerCallback` cùng tên → lần đầu bị ghi đè, mất kết quả.
- Tin kết quả callback từ client cho tiền/item mà không validate lại phía server.
- Chờ kết quả client bằng net event mà không đặt timeout → treo thread khi client im lặng.
## Checklist
- [ ] Đăng ký/gọi cùng hệ QBCore hai phía; mọi nhánh handler đều `cb(...)`
- [ ] Không gọi chồng cùng tên callback phía client
- [ ] Đã kiểm tra tên event framework + hỗ trợ client-callback trong qb-core bản cài
- [ ] Chiều server-hỏi-client bằng net event có timeout tự đặt và dọn trạng thái quá hạn
## Tham chiếu
[SKILL.md](#frameworks-qbcore-skill) · [../../core/events-and-callbacks/SKILL.md](#core-events-and-callbacks-skill) · [player-management.md](#frameworks-qbcore-player-management) · https://docs.qbcore.org/


---

<a id="frameworks-qbcore-exports-and-api"></a>

<!-- src: frameworks/qbcore/exports-and-api.md -->

# QBCore — Exports & API
## Mục đích
Tra đúng export tiện ích của qb-core (notify) và các resource hệ QB (xe, fuel) theo bản cài, phân biệt lõi qb-core với resource ngoài.
## Kích hoạt
Cần notify người chơi, lấy/spawn xe, fuel, hoặc kiểm tra một export qb-core có tồn tại ở bản cài không.
## Kiến thức & quy tắc
- Lấy lõi: `local QBCore = exports['qb-core']:GetCoreObject()`. Kiểm tra export thật bằng cách tìm `exports(` trong source qb-core bản cài (vd `server/exports.lua`).
- Cách tra hàm trong source qb-core bản cài: tìm định nghĩa trong thư mục server/client của qb-core (thường gồm các file player/functions định nghĩa `QBCore.Functions.*` và method của player object — kiểm tra cấu trúc thư mục thật). Tìm đúng tên (`QBCore.Functions.<tên>`) trước khi gọi.
- Notify chuẩn QBCore: server `QBCore.Functions.Notify(src, message, type, duration)`; client `QBCore.Functions.Notify(message, type, duration)` — kiểm tra chữ ký/tham số mặc định trong source qb-core bản cài (duration tính theo mili-giây ở các bản phổ biến). Event client `QBCore:Notify` là đường truyền nội bộ tương ứng ở nhiều bản — tên event kiểm tra khi cần phát trực tiếp.
- Chữ ký Notify khác nhau theo phía chạy (server có `src` đầu tiên, client không có) — gọi sai phía thường cho lỗi khó hiểu; đối chiếu ví dụ trong file này.
- Xe: spawn/lấy/đỗ/trả xe nằm ở resource của hệ QB trong server (thường là `qb-garages` cho garage, `qb-vehicleshop` cho mua xe, cùng các resource quản lý xe khác tùy server) — **không** có một export spawn-xe chuẩn dùng chung trong lõi qb-core mọi bản. Một số bản qb-core có export spawn hỗ trợ; ⚠️ chỉ dùng khi đã tìm thấy trong fxmanifest/source qb-core bản cài, và đọc đúng chữ ký của nó. Trước khi gọi, kiểm tra fxmanifest của resource xe thực cài để biết resource nào thật sự phụ trách.
- Fuel: qua resource fuel của server (vd `qb-fuel`, `LegacyFuel` hoặc bản port) — kiểm tra export/event của chính resource đó; qb-core lõi không quản fuel.
- Tiền mua xe/công ty: trừ vào account cash/bank của player như money-and-jobs.md, hoặc qua resource boss (`qb-bossmenu`/`qb-management`...) nếu là tiền công ty — đọc resource đó.
- Gọi export của resource khác lúc boot: kiểm tra `GetResourceState(name) == 'started'` trước khi gọi, tránh lỗi dây chuyền khi thứ tự khởi động chưa xong.
- Mẫu truy cập phòng thủ: khi một hàm tiện ích có thể không có ở bản cài (export spawn hỗ trợ...), kiểm tra tồn tại bằng `if QBCore.Functions.<tên> then` trước khi gọi, thay vì gọi thẳng theo trí nhớ rồi sập lúc runtime.
- Đọc `version` trong fxmanifest của qb-core và ghi lại khi nâng cấp; nhiều export tiện ích đã đổi tên/chữ ký giữa các bản phát hành.
- Mỗi resource tự gọi `GetCoreObject()`; không có biến `QBCore` dùng chung toàn cục giữa các resource.
- Khác biệt: QBX notify bằng `lib.notify`/`ox_lib:notify`, ESX bằng `ESX.ShowNotification`/`esx:showNotification`. Trên QBCore thuần, hai mẫu kia không phải native; chỉ dùng khi server đã thay hệ thống tương ứng.
## API
`QBCore.Functions.Notify` (server/client theo chữ ký bản cài), export của resource xe/fuel thực cài trong server (kiểm tra fxmanifest từng resource).
## Ví dụ
```lua
-- server.lua: notify một người chơi bằng QBCore
local QBCore = exports['qb-core']:GetCoreObject()
QBCore.Functions.Notify(source, 'Đã đỗ xe thành công', 'success', 3000)
```
```lua
-- client.lua: notify phía client + hiển thị trạng thái từ bản copy
local QBCore = exports['qb-core']:GetCoreObject()
local pd = QBCore.Functions.GetPlayerData()
QBCore.Functions.Notify('Xin chào ' .. pd.charinfo.firstname, 'inform')
```
```lua
-- server.lua: gọi export của resource khác — kiểm tra started trước (đặc biệt lúc boot)
if GetResourceState('qb-core') == 'started' then
    local QBCore = exports['qb-core']:GetCoreObject()
    local player = QBCore.Functions.GetPlayer(source)
    print(player and player.PlayerData.citizenid)
end
```
## Lỗi thường gặp
- Gọi export spawn xe theo trí nhớ rồi báo "export không tồn tại" ở bản cài không có.
- Nhầm chữ ký Notify server (có `src` đầu tiên) với client (không có) → thông báo không hiện.
- Giả định `qb-vehicles` là resource lõi qb-core (thường là resource ngoài/bản port) mà không kiểm tra fxmanifest server.
- Giả định qb-core quản lý fuel/mua xe mà không đọc resource xe của server.
- Truyền `duration` Notify theo giây thay vì mili-giây (tùy bản) → thông báo tắt ngay.
- Gọi export lúc boot khi resource sở hữu chưa `started`.
- Cập nhật qb-core lên bản mới mà không rà lại chữ ký Notify/export tiện ích đang dùng → thông báo hoặc spawn xe hỏng lặng.
- Gọi `QBCore.Functions.Notify` phía server mà quên `src` đầu tiên → thông báo gửi sai đích hoặc không hiện.
## Checklist
- [ ] Đã đối chiếu export trong fxmanifest qb-core bản cài
- [ ] Notify đi bằng `QBCore.Functions.Notify` đúng chữ ký phía server/client
- [ ] Việc xe/fuel tra đúng resource xe/fuel thực cài của server
- [ ] Đã kiểm tra `GetResourceState` trước khi gọi export của resource khác lúc boot
## Tham chiếu
[SKILL.md](#frameworks-qbcore-skill) · [player-management.md](#frameworks-qbcore-player-management) · [callbacks-and-events.md](#frameworks-qbcore-callbacks-and-events) · https://docs.qbcore.org/


---

<a id="frameworks-qbcore-inventory"></a>

<!-- src: frameworks/qbcore/inventory.md -->

# QBCore — Inventory (qb-inventory)
## Mục đích
Thêm/trừ/đếm item đúng hệ qb-inventory mặc định của QBCore và làm usable item bằng `CreateUseableItem`.
## Kích hoạt
Cần cấp/trừ item, kiểm tra item, hoặc gắn hành động sử dụng cho item trên QBCore.
## Kiến thức & quy tắc
- Mặc định QBCore dùng **qb-inventory**. Item định nghĩa tập trung trong `QBCore.Shared.Items` (shared của qb-core: `shared/items.lua` bản mới, `shared.lua` bản cũ — kiểm tra cấu trúc bản cài): mỗi item có `name`, `label`, `weight`, `type` (vd `item`/`weapon`), `unique`, `useable`, `shouldClose`, `combinable`, `description`... Thêm item = thêm entry vào shared items rồi restart qb-core/resource liên quan.
- Các cờ trong định nghĩa item ảnh hưởng cách AddItem xếp chồng: `unique` = mỗi instance riêng (kèm `info`), `combinable` liên quan gộp item khi kéo-thả trong UI — đọc entry item thật trong shared trước khi suy luận hành vi đếm/trừ.
- Thao tác phía server qua export của qb-inventory: `exports['qb-inventory']:AddItem(source, item, amount, slot, info)`, `RemoveItem(source, item, amount, slot)`. ⚠️ Chữ ký (thứ tự slot/info, giá trị trả về) thay đổi giữa các bản qb-inventory — kiểm tra source/export của qb-inventory bản cài trước khi dùng; `info` là bảng dữ liệu gắn thêm cho item (độ bền, serial...), phải khớp logic khi remove/đếm theo info.
- Đếm/kiểm tra: dùng export tra cứu của qb-inventory bản cài (kiểm tra tên trong source, các bản khác nhau đặt tên khác nhau) hoặc tự đếm từ dữ liệu phía server; trừ thành công mới tiến hành bước tiếp theo.
- Usable item: `QBCore.Functions.CreateUseableItem(itemName, function(source, item) ... end)` — đăng ký phía **server**; callback phải validate lại (item còn trong túi, trạng thái player) rồi mới trừ/áp dụng hiệu ứng. Điều kiện cho phép dùng (chết đội, bị còng...) nằm trong logic callback/inventory bản cài — kiểm tra.
- Hiển thị nhận item: `TriggerClientEvent('qb-inventory:client:ItemBox', src, itemData, 'add', amount)` (qb-inventory 2.2.3). Bản cũ dùng tên khác: kiểm tra source.
- ox_inventory 2.48.3 **không có bridge QBCore** (chỉ `esx`, `qbx`, `ox`, `nd`). Không đề xuất thay qb-inventory bằng ox_inventory trên QBCore. Nếu server đã dùng bản fork hoặc bản cũ có hỗ trợ, đọc source của chính bản đó.
- Đọc entry item trong `QBCore.Shared.Items` trước khi cấp số lượng lớn: `weight`/`unique` trong entry quyết định túi có chứa được và cách item xếp chồng.
- Khác biệt: QBX mặc định ox_inventory (metadata gắn qua AddItem(src,name,count,metadata), item ở `data/items.lua`); ESX mặc định item trong DB + method xPlayer. Trên QBCore thuần, bộ ba khái niệm slot/info + `Shared.Items` + `CreateUseableItem` là của qb-inventory/qb-core.
## API
`exports['qb-inventory']:AddItem/RemoveItem` (server), `QBCore.Functions.CreateUseableItem(name, cb)` (server), `QBCore.Shared.Items` (shared).
## Ví dụ
```lua
-- server.lua: usable item QBCore — đăng ký phía server, trừ sau khi validate
local QBCore = exports['qb-core']:GetCoreObject()

QBCore.Functions.CreateUseableItem('bandage', function(source, item)
    local player = QBCore.Functions.GetPlayer(source)
    if not player then return end
    -- validate lại phía server: còn bandage trong túi hay không (export tra cứu của qb-inventory bản cài)
    if not exports['qb-inventory']:RemoveItem(source, 'bandage', 1) then return end
    TriggerClientEvent('myres:client:heal', source)
end)

-- cấp item (slot/info bỏ qua khi dùng mặc định)
exports['qb-inventory']:AddItem(source, 'bandage', 1)
```
```lua
-- client.lua: chỉ nghe hiệu ứng; trừ item đã chốt phía server
RegisterNetEvent('myres:client:heal', function()
    -- animation/effect cục bộ
end)
```
```lua
-- server.lua: cấp item kèm info (vd thẻ có serial) — info nằm ở đối số cuối theo bản cài
exports['qb-inventory']:AddItem(source, 'id_card', 1, nil, { serial = 'SN-12345' })
```
## Lỗi thường gặp
- Thêm item ở `ox_inventory/data/items.lua` trên server QBCore vẫn dùng qb-inventory → item không tồn tại.
- Nhầm thứ tự đối số slot/info giữa hai bản qb-inventory → item vào sai ô hoặc mất info.
- Đăng ký `CreateUseableItem` phía client → không bao giờ được gọi.
- Không validate lại trong usable callback → dùng được item đã bị trừ bởi luồng khác.
- Giả định item `unique` cộng dồn vào một slot như item thường khi chưa đọc cờ trong shared.
- Truyền `info` cho item không `unique` rồi kỳ vọng các instance khác nhau vẫn giữ info riêng biệt (hành vi tùy cơ chế xếp chồng của bản cài).
- Đăng ký usable item ở resource load trước qb-core/qb-inventory mà không khai báo dependency → callback có thể chưa đăng ký kịp khi player dùng item.
## Checklist
- [ ] Đã xác định hệ inventory thật (qb-inventory mặc định hay ox_inventory đã thay) + kiểm tra chữ ký export bản cài
- [ ] Item mới vào `QBCore.Shared.Items` đúng shared path của bản cài, đã restart liên quan
- [ ] Usable callback ở server và tự validate bên trong
## Tham chiếu
[SKILL.md](#frameworks-qbcore-skill) · [money-and-jobs.md](#frameworks-qbcore-money-and-jobs) · [callbacks-and-events.md](#frameworks-qbcore-callbacks-and-events) · https://docs.qbcore.org/


---

<a id="frameworks-qbcore-money-and-jobs"></a>

<!-- src: frameworks/qbcore/money-and-jobs.md -->

# QBCore — Tiền, Job & Gang
## Mục đích
Thao tác tiền/job/gang đúng API QBCore, trừ tiền an toàn và đối chiếu định nghĩa job trong shared trước khi đổi.
## Kích hoạt
Cộng/trừ tiền, trả lương, đổi job/gang, hoặc validate job lựa chọn từ client trên QBCore.
## Kiến thức & quy tắc
- Tiền nằm trong `player.PlayerData.money` theo **type** định nghĩa trong config qb-core (thường `cash`, `bank`, `crypto` — danh sách/đơn vị tùy bản cài, kiểm tra config).
- API: `player.Functions.AddMoney(type, amount, reason)`, `RemoveMoney(type, amount, reason)`, `GetMoney(type)`, `SetMoney(type, amount, reason)`. Giá trị trả về của Add/Remove (boolean thành công ở nhiều bản) — kiểm tra source qb-core bản cài trước khi dựa vào; chưa chắc thì tự kiểm tra số dư trước và trừ trước cấp sau.
- An toàn: validate `amount` nguyên dương phía server; chỉ cấp item/thưởng khi trừ thành công; luôn truyền `reason` ngắn cho log. `SetMoney` đặt thẳng số dư — chỉ dùng cho admin/reset, nghiệp vụ thường dùng Add/Remove.
- `player.Functions.SetJob(jobName, grade)`: grade truyền level (số) hoặc tên bậc tùy bản/config job — kiểm tra định nghĩa job trong `QBCore.Shared.Jobs` (shared của qb-core: `shared/jobs.lua` bản mới tách file hoặc `shared.lua` bản cũ) và chữ ký `SetJob` trong source bản cài. Tương tự `SetGang(gangName, grade)` với `QBCore.Shared.Gangs`.
- Đọc định nghĩa shared để validate phía server khi client chọn job: đối chiếu tồn tại + requirement của resource, không tin client.
- Lương mặc định theo `job.payment` của bậc hiện tại và thường chỉ trả khi `job.onduty` đúng trạng thái ca của hệ thống job — kiểm tra handler job/lương của server bản cài thay vì giả định core tự trả.
- Tiền chung công ty: qb-core core không quản lý account công ty; nghiệp vụ qua `qb-bossmenu`/`qb-management` của server (tên export/event tùy resource đó) — kiểm tra resource boss thực cài.
- Kiểm tra số dư bằng `GetMoney(type)` rồi trừ bằng `RemoveMoney` trong cùng một handler phía server là mẫu an toàn, kể cả khi giá trị trả về của hàm trừ khác nhau giữa các bản.
- Khác biệt: bề mặt `AddMoney(type, amount, reason)` giống QBX nhưng object phải lấy qua `QBCore.Functions.GetPlayer` và job định nghĩa ở `QBCore.Shared.Jobs`; ESX dùng account (`money` = cash) với `addAccountMoney` và job trong DB. Cấm bê API QBX (`lib.*`, `exports.qbx_core`) sang QBCore thuần.
## API
Server: `player.Functions.AddMoney/RemoveMoney/GetMoney/SetMoney/SetJob/SetGang`; định nghĩa: `QBCore.Shared.Jobs`, `QBCore.Shared.Gangs` (shared của qb-core).
## Ví dụ
```lua
-- server.lua: trừ tiền trước, cấp item sau khi trừ thành công
local QBCore = exports['qb-core']:GetCoreObject()
local PRICE, ITEM = 250, 'bread'

local player = QBCore.Functions.GetPlayer(source)
if not player then return end

local moneyType = player.Functions.GetMoney('cash') >= PRICE and 'cash' or 'bank'
if player.Functions.GetMoney(moneyType) < PRICE then
    QBCore.Functions.Notify(source, 'Không đủ tiền', 'error')
    return
end

if not player.Functions.RemoveMoney(moneyType, PRICE, 'shop-buy-bread') then return end
exports['qb-inventory']:AddItem(source, ITEM, 1)
```
```lua
-- client.lua: hiển thị số dư từ bản copy (chỉ UI)
local QBCore = exports['qb-core']:GetCoreObject()
QBCore.Functions.Notify('Số dư: $' .. QBCore.Functions.GetPlayerData().money.bank, 'inform')

-- client.lua: xin đổi job qua server — server validate rồi mới SetJob
TriggerServerEvent('myres:server:requestJob', 'mechanic')
```
## Lỗi thường gặp
- Cấp item trước/không kiểm tra kết quả `RemoveMoney` → nhân bản khi trừ thất bại.
- Dùng money type không có trong config bản cài (vd `crypto` khi config đã bỏ).
- Truyền grade sai kiểu cho `SetJob` theo bản khác → lỗi hoặc sai bậc lương.
- Nhầm shared path giữa `shared.lua` (bản cũ) và `shared/jobs.lua` (bản mới).
- Dùng `SetMoney` cho nghiệp vụ thường ngày làm mất dấu vết reason/log giao dịch.
- Tin `job.payment` là lương luôn được core tự trả bất kể trạng thái duty (handler lương nằm ngoài core).
- Dùng `SetMoney` để trả lương/thưởng thay vì `AddMoney` → mất dấu vết reason trong log giao dịch.
- Đổi job/gang cho player offline mà không kiểm tra object nil trước khi gọi SetJob/SetGang.
## Checklist
- [ ] Đã kiểm tra money type + `QBCore.Shared.Jobs/Gangs` và chữ ký hàm trong qb-core bản cài
- [ ] Mọi thao tác tiền ở server: amount nguyên dương, kiểm tra kết quả trừ trước khi cấp
## Tham chiếu
[SKILL.md](#frameworks-qbcore-skill) · [player-management.md](#frameworks-qbcore-player-management) · [inventory.md](#frameworks-qbcore-inventory) · https://docs.qbcore.org/


---

<a id="frameworks-qbcore-player-management"></a>

<!-- src: frameworks/qbcore/player-management.md -->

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
[SKILL.md](#frameworks-qbcore-skill) · [money-and-jobs.md](#frameworks-qbcore-money-and-jobs) · [callbacks-and-events.md](#frameworks-qbcore-callbacks-and-events) · https://docs.qbcore.org/


---

<a id="frameworks-qbx-skill"></a>

<!-- src: frameworks/qbx/SKILL.md -->

# QBX — Qbox Framework (qbx_core)
## Mục đích
Điểm vào cho mọi việc trên server chạy Qbox: phân biệt API QBX native với lớp compat QBCore-legacy, tránh gọi nhầm hệ.
## Kích hoạt
Có `qbx_core` trong dependency, `exports.qbx_core`, `lib.*` (ox_lib), hoặc người dùng nói "QBX"/"Qbox".
## Nhận diện
- fxmanifest: `dependency 'qbx_core'` và thường thêm `'ox_lib'`, `'ox_inventory'`; đọc `version` trong fxmanifest của chính qbx_core trước khi dùng API mới.
- Code: `exports.qbx_core:GetPlayer(source)` (server), `exports.qbx_core:GetPlayerData()` (client), `lib.callback`, `lib.notify`, `exports.ox_inventory`.
- Kiểm tra nhanh bằng tìm chuỗi trong source resource: có `exports.qbx_core`/`lib.callback` là QBX native; chỉ có `exports['qb-core']`/`QBCore.Functions.*` là script QBCore đang chạy qua compat (xem exports-and-api.md).
- Jobs/gangs định nghĩa trong shared của qbx_core (thường `shared/jobs.lua`, `shared/gangs.lua` — kiểm tra cấu trúc bản cài, không giả định đường dẫn).
- ⚠️ Resource cũ dùng `exports['qb-core']:GetCoreObject()` / `QBCore.Functions.*` / event `QBCore:Server:...` trên server QBX thường là **lớp compat** do qbx_core cung cấp để chạy script QBCore cũ. Compat có thể thiếu một số hàm hoặc đổi chữ ký: ưu tiên API native `exports.qbx_core:...`, chỉ dùng compat khi resource đích thật sự là script QBCore chưa migrate.
- Kiểm tra export thật của bản cài bằng cách tìm `exports('` trong source qbx_core (qbx_core khai báo export trong code, không phải mảng trong fxmanifest).
## Kiến thức & quy tắc
- QBX xây trên **ox_lib**: callback, notify, menu, zone, table... dùng `lib.*` trước khi nghĩ tới API framework riêng.
- Inventory mặc định là **ox_inventory**; item định nghĩa ở ox_inventory (`data/items.lua`), không nằm trong qbx_core.
- Player object chỉ tồn tại phía server; client chỉ có bản copy qua `GetPlayerData()` — quyết định về tiền/item/job luôn đọc lại phía server.
- Tên event/callback native của QBX thường dạng `qbx_core:...`; dạng `QBCore:...` là compat. Giữ nguyên tên đã có trong resource đang sửa, không tự đổi hàng loạt.
- Resource QBX thường khai báo dependency `ox_lib` để FiveM start đúng thứ tự; thiếu dependency này là lỗi khởi động phổ biến khi tạo resource mới.
- Resource QBX mới nên khai báo `dependency` gồm `qbx_core` và (nếu dùng `lib.*`) `ox_lib` để FiveM bảo đảm thứ tự khởi động.
- Khi một API không rõ có tồn tại ở bản cài hay không, tìm định nghĩa của nó trong thư mục source của `qbx_core`/`ox_lib` thay vì đoán theo tài liệu bản khác.
- Đọc `version` trong fxmanifest của `qbx_core` và ghi lại khi nâng cấp; sau mỗi lần nâng cấp framework nên rà lại các export đã dùng trong resource của mình.
- Khác biệt nhanh: ESX lấy object bằng `getSharedObject()` và xPlayer; QBCore lấy bằng `GetCoreObject()` — cả hai đều KHÔNG đúng trên QBX native (trừ khi qua lớp compat).
## API
`exports.qbx_core:GetPlayer/GetPlayerByCitizenId/GetPlayerByUserId` (server), `exports.qbx_core:GetPlayerData` (client), `lib.callback`, `lib.notify`, `exports.ox_inventory:*`. Chi tiết ở các file con.
## File con
| File | Đọc khi |
|---|---|
| [player-management.md](#frameworks-qbx-player-management) | Lấy player object, đọc/ghi PlayerData, metadata |
| [money-and-jobs.md](#frameworks-qbx-money-and-jobs) | Tiền (cash/bank), SetJob/SetGang, trừ tiền an toàn |
| [inventory.md](#frameworks-qbx-inventory) | ox_inventory mặc định, usable item |
| [callbacks-and-events.md](#frameworks-qbx-callbacks-and-events) | `lib.callback` hai chiều, event native vs compat |
| [exports-and-api.md](#frameworks-qbx-exports-and-api) | Notify, spawn xe, danh sách export, lớp compat QBCore |
## Ví dụ
```lua
-- server.lua: lấy player QBX native, không qua lớp compat
local player = exports.qbx_core:GetPlayer(source)
if not player then return end
local jobName = player.PlayerData.job.name
```
```lua
-- client.lua: thông báo bằng ox_lib, không dùng QBCore.Functions.Notify
lib.notify({ title = 'Thông báo', description = 'Đã nhận việc', type = 'success' })
```
## Lỗi thường gặp
- Dùng `exports['qb-core']:GetCoreObject()` cho tính năng mới trên QBX rồi gặp hàm không tồn tại/đổi chữ ký ở lớp compat.
- Gọi `GetPlayer`/`AddMoney` phía client (chỉ có phía server).
- Sửa item trong shared của qbx_core thay vì ox_inventory (`data/items.lua`).
- Tin số tiền đọc được từ `GetPlayerData()` phía client để quyết định thưởng/phạt.
- Kết luận framework chỉ bằng tên thư mục resource chứa chữ "qb" mà không đọc fxmanifest/dependency thật.
- Viết code mới theo mẫu QBCore rồi chạy qua compat mà không ghi chú migrate dở → khi bản qbx_core mới đổi hành vi compat là hỏng lặng.
## Checklist
- [ ] Đã đọc `version` + danh sách export trong fxmanifest của qbx_core bản cài
- [ ] Tính năng mới dùng `exports.qbx_core` + `lib.*`, không dùng compat QBCore
- [ ] Dependency `ox_lib` đã khai báo trong fxmanifest khi dùng `lib.*`
- [ ] Đã xác định các file con cần đọc theo bảng trên
## Tham chiếu
[events-and-callbacks](#core-events-and-callbacks-skill) · [exports-and-dependencies](#core-exports-and-dependencies-skill) · [esx](#frameworks-esx-skill) · [qbcore](#frameworks-qbcore-skill) · https://docs.qbox.re/


---

<a id="frameworks-qbx-callbacks-and-events"></a>

<!-- src: frameworks/qbx/callbacks-and-events.md -->

# QBX — Callbacks & Events
## Mục đích
Dùng đúng hệ callback native của QBX (ox_lib), không trộn với hệ ESX/QBCore, và phân biệt event native với event compat.
## Kích hoạt
Có `lib.callback.register/await`, cần server hỏi client (hoặc ngược lại), hoặc nghe/phát event của qbx_core.
## Kiến thức & quy tắc
- Callback native của QBX là **ox_lib `lib.callback`** (xem [core/events-and-callbacks](#core-events-and-callbacks-skill)): server `lib.callback.register(name, function(source, ...) return ... end)`; client `lib.callback.await(name, false, ...)`; server hỏi client: `lib.callback.await(name, src, ...)`.
- Handler phía server phải **return** giá trị (không có hàm `cb` như ESX/QBCore). Mọi nhánh đều phải return, kể cả nhánh lỗi — nhánh lỗi return `nil`/`false` kèm mã rõ ràng để client phân biệt. (Cơ chế: ox_lib bọc handler bằng `pcall` — thiếu `return` ở một nhánh thì client nhận `nil` ngay chứ không treo; handler ném lỗi thì client nhận `false`. Treo tới timeout chỉ xảy ra với mẫu `cb()` ESX/QBCore. Vẫn phải return mọi nhánh để client phân biệt được lỗi nghiệp vụ với lỗi hệ thống.)
- Client `await` ném lỗi (throw) khi callback chưa đăng ký hoặc quá timeout (`ox:callbackTimeout`, mặc định 300000ms) — phía gọi phải bọc `pcall(lib.callback.await, ...)` hoặc đặt convar timeout ngắn cho thao tác tương tác, và xử lý cả `nil` khi handler không return giá trị.
- Đăng ký cùng tên callback hai lần: lần đăng ký sau ghi đè lần trước. Đảm bảo mỗi tên chỉ đăng ký đúng một lần ở đúng một nơi (thường trong server.lua của resource sở hữu nghiệp vụ).
- Net event: `RegisterNetEvent` khai báo phía nhận; server luôn đọc người gửi từ `source`, không nhận id từ tham số. Đặt tên `resource:side:action`.
- Event của framework: native dạng `qbx_core:...` chính là hệ khuyến nghị khi viết mới. Event dạng `QBCore:Server:...` / `QBCore:Client:...` trên server QBX là lớp compat: chỉ giữ khi resource đang sửa vốn đã dùng chúng; khi viết mới trên QBX thì không khởi tạo pattern này. Trước khi nghe một event framework cụ thể, tìm đúng tên trong source qbx_core bản cài.
- Không trộn: callback đăng ký bằng `lib.callback` thì gọi bằng `lib.callback`, không gọi qua `QBCore.Functions.TriggerCallback` của lớp compat trừ khi chủ đích tương thích script QBCore cũ.
- Rate limit cho event/callback có thưởng: xem core/events-and-callbacks.
- Khác biệt: ESX dùng `ESX.RegisterServerCallback`/`TriggerServerCallback` với `cb(...)`; QBCore dùng `QBCore.Functions.CreateCallback`/`TriggerCallback` với `cb(...)` — trên QBX native, cả hai mẫu đó chỉ chạy qua lớp compat (nếu có) và không nên dùng cho code mới.
## API
`lib.callback.register`, `lib.callback.await` (ox_lib), `RegisterNetEvent`, `TriggerServerEvent`, `TriggerClientEvent`, `TriggerEvent`.
## Ví dụ
```lua
-- server.lua: đăng ký bằng lib.callback, handler return mọi nhánh
lib.callback.register('myres:server:getGarage', function(source, plate)
    local player = exports.qbx_core:GetPlayer(source)
    if not player then return false end
    if type(plate) ~= 'string' then return false end
    -- ... validate quyền sở hữu xe phía server ...
    return true
end)
```
```lua
-- client.lua: gọi bằng lib.callback.await; đối số 2 là delay (false), không phải tham số
CreateThread(function()
    local success, ok = pcall(lib.callback.await, 'myres:server:getGarage', false, 'ABC12345')
    if not success then ok = false end -- callback không tồn tại/timeout là throw, không phải nil
    if ok ~= true then
        lib.notify({ title = 'Garage', description = 'Không lấy được xe', type = 'error' })
    end
end)
```
```lua
-- server.lua: chiều ngược — server hỏi client bằng lib.callback.await(name, src, ...)
-- client đăng ký phía nhận bằng lib.callback.register và return kết quả
lib.callback.register('myres:client:isNearBench', function()
    return true -- server chỉ coi đây là gợi ý UI, không tin tuyệt đối
end)
```
## Lỗi thường gặp
- Viết `cb(true)` trong handler `lib.callback.register` (đó là mẫu ESX/QBCore) → handler không return giá trị đúng nghĩa; phía await nhận `nil` (và nếu `cb` là nil thì handler lỗi → client nhận `false`) — không treo như mẫu ESX/QBCore thiếu `cb()`. Lỗi thật ở đây là client không phân biệt được thành công/thất bại, không phải treo.
- Truyền tham số ngay sau tên callback ở client: `await(name, plate)` thay vì `await(name, false, plate)`.
- Nghe event `QBCore:Server:PlayerLoaded` trên QBX mà không kiểm tra qbx_core bản cài có phát event compat đó không.
- Server gọi `lib.callback.await(name, src, ...)` nhưng quên đối số `src` (dùng nhầm chữ ký phía client) → chờ sai đích.
- Server `await` client rồi tin kết quả (tiền/item) — kết quả từ client vẫn không đáng tin, phải validate lại phía server.
- Đăng ký trùng tên callback ở hai file server → hành vi khó đoán theo thứ tự load.
## Checklist
- [ ] Đăng ký và gọi cùng một hệ (`lib.callback` hai phía), mỗi tên đăng ký đúng một lần
- [ ] Mọi nhánh handler đều return; phía awaiting xử lý được `nil`/`false`
- [ ] Event framework dùng tên native đã kiểm chứng trong source qbx_core bản cài
- [ ] Event có thưởng đã có rate limit + validate phía server
## Tham chiếu
[SKILL.md](#frameworks-qbx-skill) · [../../core/events-and-callbacks/SKILL.md](#core-events-and-callbacks-skill) · [exports-and-api.md](#frameworks-qbx-exports-and-api) · https://docs.qbox.re/


---

<a id="frameworks-qbx-exports-and-api"></a>

<!-- src: frameworks/qbx/exports-and-api.md -->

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
[SKILL.md](#frameworks-qbx-skill) · [player-management.md](#frameworks-qbx-player-management) · [callbacks-and-events.md](#frameworks-qbx-callbacks-and-events) · https://docs.qbox.re/ · https://overextended.dev/ox_lib (ox_lib docs)


---

<a id="frameworks-qbx-inventory"></a>

<!-- src: frameworks/qbx/inventory.md -->

# QBX — Inventory (ox_inventory)
## Mục đích
Thêm/trừ/đếm item đúng hệ inventory mặc định của QBX là ox_inventory, và làm usable item đúng cách.
## Kích hoạt
Cần cấp item, kiểm tra người chơi có item không, trừ item khi chế đồ/bán đồ, hoặc gắn hành động "sử dụng" cho item.
## Kiến thức & quy tắc
- Inventory mặc định của QBX là **ox_inventory**. Item định nghĩa tập trung ở `ox_inventory/data/items.lua` (mỗi item: `name`, `label`, `weight`, `stack`, `close`, `description`, có thể có `consume`, `client`/`server` export...). Thêm item = thêm entry ở đó rồi restart ox_inventory; **không** khai báo item trong qbx_core.
- Thao tác item phía server qua `exports.ox_inventory`: `AddItem(src, name, count, metadata)`, `RemoveItem(src, name, count, metadata)`, đếm/kiểm tra bằng export tương ứng của bản ox_inventory cài (`GetItemCount`/`Search` — kiểm tra tài liệu ox_inventory đúng phiên bản, tên export đã đổi qua các bản).
- `AddItem`/`RemoveItem` ở các bản ox_inventory gần đây trả boolean thành công — kiểm tra trong source ox_inventory bản cài trước khi dựa vào giá trị trả về; chưa chắc thì đếm lại số lượng sau thao tác.
- Metadata là bảng tùy ý gắn vào item (vd độ bền, serial) — so sánh/remove theo metadata phải khớp chính xác; item thường bỏ qua metadata. Item khai báo `unique` (không chồng chất) thì mỗi instance có metadata riêng, đếm theo tên thô sẽ sai nghĩa.
- Resource dùng trực tiếp ox_inventory nên khai báo dependency trong fxmanifest để FiveM start ox_inventory trước, tránh lỗi export chưa sẵn sàng lúc khởi động.
- Usable item: `exports.qbx_core:CreateUseableItem(name, cb)` có trong qbx_core 1.24.1 và bridge qbx của ox_inventory gọi tới nó. Cách khác: khai báo `server.export` / `client.export` trong entry item ở `items.lua`. Callback server vẫn phải validate lại.
- Mở giao diện inventory/stash phía client qua export của ox_inventory (`exports.ox_inventory:openInventory(...)` — kiểm tra chữ ký bản cài); quyền mở stash đặt phía server khi đăng ký stash.
- Thứ tự khởi động: ox_inventory phải `started` trước khi resource mình gọi export của nó; khai báo `dependency 'ox_inventory'` trong fxmanifest thay vì tự `Wait` phỏng đoán.
- `weight` của item trong items.lua ảnh hưởng tổng trọng lượng mang theo; cấp item số lượng lớn không kiểm tra giới hạn có thể bị ox_inventory từ chối.
- Đặt tên item theo quy ước `snake_case` nhất quán giữa items.lua và mọi chỗ gọi AddItem/RemoveItem trong các resource.
- Hành vi đóng/mở UI khi dùng item (`close` trong entry item) chỉ là trải nghiệm client; việc trừ item vẫn chốt phía server.
- Khi đổi `weight`/metadata mặc định của item trong items.lua, restart ox_inventory và kiểm tra lại các instance đã tồn tại trong túi người chơi (instance cũ giữ metadata cũ).
- Khác biệt: ESX mặc định dùng phương thức xPlayer (`addInventoryItem`) và item định nghĩa trong DB; QBCore mặc định qb-inventory với `exports['qb-inventory']:AddItem(source, item, amount, slot, info)` — trên QBX cả hai cách kia đều sai trừ khi server đã thay inventory.
## API
`exports.ox_inventory:AddItem/RemoveItem/GetItemCount/Search/openInventory` (server/client theo export), entry item trong `ox_inventory/data/items.lua`.
## Ví dụ
```lua
-- server.lua: kiểm tra rồi trừ item, trừ thành công mới cho hiệu ứng qua client event
local NEED = 'scrap'

local count = exports.ox_inventory:GetItemCount(source, NEED) -- kiểm tra tên export theo bản ox_inventory
if type(count) ~= 'number' or count < 2 then return end

if not exports.ox_inventory:RemoveItem(source, NEED, 2) then return end
TriggerClientEvent('myres:client:craftDone', source)
```
```lua
-- server.lua: cấp item kèm metadata (vd giấy tờ có serial)
exports.ox_inventory:AddItem(source, 'id_card', 1, { serial = 'SN-12345' })

-- client.lua: mở stash đã đăng ký phía server (kiểm tra chữ ký export bản cài)
exports.ox_inventory:openInventory('stash', 'myres_stash')
```
## Lỗi thường gặp
- Khai báo item ở resource của mình rồi restart mà ox_inventory không biết → item không tồn tại.
- Dùng tên export đếm item của bản ox_inventory khác → lỗi "export not found".
- Tin metadata client gửi lên để trừ item "đúng loại" thay vì đọc lại phía server.
- Giả định `CreateUseableItem` tồn tại mà không kiểm tra qbx_core bản cài.
- Không khai báo dependency ox_inventory trong fxmanifest → export chưa sẵn sàng khi resource khởi động cùng lúc.
- Đếm item `unique` theo tên mà bỏ qua metadata → tính nhầm số lượng instance.
- Cấp item vào túi đã đầy/không đủ chỗ trống mà không kiểm tra kết quả AddItem → người chơi mất tiền nhưng không nhận được item.
- Dùng tên item hoa/thường lệch với entry trong items.lua (tên item phân biệt hoa thường) → export không tìm thấy item.
- Đếm item bằng số lượng do client gửi lên thay vì từ ox_inventory phía server → gian lận số lượng.
## Checklist
- [ ] Item mới đã thêm vào `ox_inventory/data/items.lua` và restart ox_inventory
- [ ] fxmanifest đã khai báo dependency ox_inventory nếu dùng trực tiếp
- [ ] Trừ item phía server, kiểm tra kết quả trước khi cấp kết quả
- [ ] Usable item: đã kiểm chứng cơ chế (items.lua hay `CreateUseableItem`) trong source bản cài
## Tham chiếu
[SKILL.md](#frameworks-qbx-skill) · [money-and-jobs.md](#frameworks-qbx-money-and-jobs) · [callbacks-and-events.md](#frameworks-qbx-callbacks-and-events) · https://docs.qbox.re/ · ox_inventory docs (phiên bản cài)


---

<a id="frameworks-qbx-money-and-jobs"></a>

<!-- src: frameworks/qbx/money-and-jobs.md -->

# QBX — Tiền, Job & Gang
## Mục đích
Thao tác tiền/job/gang đúng API native, trừ tiền an toàn (kiểm tra số dư + kết quả trừ trước khi cấp vật phẩm).
## Kích hoạt
Cần cộng/trừ tiền, trả lương, đổi job/gang, đọc định nghĩa job để validate lựa chọn của người chơi.
## Kiến thức & quy tắc
- Tiền nằm trong `player.PlayerData.money` với các loại tiền định nghĩa trong shared config của qbx_core (thường có `cash`, `bank`; có thể thêm loại tiền khác tùy bản cài — kiểm tra config, không giả định đủ 2 loại).
- API chuẩn hiện hành là export **source-first** của qbx_core: `exports.qbx_core:AddMoney(source, type, amount, reason)`, `:RemoveMoney(source, type, amount, reason)`, `:GetMoney(source, type)`, `:SetMoney(source, type, amount, reason)` — tất cả trả boolean/number và nhận cả citizenid thay cho source. Dạng qua player object (`player.Functions.AddMoney(type, amount, reason)`...) vẫn tồn tại nhưng đã bị đánh dấu `@deprecated` trong source qbx_core (đặc biệt `SetJob`): chỉ dùng khi giữ tương thích script QBCore cũ, code mới ưu tiên dạng export.
- Quy tắc an toàn: validate `amount` là số nguyên dương phía server; trừ tiền **trước**, chỉ cấp thưởng/item khi trừ thành công; truyền `reason` ngắn gọn để log/debug.
- `SetJob(jobName, grade)` và `SetGang(gangName, grade)`: job/gang và bậc phải tồn tại trong định nghĩa shared (`shared/jobs.lua`, `shared/gangs.lua` của qbx_core bản cài — kiểm tra đường dẫn thật); grade truyền theo level hoặc tên tùy phiên bản, kiểm tra source bản cài.
- Đọc định nghĩa job/gang để validate phía server (client đưa jobName lên): đối chiếu với shared config/requirement của resource, không tin client.
- `SetMoney` đặt thẳng số dư — chỉ dùng khi thật cần đặt lại (admin, reset); nghiệp vụ thường ngày dùng Add/Remove để có log kèm reason.
- Lương mặc định theo `job.payment` của bậc hiện tại; cơ chế trả lương riêng (company/society) nằm ở resource ngoài qbx_core — kiểm tra resource đó, không thuộc core.
- Trạng thái duty (`job.onduty`) ảnh hưởng việc trả lương ở nhiều hệ thống job; cơ chế bật/tắt duty và handler của nó nằm ở resource job của server — kiểm tra resource đó thay vì suy từ core.
- Số dư đọc bằng `GetMoney(type)` phía server là nguồn tin cậy tại thời điểm gọi; mẫu kiểm-tra-rồi-trừ trong cùng một handler phía server là đủ an toàn cho nghiệp vụ thường ngày.
- Khác biệt: ESX tách theo account (`addAccountMoney('bank', n)`, cash là account `money`); QBCore dùng đúng mẫu `AddMoney(type, amount, reason)` nhưng lấy player qua `QBCore.Functions.GetPlayer` — trên QBX phải lấy qua `exports.qbx_core:GetPlayer`.
## API
Server: `exports.qbx_core:AddMoney/RemoveMoney/GetMoney/SetMoney/SetJob/SetGang` (source/citizenid đứng đầu; `player.Functions.*` là dạng deprecated tương đương). Client: chỉ đọc qua `exports.qbx_core:GetPlayerData()` (kiểm tra nil — xem player-management). Quyền hạn: `IsPlayerAceAllowed(source, 'admin')`, không dùng `HasPermission` nữa.
## Ví dụ
```lua
-- server.lua: bán hàng — trừ tiền trước, cấp item sau khi trừ thành công
local PRICE, ITEM = 250, 'bread'

local player = exports.qbx_core:GetPlayer(source)
if not player then return end
if player.Functions.GetMoney('cash') < PRICE and player.Functions.GetMoney('bank') < PRICE then
    TriggerClientEvent('ox_lib:notify', source, { title = 'Cửa hàng', description = 'Không đủ tiền', type = 'error' })
    return
end

local moneyType = exports.qbx_core:GetMoney(source, 'cash') >= PRICE and 'cash' or 'bank'
if not exports.qbx_core:RemoveMoney(source, moneyType, PRICE, 'shop-buy-bread') then return end
exports.ox_inventory:AddItem(source, ITEM, 1)
```
```lua
-- client.lua: hiển thị số dư từ bản copy local (chỉ để UI).
-- GetPlayerData() có thể nil trước khi nhân vật load / khi chưa nạp module playerdata — luôn guard:
local pd = exports.qbx_core:GetPlayerData()
if pd and pd.money then print(('Tiền mặt: $%s'):format(pd.money.cash)) end

-- client.lua: đổi job luôn qua server event, server validate rồi mới SetJob
TriggerServerEvent('myres:server:requestJob', 'mechanic')
```
## Lỗi thường gặp
- Cộng tiền trước rồi mới trừ (hoặc không kiểm tra kết quả RemoveMoney) → nhân bản item khi trừ thất bại.
- Nhận `amount` từ client mà không ép nguyên dương → amount âm thành cộng tiền.
- Gọi `SetJob` với grade sai kiểu mà bản cài không chấp nhận → lỗi hoặc về grade mặc định.
- Nhầm tên money type không có trong config bản cài (vd `crypto` khi config chỉ có cash/bank).
- Dùng `SetMoney` cho nghiệp vụ thường ngày làm mất dấu vết reason/log giao dịch.
- Gọi `SetJob`/`SetGang` cho player đã offline (không kiểm tra object nil trước).
- Trừ tiền `cash` khi điều kiện nghiệp vụ yêu cầu `bank` (hoặc ngược lại) vì chỉ kiểm tra tổng hai loại mà không chốt loại tiền sẽ trừ.
- Dùng `SetMoney` để trả lương/thưởng thay vì `AddMoney` → mất dấu vết reason trong log giao dịch.
## Checklist
- [ ] Đã kiểm tra danh sách money type + jobs/gangs trong shared config bản cài
- [ ] Mọi thao tác tiền đều ở server, validate amount > 0, kiểm tra kết quả trừ
- [ ] Client chỉ dùng tiền để hiển thị; đổi job/gang qua server validate
## Tham chiếu
[SKILL.md](#frameworks-qbx-skill) · [player-management.md](#frameworks-qbx-player-management) · [inventory.md](#frameworks-qbx-inventory) · https://docs.qbox.re/


---

<a id="frameworks-qbx-player-management"></a>

<!-- src: frameworks/qbx/player-management.md -->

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
[SKILL.md](#frameworks-qbx-skill) · [money-and-jobs.md](#frameworks-qbx-money-and-jobs) · [events-and-callbacks](#core-events-and-callbacks-skill) · https://docs.qbox.re/


---

<a id="integrations-illenium-appearance-skill"></a>

<!-- src: integrations/illenium-appearance/SKILL.md -->

# illenium-appearance

## Mục đích

Áp và lưu ngoại hình nhân vật (đầu, mặt, tóc, quần áo, hình xăm) qua một resource dùng chung, thay vì tự chế hệ thống skin riêng.

## Kích hoạt

- **Dấu hiệu nhận diện**: `ensure illenium-appearance`; gọi bằng `exports['illenium-appearance']:`; bảng lưu ngoại hình trong DB của resource (kiểm tra tên bảng/cột trong bản cài, thường là JSON theo citizenid).
- **Không giả định luôn có sẵn**: hệ thống appearance là tùy chọn theo server. Nhiều server dùng skin riêng của framework hoặc resource khác. Kiểm tra `GetResourceState('illenium-appearance')` và framework bridge của bản cài (QBCore/QBX/ESX hỗ trợ mức khác nhau).

## Kiến thức & quy tắc

- Client export chính: `setPlayerAppearance(appearance)` áp bảng ngoại hình xuống ped hiện tại; `getPlayerAppearance()` đọc ngoại hình hiện tại của mình; `setPlayerModel(model)` đổi model ped; `changeJobOutfit(...)` áp outfit theo job đã cấu hình. Tham số chính xác của từng export (đặc biệt `changeJobOutfit` nhận job/wardrobe theo config nào) — kiểm tra trong fxmanifest/client của bản cài.
- Server export: `getPlayerAppearance(source)` lấy ngoại hình đã lưu của người chơi; lưu trữ thường diễn ra qua luồng riêng của resource khi người chơi thoát menu. Callback server lấy "full appearance" (gồm cả model) dùng nội bộ illenium-appearance — tên đăng ký chính xác (vd kiểu `illenium-appearance:server:getAppearance`) **kiểm tra trong source server của bản cài**, không giả định.
- Bảng appearance gồm các phần: `model`, `headBlend` (dáng mặt/màu da và độ trộn), `faceFeatures` (mũi/môi/cằm...), `headOverlays` (mụn, má hồng, son, mắt kính áp...), `hair` (kiểu + màu + highlight), `components` (quần áo theo component id), `props` (mũ/kính theo prop id), `tattoos` (danh sách collection/overlay/zone). Chỉ truyền các trường bản cài hỗ trợ; thừa trường thường bị bỏ qua khi lưu.
- Lưu trữ: ngoại hình lưu dạng JSON trong DB theo `citizenid` (bảng của illenium-appearance). Đọc/ghi trực tiếp DB này là đường tắt — chỉ làm khi hiểu schema bản cài; đường chuẩn là qua export của resource.
- Áp appearance lúc spawn là trách nhiệm của luồng spawn của framework/resource khác (thường framework gọi khi nhân vật load xong). Resource của bạn chỉ nên gọi `setPlayerAppearance` sau khi ped tồn tại và model đã load.
- Outfit theo job: cấu hình sẵn theo từng job (kiểu đồng phục từng cơ quan) trong bản cài; `changeJobOutfit` áp theo cấu hình đó chứ không nhận bảng quần áo tự chế từ client. Muốn đồng phục riêng, sửa cấu hình jobs của illenium-appearance (cạnh file config của nó) thay vì tự ghi đè appearance.
- Bảng appearance do client gửi lên để lưu phải được server kiểm tra lại: client sửa được mọi trường (kể cả đổi model thành model không được phép trên server). Chỉ chấp nhận các trường ngoại hình hiển thị; chặn model không được phép trên server theo quy định của server bạn.

## API

Client: `setPlayerAppearance`, `getPlayerAppearance`, `setPlayerModel`, `changeJobOutfit`, mở menu tuỳ biến (export mở customization của bản cài). Server: `getPlayerAppearance(source)`, lưu ngoại hình qua luồng của resource. Chữ ký chi tiết: đối chiếu exports trong source bản cài.

## Ví dụ

```lua
-- client.lua: áp ngoại hình đã lưu (lấy qua server export/callback của resource)
local appearance = lib.callback.await('myres:server:getAppearance', false) -- callback do chính resource bạn đăng ký

if appearance then
    exports['illenium-appearance']:setPlayerAppearance(appearance)
end

-- client.lua: đọc ngoại hình hiện tại rồi gửi lên server lưu (server validate kiểu dữ liệu)
local current = exports['illenium-appearance']:getPlayerAppearance()
TriggerServerEvent('myres:server:saveAppearance', current)

-- server.lua: lấy ngoại hình đã lưu của người chơi khác khi cần (vd admin xem)
local saved = exports['illenium-appearance']:getPlayerAppearance(source)
```

## Lỗi thường gặp

- Áp appearance trước khi ped spawn/load xong → mặt/quần áo không đổi khi load lại muộn hơn.
- Tự bịa cấu trúc bảng appearance theo trí nhớ rồi truyền thiếu trường (thiếu `model`/`headBlend` khiến mặt lệch).
- Sửa trực tiếp JSON trong bảng DB bằng citizenid của framework khác (ESX) — khoá sai hệ.
- Giả định server export luôn trả `nil` khi chưa có ngoại hình — kiểm tra: có thể trả bảng mặc định.

## Checklist

- [ ] Đã xác nhận resource started + đúng export của bản cài  - [ ] Áp appearance sau spawn, model đã load
- [ ] Kiểm tra trường của bảng appearance trên dữ liệu thật  - [ ] Không ghi DB trực tiếp nếu không hiểu schema

## Tham chiếu

[compatibility](#development-compatibility-skill) · [database-development](#development-database-development-skill)


---

<a id="integrations-mysql-async-skill"></a>

<!-- src: integrations/mysql-async/SKILL.md -->

# mysql-async

## Mục đích

Nhận diện và đọc được code DB cũ của các resource ESX đời đầu, đồng thời biết đường chuyển đổi sang oxmysql mà không phá dữ liệu.

## Kích hoạt

- **Dấu hiệu nhận diện**: fxmanifest có `shared_script '@mysql-async/lib/MySQL.lua'` hoặc `dependencies { 'mysql-async' }`; code dùng `MySQL.Async.` / `MySQL.Sync.`; server.cfg có `mysql_connection_string` cho mysql-async.
- **Không giả định luôn có sẵn**: mysql-async là driver cũ, ít bảo trì. Resource mới nên dùng oxmysql; chỉ gặp mysql-async khi sửa resource legacy. Kiểm tra `GetResourceState('mysql-async')` trên server đích.

## Kiến thức & quy tắc

- API là **callback style**, không có `.await`: `MySQL.Async.fetchAll(query, params, cb)` lấy nhiều dòng, `fetchScalar` lấy một giá trị, `insert` lấy insert id qua cb, `execute` chạy lệnh ghi và cb nhận số dòng ảnh hưởng.
- `MySQL.Sync.` là biến thể đồng bộ giả (chặn chờ bằng coroutine) — chỉ dùng chỗ thật sự cần giá trị ngay trong luồng, tránh lạm dụng vì nó khoá luồng chờ DB.
- **Không trộn mysql-async với oxmysql trong cùng một luồng ghi/query**: mỗi driver dùng pool kết nối riêng, transaction không đi qua được cả hai, và thứ tự commit giữa hai driver không được đảm bảo. Một resource chọn một driver cho mọi truy vấn; chuyển đổi thì chuyển toàn bộ resource trong một lần sửa.
- Vẫn tham số hoá bằng `?` như oxmysql — thói quen nối chuỗi SQL tồn tại nhiều trong code cũ, khi sửa phải thay bằng tham số.
- Khi nào còn gặp: resource ESX cũ (xmas0r ESX legacy), bản fork chưa migrate. Server chạy cả hai driver cho hai nhóm resource khác nhau là bình thường, nhưng giao dịch xuyên hai resource đó không nguyên tử.
- Bảng chuyển đổi khi migrate một resource (giữ nguyên SQL và tham số `?`, chỉ đổi cách gọi):
  - `MySQL.Async.fetchAll(sql, params, cb)` → `MySQL.query.await(sql, params)`
  - `MySQL.Async.fetchScalar(sql, params, cb)` → `MySQL.scalar.await(sql, params)`
  - `MySQL.Async.insert(sql, params, cb)` → `MySQL.insert.await(sql, params)`
  - `MySQL.Async.execute(sql, params, cb)` → `MySQL.update.await(sql, params)`
  - `MySQL.Sync.*` (trả trực tiếp) → dạng `.await` tương ứng ở oxmysql, đặt trong coroutine/thread sẵn có của luồng gọi.
- Sau khi chuyển toàn bộ, gỡ dependency mysql-async khỏi fxmanifest của resource đó và test khởi động lại resource độc lập, không cần restart cả server.

## API

`MySQL.Async.fetchAll(sql, params, cb)`, `MySQL.Async.fetchScalar(sql, params, cb)`, `MySQL.Async.insert(sql, params, cb)`, `MySQL.Async.execute(sql, params, cb)`, `MySQL.Sync.fetchAll/fetchScalar/insert/execute` (trả trực tiếp).

## Ví dụ

```lua
-- code legacy với mysql-async (chỉ sửa tối thiểu khi bắt buộc duy trì bản cũ)
MySQL.Async.fetchAll('SELECT bank FROM myres_accounts WHERE citizenid = ?', { citizenid }, function(rows)
    if rows and rows[1] then print(rows[1].bank) end
end)

-- chuyển đổi từng hàm sang oxmysql (một resource đổi toàn bộ, không trộn)
local row = MySQL.single.await('SELECT bank FROM myres_accounts WHERE citizenid = ?', { citizenid })
if row then print(row.bank) end
```

## Lỗi thường gặp

- Nhồi `.await` vào API mysql-async — không tồn tại, lỗi runtime khó thấy vì callback không chạy.
- Trộn `MySQL.Async.insert` ở nửa đầu luồng và `MySQL.query.await` ở nửa sau — mất tính nguyên tử và khó debug thứ tự ghi.
- Lạm dụng `MySQL.Sync` trong event handler nóng khiến server chờ DB ngay giữa xử lý.
- Copy pattern nối chuỗi SQL từ code cũ sang resource mới.

## Checklist

- [ ] Xác định đúng driver server đang chạy  - [ ] Một resource chỉ một driver
- [ ] Khi migrate: thay toàn bộ Async/Sync, giữ nguyên tham số `?`  - [ ] Test cả nhánh lỗi DB (cb nhận nil/rỗng)

## Tham chiếu

[oxmysql](#integrations-oxmysql-skill) · [database-development](#development-database-development-skill)


---

<a id="integrations-ox-inventory-skill"></a>

<!-- src: integrations/ox_inventory/SKILL.md -->

# ox_inventory

## Mục đích

Quản lý đồ của người chơi phía server: cộng/trừ/đếm item, mở kho riêng và shop, đăng ký item dùng được — một điểm duy nhất, không tự sửa túi đồ bằng event phía client.

## Kích hoạt

- **Dấu hiệu nhận diện**: `ensure ox_inventory` trong server.cfg; gọi bằng `exports.ox_inventory:`; item khai báo trong `ox_inventory/data/items.lua` trên server đích.
- **Không giả định luôn có sẵn**: đây là inventory rời, mặc định của QBX nhưng QBCore/ESX cũng có thể cài thay thế. Kiểm tra `GetResourceState('ox_inventory')` và dạng dữ liệu túi đồ thực tế trên server trước khi code.

## Kiến thức & quy tắc

- Mọi thao tác cộng/trừ item **phải ở server** qua export. Client gửi yêu cầu (event/callback) kèm tên item/số lượng là gợi ý; server tự kiểm tra số lượng hiện có qua `GetItemCount` rồi mới `RemoveItem` (chống dup bằng cách trừ trước, cộng sau và kiểm tra giá trị trả về).
- **Metadata** là bảng gắn theo từng item cụ thể (vd giấy tờ có tên người ký): truyền khi `AddItem`, đọc lại qua `Search`/`GetInventoryItems`. Metadata phải là dữ liệu serialisable, không chứa function.
- Usable item khai báo trong `data/items.lua` của ox_inventory: mục `consume` (số lượng trừ khi dùng, `false`-ish tuỳ version cho không trừ) và `client = { event = '...' }` để bắn event client khi dùng, hoặc `server = { export = 'resource.function' }` để server chạy handler `(event, item, inventory, slot, data)`. Kiểm tra khai báo đúng cú pháp trong bản ox_inventory cài trên server.
- Stash: khai báo bằng `RegisterStash(...)` phía server (hoặc bảng stash có sẵn trong ox_inventory) rồi mở từ client bằng `openInventory('stash', id)` hoặc từ server bằng `forceOpenInventory(playerId, 'stash', id)` (bỏ qua thao tác của người chơi: tự kiểm quyền và khoảng cách trước); người chơi chỉ mở được stash hợp lệ khoảng cách trong ox_inventory kiểm tra phía server.
- Shop: khai bằng `exports.ox_inventory:RegisterShop(shopType, shopDetails)` phía server — **hai đối số**: `shopType` là chuỗi định danh loại shop, `shopDetails` là bảng `{ name, inventory = { { name, price, ... } }, locations = {...}, groups = {...} }` giống entry trong `data/shops.lua`. Shop đăng ký runtime chỉ dùng `locations` (không dùng `targets`/blip vì client-only), và phải đăng ký lại khi ox_inventory restart (nghe `onServerResourceStart`).
- Event phía client/export dùng kèm: `ox_inventory:usedItem` (client, khi dùng item) — kiểm tra tham số trong source ox_inventory của version cài, không giả định cố định.
- **Item hooks server**: cơ chế hook đăng ký phía server (vd qua export đăng ký hook trong source) đổi theo version và không có một export `ServerItems` chuẩn thống nhất ở mọi bản — kiểm tra `registerHook`/hook trong source ox_inventory đang cài trước khi dựa vào.

## API

`exports.ox_inventory:AddItem(source, name, count, metadata?, slot?)`, `RemoveItem(source, name, count, metadata?, slot?)`, `GetItemCount(source, name, metadata?)`, `Search(source, searchType, items?)`, `GetInventoryItems(source)`, `CanCarryItem(source, name, count, metadata?)`, `forceOpenInventory(playerId, type, data)`, `RegisterStash(id, label, slots, maxWeight, owner, groups, coords)`, `RegisterShop(shopType, shopDetails)`. Tham số chính xác từng hàm: đối chiếu `exports.lua`/`server.lua` trong ox_inventory version trên server.

## Ví dụ

```lua
-- server.lua: bán nước — server tự quyết giá và số lượng, client chỉ xin
RegisterNetEvent('myres:server:buyWater', function(amount)
    local src = source
    if type(amount) ~= 'number' or amount < 1 or amount > 20 then return CancelEvent() end

    local price = 50 * amount -- giá khai trong config server của resource này
    if not exports.ox_inventory:CanCarryItem(src, 'water', amount) then return end -- AddItem không tự chặn vượt trọng lượng

    local removed = exports.ox_inventory:RemoveItem(src, 'money', price)
    if not removed then return end -- không đủ tiền: không cộng item

    local ok = exports.ox_inventory:AddItem(src, 'water', amount, { fromShop = GetGameTimer() })
    if not ok then -- hoàn tiền khi cộng thất bại, tránh mất tiền oan
        exports.ox_inventory:AddItem(src, 'money', price)
    end
end)

-- server.lua: đăng ký stash riêng cho đồn cảnh sát
exports.ox_inventory:RegisterStash('policeLocker', 'Tủ đồ đồn', 60, 500000, false, { police = 0 })

-- server.lua: mở stash từ server, tự kiểm job trước
lib.addCommand('policelocker', { help = 'Mở tủ đồ đồn' }, function(source)
    local player = exports.qbx_core:GetPlayer(source)
    if not player or player.PlayerData.job.name ~= 'police' then return end
    -- thêm kiểm tra khoảng cách tới tủ đồ theo config của server
    exports.ox_inventory:forceOpenInventory(source, 'stash', 'policeLocker')
end)
```

Khai báo usable item (`ox_inventory/data/items.lua` trên server bạn quản lý):

```lua
['painkillers'] = {
    label = 'Thuốc giảm đau',
    weight = 10,
    consume = 1,
    client = { event = 'myres:client:usePainkillers' },
},
```

## Lỗi thường gặp

- Cộng item trước rồi mới trừ tiền → lỗi giữa chừng là dup đồ.
- Tin `amount` client gửi mà không giới hạn biên (âm, số lẻ, số cực lớn).
- Dùng tên item suy đoán thay vì đọc `data/items.lua` của đúng server đang chạy.
- Mở stash bằng tên tự chế không qua `RegisterStash`/khai báo có sẵn.
- Trộn qb-inventory và ox_inventory trong cùng server (hai mô hình dữ liệu khác nhau) mà không qua adapter — xem [compatibility](#development-compatibility-skill).

## Checklist

- [ ] Mọi thao tác item ở server, kiểm tra giá trị trả về  - [ ] Validate amount/khoảng cách/quyền trước khi trừ
- [ ] Hoàn nguyên khi cộng/trừ thất bại giữa chừng  - [ ] Item name/metadata đối chiếu đúng bản cài

## Tham chiếu

[qb-inventory](#integrations-qb-inventory-skill) · [security](#development-security-best-practices-skill) · [compatibility](#development-compatibility-skill)


---

<a id="integrations-ox-lib-skill"></a>

<!-- src: integrations/ox_lib/SKILL.md -->

# ox_lib

## Mục đích

Một helper dùng chung cho callback hai phía, thanh tiến trình, thông báo, hộp nhập liệu, menu ngữ cảnh, vùng và điểm tương tác — thay vì tự chế mỗi thứ một kiểu.

## Kích hoạt

- **Dấu hiệu nhận diện**: fxmanifest có `shared_script '@ox_lib/init.lua'` (hoặc `shared_scripts`), dùng global `lib` / `cache`; `server.cfg` có `ensure ox_lib`.
- **Không giả định luôn có sẵn**: ox_lib là thư viện tùy chọn, không phải một phần của framework. Kiểm tra `GetResourceState('ox_lib') == 'started'` trước khi gọi, và khai báo `dependencies { 'ox_lib' }` nếu phụ thuộc cứng.
- Code có `lib.callback`, `lib.progressBar`, `lib.notify`, `lib.zones`...

## Kiến thức & quy tắc

- Callback: server `lib.callback.register(name, function(source, ...) return ... end)`; client `lib.callback.await(name, false, ...)` — **đối số thứ 2 phía client là delay** (thường truyền `false`), không phải tham số dữ liệu.
- Server hỏi client: `lib.callback.await(name, source, ...)` — đối số thứ 2 là server id của client đích. Kết quả từ client vẫn không đáng tin.
- `lib.notify` là notify **của ox_lib** (client gọi trực tiếp, server gửi qua `TriggerClientEvent('ox_lib:notify', src, data)`): ox_lib tự render qua NUI của nó, không tự chuyển sang hệ notify của framework dù server có bridge QBX/QBCore/ESX. Muốn notify đi qua hệ framework thì gọi API framework (`exports.qbx_core:Notify`, `QBCore.Functions.Notify`, `ESX.ShowNotification`) thay vì `lib.notify`. Type hiện hành: `'info' | 'success' | 'warning' | 'error'`.
- `lib.progressBar` / `lib.progressCircle`: bản hiện tại (3.x) trả `true` khi hoàn tất, `false` khi bị huỷ; một số bản cũ nhận callback thứ hai. Kiểm tra version đang cài.
- `lib.inputDialog` trả bảng giá trị theo thứ tự hàng, hoặc `nil` khi người chơi đóng dialog.
- Zone/point có vòng đời: giữ object trả về để gọi `:remove()` khi không dùng nữa; đăng ký lại mỗi lần start sẽ trùng nếu quên remove.
- `cache.ped` / `cache.vehicle` / `cache.seat` được cập nhật sẵn trong thread của ox_lib: đọc trong vòng `Wait(0)` rẻ hơn gọi native mỗi frame, nhưng vẫn phải guard khi ped chưa tồn tại (vừa spawn).

## API

`lib.callback.register/await`, `lib.progressBar`, `lib.progressCircle`, `lib.notify`, `lib.inputDialog`, `lib.registerContext` / `lib.showContext` / `lib.hideContext`, `lib.alertDialog`, `lib.zones.poly/box/sphere`, `lib.points.new`, `lib.showTextUI` / `lib.hideTextUI`, `lib.skillCheck`, `lib.requestModel`, `lib.requestAnimDict`, `cache.playerId`, `cache.serverId`, `cache.ped`, `cache.vehicle`, `cache.seat`.

## Ví dụ

```lua
-- server.lua
lib.callback.register('myres:server:buyWater', function(source, _)
    -- TODO: validate tiền trong inventory/framework rồi mới trừ
    return true
end)

-- client.lua
local awaitOk, ok = pcall(lib.callback.await, 'myres:server:buyWater', false)
if not awaitOk or not ok then -- await throw khi callback không tồn tại/quá timeout (ox:callbackTimeout)
    lib.notify({ title = 'Lỗi', description = 'Không mua được.', type = 'error' })
    return
end

if lib.progressBar({
    duration = 2000,
    label = 'Đang uống nước...',
    useWhileDead = false,
    canCancel = true,
    disable = { move = true, car = true, combat = true },
    anim = { dict = 'mp_player_intdrink', clip = 'loop_bottle' },
}) then
    -- xong việc (nên gọi lại server để trừ item/item dùng, đừng tin client)
end

local input = lib.inputDialog('Tên nhân vật', {
    { type = 'input', label = 'Họ tên', required = true, min = 2, max = 40 },
})
if input then print(input[1]) end

lib.registerContext({
    id = 'myres_menu',
    title = 'Tuỳ chọn',
    options = {
        { title = 'Mở kho', icon = 'box', event = 'myres:client:openStash' },
        { title = 'Đóng cửa', icon = 'lock', serverEvent = 'myres:server:lockDoor' },
    },
})
lib.showContext('myres_menu')

local zone = lib.zones.box({
    coords = vec3(215.7, -810.3, 30.7),
    size = vec3(3.0, 3.0, 3.0),
    debug = false,
    onEnter = function()
        lib.showTextUI('[E] Nhấn để lấy hàng', { position = 'left-center', icon = 'hand' })
    end,
    onExit = function() lib.hideTextUI() end,
})

AddEventHandler('onResourceStop', function(res)
    if res ~= GetCurrentResourceName() then return end
    zone:remove()
    lib.hideTextUI()
    lib.hideContext()
end)
```

## Lỗi thường gặp

- `lib.callback.await(name, data)` — tưởng đối số 2 là dữ liệu, thật ra là delay; dữ liệu thật nằm từ đối số 3.
- Đăng ký zone/point mỗi lần mở menu mà không `:remove()` → vòng lặp onEnter chồng chéo.
- Dùng `cache.ped` trong lúc ped chưa spawn (đang loading) mà không kiểm tra `cache.ped and cache.ped ~= 0`.
- Gọi `lib.showContext` với id chưa `registerContext` (hoặc đã bị ghi đè bởi resource khác).
- Quên `lib.hideTextUI()` khi rời zone → text treo trên màn hình.

## Checklist

- [ ] Có `ox_lib` started + dependency trong fxmanifest  - [ ] Callback đúng chiều client/server  -
- [ ] Mọi zone/point đều có remove khi stop  - [ ] Notify/input xử lý nhánh đóng/huỷ (`nil`/`false`)

## Tham chiếu

[events-and-callbacks](#core-events-and-callbacks-skill) · [security](#development-security-best-practices-skill) · https://overextended.github.io/ox_lib/


---

<a id="integrations-ox-target-skill"></a>

<!-- src: integrations/ox_target/SKILL.md -->

# ox_target

## Mục đích

Đăng ký tương tác bằng mắt kiểu ox: theo entity/model/vùng hộp/vùng cầu, lọc theo nghề/băng nhóm và trạng thái, nhận lựa chọn qua `onSelect` hoặc event.

## Kích hoạt

- **Dấu hiệu nhận diện**: `ensure ox_target` trong server.cfg; gọi bằng `exports.ox_target:`; fxmanifest của resource có `dependencies { 'ox_target' }` hoặc dùng qua bridge của framework (QBX mặc định đi kèm).
- **Không giả định luôn có sẵn**: ox_target là hệ target rời. Server QBCore cổ điển thường dùng qb-target; một số server QBX kèm shim qb-target chuyển tiếp sang ox_target. Kiểm tra `GetResourceState('ox_target')` và gọi trực tiếp export của nó, đừng chỉ dựa vào shim.

## Kiến thức & quy tắc

- Kiểu đăng ký: `addEntity` (entity đã biết phía client), `addLocalEntity` (entity cục bộ, vd prop tự spawn), `addModel` (mọi entity cùng model), `addBoxZone` / `addSphereZone` theo toạ độ. Một số bản còn có poly zone — kiểm tra export trong version cài.
- Hàm `add*` trả về id của zone/option để gỡ sau này bằng `removeZone(id)` (vùng) — giữ id lại. Gỡ entity/model dùng hàm gỡ tương ứng truyền lại danh sách đối tượng và option.
- Mỗi option: `name` (duy nhất trong tập option), `label`, `icon` (tuỳ chọn), `distance` (tầm nhắm, khai rõ thay vì mặc định), `groups` (danh sách nghề/băng được thấy option, hoặc bảng `{ job = minGrade }`), `canInteract(entity, distance, coords, name, bone)` trả boolean, và hành động khi chọn: `onSelect(data)`, hoặc `event` (client event kèm data), `serverEvent` (server event kèm data), `export` (client export dạng `'resource.function'`), `command`. **Chỉ một action chạy**, theo thứ tự ưu tiên: `onSelect` > `export` > `event` > `serverEvent` > `command` — đặt nhiều field action trong cùng option không chạy hết.
- `data` trong `onSelect` gồm entity được nhắm (number; khi bắn `serverEvent` thì là network id), khoảng cách, toạ độ, tên option... — kiểm tra trường chính xác trong docs/source version cài.
- `groups` chỉ ẩn/hiện phía client: option server vẫn phải kiểm tra nghề/quyền lại phía server.
- Zone/entity/model đăng ký **ở client** (`exports.ox_target:add*` là export client): mỗi client tự đăng ký vùng nó cần thấy. Không có cơ chế đăng ký zone phía server để đồng bộ mọi client trong ox_target upstream — muốn mọi client cùng thấy thì mỗi client tự đăng ký với cùng tham số (thường trong shared/client init của resource).

## API

`exports.ox_target:addEntity(entities, options)`, `addLocalEntity(entity, options)`, `addModel(models, options)`, `addBoxZone({ coords, size, rotation?, options, debug? })`, `addSphereZone({ coords, radius, options, debug? })`, `removeZone(zoneId)`, và hàm gỡ entity/model tương ứng. Đối chiếu chữ ký/hàm gỡ đúng trong source ox_target bản cài.

## Ví dụ

```lua
-- client.lua
local zoneId = exports.ox_target:addBoxZone({
    coords = vec3(215.7, -810.3, 30.7),
    size = vec3(3.0, 3.0, 3.0),
    options = {
        {
            name = 'myres_openStash',
            label = 'Mở kho',
            icon = 'fa-solid fa-box',
            groups = { police = 0 },
            distance = 2.0,
            canInteract = function()
                return not LocalPlayer.state.isCuffed -- ví dụ điều kiện phía client
            end,
            onSelect = function(data)
                TriggerServerEvent('myres:server:openStash')
            end,
        },
    },
})

-- entity cụ thể (vd NPC do chính client này quản lý)
exports.ox_target:addLocalEntity(pedHandle, {
    {
        name = 'myres_talk',
        label = 'Trò chuyện',
        distance = 2.5,
        serverEvent = 'myres:server:talkNpc',
    },
})

AddEventHandler('onResourceStop', function(res)
    if res ~= GetCurrentResourceName() then return end
    exports.ox_target:removeZone(zoneId)
    -- gỡ entity target bằng hàm gỡ tương ứng, truyền lại entity/options như lúc đăng ký
end)
```

## Lỗi thường gặp

- Mất id trả về từ `addBoxZone` → không gỡ được, zone chồng mỗi lần restart.
- Đăng ký trùng `name` option trong cùng một thực thể → option sau ghi đè option trước.
- Tin `groups` là kiểm tra bảo mật — server vẫn phải kiểm tra lại khi nhận event.
- Khai `distance` quá lớn → người chơi dùng từ xa; quá nhỏ → không nhắm được.

## Checklist

- [ ] Giữ id zone/option để gỡ khi stop  - [ ] `groups`/`canInteract` chỉ để lọc hiển thị, server kiểm tra lại
- [ ] Tên option duy nhất trong mỗi tập đăng ký  - [ ] Đã đối chiếu hàm gỡ đúng version ox_target

## Tham chiếu

[qb-target](#integrations-qb-target-skill) · [compatibility](#development-compatibility-skill) · [security](#development-security-best-practices-skill)


---

<a id="integrations-oxmysql-skill"></a>

<!-- src: integrations/oxmysql/SKILL.md -->

# oxmysql

## Mục đích

Chạy SQL phía server có tham số hoá, lấy kết quả kiểu promise (`.await`) hoặc callback, và gộp nhiều lệnh ghi nguyên tử bằng transaction.

## Kích hoạt

- **Dấu hiệu nhận diện**: fxmanifest có `dependencies { 'oxmysql' }` (hoặc `dependency 'oxmysql'`); server.cfg có biến `mysql_connection_string`; code dùng global `MySQL.` hoặc `exports.oxmysql:`.
- **Không giả định luôn có sẵn**: oxmysql là driver DB rời. Nếu server dùng mysql-async thì API khác hẳn (xem mysql-async). Kiểm tra `GetResourceState('oxmysql')` ở server trước khi gọi, và đảm bảo connection string đã đặt — resource helper không tự kết nối thay.

## Kiến thức & quy tắc

- API chính là global `MySQL.*` do oxmysql bơm vào môi trường server của resource đã khai dependency: `MySQL.query.await`, `MySQL.single.await`, `MySQL.insert.await`, `MySQL.update.await`, `MySQL.scalar.await`, `MySQL.prepare.await`, `MySQL.transaction.await`. Dạng callback (không `.await`) vẫn tồn tại song song.
- Qua exports (`exports.oxmysql:query(...)`) cũng có các hàm cùng tên; cách gọi dạng `.await` qua exports cú pháp hơi khác global — kiểm tra trong docs/source oxmysql của version cài, ưu tiên dùng global `MySQL.*.await` cho dễ đọc.
- **Luôn tham số hoá** bằng dấu `?`: giá trị đi kèm trong bảng tham số, driver tự escape. Tuyệt đối không nối chuỗi SQL bằng `..` với dữ liệu người chơi (SQL injection). Placeholder `??` cho tên bảng/cột (identifier) được `query/single/scalar/insert/update` hỗ trợ (escape thành `` `tên` ``) nhưng **`prepare` cấm `??` và named placeholder** — chỉ nhận `?`. Dù hỗ trợ, identifier lấy từ dữ liệu ngoài phải whitelist trong code, không truyền thẳng.
- `insert.await` trả insert id; `update.await` trả số dòng bị ảnh hưởng; `single.await` trả một dòng hoặc `nil`; `query.await` trả bảng các dòng.
- `prepare.await(sql, params)` **thực thi ngay** truy vấn vừa prepare rồi trả kết quả (SELECT trả cột/hàng/mảng tùy số cột) — nó không trả về một statement handle để execute lại sau. Dùng cho truy vấn lặp nóng cần tốc độ prepared statement phía MySQL; chỉ dùng placeholder `?`.
- `transaction.await(queries, values?)` nhận danh sách `{ query = ..., values = {...} }` (định dạng "specific", mỗi lệnh tham số riêng; hoặc mảng string + bảng `values` dùng chung) và trả boolean thành công — cả loạt cùng commit, một lệnh lỗi thì rollback toàn bộ. Không có field `type` trong entry lệnh. Lưu ý transaction chỉ bảo đảm tính nguyên tử theo lỗi thực thi, không tự chặn nghiệp vụ (âm tiền, ghi 0 dòng vẫn commit) — xem mẫu transfer đã guard ở database-development.
- Khoá người chơi: truy vấn theo `identifier` (license, dùng chung mọi framework) hoặc `citizenid` (QBCore/QBX, theo nhân vật). Không bao giờ khoá bằng server id — id đó đổi mỗi lần vào server.
- Chỉ chạy phía **server**. Schema của resource đặt cạnh resource (file `.sql`) và tạo bảng idempotent (`CREATE TABLE IF NOT EXISTS`) lúc khởi động server-side hoặc chạy tay một lần khi triển khai — xem database-development.

## API

`MySQL.query.await(single...)`, `MySQL.single.await`, `MySQL.insert.await`, `MySQL.update.await`, `MySQL.scalar.await`, `MySQL.prepare.await`, `MySQL.transaction.await`, các dạng callback tương ứng `MySQL.query(sql, params, cb)`..., và `exports.oxmysql:query/single/insert/update/prepare/transaction`.

## Ví dụ

```lua
-- server.lua
local function getBank(citizenid)
    local row = MySQL.single.await('SELECT bank FROM myres_accounts WHERE citizenid = ?', { citizenid })
    return row and row.bank or 0
end

local function ensureAccount(citizenid, identifier)
    MySQL.insert.await(
        'INSERT IGNORE INTO myres_accounts (citizenid, identifier, bank) VALUES (?, ?, ?)',
        { citizenid, identifier, 0 }
    )
end

local function transfer(fromCitizen, toCitizen, amount)
    if type(amount) ~= 'number' or amount <= 0 then return false end
    local sender = MySQL.single.await('SELECT bank FROM myres_accounts WHERE citizenid = ?', { fromCitizen })
    if not sender or sender.bank < amount then return false end -- transaction không tự chặn âm tiền
    return MySQL.transaction.await({
        { query = 'UPDATE myres_accounts SET bank = bank - ? WHERE citizenid = ? AND bank >= ?', values = { amount, fromCitizen, amount } },
        { query = 'UPDATE myres_accounts SET bank = bank + ? WHERE citizenid = ?', values = { amount, toCitizen } },
    })
end

-- callback vẫn hợp lệ (đừng trộn hai phía trong cùng luồng khó debug)
MySQL.query('SELECT citizenid FROM myres_accounts WHERE identifier = ?', { identifier }, function(rows)
    if rows and rows[1] then print(rows[1].citizenid) end
end)
```

## Lỗi thường gặp

- Nối chuỗi `'... citizenid = "' .. citizenid .. '"'` — injection, luôn dùng `?`.
- Quên `.await` nhưng lại dùng kết quả như giá trị trả về trực tiếp (callback form trả về qua hàm cb, không return).
- Dùng trong vòng tick/loop mỗi frame thay vì cache rồi ghi định kỳ — xem performance-optimization.
- Khoá bản ghi bằng server id hoặc tên nhân vật hiển thị thay vì citizenid/identifier.
- Ghi hai bảng liên quan bằng hai lệnh rời — hỏng một nửa khi crash; dùng transaction.

## Checklist

- [ ] Mọi giá trị là tham số `?`, không nối chuỗi  - [ ] Transaction cho ghi nhiều bảng liên quan
- [ ] Khoá theo citizenid/identifier, không theo server id  - [ ] Schema có file .sql + tạo idempotent

## Tham chiếu

[mysql-async](#integrations-mysql-async-skill) · [database-development](#development-database-development-skill) · https://overextended.dev/oxmysql


---

<a id="integrations-pma-voice-skill"></a>

<!-- src: integrations/pma-voice/SKILL.md -->

# pma-voice

## Mục đích

Điều khiển thoại trong game: đổi độ xa nghe nói, đưa người chơi vào kênh radio/cuộc gọi, chỉnh thuộc tính tiếng (mix) qua export của pma-voice thay vì tự động vào Mumble.

## Kích hoạt

- **Dấu hiệu nhận diện**: `ensure pma-voice` trong server.cfg; gọi bằng `exports['pma-voice']:`; convar/khoá voice do resource này đảm nhiệm.
- **Không giả định luôn có sẵn**: voice là resource rời, quản lý cả radio của server. Kiểm tra `GetResourceState('pma-voice')` và cấu hình voice ranges trong pma-voice bản cài trước khi dựa vào số mét cụ thể.

## Kiến thức & quy tắc

- Chế độ proximity: ba mức thì thầm — thường — hét, chọn bằng `setVoiceProperty('mode', 1..3)` phía client; tầm nghe mặc định tham khảo lần lượt khoảng 2.5m / 8m / 20m nhưng **lấy đúng số trong config/voice ranges của bản cài**, không hardcode theo trí nhớ.
- Client export `setTalkingMode(mode)` cũng tồn tại ở một số bản — kiểm tra trong fxmanifest client của bản cài, chọn một cách gọi thống nhất trong resource của bạn.
- Radio: phía **server** đưa người chơi vào kênh bằng export cộng/trừ của pma-voice (vd `addPlayerToRadio(source, channel)` / `removePlayerFromRadio(source)`), phía client đặt kênh nghe hiện tại bằng export đặt kênh radio của bản cài (kênh 0 = tắt). Chữ ký chính xác từng export — kiểm tra source bản cài.
- Submix: hiệu ứng âm thanh theo ngữ cảnh (radio, điện thoại...) định nghĩa trong bản cài (thường qua thuộc tính `submix` khi đặt `setVoiceProperty('submix', ...)`, hoặc cấu hình submix riêng của resource). Tên submix có sẵn khác nhau theo version/server — kiểm tra danh sách trong pma-voice cài trên server.
- Sự kiện thay đổi mode: pma-voice có thể phát event/statebag báo chế độ giọng hiện tại — **kiểm tra trong source bản cài** (tên event/statebag và khoảng cách trạng thái), đừng giả định một tên cố định.
- Mọi thay đổi kênh radio nhạy cảm về quyền (cảnh sát kênh riêng...) đều quyết ở server: client chỉ xin, server kiểm tra job/nhóm rồi mới cộng vào kênh.

## API

Client: `exports['pma-voice']:setVoiceProperty(property, value)` (vd `'mode'`, `'submix'`), đặt kênh radio của bản cài, export chế độ nói của bản cài nếu có. Server: `addPlayerToRadio`, `removePlayerFromRadio` và các export kênh radio tương ứng của bản cài. Đối chiếu danh sách export trong `fxmanifest.lua` của pma-voice version cài.

## Ví dụ

```lua
-- client.lua: chuyển chế độ thường -> hét, rồi quay lại thường khi cần
exports['pma-voice']:setVoiceProperty('mode', 3)

-- server.lua: đưa cảnh sát vào kênh radio 1 (kiểm tra job phía server trước)
RegisterNetEvent('myres:server:joinRadio', function(channel)
    local src = source
    if type(channel) ~= 'number' or channel ~= math.floor(channel) then return CancelEvent() end
    if channel < 1 or channel > 10 then return CancelEvent() end

    -- TODO: lấy job thật của src từ framework phía server; kênh 1 chỉ dành cho cảnh sát
    exports['pma-voice']:addPlayerToRadio(src, channel)
end)

RegisterNetEvent('myres:server:leaveRadio', function()
    exports['pma-voice']:removePlayerFromRadio(source)
end)
```

## Lỗi thường gặp

- Hardcode tầm mét của ba mode theo trí nhớ thay vì config của server.
- Tin `channel` client gửi mà không kiểm tra kiểu/khoảng/nhóm được phép — ai cũng chui vào kênh cảnh sát.
- Nhầm phía: gọi export radio phía server ở client (export không tồn tại phía đó sẽ lỗi thầm).
- Giả định tên event báo mode cố định giữa các version pma-voice.

## Checklist

- [ ] Đã đọc voice ranges/config của pma-voice bản cài  - [ ] Kênh radio quyết định ở server (kiểm tra quyền)
- [ ] Validate channel là số nguyên trong khoảng  - [ ] Export đúng phía client/server

## Tham chiếu

[security](#development-security-best-practices-skill) · [compatibility](#development-compatibility-skill)


---

<a id="integrations-qb-inventory-skill"></a>

<!-- src: integrations/qb-inventory/SKILL.md -->

# qb-inventory

## Mục đích

Thêm/bớt/đọc đồ của người chơi theo mô hình slot của QBCore: mỗi vị trí ô đồ giữ một bản ghi `name/amount/info`, dùng được qua cơ chế usable-item của framework.

## Kích hoạt

- **Dấu hiệu nhận diện**: `ensure qb-inventory` trong server.cfg; gọi bằng `exports['qb-inventory']:`; item lấy từ `QBCore.Shared.Items`.
- **Không giả định luôn có sẵn**: qb-inventory là inventory rời theo kiểu QBCore cổ điển. QBX mặc định dùng ox_inventory; server QBX chạy qb-inventory thường là cấu hình đã thay inventory kèm adapter. Kiểm tra `GetResourceState('qb-inventory')` và bản fork đang cài trước khi dùng API ở dưới.

## Kiến thức & quy tắc

- Mô hình dữ liệu khác ox_inventory: **theo slot** (ô 1..N), số lượng tên là `amount` (không phải `count` như ox), metadata tên là `info` (không phải `metadata`). Item đi theo từng ô; cùng tên item có thể nằm nhiều ô nếu `info` khác.
- Nguồn item là `QBCore.Shared.Items[name]` (label/weight/type/useable/image...) do qb-core định nghĩa ở `qb-core/shared/items.lua`. Item không có trong bảng này sẽ lỗi/không hiển thị đúng. Trên QBX, bảng item nằm ở qbx_core qua lớp tương thích — kiểm tra nguồn thực tế trên server.
- Usable item đăng ký ở tầng framework: `QBCore.Functions.CreateUseableItem(name, function(source, item) ... end)` (lưu ý chính tả `Useable`). qb-inventory chỉ gọi handler này khi người chơi dùng item từ túi.
- Mở túi theo loại: shop / stash / trunk / glovebox được mở qua event/export của qb-inventory theo `type` kèm tên/data (vd shop theo tên shop, trunk theo biển số). Tên event và chữ ký export khác nhau giữa bản gốc QBCore và các fork — kiểm tra `client/main.lua` + `server/main.lua` của bản cài.
- Thêm/bớt item kiểm tra giá trị trả về: `AddItem` có thể thất bại khi túi đầy; luôn xử lý nhánh thất bại phía server trước khi trừ tiền/thưởng.
- Persistent: túi đồ của QBCore nằm trong dữ liệu player của framework (lưu khi thoát/lưu định kỳ), không phải bảng riêng như ox_inventory. Đừng ghi trực tiếp vào cột items.

## API

`exports['qb-inventory']:AddItem(source, item, amount, slot?, info?)` → boolean, `exports['qb-inventory']:RemoveItem(source, item, amount, slot?)` → boolean, `GetItemByName(source, name)`, `GetItemsByName(source, name)` (trả mọi ô trùng tên; chữ ký có thể khác giữa các fork — kiểm tra source bản cài), `GetItemBySlot(source, slot)`, mở túi theo type (shop/stash/trunk/glovebox) qua export/event tương ứng của bản cài.

## Ví dụ

```lua
-- server.lua
local QBCore = exports['qb-core']:GetCoreObject() -- QBX: dùng bridge của qbx_core nếu có

RegisterNetEvent('myres:server:giveWater', function(amount)
    local src = source
    if type(amount) ~= 'number' or amount < 1 or amount > 20 then return CancelEvent() end
    amount = math.floor(amount)

    local itemData = QBCore.Shared.Items['water']
    if not itemData then return end -- item chưa khai trong shared items

    local added = exports['qb-inventory']:AddItem(src, 'water', amount, nil, { batch = 'A1' })
    if not added then
        TriggerClientEvent('myres:client:notify', src, 'Túi đã đầy.', 'error')
    end
end)

-- usable item: đăng ký ở tầng framework, qb-inventory gọi khi dùng từ túi
QBCore.Functions.CreateUseableItem('painkillers', function(src, item)
    -- server tự xử lý hiệu ứng; client chỉ nhận event thông báo nếu cần
    TriggerClientEvent('myres:client:heal', src)
end)
```

## Lỗi thường gặp

- Gọi nhầm kiểu ox_inventory: `count`/`metadata` thay vì `amount`/`info`.
- Giả định một tên item chỉ nằm một ô — thực tế tách theo `info` khác nhau và theo slot.
- Tạo item mới chỉ sửa túi đồ mà quên khai trong `QBCore.Shared.Items`.
- Trộn hai inventory trên một server: framework lưu túi theo kiểu này, resource khác đọc kiểu kia → mất đồ/dup.

## Checklist

- [ ] Đúng bản qb-inventory đang cài (đối chiếu export thật)  - [ ] Item có trong Shared.Items
- [ ] Xử lý nhánh AddItem thất bại (túi đầy)  - [ ] Không ghi trực tiếp cột items của framework

## Tham chiếu

[ox_inventory](#integrations-ox-inventory-skill) · [compatibility](#development-compatibility-skill) · [security](#development-security-best-practices-skill)


---

<a id="integrations-qb-target-skill"></a>

<!-- src: integrations/qb-target/SKILL.md -->

# qb-target

## Mục đích

Đăng ký điểm tương tác bằng mắt (eye icon + label): vùng hộp cố định, entity cụ thể, model hoặc entity cục bộ — rồi gỡ đúng khi không dùng nữa.

## Kích hoạt

- **Dấu hiệu nhận diện**: `ensure qb-target` trong server.cfg; gọi bằng `exports['qb-target']:`; zone có `icon` kiểu Font Awesome và `label`.
- **Không giả định luôn có sẵn**: qb-target là hệ target của QBCore cổ điển. QBX mặc định dùng ox_target, nhưng thường kèm một resource tương thích đóng vai `qb-target` để resource cũ gọi API này vẫn chạy — shim đó có thể chuyển tiếp sang ox_target. Kiểm tra `GetResourceState('qb-target')` và bản chất của resource mang tên đó trên server trước khi dựa vào hành vi chi tiết.

## Kiến thức & quy tắc

- Ba kiểu đăng ký chính: `AddBoxZone` theo toạ độ cố định, `AddTargetEntity` theo entity/handle đã biết, `AddLocalEntity` theo entity cục bộ trên máy client, `AddTargetModel` theo model (mọi thực thể cùng model đều có target).
- Mỗi option có: `type` (`client` chạy `action(entity)` tại client, `server` bắn server event, `command`, `event`), `event` (tên event tương ứng), `icon`, `label`, và `canInteract(entity)` trả boolean để ẩn/hiện theo trạng thái (đã mở khoá, đang bị còng...).
- `action` của option `client` nhận entity được nhắm. Option `server` gửi kèm entity lên server — server vẫn phải tự kiểm tra khoảng cách và quyền, entity handle client gửi không đáng tin.
- `distance` trong targetOptions giới hạn tầm nhắm (mặc định khoảng vài mét tuỳ version — luôn khai rõ).
- Gỡ zone bằng `RemoveZone(name)`; gỡ entity target bằng `RemoveTargetEntity(entities, options)` — chữ ký gỡ có thể khác giữa bản gốc và shim tương thích, kiểm tra source bản cài. Quên gỡ khi resource stop → target ma còn lại tới khi restart resource target.
- Thêm zone trùng tên sẽ ghi đè/mất zone cũ tuỳ bản cài: đặt tên duy nhất theo resource của bạn (`myres:...`).

## API

`exports['qb-target']:AddBoxZone(name, center, length, width, zoneOptions, targetOptions)`, `AddTargetEntity(entities, targetOptions)`, `AddLocalEntity(entity, targetOptions)`, `AddTargetModel(models, targetOptions)`, `RemoveZone(name)`, `RemoveTargetEntity(...)`. Đối chiếu chữ ký trong source qb-target/shim bản cài.

## Ví dụ

```lua
-- client.lua
exports['qb-target']:AddBoxZone('myres_shopCounter', vec3(25.0, -1347.0, 29.5), 1.5, 1.5, {
    name = 'myres_shopCounter',
    debugPoly = false,
    minZ = 28.5,
    maxZ = 30.5,
}, {
    options = {
        {
            type = 'client',
            event = 'myres:client:openShop',
            icon = 'fas fa-cart-shopping',
            label = 'Mua nước',
            canInteract = function() return true end,
        },
        {
            type = 'server',
            event = 'myres:server:askNpc',
            icon = 'fas fa-comments',
            label = 'Trò chuyện',
        },
    },
    distance = 2.5,
})

AddEventHandler('onResourceStop', function(res)
    if res ~= GetCurrentResourceName() then return end
    exports['qb-target']:RemoveZone('myres_shopCounter')
end)
```

## Lỗi thường gặp

- Quên `RemoveZone` khi stop → lần start sau chồng zone trùng tên.
- Đặt `minZ/maxZ` sai khiến zone không bao giờ hiện (label ở tầng cao/thấp hơn thực tế).
- Tin entity/arg từ option `server` mà không kiểm tra khoảng cách phía server.
- Nhầm với ox_target: cú pháp option của hai hệ khác nhau hoàn toàn — xem ox_target.

## Checklist

- [ ] Tên zone duy nhất theo resource  - [ ] Có RemoveZone/RemoveTargetEntity khi stop
- [ ] Server tự validate khi nhận event từ option server  - [ ] Đã xác nhận bản qb-target thật hay shim tương thích

## Tham chiếu

[ox_target](#integrations-ox-target-skill) · [compatibility](#development-compatibility-skill) · [security](#development-security-best-practices-skill)


---

<a id="development-compatibility-skill"></a>

<!-- src: development/compatibility/SKILL.md -->

# Compatibility

## Mục đích

Một resource chạy đúng trên framework đích (hoặc nhiều framework) mà không vỡ vì giả định inventory/target/appearance/notify cố định.

## Kích hoạt

Resource cần chạy trên hơn một framework; chuyển server từ QBCore sang QBX (hoặc ngược lại); hoặc thêm integration mới (inventory/target...) vào server sẵn có.

## Kiến thức & quy tắc

- **Ma trận tham khảo** (mức mặc định phổ biến, luôn kiểm tra thực tế trên server đích):

| Integration | QBX (qbx_core) | QBCore (qb-core) | ESX (es_extended) |
|---|---|---|---|
| ox_lib | Mặc định, dùng trực tiếp | Chạy được độc lập | Chạy được độc lập |
| ox_inventory | Mặc định | **Không hỗ trợ chính thức** — ox_inventory hiện hành không có bridge QBCore (chỉ esx/qbx/ox/nd); giữ qb-inventory, chỉ dùng ox khi server đã cài fork/bản có bridge QBCore và đã kiểm chứng source | Cài thay được khi es_extended bản cài công bố hỗ trợ qua config |
| qb-inventory | **Không mặc định** — cần thay inventory kèm adapter/fork tương thích QBX, kiểm tra kỹ | Mặc định cổ điển | Cũ/khó thay, thường không dùng |
| illenium-appearance | Có bridge | Có bridge | Có bridge (mức hỗ trợ theo bản cài) |
| qb-target | Thường qua shim tương thích (ox_target đứng sau) | Mặc định cổ điển | Thường dùng target riêng/ox_target tuỳ server |
| ox_target | Mặc định | Cài thay được | Cài thay được |
| pma-voice | Độc lập framework | Độc lập | Độc lập |
| oxmysql | Server-side, độc lập framework | Độc lập | Độc lập |

- **Bridge qb-core của QBX**: qbx_core có lớp tương thích mô phỏng qb-core (nhiều resource QBCore cũ chạy không sửa nhờ các hàm/export tương đương `qb-core`). Mức bao phủ cụ thể (hàm nào được mô phỏng, callback nào tương thích) — **kiểm tra trong docs/source qbx_core của version cài trên server**, không giả định 100%.
- Ngay cả khi bridge giúp chạy, dữ liệu vẫn khác mô hình: QBX lưu túi đồ bằng ox_inventory (cột riêng), QBCore lưu trong dữ liệu player của framework. Resource tự ghi DB phụ thuộc citizenid/identifier sai hệ là mất dữ liệu.
- Callback/event: vẫn phải cùng hệ hai phía như core quy định (ox_lib vs ESX vs QBCore) — bridge không tự chuyển hệ callback của resource bạn sang hệ khác.
- **Khi nào viết adapter**: khi (a) resource phải chạy thật trên ≥2 framework, (b) inventory/target/appearance khác nhau theo nguồn cài, hoặc (c) tên job/item hai server không trùng. Một module adapter nội bộ gom mọi gọi framework-specific về một giao diện chung — phần nghiệp vụ không biết framework nào đứng sau.
- Không bao giờ gọi trực tiếp API của inventory/target "hy vọng server có" rải rác khắp code; gom ở adapter và guard bằng `GetResourceState`.
- Nhận diện runtime: `GetResourceState('qbx_core')`, `GetResourceState('qb-core')`, `GetResourceState('es_extended')`, `GetResourceState('ox_inventory')`... trước khi chọn nhánh adapter; ưu tiên kiểm tra integration thực tế (inventory nào đang started) hơn nhãn framework.
- Khác biệt cấu hình thường gặp khi chuyển server: tên job/grade, tên item, tiền tệ/ngân hàng, kênh radio, định danh người chơi (citizenid vs identifier) — tất cả đưa vào config của resource, không hardcode tên theo một server.

## API

`GetResourceState`, module adapter nội bộ của resource (`shared/adapter.lua` hoặc tương đương phía server), export của từng integration theo nhánh đã chọn.

## Ví dụ

```lua
-- server/adapter.lua: gom khác biệt inventory sau một giao diện dùng chung.
-- Adapter chứa lời gọi export SERVER nên phải là file server-only, không đặt ở shared/
-- (bản client của cùng shared file không gọi được export server).
local Adapter = {}

-- Kiểm tra trạng thái runtime MỖI lần gọi, không cache một lần lúc start:
-- thứ tự start đổi hoặc inventory restart sau đó sẽ làm cache kẹt ở nhánh sai vĩnh viễn.
function Adapter.addItem(src, itemName, amount, metadata)
    if GetResourceState('ox_inventory') == 'started' then
        return exports.ox_inventory:AddItem(src, itemName, amount, metadata)
    end
    -- qb-inventory: metadata đổi tên thành info, và kiểm tra hàm thật trong bản cài
    return exports['qb-inventory']:AddItem(src, itemName, amount, nil, metadata)
end

function Adapter.getItemCount(src, itemName, metadata)
    if GetResourceState('ox_inventory') == 'started' then
        return exports.ox_inventory:GetItemCount(src, itemName, metadata)
    end
    local ok, item = pcall(function() return exports['qb-inventory']:GetItemByName(src, itemName) end)
    return ok and item and item.amount or 0
end

return Adapter
```

```lua
-- server/main.lua: nghiệp vụ chỉ gọi adapter, không biết ox hay qb đứng sau.
-- Nạp: hoặc khai server/adapter.lua trực tiếp trong server_scripts trước main.lua rồi dùng
-- bảng Adapter toàn cục của resource, hoặc dùng require của ox_lib (file phải nằm trong
-- `files` trong fxmanifest). `dofile` bị sandbox hạn chế phía client — không coi là tương đương.
```

## Lỗi thường gặp

- Giả định "QBX có bridge qb-core nên mọi API QBCore đều chạy" — bridge có giới hạn theo version, vẫn phải test đường chính của resource trên server đích.
- Hardcode tên job/item/citizenid của server mẫu vào code dùng cho nhiều server.
- Trộn ox_inventory và qb-inventory trên một server mà không qua adapter — xem ox_inventory/qb-inventory.
- Chọn adapter theo tên framework thay vì integration thật đang started trên máy.

## Checklist

- [ ] Đã test luồng chính trên đúng framework + integration của server đích  - [ ] Kiểm tra mức bridge qb-core của qbx_core bản cài
- [ ] Config chứa job/item/định danh theo từng server  - [ ] Mọi gọi framework-specific gom sau adapter + `GetResourceState` guard

## Tham chiếu

[ox_inventory](#integrations-ox-inventory-skill) · [qb-inventory](#integrations-qb-inventory-skill) · [illenium-appearance](#integrations-illenium-appearance-skill) · [events-and-callbacks](#core-events-and-callbacks-skill)


---

<a id="development-database-development-skill"></a>

<!-- src: development/database-development/SKILL.md -->

# Database Development

## Mục đích

Dữ liệu người chơi tồn tại qua restart, không mất/không dup khi lỗi, và không làm nghẽn server vì truy vấn trong vòng lặp.

## Kích hoạt

Cần thêm bảng mới, thêm cột, viết query đọc/ghi nghiệp vụ (tiền, đồ, xe, ngoại hình...), hoặc sửa schema của resource đã triển khai.

## Kiến thức & quy tắc

- **Phân quyền dữ liệu**: bảng tài khoản/nhân vật thuộc framework (ESX/QBCore/QBX) — resource của bạn **không sửa cấu trúc** bảng đó. Resource tự có bảng tiền tố riêng (vd `myres_accounts`, `myres_vehicles`) nằm cạnh code resource (thư mục `sql/`), triển khai bằng file `.sql` chạy tay hoặc tạo idempotent lúc start phía server.
- Khoá người chơi: `identifier` (license) là định danh tài khoản dùng chung mọi framework; `citizenid` (QBCore/QBX) là định danh nhân vật hiện tại. Bảng gắn với nhân vật dùng `citizenid` làm UNIQUE; bảng gắn với tài khoản dùng `identifier`. Không bao giờ khoá bằng server id hay tên hiển thị.
- Tham số hoá bắt buộc: mọi giá trị biến là `?`. Tên bảng/cột cố định trong code, không bao giờ nhận từ client.
- Ghi nhiều bảng liên quan (trừ tiền + ghi log + cộng điểm) gói trong **transaction** — thành công tất cả hoặc không gì cả.
- Index đặt trên cột dùng trong `WHERE`/`JOIN`/`ORDER BY` thường xuyên; UNIQUE constraint cho khoá nghiệp vụ (một citizenid một dòng...). Thiếu index là nguyên nhân phổ biến nhất khiến query chậm khi server đông.
- Trường truy vấn được để cột riêng; JSON chỉ cho dữ liệu không bao giờ lọc theo (metadata item, appearance). Muốn tìm kiếm/lọc thì phải có cột thật.
- **Không query trong loop/tick**: đọc vào cache lúc load/đổi, ghi định kỳ (autosave mỗi vài phút) và lúc người chơi rời (`playerDropped`). Query trong `Wait(0)` là tự giết server.
- Ghi hàng loạt bằng một lệnh nhiều dòng (`VALUES (?,?), (?,?)`) hoặc transaction thay vì vòng lặp insert từng dòng.
- Charset `utf8mb4` cho tên tiếng Việt có dấu; đặt kiểu tiền là INT (xu) để tránh lỗi float, hoặc DECIMAL nếu bắt buộc — nhất quán một kiểu trong resource.
- Migration an toàn trên server đang chạy: lệnh idempotent (`CREATE TABLE IF NOT EXISTS`; thêm cột phải kiểm tra tồn tại trước — vd truy vấn `INFORMATION_SCHEMA` hoặc bảng phiên bản schema tự quản). Không `DROP`/đổi tên cột trên dữ liệu thật mà không có kế hoạch rollback và sao lưu.

## API

Phía server: oxmysql `MySQL.query/single/insert/update/scalar/prepare/transaction` với `.await` (xem oxmysql); tương đương callback ở mysql-async cho resource legacy.

## Ví dụ

```sql
-- sql/schema.sql (chạy một lần khi triển khai; tạo idempotent an toàn chạy lại)
CREATE TABLE IF NOT EXISTS `myres_accounts` (
  `citizenid` VARCHAR(50) NOT NULL,
  `identifier` VARCHAR(80) NOT NULL,
  `bank` INT NOT NULL DEFAULT 0,
  `updated_at` TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`citizenid`),
  UNIQUE KEY `uq_identifier` (`identifier`),
  KEY `idx_bank` (`bank`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
```

```lua
-- server.lua: tạo bảng idempotent lúc start (chạy phía server, log rõ khi lỗi)
CreateThread(function()
    local ok, err = pcall(function()
        MySQL.query.await([[
            CREATE TABLE IF NOT EXISTS `myres_accounts` (
                `citizenid` VARCHAR(50) NOT NULL,
                `identifier` VARCHAR(80) NOT NULL,
                `bank` INT NOT NULL DEFAULT 0,
                PRIMARY KEY (`citizenid`),
                UNIQUE KEY `uq_identifier` (`identifier`)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        ]])
    end)
    if not ok then print(('[myres] schema lỗi: %s'):format(err)) end
end)

-- ghi nguyên tử: entity của resource là citizenid, không phải server id
-- LƯU Ý: transaction.await chỉ bảo đảm cả hai lệnh cùng commit/rollback theo lỗi thực thi,
-- KHÔNG tự chặn trừ quá số dư. Phải kiểm tra số dư + người nhận tồn tại trước, và
-- thêm điều kiện `bank >= ?` vào lệnh trừ để hai lớp chặn độc lập với nhau.
local function transfer(fromCitizen, toCitizen, amount)
    if type(amount) ~= 'number' or amount <= 0 then return false end

    local sender = MySQL.single.await('SELECT bank FROM myres_accounts WHERE citizenid = ?', { fromCitizen })
    if not sender or sender.bank < amount then return false end
    local recipient = MySQL.single.await('SELECT citizenid FROM myres_accounts WHERE citizenid = ?', { toCitizen })
    if not recipient then return false end

    return MySQL.transaction.await({
        { query = 'UPDATE myres_accounts SET bank = bank - ? WHERE citizenid = ? AND bank >= ?', values = { amount, fromCitizen, amount } },
        { query = 'UPDATE myres_accounts SET bank = bank + ? WHERE citizenid = ?', values = { amount, toCitizen } },
    })
end
```

## Lỗi thường gặp

- Thêm cột bằng `ALTER` mù lúc resource start — lần start thứ hai lỗi `Duplicate column` làm resource chết giữa chừng.
- Query trong tick/loop hoặc trong vòng lặp người chơi → nghẽn DB khi đông người.
- Khóa bảng nghiệp vụ bằng server id → restart là mất dấu vết.
- Nối chuỗi SQL với dữ liệu người chơi (injection, mất dữ liệu toàn bảng).
- Hai lệnh ghi liên quan chạy rời — crash giữa chừng để lại nửa giao dịch.

## Checklist

- [ ] Bảng mới có tiền tố resource, file .sql idempotent  - [ ] UNIQUE + index trên cột khoá/lọc chính
- [ ] Mọi giá trị tham số `?`, ghi liên quan bằng transaction  - [ ] Không query trong loop; cache + autosave có chu kỳ

## Tham chiếu

[oxmysql](#integrations-oxmysql-skill) · [mysql-async](#integrations-mysql-async-skill) · [performance-optimization](#development-performance-optimization-skill)


---

<a id="development-performance-optimization-skill"></a>

<!-- src: development/performance-optimization/SKILL.md -->

# Performance Optimization

## Mục đích

Resource nhẹ khi idle, chỉ tốn tài nguyên lúc thật sự có tương tác — đo trước, tối ưu sau, không đoán mò.

## Kích hoạt

Resmon (F8) báo resource tốn ms cao; FPS tụt khi ở gần khu vực của resource; cần review vòng lặp `Wait(0)`, polling toạ độ/phím, hoặc spawn prop/entity.

## Kiến thức & quy tắc

- **Đo trước tối ưu sau**: mở resmon (F8) ghi số ms idle và lúc tương tác; tối ưu xong đo lại. Không có số trước/sau là không biết mình có giúp gì không.
- Vòng lặp chính (client) luôn có hai tốc độ: xa mục tiêu thì `Wait(500)`–`Wait(1000)` chỉ kiểm tra khoảng cách rẻ; gần mục tiêu mới xuống `Wait(0)` xử lý phím/hiển thị. Không bao giờ `Wait(0)` vô điều kiện cho polling toàn cục.
- Ưu tiên sự kiện thay polling: ox_lib `lib.zones` (`onEnter`/`onExit`/`inside`) và `lib.points` đã tự quản lý việc kiểm tra khoảng cách — dùng chúng thay cho vòng tự tính khoảng cách mỗi frame.
- `cache.ped` của ox_lib (khi ox_lib started) rẻ hơn gọi `PlayerPedId()` mỗi frame và tự cập nhật khi respawn/đổi model; vẫn kiểm tra ped tồn tại trước khi đọc toạ độ.
- Trong vòng nóng, so sánh khoảng cách bằng bình phương (`dx*dx + dy*dy + dz*dz < r*r`) để tránh căn bậc hai; `#(a - b)` đã là độ dài thật (có căn bậc hai) — chỉ dùng khi cần giá trị khoảng cách thật.
- Entity/prop: chỉ spawn khi người chơi tới gần (stream in), xoá khi rời xa hoặc resource dừng. Prop tồn tại vĩnh viễn ở mọi vị trí "phòng khi cần" là phí bộ nhớ và network.
- Tái sử dụng bảng (table) trong vòng lặp thay vì tạo bảng mới mỗi frame; tránh nối chuỗi/gọi `string.format` trong tick.
- In debug: `print` liên tục trong vòng lặp tự nó đã tốn và làm bẩn console; bọc log sau cờ debug trong config (vd `Config.Debug = false`) và tắt khi ship.
- Server: không chạy vòng lặp duyệt toàn bộ người chơi mỗi tick để làm việc có thể kích hoạt bằng event; việc định kỳ làm bằng một `CreateThread` duy nhất với `Wait` thưa (vài giây–phút) rồi xử lý thay đổi. CfxLua không có `SetInterval` (chỉ có `SetTimeout` một lần) — đừng gọi hàm không tồn tại.

## API

`CreateThread` + `Wait(ms)`, ox_lib `cache.ped/vehicle/seat`, `lib.zones.*` (`onEnter/onExit/inside`), `lib.points.new(...)`, resmon F8, `GetGameTimer()` để đo đoạn xử lý.

## Ví dụ

```lua
-- client.lua: polling hai tốc độ — rẻ khi xa, Wait(0) chỉ khi thật sự gần
local targetCoords = vec3(215.7, -810.3, 30.7)

CreateThread(function()
    while true do
        local ped = cache.ped
        if ped and ped ~= 0 then
            local coords = GetEntityCoords(ped)
            local dist = #(coords - targetCoords)
            if dist < 5.0 then
                -- vùng tác động: xử lý ở nhịp frame
                if IsControlJustReleased(0, 38) then -- E
                    TriggerServerEvent('myres:server:interact')
                end
                Wait(0)
            else
                Wait(500) -- xa: kiểm tra lại sau 500ms
            end
        else
            Wait(500)
        end
    end
end)

-- đo đoạn xử lý bằng cờ debug (tắt khi ship)
local t0 = GetGameTimer()
-- ... việc cần đo ...
if Config.Debug then
    print(('[myres] xử lý hết %dms'):format(GetGameTimer() - t0))
end
```

Thay polling bằng zone khi chỉ cần biết vào/ra (nhẹ hơn hẳn):

```lua
local zone = lib.zones.box({
    coords = targetCoords,
    size = vec3(4.0, 4.0, 3.0),
    onEnter = function() lib.showTextUI('[E] Tương tác') end,
    onExit = function() lib.hideTextUI() end,
})
```

## Lỗi thường gặp

- `Wait(0)` loop toàn cục chỉ để chờ phím/tọa độ — resmon đỏ ngay cả khi đứng xa.
- Cache `PlayerPedId()` một lần ngoài vòng lặp → ped cũ sau respawn, xử lý sai chỗ.
- Spawn prop cố định ở mọi điểm khi resource start thay vì stream theo khoảng cách.
- In log mỗi frame/"mỗi lần lặp" → tự tạo lag và rác console.
- Tối ưu mò không đo: sửa vòng lặp xong không mở resmon kiểm chứng.

## Checklist

- [ ] Đã có số resmon trước/sau  - [ ] Mọi vòng lặp đều có nhánh `Wait` lớn khi idle
- [ ] Ưu tiên zone/point/event thay polling  - [ ] Prop/entity được xoá khi rời xa/stop; debug print sau cờ

## Tham chiếu

[ox_lib](#integrations-ox-lib-skill) · [fivem-fundamentals](#core-fivem-fundamentals-skill) · [database-development](#development-database-development-skill)


---

<a id="development-resource-development-skill"></a>

<!-- src: development/resource-development/SKILL.md -->

# Resource Development

## Mục đích

Một resource chạy được, gỡ được khi dừng, có cấu hình và ngôn ngữ tập trung — thay vì một file `client.lua` khổng lồ khó bảo trì.

## Kích hoạt

Code nằm trong thư mục có `fxmanifest.lua`; cần thêm file mới, thêm dependency, tách client/server/shared, hoặc tạo resource từ đầu.

## Kiến thức & quy tắc

- **Dấu hiệu nhận diện resource**: thư mục chứa `fxmanifest.lua`; được nạp bằng `ensure <tên>` / `start <tên>` trong server.cfg; tên resource = tên thư mục (đổi tên thư mục là đổi tên resource — URL NUI và endpoint phụ thuộc tên này).
- Cấu trúc chuẩn:

```
myres/
  fxmanifest.lua
  client/    -- main.lua, ... (chạy trên máy người chơi)
  server/    -- main.lua, ... (chạy trên server, quyết định mọi thứ nhạy cảm)
  shared/    -- config.lua, enums dùng chung (không chứa bí mật/kết nối DB)
  locales/   -- en.json, vi.json (nếu dùng ox_lib locale)
  web/       -- chỉ khi có NUI
  sql/       -- file schema migrations của resource (chạy tay/idempotent khi triển khai)
```

- fxmanifest tối thiểu: `fx_version 'cerulean'`, `game 'gta5'`, `author/description/version`, danh sách scripts theo phía, `files {}` + `ui_page` nếu có NUI, `dependencies {}` khai rõ resource bắt buộc (ox_lib, framework...). Không cần thêm `lua54 'yes'`: FiveM đã chạy mọi Lua script ở 5.4 (5.3 bị loại bỏ từ 06/2025) — dòng này hiện là deprecated/no-op, giữ lại chỉ khi file cũ đã có (xem core/lua-development).
- `shared_scripts` chạy cả hai phía: chỉ đặt config/hàm thuần không đụng native riêng phía và **không đặt chuỗi kết nối DB hay webhook bí mật ở shared** (shared đi xuống client).
- Config tập trung ở `shared/config.lua` dạng bảng `Config`, mọi giá trị số/tên item/job đọc từ đó; hai phía không tự định nghĩa hằng số lệch nhau.
- Locale: chọn một hệ — `lib.locale()` của ox_lib với `locales/*.json` (khuyên dùng khi ox_lib đã có), hoặc hệ locale của framework; không trộn hai hệ trong một resource. Key đặt theo ngữ cảnh (vd `shop.not_enough_money`).
- Thứ tự khởi động: khai dependency trong fxmanifest là cách đúng để FiveM chờ resource kia start trước; con số thứ tự trong server.cfg (`ensure ox_lib` trước resource dùng nó) vẫn nên giữ cho dễ đọc log.
- Export của chính bạn: cách runtime `exports('id', fn)` (hàm local cũng được) là khuyến nghị; khai `exports { 'id' }` trong fxmanifest chỉ export được **hàm global** cùng phía (phía server dùng `server_exports`). Consumer gọi `exports.myres:id(...)`.

## API

`fxmanifest.lua` (khai scripts/dependencies/ui_page/files/exports), `GetCurrentResourceName()`, `GetResourceState(name)`, `lib.locale()` nếu dùng ox_lib.

## Ví dụ

```lua
-- fxmanifest.lua
fx_version 'cerulean'
game 'gta5'

author 'My Team'
description 'My resource'
version '1.0.0'

shared_scripts {
    'shared/config.lua',
}

client_scripts {
    'client/main.lua',
}

server_scripts {
    'server/main.lua',
}

dependencies {
    'ox_lib',
    'oxmysql',
}
```

```lua
-- shared/config.lua
Config = Config or {}

Config.Shop = {
    item = 'water',
    price = 50,
    maxAmount = 20,
}

-- locale nếu dùng ox_lib: locales/vi.json chứa:
-- { "shop.not_enough_money": "Bạn không đủ tiền." }
-- client: lib.notify({ title = locale('shop.not_enough_money') }) // sau lib.locale() lúc start
```

Quy trình tạo resource mới: (1) tạo thư mục + fxmanifest rỗng chạy được; (2) tách client/server/shared với config tập trung; (3) thêm dependency + `ensure` đúng thứ tự; (4) thêm locale/config; (5) test `ensure` → dừng → chạy lại không lỗi và không sót state (zone/focus/point).

## Lỗi thường gặp

- Đặt config có bí mật (connection string, webhook) ở shared/client — lộ ra mọi máy người chơi.
- Quên khai `dependencies` → resource chạy trước ox_lib/framework rồi lỗi khó hiểu lúc restart server.
- Client và server tự khai hằng số giá/giá trị khác nhau → lệch logic, exploit.
- Đổi tên thư mục resource sau khi đã cứng URL NUI/endpoint ở nơi khác.

## Checklist

- [ ] Cấu trúc client/server/shared tách rõ, config tập trung  - [ ] dependencies khai đủ trong fxmanifest
- [ ] Bí mật chỉ ở server (server.cfg convar / file server-only)  - [ ] Restart resource không lỗi, không sót dọn dẹp

## Tham chiếu

[fxmanifest](#core-fxmanifest-skill) · [resource-architecture](#core-resource-architecture-skill) · [ui-nui-development](#development-ui-nui-development-skill)


---

<a id="development-security-best-practices-skill"></a>

<!-- src: development/security-best-practices/SKILL.md -->

# Security Best Practices

## Mục đích

Client bị sửa hoàn toàn là giả định gốc: máy người chơi có thể bắn event giả, gửi số âm, giá tự chế. Server là nơi duy nhất quyết định tiền, đồ và quyền.

## Kích hoạt

Mọi `RegisterNetEvent` phía server, `lib.callback.register`, export server nhận tham số từ người chơi, hoặc luồng cộng/trừ tiền và item.

## Kiến thức & quy tắc

- **Server authoritative**: số tiền, giá, quyền sở hữu, kết quả tính toán đều do server tự lấy từ config/DB/túi đồ thật. Client gửi lên tối đa là "tôi muốn làm X với tham số Y" — server tự tính lại giá trị thật.
- Validate mọi tham số event theo thứ tự: (1) kiểu dữ liệu (`type(x) == 'number'/'string'`...), (2) khoảng hợp lệ (số nguyên, không âm, trần tối đa theo nghiệp vụ), (3) người gửi hợp lệ qua `source` — không bao giờ nhận server id từ tham số client gửi.
- Kiểm tra **khoảng cách vật lý**: lấy toạ độ ped của `source` bằng `GetEntityCoords(GetPlayerPed(source))` phía server và so với toạ độ điểm tương tác, cho phép sai số nhỏ vì độ trễ mạng (vd lệch vài mét). Bỏ qua bước này là mở cửa teleport-mua-bán.
- Kiểm tra **quyền**: nghề/nhóm/grade lấy từ framework phía server (dữ liệu player server quản lý), không tin job/grade client tự khai.
- **Rate limit**: một người chơi một thao tác tối thiểu cách nhau theo thời gian (lưu `GetGameTimer()` của lần cuối theo từng `source`), dọn bảng khi `playerDropped`. Event thưởng mà không throttle là máy in tiền.
- Chống dup: trừ trước cộng sau và kiểm tra giá trị trả về của inventory (`RemoveItem` xong mới `AddItem`); nếu cộng thất bại thì hoàn nguyên. Với ghi DB nhiều bước dùng transaction. Cờ "đang xử lý" theo `source` để một request chưa xong thì request trùng bị bỏ qua.
- `CancelEvent()` trong net event handler khi phát hiện tham số/quyền/khoảng cách sai: nó chỉ chặn các handler đăng ký **sau** handler hiện tại trong cùng đợt dispatch. Muốn chặn handler của framework chạy trước, resource của bạn phải đăng ký handler sớm hơn (khai thứ tự load trong fxmanifest/dep đúng) — gọi muộn thì không hủy ngược được việc đã xử lý.
- Ghi audit: server log (console/file/webhook server-side) các lần từ chối bất thường lặp lại (sai khoảng cách, vượt rate limit, số lượng bất hợp lệ) để phát hiện dò xét, không log mọi request hợp lệ.
- Bí mật (chuỗi kết nối DB, webhook, token) chỉ ở server: `server.cfg` convar hoặc file chỉ `server_scripts` nạp — không bao giờ ở shared/client.
- Callback chiều server→client: kết quả vẫn từ client (**không đáng tin**) — chỉ dùng cho việc hiển thị/trạng thái tạm thời, không dùng để quyết định cấp đồ/tiền.

## API

`RegisterNetEvent` + `source`, `CancelEvent`, `GetPlayerPed`, `GetEntityCoords`, `GetGameTimer`, `playerDropped`, export server của inventory/framework để đọc trạng thái thật.

## Ví dụ

```lua
-- server.lua: mẫu validate đầy đủ cho một net event có thưởng
local Config = {
    shopCoords = vec3(25.0, -1347.0, 29.5),
    maxDistance = 5.0, -- cho phép sai số trễ mạng
    pricePerUnit = 50,
    maxAmount = 20,
    cooldownMs = 800,
}

local lastBuy = {}

RegisterNetEvent('myres:server:buyWater', function(amount)
    local src = source

    -- (1) kiểu + khoảng
    if type(amount) ~= 'number' or amount ~= math.floor(amount) or amount < 1 or amount > Config.maxAmount then
        return CancelEvent()
    end

    -- (2) rate limit theo người gửi
    local now = GetGameTimer()
    if lastBuy[src] and now - lastBuy[src] < Config.cooldownMs then return CancelEvent() end
    lastBuy[src] = now

    -- (3) khoảng cách vật lý phía server
    local ped = GetPlayerPed(src)
    if not ped or ped == 0 then return CancelEvent() end
    if #(GetEntityCoords(ped) - Config.shopCoords) > Config.maxDistance then
        print(('[audit] %s bị chặn: mua quá xa'):format(src))
        return CancelEvent()
    end

    -- (4) giá do server quyết, trừ trước cộng sau.
    -- Tiền trên QBX/QBCore là money types của framework (cash/bank), KHÔNG phải item
    -- túi đồ 'money' của ox_inventory — trừ/hoàn tiền qua framework phía server:
    local price = Config.pricePerUnit * amount
    local player = QBCore.Functions.GetPlayer(src) -- QBX: exports.qbx_core:GetPlayer(src); ESX: xPlayer + moveMoney riêng
    if not player or not player.Functions.RemoveMoney('cash', price, 'myres-buyWater') then return end
    if not exports.ox_inventory:AddItem(src, 'water', amount) then
        player.Functions.AddMoney('cash', price, 'myres-buyWater-refund') -- hoàn tiền khi cộng thất bại
    end
end)

AddEventHandler('playerDropped', function()
    lastBuy[source] = nil
end)
```

## Lỗi thường gặp

- Tin giá/số lượng `amount`, `price`, `itemName` do client gửi mà không tự tính từ config/DB.
- Không kiểm tra khoảng cách → người chơi ở nhà vẫn "mua" ở shop bằng console.
- Cộng item trước khi trừ tiền, hoặc không hoàn nguyên khi bước sau lỗi → dup/mất đồ.
- Quên dọn bảng rate-limit khi `playerDropped` → rò rỉ bộ nhớ theo thời gian.
- Để webhook/connection string trong shared config → lộ cho mọi client tải về.

## Checklist

- [ ] Mọi handler server: kiểm tra kiểu + khoảng + `source`  - [ ] Kiểm tra khoảng cách/quyền phía server trước khi xử lý
- [ ] Rate limit cho event có thưởng  - [ ] Trừ trước cộng sau, hoàn nguyên khi lỗi; audit log các lần bị chặn

## Tham chiếu

[events-and-callbacks](#core-events-and-callbacks-skill) · [database-development](#development-database-development-skill) · [ox_inventory](#integrations-ox-inventory-skill)


---

<a id="development-ui-nui-development-skill"></a>

<!-- src: development/ui-nui-development/SKILL.md -->

# UI / NUI Development

## Mục đích

Giao diện web chạy trong game trao đổi đúng với Lua: mở/đóng có kiểm soát focus, JS gọi lại Lua được, và mọi dữ liệu từ trình duyệt đều bị coi là không đáng tin.

## Kích hoạt

fxmanifest có `ui_page` và `files {}`; code có `SendNUIMessage` / `RegisterNUICallback` / `SetNuiFocus`; thư mục `web/` (hoặc `html/`) chứa HTML/CSS/JS.

## Kiến thức & quy tắc

- Khai trong fxmanifest: `ui_page 'web/index.html'` và `files { 'web/index.html', 'web/app.js', 'web/style.css' }` — thiếu mục nào trong `files` thì file đó không tải được trong game (dù chạy được trong trình duyệt thường).
- Lua → JS: `SendNUIMessage({ action = 'open', data = ... })`. JS lắng nghe `window.addEventListener('message', ...)` và rẽ nhánh theo `event.data.action`.
- JS → Lua: `fetch(`https://${GetParentResourceName()}/tênCallback`, { method: 'POST', headers: { 'Content-Type': 'application/json; charset=UTF-8' }, body: JSON.stringify({...}) })`. Phần resource name **bắt buộc** dùng `GetParentResourceName()`, không hardcode tên thư mục — cứng tên sẽ vỡ khi đổi tên resource.
- `RegisterNUICallback(name, function(data, cb) ... cb(result) end)` ở Lua: callback `cb` **phải luôn được gọi** ở mọi nhánh, thiếu là promise phía JS treo vĩnh viễn.
- Focus: mở UI gọi `SetNuiFocus(true, false)`; cần con trỏ chuột trong lúc mở thì tham số thứ hai `true`. Đóng UI luôn gọi `SetNuiFocus(false, false)`. Khi mở UI có focus, phím game bị chặn — xử lý phím đóng cửa (Escape) ở JS bằng `keydown` rồi fetch callback đóng, không dùng vòng `IsControlJustPressed` ở Lua.
- Vòng đời focus: đóng focus ở mọi đường — đóng UI thường, huỷ dialog, và `onResourceStop` lọc đúng resource của mình. Focus kẹt khiến người chơi không điều khiển nhân vật được.
- **Client/NUI không đáng tin**: người chơi sửa được file JS, gõ fetch bằng console. Lua client validate kiểu/khoảng mọi field nhận từ NUI, và server validate lại lần nữa trước khi trừ tiền/cộng đồ — NUI chỉ là trải nghiệm, không phải bảo mật.
- URL fetch phải đúng dạng `https://<resource>/<callbackName>`; sai tên resource/callback → lỗi 404 trong DevTools của FiveM (F8 → NUI DevTools) chứ không báo đỏ ở Lua.

## API

`SendNUIMessage`, `RegisterNUICallback`, `SetNuiFocus(hasFocus, hasCursor)`, `SetNuiFocusKeepInput` (tuỳ trường hợp mở UI vừa tương tác vừa di chuyển — kiểm tra nhu cầu), `GetParentResourceName()` phía JS, `fetch` POST JSON.

## Ví dụ

```lua
-- client.lua
RegisterNUICallback('closeShop', function(_, cb)
    cb('ok')
    SetNuiFocus(false, false)
    SendNUIMessage({ action = 'close' })
end)

RegisterNUICallback('buyItem', function(data, cb)
    local amount = data and data.amount
    if type(amount) ~= 'number' then
        cb({ ok = false, error = 'invalid_amount' })
        return
    end
    -- Lua 5.4 chuẩn không có math.clamp (chỉ có khi ox_lib nạp module math);
    -- clamp bằng min/max cho không phụ thuộc thư viện:
    amount = math.max(1, math.min(20, math.floor(amount)))

    -- chỉ forward yêu cầu đã validate sơ bộ; server kiểm tra lại tiền/số lượng mới trừ
    TriggerServerEvent('myres:server:buyItem', amount)
    cb({ ok = true })
end)

local function openShop()
    SetNuiFocus(true, true)
    SendNUIMessage({ action = 'open', items = { { name = 'water', price = 50 } } })
end

AddEventHandler('onResourceStop', function(res)
    if res ~= GetCurrentResourceName() then return end
    SetNuiFocus(false, false)
end)
```

```js
// web/app.js
const resourceName = window.GetParentResourceName();

async function nuiFetch(name, data = {}) {
  const resp = await fetch(`https://${resourceName}/${name}`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json; charset=UTF-8' },
    body: JSON.stringify(data),
  }).catch(() => null);
  return resp && resp.ok ? resp.json().catch(() => null) : null;
}

window.addEventListener('message', (event) => {
  const { action, items } = event.data || {};
  if (action === 'open') renderItems(items);
  if (action === 'close') document.body.style.display = 'none';
});

window.addEventListener('keydown', (event) => {
  if (event.key === 'Escape') nuiFetch('closeShop');
});
```

## Lỗi thường gặp

- `cb` không được gọi ở nhánh lỗi validate → JS chờ mãi, UI bị khoá tính năng đó.
- Mở focus nhưng quên đường đóng (đóng bằng nút X ở JS mà quên `SetNuiFocus(false,false)` phía Lua).
- Hardcode `https://myres/...` trong JS → vỡ khi đổi tên thư mục resource.
- Tin giá tiền/số lượng từ JS mà không validate ở Lua client + server.
- Thiếu file trong `files {}` → trắng trang trong game nhưng chạy ngon ở trình duyệt.

## Checklist

- [ ] `ui_page` + mọi file web có trong `files {}`  - [ ] JS dùng `GetParentResourceName()` cho mọi fetch
- [ ] Mọi nhánh `RegisterNUICallback` đều gọi `cb`  - [ ] Focus được thả khi đóng và khi resource stop
- [ ] Validate input NUI ở client và server

## Tham chiếu

[resource-development](#development-resource-development-skill) · [security-best-practices](#development-security-best-practices-skill) · https://docs.fivem.net/docs/scripting-manual/nui-development/


---

<a id="reverse-engineering-behavior-preservation-skill"></a>

<!-- src: reverse-engineering/behavior-preservation/SKILL.md -->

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
[code-refactoring](#reverse-engineering-code-refactoring-skill) · [lua-deobfuscation](#reverse-engineering-lua-deobfuscation-skill) · [code-reconstruction](#reverse-engineering-code-reconstruction-skill) · [migrate-resource workflow](#workflows-migrate-resource-skill)


---

<a id="reverse-engineering-code-reconstruction-skill"></a>

<!-- src: reverse-engineering/code-reconstruction/SKILL.md -->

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
[lua-deobfuscation](#reverse-engineering-lua-deobfuscation-skill) · [behavior-preservation](#reverse-engineering-behavior-preservation-skill) · [fxmanifest](#core-fxmanifest-skill) · [resource-architecture](#core-resource-architecture-skill)


---

<a id="reverse-engineering-code-refactoring-skill"></a>

<!-- src: reverse-engineering/code-refactoring/SKILL.md -->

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
[behavior-preservation](#reverse-engineering-behavior-preservation-skill) · [lua-deobfuscation](#reverse-engineering-lua-deobfuscation-skill) · [refactor-resource workflow](#workflows-refactor-resource-skill) · [lua-development](#core-lua-development-skill)


---

<a id="reverse-engineering-lua-deobfuscation-skill"></a>

<!-- src: reverse-engineering/lua-deobfuscation/SKILL.md -->

# Lua Deobfuscation
## Mục đích
Biến code máy sinh thành code đọc được, **giữ nguyên hành vi**, không thực thi code chưa hiểu.
## Kích hoạt
Thấy `L0_1`/`A0_2`/`l_1`, chuỗi `\xNN`/`\NNN`, một dòng dài hàng nghìn ký tự, `string.char(...)` nối chuỗi, hoặc file >200KB chỉ vài dòng.
## Kiến thức & quy tắc
- **Không chạy code lạ.** Không load resource vào server test, không `dofile`/`loadstring` file chưa audit. Chỉ đọc tĩnh (đọc text, grep, parse).
- Obfuscator thường làm: rename biến, minify (bỏ khoảng trắng/ngắt dòng), mã hoá chuỗi (`\104\101...`, `\x68\x65...`, `string.char(104,101)`), chèn code chết, lồng `do ... end`, thay `if` bằng biểu thức.
- Rename **dần theo ngữ cảnh sử dụng**, không đoán một lần: lần 1 chỉ đánh dấu vai trò (`arg_1`, `tmp_fn`), lần 2 mới đặt tên có nghĩa khi đã thấy nơi dùng.
- Ba loại tên dễ nhận ra ngay: (1) biến nhận từ `source`/tham số event, (2) hằng số ngay trước phép so sánh tiền/item, (3) hàm được gọi bởi `RegisterNetEvent`/`CreateThread`.
- String escape: giải mã bằng script đọc tĩnh (Python) ghi ra bảng ánh xạ, **không** chạy Lua. Gặp `string.char` nối dài thì ghi lại chuỗi gốc vào comment cạnh chỗ dùng.
- Giữ nguyên: thứ tự thực thi, tên event/export/callback, mọi giá trị số/chuỗi, điều kiện rẽ nhánh. Đổi tên biến local là an toàn; đổi tên biến toàn cục (global) thì phải grep toàn resource trước.
- Code chết (hàm không ai gọi): đánh dấu nghi ngờ, **không tự xoá** khi chưa chắc. Nhiều backdoor núp dạng hàm không gọi trực tiếp mà được gọi qua `TriggerEvent`/chuỗi động.
## Quy trình
1. Sao lưu nguyên bản (đừng sửa trên bản gốc). Ghi hash/danh sách file + dòng đầu mỗi file.
2. Quét nguy hiểm trước khi đọc sâu (bảng dưới). File nào có dấu hiệu tải-thực-thi từ xa thì dừng, báo người dùng, không "dọn sạch hộ".
3. Tách minify: format lại bằng formatter Lua nếu có, hoặc tách theo dấu `;`/dấu ngoặc. Mỗi hàm 1 khối riêng để đọc.
4. Giải mã chuỗi tĩnh: liệt kê mọi chuỗi escape/`string.char`, map sang chữ thường, thay tại chỗ đã chắc chắn.
5. Rename vòng 1 — vai trò: `playerSrc`, `cbFn`, `cfgVal`... từ vị trí truyền tham số.
6. Rename vòng 2 — ngữ nghĩa: thấy `AddMoney`/`RemoveItem` cạnh biến thì đặt `price`, `reward`...
7. Viết comment ngắn cho từng hàm: "ai gọi, trả thưởng gì, validate gì". Hàm không hiểu được thì ghi `UNVERIFIED:` thay vì bịa.
8. Đối chiếu: grep danh sách event/export trước/sau phải trùng khớp (xem checklist behavior-preservation).
## API
Đọc tĩnh: `fxmanifest.lua` (entry point), grep `RegisterNetEvent|AddEventHandler|exports\.|CreateCallback|lib\.callback`. Không dùng API runtime để "thử cho dễ hiểu".
## Ví dụ
```lua
-- Trước (minified + escape):
local L0_1={Config={Price=500}};RegisterNetEvent('shop:server:buy',function(A0_2)local L1_1=source;...)
-- \115\104\111\112 = "shop"
-- Sau vòng 2 (chỉ đổi tên local, không đổi event/giá):
local Config = { Price = 500 } -- hằng số giữ nguyên từ bản gốc
RegisterNetEvent('shop:server:buy', function() -- tên event giữ nguyên, xem behavior-preservation
    local src = source
    -- ...
end)
```
> Tên event trong ví dụ đổi là **không làm** nếu resource đang chạy trên server thật — chỉ đổi tên biến local.
## Nguy hiểm phải dừng lại kiểm tra
| Mẫu | Vì sao nguy hiểm | Xử lý |
|---|---|---|
| `LoadResourceFile` + `loadstring`/`load(` | Tải code rồi thực thi | Dừng, báo người dùng |
| `os.execute`, `io.popen`, `PerformHttpRequest` rồi execute chuỗi nhận được | Chạy lệnh hệ thống / code từ xa | Dừng, báo người dùng |
| `TriggerServerEvent` tên lạ, chuỗi nối động | Kích hoạt từ xa khó truy vết | Liệt kê, hỏi người dùng |
| Gửi `source`/token ra URL lạ | Đánh cắp dữ liệu | Dừng, báo người dùng |
| `while true do ... end` không `Wait` | Treo thread/server lag | Ghi nhận, bỏ qua ở lượt đọc này |
`Citizen.InvokeNative` chuỗi động, `loadstring` nói chung: coi là tín hiệu đỏ cho tới khi chứng minh ngược lại bằng văn bản.
## Lỗi thường gặp
- Chạy thử resource để "xem nó làm gì" — code lạ có thể phá server/DB ngay lần chạy đầu.
- Rename cả biến toàn cục `Config` mà file khác dùng `Config.xxx` — grep thiếu file.
- "Dọn" luôn hàm lạ tưởng code chết — thực ra là handler đăng ký gián tiếp.
- Giải mã chuỗi sai thứ tự byte → đổi event name → resource im lặng hỏng.
- Sửa cả giá/tiền trong lúc deobfuscate (thay đổi behavior trá hình).
## Checklist
- [ ] Không chạy bất kỳ đoạn code nào chưa audit
- [ ] Đã quét bảng nguy hiểm; mọi tín hiệu đỏ đã báo người dùng
- [ ] Chuỗi giải mã được ghi lại; không đổi tên event/export
- [ ] Mỗi hàm có comment vai trò hoặc nhãn `UNVERIFIED`
- [ ] Grep event/export trước–sau trùng khớp; không đổi hằng số
## Tham chiếu
[code-reconstruction](#reverse-engineering-code-reconstruction-skill) · [behavior-preservation](#reverse-engineering-behavior-preservation-skill) · [code-refactoring](#reverse-engineering-code-refactoring-skill) · [debugging](#core-debugging-skill)


---

<a id="migration-esx-to-qbcore-skill"></a>

<!-- src: migration/esx-to-qbcore/SKILL.md -->

# Migrate ESX → QBCore
## Mục đích
Đổi API ESX sang API QBCore native, giữ nguyên behavior gameplay của resource (event nội bộ, giá, item, job).
## Kích hoạt
Resource gốc dùng `es_extended`/`ESX.`, đích là `qb-core`. Đã đọc [framework-detection](#migration-framework-detection-skill).
## Kiến thức & quy tắc
- ESX `xPlayer` (từ `ESX.GetPlayerFromId`) ↔ QBCore `Player` (từ `QBCore.Functions.GetPlayer(source)`), có `.PlayerData` và `.Functions.*`. Không giữ method ESX như `xPlayer.getInventoryItem` trên object QBCore.
- Tiền: ESX accounts (`getAccount('bank')`, `addAccountMoney`) ↔ QBCore money types qua `Player.Functions.AddMoney('bank', n)`, `Player.PlayerData.money.bank`. Account tuỳ chỉnh phía ESX không tự động tồn tại phía QBCore — phải xác nhận money types server đích.
- Job/grade: ESX `job.grade` (số) + `grade_name` ↔ QBCore `Player.PlayerData.job.grade` là **bảng** `{name=..., level=...}` trong nhiều bản QBCore. So sánh grade phải đọc `job.grade.level`, không so sánh trực tiếp với bảng.
- Inventory: ESX item count theo tên ↔ QBCore mặc định qb-inventory (`Player.Functions.AddItem(name, amount, slot, info)`) hoặc ox_inventory nếu server thay. Slot/info là điểm khác biệt dữ liệu chính — item có metadata ở ESX thường mất khi sang qb-inventory mặc định.
- Callback: giữ hệ QBCore nếu không có ox_lib: `QBCore.Functions.CreateCallback` + `TriggerCallback` với `cb(...)`. Chỉ đổi sang `lib.callback` khi server đích thật sự có ox_lib và áp dụng đồng bộ hai phía.
- Database: bảng ESX (`users`, `owned_vehicles`, `user_accounts`...) ↔ schema QBCore (`players`, `player_vehicles`...). Map bảng/cột là thay đổi dữ liệu có chủ đích — phải liệt kê trong báo cáo, được người dùng duyệt, không âm thầm giữ SQL cũ.
## Quy trình
1. Chụp mốc behavior-preservation bản ESX (event/export/callback/item/job/config/SQL).
2. Xác nhận server đích: version qb-core, inventory mặc định hay ox_inventory, định nghĩa job/money/item thật.
3. Áp dụng bảng mapping; API không có tương đương → adapter nội bộ giữ chữ ký cũ, ghi rõ trong báo cáo.
4. fxmanifest: `es_extended` → `qb-core`, bỏ `@es_extended/imports.lua`, thêm dependency thật sự dùng.
5. Đổi mọi lời gọi/event ESX trong resource sang QBCore; event nội bộ giữ nguyên tên.
6. Đối chiếu mốc và chạy checklist; báo cáo phần chưa kiểm chứng được.
## Bảng mapping bắt buộc
| Khía cạnh | ESX (gốc) | QBCore (đích) | Lưu ý khác biệt dữ liệu |
|---|---|---|---|
| Player object | `ESX.GetPlayerFromId(src)` | `QBCore.Functions.GetPlayer(src)` | QBCore object: `.PlayerData` + `.Functions.*` |
| Lấy money | `xPlayer.getAccount('bank').money` | `Player.PlayerData.money.bank` | ESX account tuỳ chỉnh vs QBCore money types cố định |
| Cộng/trừ tiền | `addAccountMoney/removeAccountMoney` | `Player.Functions.AddMoney/RemoveMoney` | Kiểm tra money type tồn tại trên server đích |
| Job | `xPlayer.job.name`, `.job.grade`, `.job.grade_name` | `Player.PlayerData.job.name`, `.job.grade.level` | Grade ESX số vs grade QBCore là bảng có level |
| Inventory | `addInventoryItem(name,n)`, `getInventoryItem(name).count` | `Player.Functions.AddItem(name, amount, slot, info)` / ox_inventory nếu có | Slot + info khác model ESX; metadata dễ mất |
| Callback | `ESX.RegisterServerCallback` + `cb(x)` | `QBCore.Functions.CreateCallback` + `cb(x)` | Giữ `cb()`; chỉ đổi sang lib.callback khi đồng bộ hai phía |
| Notification | `ESX.ShowNotification` / `esx:showNotification` | `Player.Functions.Notify(msg, type)` hoặc event notify của server đích | Kiểm tra cơ chế notify bản đích đang dùng |
| Database | Bảng ESX qua oxmysql/mysql-async | Schema QBCore qua oxmysql | Map bảng/cột, báo rõ thay đổi có chủ đích |
| Usable item | `ESX.RegisterUsableItem(name, fn)` | `QBCore.Functions.CreateUseableItem(name, fn)` | Giữ tên item; đổi hàm đăng ký |
| Vehicle | `owned_vehicles` + `ESX.Game.SpawnVehicle` (API **phía client**) | `player_vehicles` + API vehicle/garage của server đích | Schema chủ sở hữu khác; không copy nguyên bảng |
## API (đích)
`QBCore.Functions.GetPlayer`, `Player.Functions.AddMoney/RemoveMoney/AddItem/RemoveItem/Notify`, `QBCore.Functions.CreateCallback/CreateUseableItem`.
## Ví dụ
```lua
-- ESX gốc:
ESX.RegisterServerCallback('shop:server:canBuy', function(src, cb, price)
    local xPlayer = ESX.GetPlayerFromId(src)
    local account = xPlayer.getAccount('money') -- tiền mặt trên ESX mặc định tên là 'money', không phải 'cash'
    cb(account ~= nil and account.money >= price)
end)

-- QBCore đích:
QBCore.Functions.CreateCallback('shop:server:canBuy', function(src, cb, price)
    local Player = QBCore.Functions.GetPlayer(src)
    cb(Player and Player.PlayerData.money.cash >= price)
end)
```
## Adapter khi không có tương đương
- Tiện ích ESX riêng (`ESX.Game.*`, `ESX.MakeS...`) không có bên QBCore: tự viết hàm nội bộ bằng native sẵn có, giữ chữ ký cũ để các chỗ gọi không phải đổi hàng loạt.
- Account ESX đặc thù không có money type QBCore tương ứng: hỏi người dùng map sang money type nào, ghi vào báo cáo — không tự chọn.
## Lỗi thường gặp
- So sánh `job.grade == 2` trên QBCore (grade là bảng) → luôn false, mất quyền âm thầm.
- Giữ `getAccount('money')` ESX trên QBCore (money type là `cash`/`bank`) → nil/error.
- Mất metadata item khi chuyển ESX → qb-inventory mặc định mà không báo.
- Đổi một phía callback sang lib.callback, phía kia vẫn QBCore → treo vĩnh viễn.
## Checklist
- [ ] Đã xác nhận version qb-core + inventory + job/money định nghĩa trên server đích
- [ ] Mọi hàng bảng mapping đã áp dụng hoặc có adapter ghi rõ
- [ ] Không còn `ESX.`/`es_extended` trong code đích (trừ comment)
- [ ] Event/export nội bộ khớp mốc ESX; thay đổi schema DB đã báo rõ
- [ ] Phần chưa kiểm chứng được nêu trong báo cáo
## Tham chiếu
[framework-detection](#migration-framework-detection-skill) · [esx-to-qbx](#migration-esx-to-qbx-skill) · [migrate-resource workflow](#workflows-migrate-resource-skill) · [behavior-preservation](#reverse-engineering-behavior-preservation-skill) · framework [qbcore](#frameworks-qbcore-skill)


---

<a id="migration-esx-to-qbx-skill"></a>

<!-- src: migration/esx-to-qbx/SKILL.md -->

# Migrate ESX → QBX
## Mục đích
Đổi toàn bộ API ESX sang API QBX native, giữ nguyên behavior gameplay (giá, item, job, event nội bộ của resource).
## Kích hoạt
Resource gốc dùng `es_extended`/`ESX.`, đích là `qbx_core`. Đã đọc [framework-detection](#migration-framework-detection-skill).
## Kiến thức & quy tắc
- ESX `xPlayer`/`GetPlayerFromId` ↔ QBX `exports.qbx_core:GetPlayer(source)` trả player object kiểu QBCore (`PlayerData`, `Functions.*`). Đừng giữ biến tên `xPlayer` rồi gọi method ESX — lỗi runtime đầu tiên.
- Tiền: ESX dùng **accounts** (`bank`, `cash`/`money`, `black_money`...) qua `xPlayer.getAccount('bank').money`, `addAccountMoney`. QBX/QBCore dùng **money types** (`cash`, `bank`, `crypto`...) qua `Functions.AddMoney('cash', n)`. Ánh xạ theo tên account đã cấu hình trong ESX của server gốc — không tự đoán `money` ESX = `cash` QBX nếu server đặt tên khác.
- Job: ESX job có `grade` (số) + `grade_name`; QBX job có `grade` với `level` trong định nghĩa job (`jobData.grade.level`... tuỳ bản qbx_core). Kiểm tra định nghĩa job trên server đích trước khi map điều kiện `job.grade == 2`.
- Inventory: ESX mặc định item theo tên + count, slot mơ hồ; nếu đích dùng ox_inventory thì item có slot/metadata rõ ràng. Kiểm tra server đích dùng ox_inventory hay qb-inventory trước khi viết `AddItem`.
- Callback: ESX `RegisterServerCallback`/`TriggerServerCallback` với `cb(...)` → QBX ưu tiên `lib.callback.register`/`.await` với `return`. Giữ cùng hệ hai phía; không trộn `cb()` của ESX vào `lib.callback`.
- Database: ESX hay dùng `users`, `owned_vehicles`... QBX/qbx_core dùng schema riêng (`players`, `player_vehicles`... tuỳ core). **Không** giữ nguyên tên bảng ESX trên server QBX nếu schema đích khác — phải map bảng/cột và ghi rõ thay đổi này trong báo cáo (đây là thay đổi behavior dữ liệu, cần người dùng duyệt).
## Quy trình
1. Chụp mốc behavior-preservation của bản ESX (event/export/callback/item/job/config/SQL).
2. Xác nhận trên server đích: version qbx_core, có ox_lib/ox_inventory không, định nghĩa job/item/money types thật.
3. Map từng API theo bảng dưới; phần không có tương đương viết adapter nhỏ (hàm nội bộ) thay vì gọi API bịa.
4. Đổi fxmanifest: dependency `es_extended` → `qbx_core` (+ `ox_lib` nếu dùng lib.callback), bỏ `@es_extended/imports.lua`.
5. Đổi mọi `TriggerEvent('esx:...')`/hàm ESX trong resource sang QBX; event nội bộ của chính resource giữ nguyên tên.
6. Đối chiếu mốc: event/export/callback của resource phải khớp bản ESX; khác biệt framework API là chủ đích và liệt kê trong báo cáo.
7. Validate theo checklist; báo cáo phần chưa kiểm chứng (chưa chạy trong game, chưa có DB QBX thật...).
## Bảng mapping bắt buộc
| Khía cạnh | ESX (gốc) | QBX (đích) | Lưu ý khác biệt dữ liệu |
|---|---|---|---|
| Player object | `ESX.GetPlayerFromId(src)` | `exports.qbx_core:GetPlayer(src)` | QBX object có `.PlayerData`, `.Functions.*` |
| Lấy money | `xPlayer.getAccount('bank').money` | `Player.PlayerData.money.bank` | ESX account tuỳ chỉnh; QBX money types cố định theo core |
| Cộng/trừ tiền | `xPlayer.addAccountMoney('bank', n)` / `removeAccountMoney` | `Player.Functions.AddMoney('bank', n)` / `RemoveMoney` | Tham số ESX là account name; kiểm tra tồn tại trên server đích |
| Job | `xPlayer.job.name`, `xPlayer.job.grade` | `Player.PlayerData.job.name`, `.job.grade.level` (tuỳ bản) | Grade ESX (số) vs level QBX — map theo định nghĩa job đích, không copy nguyên số |
| Inventory | `xPlayer.getInventoryItem(name).count`, `addInventoryItem(name, n)` | `exports.ox_inventory:AddItem(src, name, n)` (nếu ox_inv) hoặc `Player.Functions.AddItem` | Slot model khác nhau; metadata chỉ có ở ox |
| Callback | `ESX.RegisterServerCallback(n, function(src, cb, ...) cb(x) end)` | `lib.callback.register(n, function(src, ...) return x end)` | Đổi `cb(x)` → `return x`; chiều gọi client đổi theo |
| Notification | `ESX.ShowNotification(msg)` / `TriggerEvent('esx:showNotification')` | `lib.notify({ description = msg })` hoặc `Player.Functions.Notify` (cần kiểm tra bản core) | Chọn đúng cơ chế thông báo server đích đang dùng |
| Database | `MySQL.query('SELECT ... FROM users ...')` (tuỳ resource) | oxmysql với schema QBX (`players`, `player_vehicles`...) | Map tên bảng/cột; **không** giữ bảng ESX trên DB QBX |
| Usable item | `ESX.RegisterUsableItem(name, function(src) ... end)` | Đăng ký qua framework (`exports.qbx_core:CreateUseableItem`) hoặc `server.export` trong `items.lua` của ox_inventory | Kiểm tra API usable-item bản đích; giữ tên item |
| Vehicle | `ESX.Game.SpawnVehicle` / `owned_vehicles` ESX | `qbx_core` vehicle API / `player_vehicles` + garage resource đích | Chủ sở hữu lưu khác schema; không copy bảng owned_vehicles sang nguyên trạng |
## API (đích)
`exports.qbx_core:GetPlayer`, `Player.Functions.AddMoney/RemoveMoney/GetMoney`, `lib.callback.*`, `lib.notify`, `exports.ox_inventory:*` (khi có).
## Ví dụ
```lua
-- ESX gốc:
ESX.RegisterServerCallback('garage:server:getCars', function(src, cb)
    local xPlayer = ESX.GetPlayerFromId(src)
    cb(xPlayer.getAccount('bank').money)
end)

-- QBX đích (ox_lib đã có trên server đích):
lib.callback.register('garage:server:getCars', function(src)
    local Player = exports.qbx_core:GetPlayer(src)
    if not Player then return 0 end
    return Player.PlayerData.money.bank or 0
end)
-- client: local bank = lib.callback.await('garage:server:getCars', false)
```
## Adapter khi không có tương đương
- Hàm ESX không có bên QBX (ví dụ tiện ích `ESX.Game.*` riêng): viết hàm nội bộ dùng native/QBX sẵn có, giữ nguyên chữ ký gọi cũ trong resource để giảm diff; ghi trong báo cáo đây là adapter tự viết.
- Account ESX tuỳ chỉnh không có money type tương ứng trên QBX: map sang money type gần nhất **chỉ khi người dùng xác nhận**, ghi rõ trong báo cáo — không tự quyết.
## Lỗi thường gặp
- Quên đổi chiều callback: giữ `cb(x)` trong `lib.callback.register` → client chờ mãi không có kết quả.
- Copy nguyên số grade ESX sang điều kiện level QBX → sai phân quyền âm thầm.
- Giữ SQL bảng ESX trên DB QBX → resource im lặng không có dữ liệu.
- Giả định server đích có ox_inventory/ox_lib mà không đọc fxmanifest đích.
## Checklist
- [ ] Đã xác nhận version qbx_core + ox_lib/ox_inventory trên server đích
- [ ] Mọi hàng bảng mapping đã áp dụng hoặc có adapter ghi rõ
- [ ] Event/export/callback nội bộ của resource khớp mốc ESX
- [ ] Không còn chuỗi `es_extended`/`ESX.` trong code đích (trừ comment lịch sử)
- [ ] Báo cáo nêu rõ thay đổi schema DB và phần chưa kiểm chứng
## Tham chiếu
[framework-detection](#migration-framework-detection-skill) · [qbcore-to-qbx](#migration-qbcore-to-qbx-skill) · [migrate-resource workflow](#workflows-migrate-resource-skill) · [behavior-preservation](#reverse-engineering-behavior-preservation-skill) · framework [qbx](#frameworks-qbx-skill)


---

<a id="migration-framework-detection-skill"></a>

<!-- src: migration/framework-detection/SKILL.md -->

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
[esx-to-qbx](#migration-esx-to-qbx-skill) · [esx-to-qbcore](#migration-esx-to-qbcore-skill) · [qbcore-to-qbx](#migration-qbcore-to-qbx-skill) · [compatibility](#development-compatibility-skill) · script `../../scripts/detect_framework.py`


---

<a id="migration-qbcore-to-esx-skill"></a>

<!-- src: migration/qbcore-to-esx/SKILL.md -->

# Migration: QBCore → ESX Legacy
## Mục đích
Chuyển resource QBCore sang chạy trên ESX Legacy đích bằng bảng mapping có sẵn, giữ nghiệp vụ (giá, item, job, luồng) và báo rõ mọi thay đổi dữ liệu có chủ đích. Đây là chiều ngược của [esx-to-qbcore](#migration-esx-to-qbcore-skill) — đọc cả hai file để đối chiếu, nhưng chỉ áp dụng chiều QBCore→ESX ở đây.
## Kích hoạt
Người dùng yêu cầu port resource QBCore sang server ESX, hoặc workflow migrate-resource chọn đích `es_extended`.
## Kiến thức & quy tắc
- Xác nhận đích trước khi sửa: version `es_extended` bản cài (nhánh Legacy 1.9/1.10/1.16...), `esx_lib` có không, `ox_lib`/`ox_inventory` có không, định nghĩa job/account/item thật trên server ESX đích (jobs nằm trong DB `jobs`/`job_grades`, item trong bảng `items`, money theo account). Thiếu thông tin đích → dừng ở Plan hỏi người dùng, không đoán theo mặc định QBCore.
- Event/callback/export **nội bộ của resource** giữ nguyên tên; chỉ API framework được phép đổi và phải liệt kê vào báo cáo.
- Callback: đổi cả hai phía trong cùng một đợt. ESX đích không có ox_lib thì dùng `cb()` hai phía như bản gốc; chỉ đổi sang `lib.callback` khi server đích thật sự có ox_lib **và** đã đổi phía còn lại.
- Inventory là thay đổi mô hình dữ liệu (slot/info của qb-inventory → count của ESX mặc định, hoặc → ox_inventory nếu server ESX đích đã thay): phải nêu trong báo cáo, không trình bày là tương thích vô hình.
## Bảng mapping QBCore → ESX
| Nhóm | QBCore (gốc) | ESX (đích) | Ghi chú |
|---|---|---|---|
| Khởi tạo | `exports['qb-core']:GetCoreObject()` | `exports['es_extended']:getSharedObject()` | Mỗi resource tự lấy; không có core object toàn cục chia sẻ |
| Player object | `QBCore.Functions.GetPlayer(src)` | `ESX.GetPlayerFromId(src)` | Trả `nil` khi chưa load — luôn kiểm tra |
| Lấy money | `Player.PlayerData.money.bank` / `.cash` | `xPlayer.getAccount('bank').money` / `getAccount('money').money` | ⚠️ Tiền mặt ESX tên account là **`money`**, không phải `cash` (đối chiếu `Config.Accounts` bản cài) |
| Cộng/trừ tiền | `Player.Functions.AddMoney/RemoveMoney(type, n, reason)` | `xPlayer.addAccountMoney/removeAccountMoney(name, n)` (tiền mặt: `addMoney/removeMoney`) | Kiểm tra money type/account tồn tại ở đích; validate amount nguyên dương phía server |
| Job/gang | `job.name`, `job.grade.level`, `job.grade.name` (shared `QBCore.Shared.Jobs`) | `xPlayer.job.name`, `job.grade` (số), `job.grade_name` (DB `jobs`/`job_grades`) | Grade ESX là số; gang QBCore không có tương đương core trên ESX — gang thường map sang job phụ/adapter, phải hỏi người dùng |
| Metadata | `Player.Functions.SetMetaData(key, v)` | `xPlayer.setMeta(key, v)` / `getMeta(key)` (kiểm tra method trong source bản cài) | Tên method đã đổi giữa các nhánh Legacy |
| Inventory | `Player.Functions.AddItem(name, amount, slot, info)` / qb-inventory | Mặc định: `xPlayer.addInventoryItem(name, n)`, `getInventoryItem(name).count`; ox_inventory nếu đích đã thay | `info` QBCore không có chỗ chứa trong inventory ESX mặc định — mất metadata phải báo rõ |
| Callback | `CreateCallback` + `cb(x)` / `TriggerCallback` | `ESX.RegisterServerCallback` + `cb(x)` / `ESX.TriggerServerCallback` | Giữ mẫu `cb()` nếu đích không có ox_lib; đồng bộ hai phía |
| Notification | `QBCore.Functions.Notify(msg, type)` / `QBCore:Notify` | Client: `ESX.ShowNotification(msg, type, length)`; server: `TriggerClientEvent('esx:showNotification', src, ...)` | Đừng giữ `TriggerEvent('esx:showNotification')` phía server |
| Usable item | `QBCore.Functions.CreateUseableItem(name, fn)` | `ESX.RegisterUsableItem(name, fn)` | Đăng ký phía server; giữ tên item |
| Vehicle | `player_vehicles` + API garage của hệ QB | `owned_vehicles` + `ESX.Game.SpawnVehicle` (client) / resource garage của hệ ESX | Schema chủ sở hữu khác; không copy nguyên bảng |
| Database | Schema QBCore qua oxmysql | Bảng ESX (`users`, `owned_vehicles`...) qua oxmysql của bản cài | Map bảng/cột có chủ đích, liệt kê trong báo cáo |
## API (đích)
`exports['es_extended']:getSharedObject()`, `ESX.GetPlayerFromId`, xPlayer `getAccount/addAccountMoney/removeAccountMoney/getJob/setJob/setMeta`, `ESX.RegisterServerCallback/RegisterUsableItem`. Chi tiết: [frameworks/esx](#frameworks-esx-skill).
## Ví dụ
```lua
-- QBCore gốc:
QBCore.Functions.CreateCallback('shop:server:canBuy', function(src, cb, price)
    local Player = QBCore.Functions.GetPlayer(src)
    cb(Player and Player.PlayerData.money.cash >= price)
end)

-- ESX đích:
local ESX = exports['es_extended']:getSharedObject()
ESX.RegisterServerCallback('shop:server:canBuy', function(src, cb, price)
    local xPlayer = ESX.GetPlayerFromId(src)
    local cash = xPlayer and xPlayer.getAccount('money') -- 'money' là tiền mặt ESX, không phải 'cash'
    cb(cash ~= nil and cash.money >= price)
end)
```
## Lỗi thường gặp
- Giữ `PlayerData.money.cash` / `job.grade.level` kiểu QBCore trên ESX → nil/index lỗi.
- Dịch account tiền mặt thành `'cash'` trên ESX → account không tồn tại (nil hoặc throw tùy bản).
- Đổi callback một phía sang ox_lib trong khi đích không có ox_lib, phía kia vẫn `cb()` sai hệ → treo.
- Âm thầm giữ bảng `player_vehicles` của QBCore trên DB ESX, hoặc mất `info` của qb-inventory mà không báo.
- Coi gang QBCore là có sẵn trên ESX core — ESX không có gang core tương đương, phải adapter/hỏi người dùng.
## Checklist
- [ ] Đã xác nhận version es_extended + esx_lib/ox_lib/ox_inventory + job/account/item thật trên server ESX đích
- [ ] Mọi hàng bảng mapping đã áp dụng hoặc có adapter ghi rõ
- [ ] Không còn `QBCore.`/`qb-core` trong code đích (trừ comment)
- [ ] Thay đổi schema DB và mất mát dữ liệu (metadata/gang) đã liệt kê trong báo cáo
## Tham chiếu
[esx-to-qbcore](#migration-esx-to-qbcore-skill) · [esx-to-qbx](#migration-esx-to-qbx-skill) · [frameworks/esx](#frameworks-esx-skill) · [workflows/migrate-resource](#workflows-migrate-resource-skill)


---

<a id="migration-qbcore-to-qbx-skill"></a>

<!-- src: migration/qbcore-to-qbx/SKILL.md -->

# Migrate QBCore → QBX
## Mục đích
Đưa resource từ API QBCore sang **API QBX native**, giữ nguyên behavior gameplay. QBX giữ lớp tương thích `qb-core` một phần nhưng **không hoàn toàn** — dựa vào compat là nợ kỹ thuật, không phải đích đến.
## Kích hoạt
Resource gốc dùng `qb-core`/`QBCore.Functions.*`, đích là `qbx_core`. Đã đọc [framework-detection](#migration-framework-detection-skill).
## Kiến thức & quy tắc
- Lớp compat: server QBX thường vẫn expose `qb-core` export/event (`QBCore:Server:OnPlayerLoaded`...) để resource QBCore cũ chạy tạm. Resource "chạy được" qua compat ≠ đã migrate xong. Mục tiêu: code đích gọi `exports.qbx_core` và (khi có ox_lib) `lib.callback`.
- Callback: đích QBX chuẩn là **ox_lib** — `lib.callback.register` (server, `return`) / `lib.callback.await` (client). Nếu server đích không có ox_lib thì mới giữ `QBCore.Functions.CreateCallback` qua compat và ghi rõ nợ này trong báo cáo.
- Player/money/job API phần lớn tương đồng hình dáng (`PlayerData`, `Functions.AddMoney`, money types `cash`/`bank`) vì QBX kế thừa mô hình QBCore — nhưng tên hàm lấy player khác: `exports.qbx_core:GetPlayer(src)` thay `QBCore.Functions.GetPlayer(src)`.
- Job grade: cả hai đều mô hình có `level`; vẫn phải kiểm tra định nghĩa job trên server đích, không copy điều kiện grade nguyên vẹn khi bản core khác nhau.
- Inventory: nhiều server QBX dùng ox_inventory thay qb-inventory — đổi lời gọi `AddItem` theo inventory server đích thật, slot/metadata khác model cũ là thay đổi dữ liệu phải báo.
- Database: schema QBX/qbx_core khác QBCore ở một số bảng/cột (vehicles, players...). Kiểm tra schema đích; giữ SQL QBCore nguyên vẹn chỉ khi đã xác nhận bảng tương ứng tồn tại.
- Event framework: `QBCore:Server:OnPlayerLoaded` phía QBX compat vẫn phát, nhưng code mới nên nghe `qbx_core:server:onPlayerLoaded` (và kiểm tra tên chính xác theo bản qbx_core trên server đích trong skill frameworks/qbx).
## Quy trình
1. Chụp mốc behavior-preservation bản QBCore (event/export/callback/item/job/config/SQL).
2. Xác nhận server đích: version qbx_core, có ox_lib/ox_inventory không, định nghĩa job/item/money thật, compat qb-core có bật không.
3. Áp dụng bảng mapping — ưu tiên cột "QB X native". Hạng mục giữ compat phải có lý do ghi trong báo cáo.
4. fxmanifest: `qb-core` → `qbx_core` (+ `ox_lib` nếu dùng lib.callback/notify), bỏ script `@qb-core/...` cũ.
5. Đối chiếu mốc: event/export nội bộ của resource khớp bản QBCore; khác biệt framework API liệt kê rõ.
6. Checklist validate; báo cáo phần chưa kiểm chứng (đặc biệt nếu còn giữ compat).
## Bảng mapping bắt buộc
| Khía cạnh | QBCore (gốc) | QBX (đích) | Lưu ý khác biệt dữ liệu |
|---|---|---|---|
| Player object | `QBCore.Functions.GetPlayer(src)` | `exports.qbx_core:GetPlayer(src)` | Object tương đồng `.PlayerData`/`.Functions` |
| Lấy money | `Player.PlayerData.money.cash` | `Player.PlayerData.money.cash` | Money types giữ nguyên hình dáng — vẫn kiểm tra tồn tại |
| Cộng/trừ tiền | `Player.Functions.AddMoney('cash', n)` | `Player.Functions.AddMoney('cash', n)` qua object QBX | Giữ nguyên nếu object lấy từ qbx_core |
| Job | `Player.PlayerData.job.name`, `.job.grade.level` | `Player.PlayerData.job.name`, `.job.grade.level` (kiểm tra bản đích) | Định nghĩa job đích quyết định level; không copy mù |
| Inventory | `Player.Functions.AddItem(name, amount, slot, info)` (qb-inventory) | `exports.ox_inventory:AddItem(src, name, amount, metadata)` nếu ox_inv; ngược lại giữ Functions.* | Slot/arg thứ 3–4 đổi ý nghĩa giữa hai inventory |
| Callback | `QBCore.Functions.CreateCallback` + `cb(x)` | `lib.callback.register` + `return x` (ưu tiên); compat mới giữ CreateCallback | Đổi cả hai phía cùng lúc; `cb()` → `return` |
| Notification | `Player.Functions.Notify(msg, type)` | `lib.notify({ title=..., description=msg, type=... })` nếu có ox_lib | Kiểu notify là tham số khác hình dáng |
| Database | Schema `players`/`player_vehicles` QBCore qua oxmysql | Schema qbx_core tương ứng (kiểm tra tồn tại) | Một số bảng/cột khác tên — map có chủ đích, báo rõ |
| Usable item | `QBCore.Functions.CreateUseableItem(name, fn)` | Đăng ký qua framework (`exports.qbx_core:CreateUseableItem`) hoặc `server.export` trong `items.lua` của ox_inventory | Giữ tên item; chọn API theo server đích |
| Vehicle | QBCore vehicle API + `player_vehicles` | qbx_core vehicle API + garage đích | Kiểm tra schema sở hữu xe phía đích |
## API (đích)
`exports.qbx_core:GetPlayer`, `Player.Functions.*` (từ object QBX), `lib.callback.*`, `lib.notify`, `exports.ox_inventory:*` khi có.
## Ví dụ
```lua
-- QBCore gốc:
QBCore.Functions.CreateCallback('shop:server:balance', function(src, cb)
    local Player = QBCore.Functions.GetPlayer(src)
    cb(Player.PlayerData.money.cash)
end)

-- QBX đích (ưu tiên native + ox_lib):
lib.callback.register('shop:server:balance', function(src)
    local Player = exports.qbx_core:GetPlayer(src)
    return Player and Player.PlayerData.money.cash or 0
end)
-- client: local cash = lib.callback.await('shop:server:balance', false)
```
## Adapter khi không có tương đương
- API QBCore bản đích không có (hàm tiện ích riêng từng fork): viết adapter nội bộ dựa trên QBX/ox sẵn có, giữ chữ ký gọi cũ trong resource, ghi rõ trong báo cáo.
- Chưa kịp chuyển callback sang lib.callback (server đích thiếu ox_lib): giữ compat `qb-core` tạm thời, **ghi nợ kỹ thuật trong báo cáo** kèm điều kiện chuyển tiếp (cài ox_lib), không trình bày như đã migrate xong.
## Lỗi thường gặp
- Thấy resource chạy trên QBX qua compat là xong — thực ra chưa đổi dòng API nào, nợ compat còn nguyên.
- Đổi callback một phía sang lib.callback, phía kia giữ `cb()` → treo.
- Copy điều kiện `job.grade.level` từ QBCore sang mà không kiểm tra định nghĩa job QBX → sai phân quyền.
- Giả định ox_inventory có trên server đích → `AddItem` sai chữ ký slot/metadata.
## Checklist
- [ ] Đã xác nhận version qbx_core + ox_lib/ox_inventory + compat trên server đích
- [ ] Code đích gọi `exports.qbx_core`; callback đã sang lib.callback (hoặc đã báo nợ compat)
- [ ] Không còn `QBCore.Functions.`/`qb-core` dependency (trừ mục nợ đã báo)
- [ ] Event/export nội bộ khớp mốc QBCore; khác biệt schema đã báo
- [ ] Phần chưa kiểm chứng nêu rõ
## Tham chiếu
[framework-detection](#migration-framework-detection-skill) · [esx-to-qbx](#migration-esx-to-qbx-skill) · [esx-to-qbcore](#migration-esx-to-qbcore-skill) · [migrate-resource workflow](#workflows-migrate-resource-skill) · framework [qbx](#frameworks-qbx-skill)


---

<a id="workflows-analyze-resource-skill"></a>

<!-- src: workflows/analyze-resource/SKILL.md -->

# Workflow: Analyze Resource
## Mục đích
Hiểu resource trước khi đụng vào: framework gì, chạy phần nào, gọi gì, nguy hiểm gì. Đầu ra là báo cáo, không phải code sửa.
## Kích hoạt
Nhận resource mới/lạ, script tải về, bản decompile, hoặc người dùng hỏi "resource này làm gì".
## Kiến thức & quy tắc
- Analyze là giai đoạn 1/5 (Analyze → Plan → Develop → Validate → Report). Không sửa code trong giai đoạn này.
- Mọi kết luận phải kèm bằng chứng `file:dòng`. Không có bằng chứng thì ghi "chưa xác định".
- Đọc theo thứ tự: fxmanifest → dependency thật → entry point → event/export/callback → DB → NUI → code nguy hiểm.
- Phân biệt "code có gọi" và "code có chạy": hàm không ai gọi, nhánh không tới được phải ghi nhận riêng, không trình bày như hành vi thật.
- Code obfuscated: áp dụng quy trình đọc tĩnh an toàn ở [lua-deobfuscation](#reverse-engineering-lua-deobfuscation-skill) — không chạy thử.
## Quy trình
1. Liệt kê cấu trúc: cây thư mục, file `.lua` theo client/server/shared (theo fxmanifest), công việc của từng file.
2. Chạy `scripts/detect_framework.py <resource>`; ghi framework + điểm + xung đột (nếu có) kèm bằng chứng.
3. Danh mục entry point: net event (hai chiều), local event, callback (hệ nào), export định nghĩa/gọi, NUI callback, usable item, vòng lặp `CreateThread`.
4. Dependency thật: resource khác được gọi qua `exports.`, event framework, hay chỉ khai báo thừa trong fxmanifest.
5. Dữ liệu: bảng/câu SQL, item/job/money dùng tới, config quan trọng.
6. Rủi ro: mẫu nguy hiểm (loadstring từ xa, os.execute, gửi dữ liệu ra ngoài), điểm không validate server, `Wait(0)` spam, đoạn không hiểu được.
7. Xuất báo cáo theo mẫu dưới — đây là sản phẩm của giai đoạn này.
## Phân loại rủi ro nhanh (để xếp vào báo cáo)
| Mức | Dấu hiệu điển hình | Ghi vào báo cáo |
|---|---|---|
| Cao | Tải code từ xa rồi thực thi, `os.execute`, gửi token/dữ liệu người chơi ra URL lạ | Dừng phân tích sâu, khuyến nghị không cài, chờ người dùng quyết định |
| Trung bình | Event server có thưởng chưa validate khoảng cách/giá, SQL nối chuỗi, `Wait(0)` vô điều kiện | Liệt kê file:dòng, đề xuất đưa vào giai đoạn fix riêng |
| Thấp | Dependency thừa, hàm không ai gọi, config trùng lắp | Ghi nhận để dọn ở đợt refactor sau, không tự sửa trong Analyze |
Phân loại này chỉ để ưu tiên xử lý ở giai đoạn sau; Analyze không tự sửa theo mức rủi ro.

## API
Đọc tĩnh là chính: `fxmanifest.lua`, grep `RegisterNetEvent|AddEventHandler|exports\.|exports\[|MySQL\.|RegisterNUICallback|CreateThread` (phải gồm cả dạng bracket `exports['qb-core']:` — chỉ quét `exports\.` sẽ sót).
## Ví dụ (mẫu báo cáo Analyze)
```markdown
# Analyze: <resource>
- Framework: QBX (điểm cao, bằng chứng fxmanifest:5 `qbx_core`, server/main.lua:12 `exports.qbx_core:GetPlayer`) — chưa xung đột
- Entry point: server `shop:server:buy` (server/main.lua:40), callback `shop:server:balance` lib.callback (server/main.lua:55)
- Dependency thật: qbx_core, ox_lib; ox_inventory chỉ khai báo, không thấy lời gọi — nghi thừa
- Dữ liệu: bảng `player_vehicles` (server/garage.lua:22); item `bread`; job `police` grade>=1
- Rủi ro: chưa thấy validate khoảng cách ở shop:server:buy — xem gợi ý fix ở giai đoạn Plan
- Chưa xác minh: không chạy trong game; hành vi runtime có thể khác phân tích tĩnh
```
## Lỗi thường gặp
- Kết luận framework chỉ từ tên thư mục/resource.
- Bỏ qua file shared khi liệt kê entry point → tưởng config của client.
- Nhảy thẳng vào sửa trong lúc phân tích (sửa xong mất mốc đối chiếu).
- Báo cáo không có file:dòng nên người đọc không kiểm chứng được.
## Checklist
- [ ] Đã có danh mục entry point + dependency thật + dữ liệu chạm tới
- [ ] Framework kèm bằng chứng và mức chắc chắn
- [ ] Rủi ro được liệt kê riêng, đoạn không hiểu ghi `UNVERIFIED`
- [ ] Chưa sửa dòng code nào; mốc behavior-preservation đã sẵn sàng cho giai đoạn sau
## Tham chiếu
[framework-detection](#migration-framework-detection-skill) · [lua-deobfuscation](#reverse-engineering-lua-deobfuscation-skill) · [behavior-preservation](#reverse-engineering-behavior-preservation-skill) · [create-resource](#workflows-create-resource-skill)


---

<a id="workflows-create-resource-skill"></a>

<!-- src: workflows/create-resource/SKILL.md -->

# Workflow: Create Resource
## Mục đích
Từ yêu cầu nghiệp vụ tạo resource chạy được trên **đúng framework đích**, server là nguồn chân lý cho mọi trao đổi giá trị.
## Kích hoạt
Người dùng mô tả tính năng mới (job, shop, garage, minigame...) hoặc nói "tạo resource...".
## Kiến thức & quy tắc
- Chưa rõ framework đích thì chạy nhận diện trên resource mẫu của server hoặc hỏi người dùng; không chọn bừa QBX/ESX/QBCore.
- Đọc fxmanifest và skill framework đích trước khi viết API đầu tiên. Không bịa API: chỉ dùng API có trong bộ skill hoặc đã thấy trong source server đích.
- Thiết kế trước khi viết: danh sách event/callback (tên theo convention `resource:side:action`), item/job/config cần thêm, bảng DB nếu có.
- Mọi net event phía server đều phải validate: người gửi (`source` thật), khoảng cách/trạng thái, số lượng, quyền job, giá lấy từ config server (không nhận giá từ client), rate limit cho event có thưởng.
- Client chỉ gửi ý định ("muốn mua id X"); server quyết định có cho không, trừ tiền gì. Client-side check chỉ để hiển thị, không phải bảo mật.
- `Wait(0)` chỉ trong vòng lặp cần theo dõi theo khung hình thật sự (đang mở menu cần phím); việc chờ giây dùng vòng lặp có `Wait` lớn hơn hoặc event-driven.
- Config để ở shared một chỗ duy nhất; giá trị gameplay nhạy cảm (giá, phần thưởng) phía server tự giữ bản quyền quyết định.
## Quy trình
1. **Analyze yêu cầu**: framework đích, tính năng, luồng người dùng, phần thưởng/giá, item/job/DB cần có — phần nào chưa rõ thì hỏi một lần, liệt kê giả định trong báo cáo.
2. **Plan**: cây file (client/server/shared), fxmanifest tối thiểu, danh sách event/callback/export tự định nghĩa, dependency thật sự cần.
3. **Develop**: viết theo Plan. Mỗi handler server: lấy `source` → validate → mới xử lý giá trị. Callback dùng đúng một hệ theo framework đích (QBX: lib.callback; ESX/QBCore: callback riêng framework) đồng bộ hai phía.
4. **Validate**: grep tự kiểm — không còn API bịa, mọi `RegisterNetEvent` server có validate, không `Wait(0)` thừa, fxmanifest khớp file thật. Chạy `scripts/detect_framework.py` xác nhận không xung đột.
5. **Report** theo mẫu cuối file.
## API
Theo framework đích: QBX (`exports.qbx_core:GetPlayer`, `lib.callback.*`), ESX (`ESX.GetPlayerFromId`, `ESX.RegisterServerCallback`), QBCore (`QBCore.Functions.GetPlayer`, `CreateCallback`). Chi tiết ở `frameworks/<name>/`.
## Ví dụ
```lua
-- server/main.lua (QBX + ox_lib): client chỉ gửi itemId, giá do server quyết định
lib.callback.register('myshop:server:buy', function(src, itemId)
    local cfg = Config.Items[itemId]
    if not cfg then return false, 'invalid_item' end
    local Player = exports.qbx_core:GetPlayer(src)
    if not Player then return false, 'no_player' end
    local ped = GetPlayerPed(src)
    if not ped or ped == 0 then return false, 'no_ped' end
    if #(GetEntityCoords(ped) - cfg.coords) > 3.0 then return false, 'too_far' end
    -- rate-limit theo src (xem mẫu đầy đủ ở development/security-best-practices) trước khi trừ tiền:
    if lastBuy[src] and GetGameTimer() - lastBuy[src] < 800 then return false, 'cooldown' end
    lastBuy[src] = GetGameTimer()
    if not exports.qbx_core:RemoveMoney(src, 'cash', cfg.price, 'myshop-buy') then return false, 'no_money' end
    if not exports.ox_inventory:AddItem(src, itemId, 1) then -- chỉ khi server đích dùng ox_inventory
        exports.qbx_core:AddMoney(src, 'cash', cfg.price, 'myshop-buy-refund') -- cộng thất bại: hoàn nguyên
        return false, 'add_failed_refunded'
    end
    return true
end)
```
## Mẫu báo cáo cuối (Report)
```markdown
# Đã tạo: <resource>
- File đã tạo: fxmanifest.lua, shared/config.lua, client/main.lua, server/main.lua
- Framework + dependency: <QBX/ESX/QBCore>, <danh sách thật>; bằng chứng: <file:dòng>
- API dùng: callback <hệ>, money <types>, inventory <...>
- Event/export tự định nghĩa: <danh sách>
- Hướng dẫn test: <các bước chạy trong game cần người dùng tự làm>
- Chưa kiểm chứng: <chưa chạy game/DB>, giả định: <...>
```
## Lỗi thường gặp
- Nhận giá/số lượng từ client rồi trừ tiền theo số client gửi — khai thác được ngay.
- Callback hai phía khác hệ (lib.callback server, QBCore client) → treo.
- Viết `Wait(0)` cho việc chờ vài giây → lag client.
- Khai báo dependency fxmanifest không dùng, hoặc dùng mà không khai báo.
## Checklist
- [ ] Framework đích có bằng chứng; API đã đối chiếu skill/source đích
- [ ] Mọi handler server có validate `source`/khoảng cách/giá/rate limit
- [ ] fxmanifest khớp file thật và dependency thật
- [ ] Báo cáo theo mẫu; chưa chạy game thì ghi rõ chưa kiểm chứng
## Tham chiếu
[analyze-resource](#workflows-analyze-resource-skill) · [fix-resource](#workflows-fix-resource-skill) · [security-best-practices](#development-security-best-practices-skill) · [events-and-callbacks](#core-events-and-callbacks-skill) · [fxmanifest](#core-fxmanifest-skill)


---

<a id="workflows-fix-resource-skill"></a>

<!-- src: workflows/fix-resource/SKILL.md -->

# Workflow: Fix Resource
## Mục đích
Sửa đúng nguyên nhân gốc với thay đổi nhỏ nhất, không "tiện tay" refactor hay đổi behavior khác.
## Kích hoạt
Có mô tả lỗi: lỗi đỏ console, mất tiền/item, callback treo, xe không lưu, quyền sai...
## Kiến thức & quy tắc
- Không sửa trước khi tái hiện được bằng đọc code/log: lỗi nằm ở file:dòng nào, điều kiện kích hoạt là gì.
- Phân biệt triệu chứng và nguyên nhân: callback treo thường do lệch hệ đăng ký/gọi hoặc nhánh không trả kết quả — không phải do "mạng".
- Sửa tối thiểu: chỉ dòng gây lỗi (+ dòng phụ thuộc trực tiếp). Phát hiện lỗi khác trong lúc sửa → ghi nhận, tách việc riêng.
- Trước khi sửa, chụp mốc behavior-preservation; sau khi sửa diff mốc phải chỉ chứa thay đổi thuộc lỗi đang fix.
- Đọc [debugging](#core-debugging-skill) khi chưa rõ vòng lặp debug (log server/client, tái hiện tối thiểu).
## Quy trình
1. **Analyze lỗi**: mô tả kích hoạt, log/lỗi thấy được, file nghi ngờ. Đọc code quanh đó, đối chiếu framework bằng detect_framework.py nếu chưa rõ.
2. **Plan sửa**: nguyên nhân gốc giả định + bằng chứng file:dòng; phương án sửa tối thiểu; rủi ro đổi behavior.
3. **Develop**: sửa đúng phạm vi đã chốt. Giữ nguyên tên event/callback/API trừ khi chính chúng là nguyên nhân.
4. **Validate**: grep mốc trước/sau; kiểm tra các nhánh trả kết quả (callback), đường lỗi (player nil, thiếu tiền) đi qua an toàn; không còn chuỗi lỗi cũ trong code path.
5. **Report** theo mẫu.
## API
Dùng đúng API framework đích của resource đang sửa (xác định ở bước 1). Không thay framework trong task fix (đó là migrate-resource).
## Ví dụ
```lua
-- Lỗi: nhánh thiếu return khiến client nhận nil (ox_lib bọc handler bằng pcall,
-- thiếu return KHÔNG treo như mẫu cb() của ESX/QBCore — nó trả nil ngay,
-- handler ném lỗi thì trả false). Triệu chứng thật là client không phân biệt được.
-- Trước:
lib.callback.register('garage:server:balance', function(src)
    local Player = exports.qbx_core:GetPlayer(src)
    if Player then return Player.PlayerData.money.bank end
    -- thiếu nhánh else → client nhận nil, tưởng số dư = 0/treo UI ở tầng trên
end)
-- Sau (sửa tối thiểu, thêm đúng nhánh thiếu):
lib.callback.register('garage:server:balance', function(src)
    local Player = exports.qbx_core:GetPlayer(src)
    if not Player then return 0 end
    return Player.PlayerData.money.bank or 0
end)
```
## Mẫu báo cáo cuối (Report)
```markdown
# Đã sửa: <lỗi>
- Nguyên nhân gốc: <mô tả + bằng chứng file:dòng>
- File đã sửa: <danh sách>; thay đổi: <tóm tắt từng chỗ>
- Đối chiếu mốc: event/export/callback còn lại khớp trước/sau (đã grep)
- Hướng dẫn test lại: <bước kích hoạt lỗi cũ xem đã hết chưa>
- Chưa kiểm chứng: <phần chưa chạy game được>
```
## Lỗi thường gặp
- Sửa triệu chứng (thêm `Wait` dài) che mất nguyên nhân (lệch callback).
- Đổi cả tên event khi fix một nhánh — phá resource khác đang nghe.
- Fix xong không kiểm tra đường lỗi (player offline, thiếu item, callback client không trả lời).
- Báo "đã sửa xong" khi mới sửa tĩnh, chưa có cách xác nhận bằng chạy thật — phải ghi rõ.
## Checklist
- [ ] Nguyên nhân gốc có bằng chứng file:dòng, không phải đoán
- [ ] Diff chỉ chứa sửa tối thiểu cho lỗi đó
- [ ] Mọi nhánh callback/event liên quan đều có kết quả xác định
- [ ] Báo cáo có hướng dẫn test lại và phần chưa kiểm chứng
## Tham chiếu
[debugging](#core-debugging-skill) · [events-and-callbacks](#core-events-and-callbacks-skill) · [common-errors](#references-common-errors) · [behavior-preservation](#reverse-engineering-behavior-preservation-skill) · [analyze-resource](#workflows-analyze-resource-skill)


---

<a id="workflows-migrate-resource-skill"></a>

<!-- src: workflows/migrate-resource/SKILL.md -->

# Workflow: Migrate Resource
## Mục đích
Chuyển resource sang framework đích bằng mapping có sẵn, giữ behavior gameplay, thay đổi dữ liệu/API nào có chủ đích đều phải báo rõ.
## Kích hoạt
Người dùng yêu cầu đổi framework (ESX→QBX, ESX→QBCore, QBCore→QBX, QBCore→ESX) hoặc port resource sang server framework khác.
## Kiến thức & quy tắc
- Migate là thay đổi có chủ đích lớn nhất: API framework, schema DB, inventory model có thể khác bản gốc. "Giữ nguyên behavior" ở đây là giữ **nghiệp vụ** (giá, item, job, luồng), không phải giữ từng dòng API.
- Đọc mapping tương ứng ở [migration/](#migration-esx-to-qbx-skill) trước khi sửa: [framework-detection](#migration-framework-detection-skill), [esx-to-qbx](#migration-esx-to-qbx-skill), [esx-to-qbcore](#migration-esx-to-qbcore-skill), [qbcore-to-qbx](#migration-qbcore-to-qbx-skill), [qbcore-to-esx](#migration-qbcore-to-esx-skill).
- Phải xác nhận môi trường đích trước: version core, ox_lib/ox_inventory có không, định nghĩa job/item/money thật, schema DB đích. Thiếu thông tin đích thì hỏi, không đoán.
- QBX compat `qb-core` chỉ là cầu tạm: migrate QBCore→QBX phải hướng tới API QBX native + lib.callback, giữ compat phải ghi nợ trong báo cáo.
- Event/callback/export **nội bộ của resource** giữ nguyên tên; chỉ khác biệt API framework mới được phép lệch mốc — và phải liệt kê.
## Quy trình
1. **Analyze**: framework gốc bằng `scripts/detect_framework.py` + bằng chứng; chụp mốc behavior-preservation bản gốc; xác nhận đích (core version, ox_lib/ox_inventory, job/item/money/schema).
2. **Plan**: bảng mapping áp dụng cho resource này (hàng nào dùng API đích nào, hàng nào cần adapter), thay đổi schema DB dự kiến, dependency đích.
3. **Develop**: đổi init code, player object, money, job, inventory, callback (đồng bộ hai phía), notify, usable item, vehicle, SQL theo mapping. Viết adapter cho phần không có tương đương, giữ chữ ký gọi cũ trong resource.
4. **Validate**: không còn chuỗi framework gốc trong code đích (trừ comment); grep mốc nghiệp vụ (event/export nội bộ khớp bản gốc); `detect_framework.py` phải ra framework đích; checklist của file migration tương ứng đạt.
5. **Report** theo mẫu, đặc biệt nêu thay đổi dữ liệu có chủ đích và phần chưa kiểm chứng trên server đích thật.
## Điểm dừng bắt buộc trước khi Develop
- Chưa xác nhận được môi trường đích (version core, ox_lib/ox_inventory, định nghĩa job/item/money, schema DB) → dừng ở Plan, hỏi người dùng. Đoán môi trường đích bằng kinh nghiệm chung là nguyên nhân migrate hỏng phổ biến nhất.
- Bảng mapping có hàng áp dụng cho resource này nhưng API đích không tồn tại trên bản core đang cài → viết adapter hoặc báo nợ, không bịa tên hàm đích.
- Thay đổi schema DB chưa được người dùng duyệt → không tự đổi tên bảng/cột trong SQL; liệt kê đề xuất map bảng vào Plan trước.

## API
Theo bảng mapping của file migration tương ứng — không tự thêm API ngoài bảng đó và skill framework đích.
## Ví dụ (mẫu đoạn Plan)
```markdown
- Player: ESX.GetPlayerFromId → exports.qbx_core:GetPlayer (server/shop.lua:14)
- Callback: ESX.RegisterServerCallback + cb → lib.callback.register + return (đồng bộ client shop.lua:80 await)
- Inventory: addInventoryItem → exports.ox_inventory:AddItem (đã xác nhận server đích có ox_inventory)
- DB: users(account) → players(money) — thay đổi dữ liệu có chủ đích, cần duyệt
```
## Mẫu báo cáo cuối (Report)
```markdown
# Đã migrate: <resource> <gốc> → <đích>
- File đã sửa/tạo: <danh sách>
- API đã đổi: <theo bảng mapping> ; adapter tự viết: <danh sách hoặc "không có">
- Dependency: <trước → sau>
- Thay đổi dữ liệu có chủ đích: <schema/money/job/inventory khác bản gốc>
- Chưa kiểm chứng: <chưa chạy trên server đích/DB thật>; hướng dẫn test: <luồng nghiệp vụ cần chạy lại>
```
## Lỗi thường gặp
- Migrate một nửa: phía server đổi callback, phía client giữ `cb()` cũ → treo.
- Giữ SQL/schema gốc trên DB đích khác schema → mất dữ liệu im lặng.
- Dựa vào compat QBX rồi tuyên bố đã migrate QBCore→QBX xong.
- Không xác nhận ox_lib/ox_inventory ở đích mà viết code dùng chúng.
## Checklist
- [ ] Framework gốc/đích có bằng chứng; môi trường đích đã xác nhận
- [ ] Toàn bộ hàng bảng mapping đã áp dụng hoặc có adapter báo rõ
- [ ] Không còn API gốc trong code đích; mốc nghiệp vụ khớp bản gốc
- [ ] Thay đổi dữ liệu có chủ đích được liệt kê trong báo cáo
## Tham chiếu
[framework-detection](#migration-framework-detection-skill) · [esx-to-qbx](#migration-esx-to-qbx-skill) · [esx-to-qbcore](#migration-esx-to-qbcore-skill) · [qbcore-to-qbx](#migration-qbcore-to-qbx-skill) · [qbcore-to-esx](#migration-qbcore-to-esx-skill) · [behavior-preservation](#reverse-engineering-behavior-preservation-skill) · [analyze-resource](#workflows-analyze-resource-skill)


---

<a id="workflows-refactor-resource-skill"></a>

<!-- src: workflows/refactor-resource/SKILL.md -->

# Workflow: Refactor Resource
## Mục đích
Cải thiện độ đọc được/cấu trúc của resource đang chạy mà không đổi hành vi quan sát được, từng đợt nhỏ kiểm chứng được.
## Kích hoạt
Code obfuscated/minified, tên biến máy sinh, file một cục, hàm dài, lặp logic — nhưng người dùng vẫn xác nhận resource đang chạy đúng.
## Kiến thức & quy tắc
- Refactor và fix là hai việc khác nhau: phát hiện bug trong lúc refactor thì tách việc, không sửa trá hình.
- Đọc [reverse-engineering/](#reverse-engineering-code-refactoring-skill) và [behavior-preservation](#reverse-engineering-behavior-preservation-skill) trước khi sửa.
- Mỗi đợt: một file, một loại thay đổi, một mục tiêu viết thành một dòng. Xong một đợt phải đối chiếu mốc mới được sang đợt tiếp.
- Code lạ/chưa hiểu: không chạy thử, không xoá. Dấu hiệu backdoor (loadstring từ xa, os.execute...) thì dừng đợt refactor, báo cáo riêng.
- Thứ tự ưu tiên đợt: (1) format/tách khối đọc, (2) rename local theo ngữ cảnh, (3) local hoá API lặp, (4) tách hàm thuần, (5) tách module file — chỉ khi bằng chứng load order rõ.
## Quy trình
1. **Analyze**: cấu trúc hiện tại, danh sách bất biến (event/export/callback/config/SQL/item/job) chụp mốc grep.
2. **Plan**: chia đợt refactor, mỗi đợt ghi mục tiêu + phạm vi file. Đợt nào chạm tên toàn cục phải grep toàn resource trước.
3. **Develop** từng đợt: sửa đúng phạm vi; code không hiểu giữ nguyên + comment `UNCHANGED:`; thay đổi ngoài phạm vi tự revert.
4. **Validate** từng đợt: chạy lại grep mốc, diff phải trống ngoài các mục thuộc phạm vi đợt. Lệch bất biến ngoài phạm vi = dừng, tìm nguyên nhân.
5. **Report** theo mẫu, liệt kê từng đợt và kết quả đối chiếu.
## Thứ tự đợt mẫu cho một resource obfuscated
1. Đợt 0 (chỉ đọc): chụp mốc + danh mục entry point, không sửa dòng nào.
2. Đợt 1 (format): tách khối minified thành hàm/file đọc được, chưa đổi tên.
3. Đợt 2 (rename vòng 1): đặt tên vai trò cho local (`src`, `Player`, `cb`) theo vị trí truyền tham số.
4. Đợt 3 (rename vòng 2): đặt tên ngữ nghĩa (`price`, `reward`) khi đã thấy chỗ dùng; giữ `UNCHANGED:` ở đoạn chưa chắc.
5. Đợt 4 (local hoá/tách hàm): chỉ khi hai đợt rename đã đối chiếu mốc xong.
Mỗi đợt kết thúc bằng grep đối chiếu mốc; lệch bất biến ngoài phạm vi đợt là dừng và revert đợt đó trước khi đi tiếp.

## API
Không thêm API mới. Giữ nguyên mọi lời gọi API sẵn có; chỉ đổi tổ chức/tên nội bộ.
## Ví dụ
```lua
-- Đợt 2 (chỉ rename local trong một handler): diff review được vì chỉ đổi tên
-- Trước: local L1_1=exports.qbx_core:GetPlayer(A0_2); L1_1.Functions.AddMoney('cash',-500)
-- Sau:
local Player = exports.qbx_core:GetPlayer(src)
Player.Functions.AddMoney('cash', -500) -- event 'shop:server:buy' và giá 500 giữ nguyên
```
## Mẫu báo cáo cuối (Report)
```markdown
# Đã refactor: <resource>
- File đã sửa: <danh sách theo đợt>; mỗi đợt: mục tiêu + loại thay đổi
- Bất biến đã đối chiếu: event/export/callback/config/SQL khớp mốc (grep trước/sau)
- Đoạn giữ nguyên vì chưa chắc: <danh sách UNCHANGED>
- Chưa kiểm chứng: <chưa chạy game>; hướng dẫn test: <các luồng nghiệp vụ cần kiểm tra lại>
```
## Lỗi thường gặp
- Trộn rename + tách hàm + sửa logic trong một đợt → diff không review nổi.
- Đổi tên biến toàn cục khi resource khác đang dùng.
- Xoá hàm "không ai gọi" tưởng code chết — có thể đăng ký gián tiếp qua chuỗi.
- Refactor xong không đối chiếu mốc, báo cáo cảm tính "vẫn chạy tốt".
## Checklist
- [ ] Mốc bất biến đã chụp trước đợt đầu
- [ ] Mỗi đợt một loại thay đổi, một phạm vi file; diff sạch ngoài phạm vi
- [ ] Đoạn chưa hiểu giữ nguyên + `UNCHANGED:`; tín hiệu nguy hiểm đã báo riêng
- [ ] Báo cáo theo đợt kèm kết quả đối chiếu grep
## Tham chiếu
[code-refactoring](#reverse-engineering-code-refactoring-skill) · [lua-deobfuscation](#reverse-engineering-lua-deobfuscation-skill) · [code-reconstruction](#reverse-engineering-code-reconstruction-skill) · [behavior-preservation](#reverse-engineering-behavior-preservation-skill) · [analyze-resource](#workflows-analyze-resource-skill)


---

<a id="references-api-reference"></a>

<!-- src: references/api-reference.md -->

# API Reference — Tra nhanh tối thiểu theo framework

Tài liệu tham chiếu (không phải skill): mỗi ô là API đúng của framework đó. Chi tiết từng framework ở `../frameworks/<name>/`. Chỉ dùng các API dưới đây khi chưa kiểm chứng sâu hơn; chữ ký có thể khác theo version — đối chiếu source đang cài (xem [official-documentation.md](#references-official-documentation)).

## Bảng tra nhanh

| Thao tác | QBX (`qbx_core`) | ESX (`es_extended`) | QBCore (`qb-core`) |
|---|---|---|---|
| Khởi tạo object | `exports.qbx_core:GetPlayer(src)` | `ESX = exports['es_extended']:getSharedObject()` rồi `ESX.GetPlayerFromId(src)` | `QBCore = exports['qb-core']:GetCoreObject()` rồi `QBCore.Functions.GetPlayer(src)` |
| Lấy player từ source | `exports.qbx_core:GetPlayer(source)` | `ESX.GetPlayerFromId(source)` | `QBCore.Functions.GetPlayer(source)` |
| Đọc tiền | `Player.PlayerData.money.cash` / `.bank` | `xPlayer.getAccount('bank').money` | `Player.PlayerData.money.cash` / `.bank` |
| Cộng tiền | `exports.qbx_core:AddMoney(src, 'cash', n, reason)` (dạng mới; `player.Functions.AddMoney` là compat đã deprecated) | `xPlayer.addAccountMoney('money', n)` — tiền mặt trên ESX mặc định tên là `money`, không phải `cash` (đối chiếu `Config.Accounts` bản cài) | `Player.Functions.AddMoney('cash', n, reason)` |
| Trừ tiền (kiểm tra đủ) | `exports.qbx_core:RemoveMoney(src, 'cash', n, reason)` — kiểm tra giá trị trả về | Tự kiểm tra `getAccount('money').money >= n` rồi `removeAccountMoney('money', n)` | `Player.Functions.RemoveMoney('cash', n, reason)` — kiểm tra giá trị trả về |
| Đọc job | `Player.PlayerData.job.name`, `.job.grade.level` | `xPlayer.job.name`, `xPlayer.job.grade`, `.job.grade_name` | `Player.PlayerData.job.name`, `.job.grade.level` |
| Đọc/ghi metadata | Đọc `Player.PlayerData.metadata.<key>`; ghi `exports.qbx_core:SetMetadata(src, key, v)` | `xPlayer.getMeta(key)` / `xPlayer.setMeta(key, v)` (kiểm tra bản ESX) | `Player.PlayerData.metadata.<key>`; ghi qua `Player.Functions.SetMetaData(key, v)` |
| Callback server đăng ký | `lib.callback.register(name, function(src, ...) return ... end)` | `ESX.RegisterServerCallback(name, function(src, cb, ...) cb(...) end)` | `QBCore.Functions.CreateCallback(name, function(src, cb, ...) cb(...) end)` |
| Callback client gọi | `lib.callback.await(name, false, ...)` | `ESX.TriggerServerCallback(name, cb, ...)` (hoặc `ESX.AwaitServerCallback`) | `QBCore.Functions.TriggerCallback(name, cb, ...)` |
| Usable item | Theo server đích: Đăng ký qua framework (`exports.qbx_core:CreateUseableItem`) hoặc `server.export` trong `items.lua` của ox_inventory | `ESX.RegisterUsableItem(name, function(src) ... end)` | `QBCore.Functions.CreateUseableItem(name, function(src, item) ... end)` |
| Notify | `lib.notify({ description = msg })` (khi có ox_lib; ox_lib tự render, không tự chuyển sang notify framework) / `exports.qbx_core:Notify(src, msg, type)` từ server | Client: `ESX.ShowNotification(msg)`; server gửi xuống: `TriggerClientEvent('esx:showNotification', src, msg, type, length)` | `Player.Functions.Notify(msg, type)` (server: kèm `src` đầu tiên) |
| Thêm item | `exports.ox_inventory:AddItem(src, name, count, metadata)` nếu ox_inv; ngược lại qua hàm inventory bản core | `xPlayer.addInventoryItem(name, count)` | `Player.Functions.AddItem(name, amount, slot, info)` (qb-inventory) / ox_inventory nếu thay thế |
| Xoá item | `exports.ox_inventory:RemoveItem(src, name, count)` nếu ox_inv | `xPlayer.removeInventoryItem(name, count)` | `Player.Functions.RemoveItem(name, amount, slot)` / ox_inventory nếu thay thế |
| Đếm item | `exports.ox_inventory:GetItemCount(src, name)` nếu ox_inv | `xPlayer.getInventoryItem(name).count` | `Player.Functions.GetItemByName(name)` (qb-inventory) |

## Ghi chú bắt buộc

- **Callback không trộn hệ**: đăng ký và gọi phải cùng hệ và cùng chiều trả kết quả (`return` cho ox_lib, `cb()` cho ESX/QBCore).
- `lib.callback.await` phía client đối số thứ 2 là **delay** (`false`), phía server gọi client đối số thứ 2 là server id.
- ESX account tên tuỳ chỉnh theo server; money types QBX/QBCore cố định theo core. Không tự đoán tên account/money type.
- Grade ESX là số; grade QBCore/QBX thường là bảng có `level` — đọc `job.grade.level` thay vì so sánh trực tiếp.
- Bảng này là tối thiểu tra nhanh. Trước khi dùng trong code thật, mở skill `frameworks/qbx/`, `frameworks/esx/` hoặc `frameworks/qbcore/` tương ứng và đối chiếu version.

## Tham chiếu nội bộ

- [official-documentation.md](#references-official-documentation) — nguồn docs + quy tắc version
- [common-errors.md](#references-common-errors) — lỗi điển hình quanh các API trên
- [compatibility-matrix.md](#references-compatibility-matrix) — inventory/ox_lib/target theo framework
- [events-and-callbacks](#core-events-and-callbacks-skill) — quy tắc callback chi tiết


---

<a id="references-common-errors"></a>

<!-- src: references/common-errors.md -->

# Common Errors — Lỗi kinh điển FiveM

Tài liệu tham chiếu (không phải skill): mỗi lỗi gồm nguyên nhân ngắn + cách sửa. Dùng khi debug hoặc review code. Thứ tự không quan trọng; tra theo triệu chứng.

## Callback & event

1. **Callback dispatcher mismatch (treo vĩnh viễn)** — Nguyên nhân: một phía dùng `lib.callback`, phía kia dùng `QBCore.Functions.TriggerCallback`/`ESX.TriggerServerCallback`. Cách sửa: thống nhất một hệ hai phía; ox_lib dùng `return`, ESX/QBCore dùng `cb()`.
2. **`lib.callback.await(name, ...)` thiếu delay phía client** — Nguyên nhân: đối số 2 phía client là delay, truyền tham số thật vào đó sẽ bị nuốt/lệch. Cách sửa: `lib.callback.await(name, false, ...)`.
3. **Nhánh callback không trả kết quả** — Nguyên nhân/cách sửa tuỳ hệ: ESX/QBCore quên gọi `cb()` ở một nhánh (player nil, thiếu tiền...) → client treo thật vì không ai trả lời. ox_lib thì khác: handler được bọc `pcall` — không `return` ở nhánh đó client nhận `nil` ngay, handler lỗi client nhận `false`; chỉ khi callback chưa đăng ký hoặc quá timeout (`ox:callbackTimeout`, mặc định 300s) thì `await` mới throw. Cách sửa: mọi nhánh đều trả kết quả xác định kể cả đường lỗi, và phía gọi `lib.callback.await` phải `pcall` để sống qua throw timeout.
4. **Đọc `source` từ tham số client gửi** — Nguyên nhân: tin id người gửi do client truyền → giả mạo được. Cách sửa: server chỉ đọc `source` toàn cục của event; id cần đối chiếu phải lấy từ đó.
5. **Đăng ký callback/net event trùng hai lần** — Nguyên nhân: copy-paste handler hoặc load file hai lần trong fxmanifest → handler sau ghi đè/hành vi nhân đôi. Cách sửa: mỗi tên đăng ký đúng một nơi; grep kiểm tra trùng.
6. **TriggerServerEvent dùng nhầm phía / sai tên** — Nguyên nhân: gọi server event từ server hoặc sai chuỗi tên (event nội bộ khác net event). Cách sửa: net event hai chiều dùng `TriggerServerEvent`/`TriggerClientEvent`; event nội bộ cùng phía dùng `TriggerEvent` + `AddEventHandler` (không net-register nếu không cần mạng).

## Client & vòng lặp

7. **Wait(0) spam cả khi không cần** — Nguyên nhân: vòng lặp theo dõi vô điều kiện chạy mỗi khung hình dù menu/điều kiện đã đóng. Cách sửa: chỉ `Wait(0)` khi thật sự cần theo khung hình; ngoài phạm vi đó dùng `Citizen.Wait` lớn hơn hoặc event-driven, và tắt vòng lặp khi rời trạng thái.
8. **GetPlayerPed cache cũ / ped không cập nhật** — Nguyên nhân: lưu `PlayerPedId()` một lần rồi dùng mãi, ped đổi sau respawn/teleport. Cách sửa: lấy lại ped trong vòng lặp/gần điểm dùng; không cache qua các lần respawn.
9. **Entity handle dùng qua mạng sai cách** — Nguyên nhân: client tự ý sửa entity không phải của mình, hoặc dùng handle server không tồn tại ở client. Cách sửa: thao tác entity qua owner của nó; đồng bộ qua server khi cần (entity của người khác không tự sửa).
10. **Model chưa load đã spawn** — Nguyên nhân: gọi spawn/attach ngay sau `RequestModel` mà không chờ load. Cách sửa: chờ `HasModelLoaded` (vòng lặp có timeout) trước khi tạo entity; timeout thì bỏ qua và báo lỗi rõ thay vì spawn hỏng.
11. **NUI focus không tắt** — Nguyên nhân: mở `SetNuiFocus(true, true)` nhưng đóng menu không gọi lại, hoặc callback NUI lỗi làm gián đoạn. Cách sửa: mọi đường đóng (click đóng, ESC ở JS, lỗi) đều `SetNuiFocus(false, false)`. Khi NUI đang giữ focus, control của game bị chặn nên ESC phải xử lý ở JS (`keydown`) rồi fetch callback đóng — vòng `IsControlJustPressed` ở Lua không nhận được phím này.
12. **Không kiểm tra nil sau callback/event** — Nguyên nhân: giả định player/item luôn tồn tại; player thoát giữa chừng → lỗi đỏ hoặc mất dữ liệu. Cách sửa: kiểm tra nil ở đầu handler, trả kết quả an toàn và dọn trạng thái theo `source` khi `playerDropped`.

## Bảo mật & validate server

13. **Không validate phía server** — Nguyên nhân: tin khoảng cách/giá/số lượng client gửi. Cách sửa: server lấy `source` thật, tự tính khoảng cách từ `GetEntityCoords(GetPlayerPed(source))`, giá từ config server, kiểm tra item/job/quyền trước khi thưởng.
14. **Event có thưởng không rate-limit** — Nguyên nhân: client spam event nhận thưởng liên tục. Cách sửa: theo dõi thời gian lần cuối theo `source`, chặn khoảng cách thời gian tối thiểu; dọn map theo người chơi khi rời server.
15. **SQL nối chuỗi với đầu vào người dùng** — Nguyên nhân: `"... WHERE id = "..id` mở đường SQL injection và vỡ khi có dấu nháy. Cách sửa: luôn dùng tham số hoá của oxmysql (`MySQL.query.await`/`MySQL.prepare.await` với placeholder `?`), không nối chuỗi đầu vào.

## Framework & dependency

16. **Sai framework API (ESX code trên QBCore và ngược lại)** — Nguyên nhân: nhận diện sai từ đầu. Cách sửa: chạy `scripts/detect_framework.py` và đọc skill framework-detection; đổi toàn bộ nhóm API (player, money, job, callback) theo bảng mapping.
17. **Giả định server có ox_lib/ox_inventory** — Nguyên nhân: viết `lib.*`/`exports.ox_inventory` mà fxmanifest đích không có. Cách sửa: đọc dependency server đích trước; thiếu thì dùng API mặc định của core hoặc hỏi người dùng, không tự thêm tĩnh.
18. **`exports.qbx_core` nhưng gọi method QBCore qua compat mà cố tình... (compat một phần)** — Nguyên nhân: dựa vào lớp tương thích `qb-core` trên QBX tưởng là native. Cách sửa: migrate sang API QBX native; phần giữ compat phải ghi nợ trong báo cáo.
19. **fxmanifest thiếu dependency hoặc khai báo thừa** — Nguyên nhân: dùng export của resource khác mà không khai, hoặc khai cho có. Cách sửa: dependency = đúng tập resource thật sự được gọi; kiểm tra cả script `@resource/...`.
20. **Nhầm qb-inventory với ox_inventory (slot/metadata)** — Nguyên nhân: chữ ký `AddItem` khác nhau, tham số thứ 3 là slot ở qb-inventory nhưng là metadata/count ở ox_inventory tuỳ lời gọi. Cách sửa: xác định inventory server đích rồi dùng đúng chữ ký của nó.
21. **Job grade so sánh sai kiểu** — Nguyên nhân: ESX grade là số, QBCore/QBX grade thường là bảng có `level`. Cách sửa: ESX so sánh `job.grade`, QBCore/QBX đọc `job.grade.level` sau khi kiểm tra định nghĩa job đích.
22. **Money type/account không tồn tại** — Nguyên nhân: dùng tên account ESX tuỳ chỉnh trên QBCore hoặc money type không có trong core. Cách sửa: đối chiếu money types/account thật trên server đích trước khi viết `AddMoney`/`getAccount`.
23. **Callback QBCore trùng tên song song ghi đè** — Nguyên nhân: bản chất lưu callback phía client theo tên, gọi chồng cùng tên sẽ đè nhau. Cách sửa: tránh await chồng cùng tên; cần song song thì dùng hệ callback hỗ trợ hoặc tuần tự hoá.
24. **Server callback đăng ký nhưng client không có quyền/không gọi đúng tên** — Nguyên nhân: sai chính tả tên callback giữa hai phía (chuỗi literal). Cách sửa: grep tên callback hai phía và đối chiếu từng ký tự; giữ convention `resource:side:action`.
25. **Đổi hàng đợi bằng cách thêm Wait dài để "hết lỗi"** — Nguyên nhân: che nguyên nhân gốc (race giữa load model/callback/phụ thuộc khởi tạo). Cách sửa: tìm đúng điểm race (khởi tạo framework, load model, thứ tự script trong fxmanifest) và sửa tại đó; Wait chỉ là cách đợi có điều kiện xác minh.

## Tham chiếu nội bộ

- [api-reference.md](#references-api-reference) — API đúng từng framework
- [official-documentation.md](#references-official-documentation) — nguồn docs + xác minh version
- [debugging](#core-debugging-skill) — quy trình debug tổng quát
- [events-and-callbacks](#core-events-and-callbacks-skill) — quy tắc callback chi tiết


---

<a id="references-compatibility-matrix"></a>

<!-- src: references/compatibility-matrix.md -->

# Compatibility Matrix — Framework × Thư viện phổ biến

Tài liệu tham chiếu (không phải skill): mức độ theo từng ô là **khuyên dùng / mặc định / chạy được qua bridge / không dùng**, kèm điều kiện bắt buộc. "Mặc định" nghĩa là core cài sẵn dùng cơ chế đó; vẫn phải đọc fxmanifest server đích trước khi giả định.

Chú thích mức:

- **Mặc định**: đi kèm/mặc định của core đó trên phần lớn server.
- **Khuyên dùng**: cộng đồng/core khuyến nghị, native cho framework đó.
- **Bridge**: chạy được qua lớp tương thích/adapter, có điều kiện và rủi ro đổi hành vi.
- **Không dùng**: không có cơ chế tương đương hoặc xung đột trực tiếp.

## Ma trận

| Thư viện | QBX (`qbx_core`) | ESX (`es_extended`) | QBCore (`qb-core`) |
|---|---|---|---|
| **ox_lib** | **Mặc định/Khuyên dùng** — callback, notify, context/menu của hệ Qbox dựa trên ox_lib. Điều kiện: có `ox_lib` trong dependency server đích. | **Bridge/Khuyên dùng có điều kiện** — thêm ox_lib song song được (callback, notify, context), nhưng callback framework ESX vẫn tồn tại riêng; không trộn hệ. Điều kiện: thống nhất hệ callback từng luồng. | **Bridge** — thêm ox_lib được, callback/notify có thể dùng song song với hệ QBCore từng phần. Điều kiện: mỗi luồng chọn một hệ callback duy nhất hai phía. |
| **ox_inventory** | **Khuyên dùng** — inventory phổ biến trên hệ Qbox; item có slot/metadata rõ ràng. Điều kiện: server đích thay inventory mặc định bằng ox_inventory; khai báo `ox_inventory` dependency. | **Bridge (thay thế)** — thay inventory ESX mặc định bằng ox_inventory được, nhưng phải đổi toàn bộ lời gọi add/remove/count sang `exports.ox_inventory`, và map item/metadata. Điều kiện: migrate inventory có chủ đích, báo thay đổi dữ liệu. | **Không hỗ trợ chính thức** — ox_inventory 2.48.3 không có bridge QBCore. Giữ qb-inventory, hoặc kiểm tra source nếu server dùng fork/bản cũ. |
| **qb-inventory** | **Không dùng (trực tiếp)** — inventory của hệ QBX là ox_inventory (hoặc cơ chế riêng theo server); qb-inventory là của hệ QBCore. chạy qua bridge chỉ khi server đích thật sự cài và cấu hình nó. Điều kiện: xác nhận inventory mặc định của server đích trước. | **Không dùng** — ESX có inventory riêng; qb-inventory không phải cơ chế ESX, ghép vào là chồng hệ không cần thiết. | **Mặc định** — inventory đi kèm hệ QBCore truyền thống (slot + info). Điều kiện: nếu server thay bằng ox_inventory thì chuyển sang hàng ox_inventory ở trên. |
| **oxmysql** | **Khuyên dùng** — truy vấn async với tham số hoá, dùng cho schema qbx_core. Điều kiện: tên bảng/cột theo schema server đích, luôn dùng placeholder `?` (hoặc `MySQL.prepare.await`). | **Khuyên dùng** — ESX hiện đại dùng oxmysql thay mysql-async cũ; giữ nguyên tên bảng ESX khi còn trên ESX. Điều kiện: tránh nối chuỗi SQL. | **Khuyên dùng** — như QBX nhưng schema QBCore. Điều kiện: đối chiếu bảng/cột bản QBCore đang cài. |
| **target (ox_target)** | **Khuyên dùng** — `ox_target` là lựa chọn của hệ Qbox/Overextended. Điều kiện: khai báo dependency, tên export đúng bản đang cài. | **Bridge** — ox_target thêm vào ESX được (target là lớp tương tác, tách khỏi core), nhưng resource cũ dùng target khác phải đổi lời gọi. Điều kiện: một hệ target duy nhất trên server. | **Bridge** — ox_target thay qb-target được; đổi lời gọi `AddBoxZone`/`addLocalEntity`... theo API ox_target. Điều kiện: không chạy hai hệ target cùng lúc. |
| **target (qb-target)** | **Không dùng** — qb-target thuộc hệ QBCore; trên QBX chỉ chạy qua compat khi server đích cấu hình, không phải hướng khuyến nghị. | **Không dùng** — không phải cơ chế ESX; ESX server thường dùng target riêng hoặc ox_target qua bridge. | **Mặc định/Khuyên dùng (truyền thống)** — target đi kèm hệ QBCore cũ. Điều kiện: nếu server chuyển ox_target thì đổi theo hàng ox_target. |
| **appearance** | **Khuyên dùng: illenium-appearance** (phổ biến trên QBX/QBCore) — đổi trang phục/face qua export của resource appearance server đích. Điều kiện: đúng tên export và metadata nhân vật của bản đang cài. | **Theo server** — ESX dùng resource appearance riêng của server (skinchanger truyền thống hoặc illenium khi đã cài). Điều kiện: xác nhận resource appearance thật trên server, không giả định. | **Khuyên dùng: illenium-appearance** như QBX. Điều kiện: tương thích metadata/skin của bản QBCore đang cài. |
| **voice (pma-voice)** | **Khuyên dùng** — pma-voice là lựa chọn voice phổ biến, độc lập với core. Điều kiện: cấu hình kênh/range theo server. | **Khuyên dùng** — như QBX, độc lập với core. Điều kiện: không chạy hai hệ voice cùng lúc. | **Khuyên dùng** — như QBX. Điều kiện: tương tự. |

## Điều kiện áp dụng chung

1. Ma trận là định hướng, **server đích thắng**: chỉ lớp "khuyên dùng/mặc định" khi dependency thật sự xuất hiện trong fxmanifest server đích.
2. Hàng "Bridge" luôn kèm việc đổi lời gọi API trong resource — không phải chỉ thêm dependency.
3. Hai hệ cùng loại (hai inventory, hai target, hai voice) không chạy song song trên một server.
4. Inventory thay đổi là thay đổi dữ liệu (slot/metadata): phải nêu trong báo cáo migrate, không trình bày như tương thích vô hình.
5. Cần chi tiết API từng tổ hợp: xem thư mục `../integrations/` và skill framework tương ứng.

## Tham chiếu nội bộ

- [api-reference.md](#references-api-reference) — API inventory/money/job theo framework
- [official-documentation.md](#references-official-documentation) — docs ox_lib/ox_inventory/oxmysql/ox_target (Overextended)
- [framework-detection](#migration-framework-detection-skill) — nhận diện framework trước khi áp ma trận


---

<a id="references-official-documentation"></a>

<!-- src: references/official-documentation.md -->

# Official Documentation — Nguồn chính thức & quy tắc xác minh

Tài liệu tham chiếu (không phải skill): bảng URL docs chính thức của FiveM và các framework/thư viện dùng trong bộ skill này, kèm quy tắc xác minh phiên bản trước khi dùng API. Nếu offline hoặc không truy cập được: **không bịa** — chỉ dùng API đã có trong bộ skill này hoặc đã nhìn thấy trong source đang cài, và nêu rõ phần chưa xác minh được.

## Bảng URL chính thức

| Chủ đề | URL chính thức |
|---|---|
| FiveM natives (client/server API gốc) | https://docs.fivem.net/natives/ |
| FiveM resource / fxmanifest | https://docs.fivem.net/docs/scripting-reference/resource-manifest/resource-manifest/ |
| FiveM events (game events, client/server events) | https://docs.fivem.net/docs/scripting-manual/working-with-events/ |
| Qbox (qbx_core) documentation | https://docs.qbox.re/ |
| QBCore documentation | https://docs.qbcore.org/ |
| ESX Legacy documentation | https://docs.esx-framework.org/ |
| ox_lib documentation | https://overextended.dev/ox_lib |
| ox_inventory documentation | https://overextended.dev/ox_inventory |
| oxmysql documentation | https://overextended.dev/oxmysql |
| ox_target documentation | https://overextended.dev/ox_target |
| Overextended (trang chủ các thư viện ox_*) | https://overextended.dev/ |

> URL trên là entry point chính thức đã biết; khi mở được docs, luôn đối chiếu thêm **version** của resource đang cài trên server người dùng (xem quy tắc bên dưới) — docs mới nhất có thể mô tả API chưa có trên server cũ hơn hoặc ngược lại.

## Hai nhánh ox
`ox_lib`, `oxmysql`... hiện có nhánh `overextended` và nhánh `CommunityOx` (tài liệu: https://coxdocs.dev), số phiên bản khác nhau. Đọc `repository` và `version` của bản đang cài trước khi chọn tài liệu.

## Quy tắc xác minh version

1. Đọc `version` trong `fxmanifest.lua` của dependency thật trên máy người dùng (hoặc server đích) trước khi dùng bất kỳ API nào có dấu hiệu mới (callback, target option, inventory metadata...).
2. Đối chiếu chữ ký hàm ở ba nguồn theo thứ tự thắng: (1) source đang cài trên máy người dùng, (2) bộ skill này, (3) docs trực tuyến đúng version. Source trên máy thắng docs.
3. API chỉ có ở docs version mới hơn bản đang cài → không dùng; ghi "cần nâng cấp <dependency> lên bản X" nếu người dùng muốn dùng.
4. Hàm đổi tên/đổi chữ ký giữa các version (điển hình: callback ox_lib các bản, API inventory) → grep source đang cài để lấy đúng chữ ký, không copy ví dụ từ docs khác version.

## Quy tắc khi offline / không xác minh được

- Không bịa tên hàm, tên event, tham số hay giá trị mặc định. Thiếu bằng chứng thì nói rõ "chưa xác minh được API này trên bản đang cài".
- Chỉ dùng tập API tối thiểu đã có trong `references/api-reference.md` của bộ skill và đã thấy trong code người dùng gửi.
- Mọi đoạn code dùng API chưa xác minh được phải được đánh dấu trong báo cáo cuối là chưa kiểm chứng, kèm hướng dẫn người dùng cách tự kiểm tra (mở file của dependency tương ứng, tìm tên hàm).

## Cảnh báo thực hành

- Nhiều bài viết/video hướng dẫn trên mạng mô tả API của bản cũ hoặc fork riêng — không lấy làm bằng chứng.
- Tên resource giống nhau không có nghĩa cùng API: `qb-target` và `ox_target` khác hệ; `qb-inventory` và `ox_inventory` khác model slot/metadata.
- Khi docs và source đang cài mâu thuẫn, tin source đang cài và ghi nhận mâu thuẫn trong báo cáo.

## Tham chiếu nội bộ

- [api-reference.md](#references-api-reference) — bảng tra nhanh API đúng framework
- [compatibility-matrix.md](#references-compatibility-matrix) — mức tương thích ox_lib/ox_inventory/target/voice...
- [framework-detection](#migration-framework-detection-skill) — nhận diện framework trước khi tra docs
