---
name: ox-target
description: Target bằng ox_target: entity/model/box/sphere zone, groups, canInteract, onSelect. Đọc khi server QBX/ox dùng ox_target thay qb-target.
---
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

[qb-target](../qb-target/SKILL.md) · [compatibility](../../development/compatibility/SKILL.md) · [security](../../development/security-best-practices/SKILL.md)
