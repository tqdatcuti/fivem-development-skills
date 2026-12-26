---
name: resource-architecture
description: Cách tổ chức thư mục client/server/shared, config, bridge. Đọc khi tạo resource mới hoặc tái cấu trúc.
---
# Resource Architecture
## Mục đích
Tách trách nhiệm, không lộ dữ liệu server.
## Kích hoạt
Tạo mới, refactor lớn, hỗ trợ đa framework.
## Kiến thức & quy tắc
```text
my_resource/
├── fxmanifest.lua
├── config/shared.lua      # tải về client: KHÔNG chứa bí mật
├── config/server.lua      # giá thưởng, webhook
├── client/main.lua
├── server/main.lua
├── bridge/                # chỉ khi thật sự hỗ trợ >1 framework
│   ├── server/{qbx,esx,qb}.lua
│   └── client/{qbx,esx,qb}.lua
├── locales/
└── web/                   # NUI
```
- Webhook, token, công thức phần thưởng: chỉ ở server script (không nằm trong `files`/`shared_scripts`).
- Bridge: một interface nhỏ (`Bridge.getPlayer`, `Bridge.addMoney`...), mỗi adapter tự `return` nếu framework của nó không chạy — nhưng kiểm tra `started` **tại thời điểm gọi** (hoặc khai `dependency` cứng), không `return` ngay lúc nạp file: lúc nạp framework có thể còn `starting`, `return` sớm làm adapter không bao giờ tồn tại. Không tạo bridge cho resource chỉ chạy một framework.
- Một resource không đọc trực tiếp bảng DB do resource khác sở hữu nếu có export.
- Không đổi tên thư mục resource đang chạy: export/event/NUI URL phụ thuộc tên.
## API
`shared_scripts`, `server_scripts`, `files`, `LoadResourceFile`, `require` (chỉ có qua ox_lib).
## Ví dụ
```lua
-- bridge/server/esx.lua: kiểm tra started lúc gọi + lấy object lười, không return lúc nạp
Bridge = Bridge or {}
local ESX = nil
function Bridge.getJobName(src)
    if GetResourceState('es_extended') ~= 'started' then return nil end
    ESX = ESX or exports.es_extended:getSharedObject()
    local xPlayer = ESX.GetPlayerFromId(src)
    return xPlayer and xPlayer.getJob().name or nil
end
```
Lưu ý: Qbox khai báo `provide 'qb-core'` nên adapter `qb` phải kiểm tra `qbx_core` **trước**.
## Lỗi thường gặp
Đặt `Config.Webhook` trong shared; bridge phình thành framework thứ hai.
## Checklist
- [ ] Không bí mật ở client  - [ ] Thứ tự load đúng  - [ ] Chỉ một adapter active
## Tham chiếu
[fxmanifest](../fxmanifest/SKILL.md) · [compatibility](../../development/compatibility/SKILL.md)
