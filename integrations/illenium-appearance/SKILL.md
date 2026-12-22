---
name: illenium-appearance
description: Lưu/lấy ngoại hình nhân vật bằng illenium-appearance: setPlayerAppearance, getPlayerAppearance, model, outfit theo job. Đọc khi code đụng tới skin/clothing.
---
# illenium-appearance

## Mục đích

Áp và lưu ngoại hình nhân vật (đầu, mặt, tóc, quần áo, hình xăm) qua một resource dùng chung, thay vì tự chế hệ thống skin riêng.

## Kích hoạt

- **Dấu hiệu nhận diện**: `ensure illenium-appearance`; gọi bằng `exports['illenium-appearance']:`; bảng lưu ngoại hình trong DB của resource (kiểm tra tên bảng/cột trong bản cài, thường là JSON theo citizenid).
- **Không giả định luôn có sẵn**: hệ thống appearance là tùy chọn theo server. Nhiều server dùng skin riêng của framework hoặc resource khác. Kiểm tra `GetResourceState('illenium-appearance')` và framework bridge của bản cài (QBCore/QBX/ESX hỗ trợ mức khác nhau).

## Kiến thức & quy tắc

- Client export chính: `setPlayerAppearance(appearance)` áp bảng ngoại hình xuống ped hiện tại; `getPlayerAppearance()` đọc ngoại hình hiện tại của mình; `setPlayerModel(model)` đổi model ped; `changeJobOutfit(...)` áp outfit theo job đã cấu hình. Tham số chính xác của từng export (đặc biệt `changeJobOutfit` nhận job/wardrobe theo config nào) — kiểm tra trong fxmanifest/client của bản cài.
- Server export: `getPlayerAppearance(source)` lấy ngoại hình đã lưu của người chơi; lưu trữ thường diễn ra qua luồng riêng của resource khi người chơi thoát menu. Callback server lấy "full appearance" (gồm cả model) dùng nội bộ illenium-appearance — tên đăng ký chính xác (vd kiểu `illenium-appearance:server:getAppearance`) **kiểm tra trong source server của bản cài**, không giả định.
- Bảng appearance gồm các phần: `model`, `headBlend` (dáng mặt/màu da và độ trộn), `faceFeatures` (mũi/môi/cằm...), `headOverlays` (mụn, má hồng, son, mắt kính áp...), `hair` (kiểu + màu + highlight), `components` (quần áo theo component id), `props` (mũ/kính theo prop id), `tattoos` (danh sách collection/overlay/zone). Chỉ truyền các trường bản cài hỗ trợ; thừa trường thường bị bỏ qua khi lưu.
- Lưu trữ: ngoại hình lưu dạng JSON trong DB theo `citizenid` (bảng của illenium-appearance). Đọc/ghi trực tiếp DB này là đường tắt — chỉ làm khi hiểu schema bản cài; đường chuẩn là qua export của resource.
- Áp appearance lúc spawn là trách nhiệm của luồng spawn của framework/resource khác (thường framework gọi khi nhân vật load xong). Resource của bạn chỉ nên gọi `setPlayerAppearance` sau khi ped tồn tại và model đã load.
- Outfit theo job: cấu hình sẵn theo từng job (kiểu đồng phục từng cơ quan) trong bản cài; `changeJobOutfit` áp theo cấu hình đó chứ không nhận bảng quần áo tự chế từ client. Muốn đồng phục riêng, sửa cấu hình jobs của illenium-appearance (cạnh file config của nó) thay vì tự ghi đè appearance.
- Bảng appearance do client gửi lên để lưu phải được server kiểm tra lại: client sửa được mọi trường (kể cả đổi model thành model không được phép trên server). Chỉ chấp nhận các trường ngoại hình hiển thị; chặn model không được phép trên server theo quy định của server bạn.

## API

Client: `setPlayerAppearance`, `getPlayerAppearance`, `setPlayerModel`, `changeJobOutfit`, mở menu tuỳ biến (export mở customization của bản cài). Server: `getPlayerAppearance(source)`, lưu ngoại hình qua luồng của resource. Chữ ký chi tiết: đối chiếu exports trong source bản cài.

## Ví dụ

```lua
-- client.lua: áp ngoại hình đã lưu (lấy qua server export/callback của resource)
local appearance = lib.callback.await('myres:server:getAppearance', false) -- callback do chính resource bạn đăng ký

if appearance then
    exports['illenium-appearance']:setPlayerAppearance(appearance)
end

-- client.lua: đọc ngoại hình hiện tại rồi gửi lên server lưu (server validate kiểu dữ liệu)
local current = exports['illenium-appearance']:getPlayerAppearance()
TriggerServerEvent('myres:server:saveAppearance', current)

-- server.lua: lấy ngoại hình đã lưu của người chơi khác khi cần (vd admin xem)
local saved = exports['illenium-appearance']:getPlayerAppearance(source)
```

## Lỗi thường gặp

- Áp appearance trước khi ped spawn/load xong → mặt/quần áo không đổi khi load lại muộn hơn.
- Tự bịa cấu trúc bảng appearance theo trí nhớ rồi truyền thiếu trường (thiếu `model`/`headBlend` khiến mặt lệch).
- Sửa trực tiếp JSON trong bảng DB bằng citizenid của framework khác (ESX) — khoá sai hệ.
- Giả định server export luôn trả `nil` khi chưa có ngoại hình — kiểm tra: có thể trả bảng mặc định.

## Checklist

- [ ] Đã xác nhận resource started + đúng export của bản cài  - [ ] Áp appearance sau spawn, model đã load
- [ ] Kiểm tra trường của bảng appearance trên dữ liệu thật  - [ ] Không ghi DB trực tiếp nếu không hiểu schema

## Tham chiếu

[compatibility](../../development/compatibility/SKILL.md) · [database-development](../../development/database-development/SKILL.md)
