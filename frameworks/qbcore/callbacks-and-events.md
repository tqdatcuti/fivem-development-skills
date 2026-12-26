---
name: qbcore-callbacks-and-events
description: Callback và event trên QBCore: CreateCallback/TriggerCallback với cb(...), chiều client-callback ở bản mới, và bẫy gọi chồng cùng tên phía client. Đọc khi đăng ký/gọi callback QBCore.
---
# QBCore — Callbacks & Events
## Mục đích
Đăng ký/gọi callback QBCore đúng mẫu `cb(...)`, tránh treo và tránh ghi đè callback khi gọi chồng.
## Kích hoạt
Có `QBCore.Functions.CreateCallback` / `TriggerCallback`, hoặc cần server chờ kết quả từ client trên QBCore.
## Kiến thức & quy tắc
- Mẫu chuẩn: server `QBCore.Functions.CreateCallback(name, function(source, cb, ...) cb(result) end)`; client `QBCore.Functions.TriggerCallback(name, function(result) ... end, ...)`. Handler kết thúc bằng `cb(...)` ở **mọi** nhánh — nhánh lỗi cũng gọi `cb(nil/false)`. Viết `return x` kiểu ox_lib là sai mẫu cho hệ này.
- Callback phía client của QBCore được lưu theo **tên**: gọi hai lần cùng tên trong lúc lần đầu chưa trả lời sẽ ghi đè handler của lần đầu, lần đầu có thể không bao giờ nhận kết quả. Tránh gọi chồng cùng tên; nếu cần, dùng hàng đợi/flag phía client (xem [core/events-and-callbacks](../../core/events-and-callbacks/SKILL.md)).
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
[SKILL.md](SKILL.md) · [../../core/events-and-callbacks/SKILL.md](../../core/events-and-callbacks/SKILL.md) · [player-management.md](player-management.md) · https://docs.qbcore.org/
