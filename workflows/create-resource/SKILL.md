---
name: create-resource
description: Tạo mới resource FiveM từ yêu cầu — nhận diện framework đích, thiết kế event/callback/config, viết code server-validate và báo cáo theo mẫu. Dùng khi làm resource mới.
---
# Workflow: Create Resource
## Mục đích
Từ yêu cầu nghiệp vụ tạo resource chạy được trên **đúng framework đích**, server là nguồn chân lý cho mọi trao đổi giá trị.
## Kích hoạt
Người dùng mô tả tính năng mới (job, shop, garage, minigame...) hoặc nói "tạo resource...".
## Kiến thức & quy tắc
- Chưa rõ framework đích thì chạy nhận diện trên resource mẫu của server hoặc hỏi người dùng; không chọn bừa QBX/ESX/QBCore.
- Đọc fxmanifest và skill framework đích trước khi viết API đầu tiên. Không bịa API: chỉ dùng API có trong bộ skill hoặc đã thấy trong source server đích.
- Thiết kế trước khi viết: danh sách event/callback (tên theo convention `resource:side:action`), item/job/config cần thêm, bảng DB nếu có.
- Mọi net event phía server đều phải validate: người gửi (`source` thật), khoảng cách/trạng thái, số lượng, quyền job, giá lấy từ config server (không nhận giá từ client), rate limit cho event có thưởng.
- Client chỉ gửi ý định ("muốn mua id X"); server quyết định có cho không, trừ tiền gì. Client-side check chỉ để hiển thị, không phải bảo mật.
- `Wait(0)` chỉ trong vòng lặp cần theo dõi theo khung hình thật sự (đang mở menu cần phím); việc chờ giây dùng vòng lặp có `Wait` lớn hơn hoặc event-driven.
- Config để ở shared một chỗ duy nhất; giá trị gameplay nhạy cảm (giá, phần thưởng) phía server tự giữ bản quyền quyết định.
## Quy trình
1. **Analyze yêu cầu**: framework đích, tính năng, luồng người dùng, phần thưởng/giá, item/job/DB cần có — phần nào chưa rõ thì hỏi một lần, liệt kê giả định trong báo cáo.
2. **Plan**: cây file (client/server/shared), fxmanifest tối thiểu, danh sách event/callback/export tự định nghĩa, dependency thật sự cần.
3. **Develop**: viết theo Plan. Mỗi handler server: lấy `source` → validate → mới xử lý giá trị. Callback dùng đúng một hệ theo framework đích (QBX: lib.callback; ESX/QBCore: callback riêng framework) đồng bộ hai phía.
4. **Validate**: grep tự kiểm — không còn API bịa, mọi `RegisterNetEvent` server có validate, không `Wait(0)` thừa, fxmanifest khớp file thật. Chạy `scripts/detect_framework.py` xác nhận không xung đột.
5. **Report** theo mẫu cuối file.
## API
Theo framework đích: QBX (`exports.qbx_core:GetPlayer`, `lib.callback.*`), ESX (`ESX.GetPlayerFromId`, `ESX.RegisterServerCallback`), QBCore (`QBCore.Functions.GetPlayer`, `CreateCallback`). Chi tiết ở `frameworks/<name>/`.
## Ví dụ
```lua
-- server/main.lua (QBX + ox_lib): client chỉ gửi itemId, giá do server quyết định
lib.callback.register('myshop:server:buy', function(src, itemId)
    local cfg = Config.Items[itemId]
    if not cfg then return false, 'invalid_item' end
    local Player = exports.qbx_core:GetPlayer(src)
    if not Player then return false, 'no_player' end
    local ped = GetPlayerPed(src)
    if not ped or ped == 0 then return false, 'no_ped' end
    if #(GetEntityCoords(ped) - cfg.coords) > 3.0 then return false, 'too_far' end
    -- rate-limit theo src (xem mẫu đầy đủ ở development/security-best-practices) trước khi trừ tiền:
    if lastBuy[src] and GetGameTimer() - lastBuy[src] < 800 then return false, 'cooldown' end
    lastBuy[src] = GetGameTimer()
    if not exports.qbx_core:RemoveMoney(src, 'cash', cfg.price, 'myshop-buy') then return false, 'no_money' end
    if not exports.ox_inventory:AddItem(src, itemId, 1) then -- chỉ khi server đích dùng ox_inventory
        exports.qbx_core:AddMoney(src, 'cash', cfg.price, 'myshop-buy-refund') -- cộng thất bại: hoàn nguyên
        return false, 'add_failed_refunded'
    end
    return true
end)
```
## Mẫu báo cáo cuối (Report)
```markdown
# Đã tạo: <resource>
- File đã tạo: fxmanifest.lua, shared/config.lua, client/main.lua, server/main.lua
- Framework + dependency: <QBX/ESX/QBCore>, <danh sách thật>; bằng chứng: <file:dòng>
- API dùng: callback <hệ>, money <types>, inventory <...>
- Event/export tự định nghĩa: <danh sách>
- Hướng dẫn test: <các bước chạy trong game cần người dùng tự làm>
- Chưa kiểm chứng: <chưa chạy game/DB>, giả định: <...>
```
## Lỗi thường gặp
- Nhận giá/số lượng từ client rồi trừ tiền theo số client gửi — khai thác được ngay.
- Callback hai phía khác hệ (lib.callback server, QBCore client) → treo.
- Viết `Wait(0)` cho việc chờ vài giây → lag client.
- Khai báo dependency fxmanifest không dùng, hoặc dùng mà không khai báo.
## Checklist
- [ ] Framework đích có bằng chứng; API đã đối chiếu skill/source đích
- [ ] Mọi handler server có validate `source`/khoảng cách/giá/rate limit
- [ ] fxmanifest khớp file thật và dependency thật
- [ ] Báo cáo theo mẫu; chưa chạy game thì ghi rõ chưa kiểm chứng
## Tham chiếu
[analyze-resource](../analyze-resource/SKILL.md) · [fix-resource](../fix-resource/SKILL.md) · [security-best-practices](../../development/security-best-practices/SKILL.md) · [events-and-callbacks](../../core/events-and-callbacks/SKILL.md) · [fxmanifest](../../core/fxmanifest/SKILL.md)
