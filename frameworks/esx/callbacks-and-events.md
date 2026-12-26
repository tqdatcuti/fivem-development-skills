---
name: esx-callbacks-and-events
description: Callback và event trên ESX Legacy: RegisterServerCallback/TriggerServerCallback, mẫu AwaitServerCallback ở bản mới, chiều ngược server-hỏi-client theo version. Đọc khi đăng ký/gọi callback ESX.
---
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
[SKILL.md](SKILL.md) · [../../core/events-and-callbacks/SKILL.md](../../core/events-and-callbacks/SKILL.md) · [player-management.md](player-management.md) · https://docs.esx-framework.org/
