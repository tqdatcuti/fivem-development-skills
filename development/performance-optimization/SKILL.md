---
name: performance-optimization
description: Đo bằng resmon, Wait() có điều kiện, zone/point thay polling, streaming entity, cache ox_lib. Đọc khi resource ăn ms/FPS hoặc cần tối ưu vòng lặp.
---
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

[ox_lib](../../integrations/ox_lib/SKILL.md) · [fivem-fundamentals](../../core/fivem-fundamentals/SKILL.md) · [database-development](../database-development/SKILL.md)
