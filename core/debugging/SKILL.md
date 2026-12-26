---
name: debugging
description: Quy trình debug resource FiveM từ log F8/server, khoanh vùng nil, event, callback, hiệu năng. Đọc khi có lỗi hoặc "không chạy".
---
# Debugging
## Mục đích
Tìm nguyên nhân gốc trước khi sửa.
## Kích hoạt
Lỗi console, hành vi sai, resource im lặng.
## Kiến thức & quy tắc
1. Lấy nguyên văn lỗi: server console **và** client F8.
2. Xác định phía và `@resource/file:line`.
3. Lần ngược: ai tạo giá trị nil? Thiếu import, sai framework, player chưa load, restart resource?
4. Sửa nguyên nhân; không bọc `if x then` để giấu lỗi.
5. Lệnh: `refresh`, `ensure name`, `resmon 1` (F8), `profiler record 500` → `profiler view`, `neteventlog` khi nghi spam (nếu build hỗ trợ).

| Triệu chứng | Kiểm tra |
|---|---|
| `attempt to index a nil value (global 'ESX'/'QBCore')` | chưa lấy object/import |
| `No such export` | resource chưa start, sai tên, sai phía |
| `event X was not safe for net` | thiếu `RegisterNetEvent` phía nhận |
| Callback không bao giờ trả | tên lệch, sai hệ callback; ESX/QBCore: quên `cb()` một nhánh; ox_lib: `await` throw khi timeout/chưa đăng ký (kiểm tra `ox:callbackTimeout`) — thiếu `return` chỉ trả nil/false chứ không treo ox_lib |
| Chỉ lỗi sau khi restart | chỉ init trong `OnPlayerLoaded`, thiếu nhánh đã đăng nhập |
## API
`print`, `lib.print.debug`, `json.encode`, `Citizen.Trace`.
## Ví dụ
```lua
local DEBUG = GetConvarInt('myres_debug', 0) == 1
local function dbg(fmt, ...)
    if DEBUG then print(('[%s] ' .. fmt):format(GetCurrentResourceName(), ...)) end
end
```
## Lỗi thường gặp
Đoán sửa khi chưa có log; để `print` trong vòng lặp.
## Checklist
- [ ] Tái hiện được  - [ ] Giải thích được nguyên nhân  - [ ] Test cả restart resource khi đang online
## Tham chiếu
[common-errors](../../references/common-errors.md)
