---
name: fxmanifest
description: Viết và kiểm tra fxmanifest.lua, thứ tự load, dependencies, files, ui_page, escrow. Đọc khi resource không start hoặc thêm file/thư viện.
---
# fxmanifest
## Mục đích
Manifest đúng là điều kiện để mọi thứ khác chạy.
## Kích hoạt
Tạo resource, thêm file, lỗi load, đổi dependency.
## Kiến thức & quy tắc
- Bắt buộc `fx_version 'cerulean'` và `game 'gta5'`.
- Load theo thứ tự khai báo. Import thư viện trước code dùng nó.
- `dependencies` chặn start khi thiếu; hỗ trợ ràng buộc `'/server:NNNN'`, `'/onesync'`.
- `files` chỉ cần cho thứ client tải về qua packfile: NUI (`ui_page` + assets), file đọc bằng `LoadResourceFile`/`require`. Script khai qua `client_scripts` không cần (và không nên) đưa vào `files` — đưa vào là tải thừa xuống mọi client.
- Manifest `exports { 'tên' }` / `server_exports { 'tên' }` chỉ export được **hàm global** cùng phía; export runtime bằng `exports('tên', fn)` linh hoạt hơn (hàm local cũng được).
- `ensure` trong server.cfg: oxmysql → ox_lib → framework → target/inventory → resource của bạn (theo hướng dẫn framework đang dùng).
- Resource mã hóa (escrow, file `.fxap`): **không giải mã/bypass**. Chỉ làm việc với phần `escrow_ignore`.
## API
`shared_script(s)`, `client_script(s)`, `server_script(s)`, `files`, `ui_page`, `dependencies`, `provide`, `escrow_ignore`.
## Ví dụ
```lua
fx_version 'cerulean'
game 'gta5'

version '1.0.0'

shared_scripts {
    '@ox_lib/init.lua',
    'config/shared.lua',
}
client_script 'client/main.lua'
server_scripts {
    '@oxmysql/lib/MySQL.lua',
    'config/server.lua',
    'server/main.lua',
}

dependencies { 'ox_lib', 'oxmysql' }
```
ESX thêm `'@es_extended/imports.lua'` vào `shared_scripts`.
## Lỗi thường gặp
- Sai hoa/thường trong đường dẫn (Linux).
- Quên `@oxmysql/lib/MySQL.lua` → `MySQL` là nil.
- Khai `exports {}` trong manifest nhưng triển khai hàm `local` → phía gọi nhận "No such export" (dạng manifest chỉ thấy hàm global).
- Dùng `@ox_lib/init.lua` mà không khai báo dependency.
- `client/**` thiếu đuôi `*.lua`.
## Checklist
- [ ] Mọi path tồn tại  - [ ] Thứ tự import  - [ ] `files` đủ cho NUI/require
## Tham chiếu
https://docs.fivem.net/docs/scripting-reference/resource-manifest/
