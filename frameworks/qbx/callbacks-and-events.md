---
name: qbx-callbacks-and-events
description: Callback và event trên Qbox — native là ox_lib lib.callback hai chiều; phân biệt event QBX native và event QBCore-legacy tương thích. Đọc khi đăng ký/gọi callback hoặc cần chờ kết quả từ phía đối diện.
---
# QBX — Callbacks & Events
## Mục đích
Dùng đúng hệ callback native của QBX (ox_lib), không trộn với hệ ESX/QBCore, và phân biệt event native với event compat.
## Kích hoạt
Có `lib.callback.register/await`, cần server hỏi client (hoặc ngược lại), hoặc nghe/phát event của qbx_core.
## Kiến thức & quy tắc
- Callback native của QBX là **ox_lib `lib.callback`** (xem [core/events-and-callbacks](../../core/events-and-callbacks/SKILL.md)): server `lib.callback.register(name, function(source, ...) return ... end)`; client `lib.callback.await(name, false, ...)`; server hỏi client: `lib.callback.await(name, src, ...)`.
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
[SKILL.md](SKILL.md) · [../../core/events-and-callbacks/SKILL.md](../../core/events-and-callbacks/SKILL.md) · [exports-and-api.md](exports-and-api.md) · https://docs.qbox.re/
