---
name: lua-development
description: Chuẩn viết Lua 5.4 cho FiveM (CfxLua): scope, naming, nil-safety, xử lý lỗi. Đọc khi viết hoặc review file .lua.
---
# Lua Development
## Mục đích
Code nhất quán, không rò global, không crash vì nil.
## Kích hoạt
Viết/sửa/review Lua.
## Kiến thức & quy tắc
- FiveM chỉ còn **Lua 5.4**; 5.3 đã bị loại bỏ, `lua54 'yes'` không còn tác dụng (giữ nếu file cũ đang có, không cần thêm).
- CfxLua mở rộng: `vec3()`, `#(a - b)` tính khoảng cách, backtick `` `adder` `` = joaat, `+=`, `obj?.field` (safe navigation). `?.` và `+=` **không** phải Lua chuẩn: `luac` thường sẽ báo lỗi.
- `local` mặc định. Global chỉ cho `Config` hoặc bảng namespace.
- camelCase cho biến/hàm, PascalCase cho bảng config/class, UPPER cho hằng.
- `source` là global tạm: gán `local src = source` ở **dòng đầu** handler, trước mọi `Wait`/await.
- Early return. Chỉ `pcall` quanh ranh giới ngoài (export resource khác, JSON từ ngoài).
- `ipairs`/`for i = 1, #t` chỉ cho mảng liên tục; bảng thưa dùng `pairs`.
## API
`type`, `math.type`, `pcall`, `table.unpack`, `json.encode/decode`.
## Ví dụ
```lua
---@param value any
---@param min integer
---@param max integer
---@return integer?
local function toInteger(value, min, max)
    if type(value) ~= 'number' then return end
    if value ~= value or value % 1 ~= 0 then return end -- NaN, số lẻ, vô cực
    if value < min or value > max then return end
    return math.tointeger(value)
end
```
## Lỗi thường gặp
- `if amount > 0` khi `amount` do client gửi có thể là string/nil → lỗi runtime.
- Dùng `#` trên bảng có key không liên tục.
- Sau 5.4, `10 / 2` là float `5.0`; dùng `//` nếu cần integer cho item count.
## Checklist
- [ ] Không global ngoài ý muốn  - [ ] `local src = source`  - [ ] Kiểm nil cho player/entity/kết quả DB
## Tham chiếu
https://www.lua.org/manual/5.4/
