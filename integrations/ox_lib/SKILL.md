---
name: ox-lib
description: Callback, progress, notify, input, context, zone, point, textUI của ox_lib. Đọc khi resource dùng global lib/cache hoặc cần UI không tự làm NUI.
---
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

[events-and-callbacks](../../core/events-and-callbacks/SKILL.md) · [security](../../development/security-best-practices/SKILL.md) · https://overextended.github.io/ox_lib/
