---
name: fivem-fundamentals
description: Runtime CitizenFX/FiveM, natives, entity, OneSync, statebag, resource lifecycle. Đọc khi code đụng tới ped, vehicle, entity, network ID, thread hoặc start/stop resource.
---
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
[events](../events-and-callbacks/SKILL.md) · [performance](../../development/performance-optimization/SKILL.md) · https://docs.fivem.net/
