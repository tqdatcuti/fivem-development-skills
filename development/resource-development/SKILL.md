---
name: resource-development
description: Vòng đời và cấu trúc một resource FiveM chuẩn: fxmanifest, client/server/shared, config, locale, quy trình tạo mới. Đọc khi bắt đầu resource mới hoặc sửa cấu trúc resource cũ.
---
# Resource Development

## Mục đích

Một resource chạy được, gỡ được khi dừng, có cấu hình và ngôn ngữ tập trung — thay vì một file `client.lua` khổng lồ khó bảo trì.

## Kích hoạt

Code nằm trong thư mục có `fxmanifest.lua`; cần thêm file mới, thêm dependency, tách client/server/shared, hoặc tạo resource từ đầu.

## Kiến thức & quy tắc

- **Dấu hiệu nhận diện resource**: thư mục chứa `fxmanifest.lua`; được nạp bằng `ensure <tên>` / `start <tên>` trong server.cfg; tên resource = tên thư mục (đổi tên thư mục là đổi tên resource — URL NUI và endpoint phụ thuộc tên này).
- Cấu trúc chuẩn:

```
myres/
  fxmanifest.lua
  client/    -- main.lua, ... (chạy trên máy người chơi)
  server/    -- main.lua, ... (chạy trên server, quyết định mọi thứ nhạy cảm)
  shared/    -- config.lua, enums dùng chung (không chứa bí mật/kết nối DB)
  locales/   -- en.json, vi.json (nếu dùng ox_lib locale)
  web/       -- chỉ khi có NUI
  sql/       -- file schema migrations của resource (chạy tay/idempotent khi triển khai)
```

- fxmanifest tối thiểu: `fx_version 'cerulean'`, `game 'gta5'`, `author/description/version`, danh sách scripts theo phía, `files {}` + `ui_page` nếu có NUI, `dependencies {}` khai rõ resource bắt buộc (ox_lib, framework...). Không cần thêm `lua54 'yes'`: FiveM đã chạy mọi Lua script ở 5.4 (5.3 bị loại bỏ từ 06/2025) — dòng này hiện là deprecated/no-op, giữ lại chỉ khi file cũ đã có (xem core/lua-development).
- `shared_scripts` chạy cả hai phía: chỉ đặt config/hàm thuần không đụng native riêng phía và **không đặt chuỗi kết nối DB hay webhook bí mật ở shared** (shared đi xuống client).
- Config tập trung ở `shared/config.lua` dạng bảng `Config`, mọi giá trị số/tên item/job đọc từ đó; hai phía không tự định nghĩa hằng số lệch nhau.
- Locale: chọn một hệ — `lib.locale()` của ox_lib với `locales/*.json` (khuyên dùng khi ox_lib đã có), hoặc hệ locale của framework; không trộn hai hệ trong một resource. Key đặt theo ngữ cảnh (vd `shop.not_enough_money`).
- Thứ tự khởi động: khai dependency trong fxmanifest là cách đúng để FiveM chờ resource kia start trước; con số thứ tự trong server.cfg (`ensure ox_lib` trước resource dùng nó) vẫn nên giữ cho dễ đọc log.
- Export của chính bạn: cách runtime `exports('id', fn)` (hàm local cũng được) là khuyến nghị; khai `exports { 'id' }` trong fxmanifest chỉ export được **hàm global** cùng phía (phía server dùng `server_exports`). Consumer gọi `exports.myres:id(...)`.

## API

`fxmanifest.lua` (khai scripts/dependencies/ui_page/files/exports), `GetCurrentResourceName()`, `GetResourceState(name)`, `lib.locale()` nếu dùng ox_lib.

## Ví dụ

```lua
-- fxmanifest.lua
fx_version 'cerulean'
game 'gta5'

author 'My Team'
description 'My resource'
version '1.0.0'

shared_scripts {
    'shared/config.lua',
}

client_scripts {
    'client/main.lua',
}

server_scripts {
    'server/main.lua',
}

dependencies {
    'ox_lib',
    'oxmysql',
}
```

```lua
-- shared/config.lua
Config = Config or {}

Config.Shop = {
    item = 'water',
    price = 50,
    maxAmount = 20,
}

-- locale nếu dùng ox_lib: locales/vi.json chứa:
-- { "shop.not_enough_money": "Bạn không đủ tiền." }
-- client: lib.notify({ title = locale('shop.not_enough_money') }) // sau lib.locale() lúc start
```

Quy trình tạo resource mới: (1) tạo thư mục + fxmanifest rỗng chạy được; (2) tách client/server/shared với config tập trung; (3) thêm dependency + `ensure` đúng thứ tự; (4) thêm locale/config; (5) test `ensure` → dừng → chạy lại không lỗi và không sót state (zone/focus/point).

## Lỗi thường gặp

- Đặt config có bí mật (connection string, webhook) ở shared/client — lộ ra mọi máy người chơi.
- Quên khai `dependencies` → resource chạy trước ox_lib/framework rồi lỗi khó hiểu lúc restart server.
- Client và server tự khai hằng số giá/giá trị khác nhau → lệch logic, exploit.
- Đổi tên thư mục resource sau khi đã cứng URL NUI/endpoint ở nơi khác.

## Checklist

- [ ] Cấu trúc client/server/shared tách rõ, config tập trung  - [ ] dependencies khai đủ trong fxmanifest
- [ ] Bí mật chỉ ở server (server.cfg convar / file server-only)  - [ ] Restart resource không lỗi, không sót dọn dẹp

## Tham chiếu

[fxmanifest](../../core/fxmanifest/SKILL.md) · [resource-architecture](../../core/resource-architecture/SKILL.md) · [ui-nui-development](../ui-nui-development/SKILL.md)
