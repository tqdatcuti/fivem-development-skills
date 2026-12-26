---
name: security-best-practices
description: Server authoritative, validate RegisterNetEvent, chống dup item/tiền, rate limit, CancelEvent. Đọc khi viết bất kỳ handler server nào nhận dữ liệu từ client.
---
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

[events-and-callbacks](../../core/events-and-callbacks/SKILL.md) · [database-development](../database-development/SKILL.md) · [ox_inventory](../../integrations/ox_inventory/SKILL.md)
