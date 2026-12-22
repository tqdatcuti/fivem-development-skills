---
name: qb-target
description: Target mắt bằng qb-target: AddBoxZone/AddTargetEntity/AddTargetModel và option server/client. Đọc khi tương tác bằng mắt kiểu QBCore.
---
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

[ox_target](../ox_target/SKILL.md) · [compatibility](../../development/compatibility/SKILL.md) · [security](../../development/security-best-practices/SKILL.md)
