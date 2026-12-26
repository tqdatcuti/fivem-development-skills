---
name: events-and-callbacks
description: Cú pháp net event, local event, callback, rate limit, debug callback treo. Đọc khi đăng ký/gọi event hoặc callback.
---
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
[ox_lib](../../integrations/ox_lib/SKILL.md) · framework `callbacks-and-events.md`
