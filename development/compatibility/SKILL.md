---
name: compatibility
description: Ma trận QBX/QBCore/ESX theo integration, bridge qb-core của QBX, khi nào viết adapter. Đọc trước khi ship resource chạy đa framework hoặc chuyển framework.
---
# Compatibility

## Mục đích

Một resource chạy đúng trên framework đích (hoặc nhiều framework) mà không vỡ vì giả định inventory/target/appearance/notify cố định.

## Kích hoạt

Resource cần chạy trên hơn một framework; chuyển server từ QBCore sang QBX (hoặc ngược lại); hoặc thêm integration mới (inventory/target...) vào server sẵn có.

## Kiến thức & quy tắc

- **Ma trận tham khảo** (mức mặc định phổ biến, luôn kiểm tra thực tế trên server đích):

| Integration | QBX (qbx_core) | QBCore (qb-core) | ESX (es_extended) |
|---|---|---|---|
| ox_lib | Mặc định, dùng trực tiếp | Chạy được độc lập | Chạy được độc lập |
| ox_inventory | Mặc định | **Không hỗ trợ chính thức** — ox_inventory hiện hành không có bridge QBCore (chỉ esx/qbx/ox/nd); giữ qb-inventory, chỉ dùng ox khi server đã cài fork/bản có bridge QBCore và đã kiểm chứng source | Cài thay được khi es_extended bản cài công bố hỗ trợ qua config |
| qb-inventory | **Không mặc định** — cần thay inventory kèm adapter/fork tương thích QBX, kiểm tra kỹ | Mặc định cổ điển | Cũ/khó thay, thường không dùng |
| illenium-appearance | Có bridge | Có bridge | Có bridge (mức hỗ trợ theo bản cài) |
| qb-target | Thường qua shim tương thích (ox_target đứng sau) | Mặc định cổ điển | Thường dùng target riêng/ox_target tuỳ server |
| ox_target | Mặc định | Cài thay được | Cài thay được |
| pma-voice | Độc lập framework | Độc lập | Độc lập |
| oxmysql | Server-side, độc lập framework | Độc lập | Độc lập |

- **Bridge qb-core của QBX**: qbx_core có lớp tương thích mô phỏng qb-core (nhiều resource QBCore cũ chạy không sửa nhờ các hàm/export tương đương `qb-core`). Mức bao phủ cụ thể (hàm nào được mô phỏng, callback nào tương thích) — **kiểm tra trong docs/source qbx_core của version cài trên server**, không giả định 100%.
- Ngay cả khi bridge giúp chạy, dữ liệu vẫn khác mô hình: QBX lưu túi đồ bằng ox_inventory (cột riêng), QBCore lưu trong dữ liệu player của framework. Resource tự ghi DB phụ thuộc citizenid/identifier sai hệ là mất dữ liệu.
- Callback/event: vẫn phải cùng hệ hai phía như core quy định (ox_lib vs ESX vs QBCore) — bridge không tự chuyển hệ callback của resource bạn sang hệ khác.
- **Khi nào viết adapter**: khi (a) resource phải chạy thật trên ≥2 framework, (b) inventory/target/appearance khác nhau theo nguồn cài, hoặc (c) tên job/item hai server không trùng. Một module adapter nội bộ gom mọi gọi framework-specific về một giao diện chung — phần nghiệp vụ không biết framework nào đứng sau.
- Không bao giờ gọi trực tiếp API của inventory/target "hy vọng server có" rải rác khắp code; gom ở adapter và guard bằng `GetResourceState`.
- Nhận diện runtime: `GetResourceState('qbx_core')`, `GetResourceState('qb-core')`, `GetResourceState('es_extended')`, `GetResourceState('ox_inventory')`... trước khi chọn nhánh adapter; ưu tiên kiểm tra integration thực tế (inventory nào đang started) hơn nhãn framework.
- Khác biệt cấu hình thường gặp khi chuyển server: tên job/grade, tên item, tiền tệ/ngân hàng, kênh radio, định danh người chơi (citizenid vs identifier) — tất cả đưa vào config của resource, không hardcode tên theo một server.

## API

`GetResourceState`, module adapter nội bộ của resource (`shared/adapter.lua` hoặc tương đương phía server), export của từng integration theo nhánh đã chọn.

## Ví dụ

```lua
-- server/adapter.lua: gom khác biệt inventory sau một giao diện dùng chung.
-- Adapter chứa lời gọi export SERVER nên phải là file server-only, không đặt ở shared/
-- (bản client của cùng shared file không gọi được export server).
local Adapter = {}

-- Kiểm tra trạng thái runtime MỖI lần gọi, không cache một lần lúc start:
-- thứ tự start đổi hoặc inventory restart sau đó sẽ làm cache kẹt ở nhánh sai vĩnh viễn.
function Adapter.addItem(src, itemName, amount, metadata)
    if GetResourceState('ox_inventory') == 'started' then
        return exports.ox_inventory:AddItem(src, itemName, amount, metadata)
    end
    -- qb-inventory: metadata đổi tên thành info, và kiểm tra hàm thật trong bản cài
    return exports['qb-inventory']:AddItem(src, itemName, amount, nil, metadata)
end

function Adapter.getItemCount(src, itemName, metadata)
    if GetResourceState('ox_inventory') == 'started' then
        return exports.ox_inventory:GetItemCount(src, itemName, metadata)
    end
    local ok, item = pcall(function() return exports['qb-inventory']:GetItemByName(src, itemName) end)
    return ok and item and item.amount or 0
end

return Adapter
```

```lua
-- server/main.lua: nghiệp vụ chỉ gọi adapter, không biết ox hay qb đứng sau.
-- Nạp: hoặc khai server/adapter.lua trực tiếp trong server_scripts trước main.lua rồi dùng
-- bảng Adapter toàn cục của resource, hoặc dùng require của ox_lib (file phải nằm trong
-- `files` trong fxmanifest). `dofile` bị sandbox hạn chế phía client — không coi là tương đương.
```

## Lỗi thường gặp

- Giả định "QBX có bridge qb-core nên mọi API QBCore đều chạy" — bridge có giới hạn theo version, vẫn phải test đường chính của resource trên server đích.
- Hardcode tên job/item/citizenid của server mẫu vào code dùng cho nhiều server.
- Trộn ox_inventory và qb-inventory trên một server mà không qua adapter — xem ox_inventory/qb-inventory.
- Chọn adapter theo tên framework thay vì integration thật đang started trên máy.

## Checklist

- [ ] Đã test luồng chính trên đúng framework + integration của server đích  - [ ] Kiểm tra mức bridge qb-core của qbx_core bản cài
- [ ] Config chứa job/item/định danh theo từng server  - [ ] Mọi gọi framework-specific gom sau adapter + `GetResourceState` guard

## Tham chiếu

[ox_inventory](../../integrations/ox_inventory/SKILL.md) · [qb-inventory](../../integrations/qb-inventory/SKILL.md) · [illenium-appearance](../../integrations/illenium-appearance/SKILL.md) · [events-and-callbacks](../../core/events-and-callbacks/SKILL.md)
