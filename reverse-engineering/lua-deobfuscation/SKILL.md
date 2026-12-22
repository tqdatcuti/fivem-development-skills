---
name: lua-deobfuscation
description: Đọc hiểu Lua bị obfuscate/minify (L0_1, A0_2, string escape) bằng cách rename dần theo ngữ cảnh mà không chạy code lạ. Dùng khi gặp file Lua khó đọc, tên biến máy sinh, hoặc script tải về không rõ nguồn.
---
# Lua Deobfuscation
## Mục đích
Biến code máy sinh thành code đọc được, **giữ nguyên hành vi**, không thực thi code chưa hiểu.
## Kích hoạt
Thấy `L0_1`/`A0_2`/`l_1`, chuỗi `\xNN`/`\NNN`, một dòng dài hàng nghìn ký tự, `string.char(...)` nối chuỗi, hoặc file >200KB chỉ vài dòng.
## Kiến thức & quy tắc
- **Không chạy code lạ.** Không load resource vào server test, không `dofile`/`loadstring` file chưa audit. Chỉ đọc tĩnh (đọc text, grep, parse).
- Obfuscator thường làm: rename biến, minify (bỏ khoảng trắng/ngắt dòng), mã hoá chuỗi (`\104\101...`, `\x68\x65...`, `string.char(104,101)`), chèn code chết, lồng `do ... end`, thay `if` bằng biểu thức.
- Rename **dần theo ngữ cảnh sử dụng**, không đoán một lần: lần 1 chỉ đánh dấu vai trò (`arg_1`, `tmp_fn`), lần 2 mới đặt tên có nghĩa khi đã thấy nơi dùng.
- Ba loại tên dễ nhận ra ngay: (1) biến nhận từ `source`/tham số event, (2) hằng số ngay trước phép so sánh tiền/item, (3) hàm được gọi bởi `RegisterNetEvent`/`CreateThread`.
- String escape: giải mã bằng script đọc tĩnh (Python) ghi ra bảng ánh xạ, **không** chạy Lua. Gặp `string.char` nối dài thì ghi lại chuỗi gốc vào comment cạnh chỗ dùng.
- Giữ nguyên: thứ tự thực thi, tên event/export/callback, mọi giá trị số/chuỗi, điều kiện rẽ nhánh. Đổi tên biến local là an toàn; đổi tên biến toàn cục (global) thì phải grep toàn resource trước.
- Code chết (hàm không ai gọi): đánh dấu nghi ngờ, **không tự xoá** khi chưa chắc. Nhiều backdoor núp dạng hàm không gọi trực tiếp mà được gọi qua `TriggerEvent`/chuỗi động.
## Quy trình
1. Sao lưu nguyên bản (đừng sửa trên bản gốc). Ghi hash/danh sách file + dòng đầu mỗi file.
2. Quét nguy hiểm trước khi đọc sâu (bảng dưới). File nào có dấu hiệu tải-thực-thi từ xa thì dừng, báo người dùng, không "dọn sạch hộ".
3. Tách minify: format lại bằng formatter Lua nếu có, hoặc tách theo dấu `;`/dấu ngoặc. Mỗi hàm 1 khối riêng để đọc.
4. Giải mã chuỗi tĩnh: liệt kê mọi chuỗi escape/`string.char`, map sang chữ thường, thay tại chỗ đã chắc chắn.
5. Rename vòng 1 — vai trò: `playerSrc`, `cbFn`, `cfgVal`... từ vị trí truyền tham số.
6. Rename vòng 2 — ngữ nghĩa: thấy `AddMoney`/`RemoveItem` cạnh biến thì đặt `price`, `reward`...
7. Viết comment ngắn cho từng hàm: "ai gọi, trả thưởng gì, validate gì". Hàm không hiểu được thì ghi `UNVERIFIED:` thay vì bịa.
8. Đối chiếu: grep danh sách event/export trước/sau phải trùng khớp (xem checklist behavior-preservation).
## API
Đọc tĩnh: `fxmanifest.lua` (entry point), grep `RegisterNetEvent|AddEventHandler|exports\.|CreateCallback|lib\.callback`. Không dùng API runtime để "thử cho dễ hiểu".
## Ví dụ
```lua
-- Trước (minified + escape):
local L0_1={Config={Price=500}};RegisterNetEvent('shop:server:buy',function(A0_2)local L1_1=source;...)
-- \115\104\111\112 = "shop"
-- Sau vòng 2 (chỉ đổi tên local, không đổi event/giá):
local Config = { Price = 500 } -- hằng số giữ nguyên từ bản gốc
RegisterNetEvent('shop:server:buy', function() -- tên event giữ nguyên, xem behavior-preservation
    local src = source
    -- ...
end)
```
> Tên event trong ví dụ đổi là **không làm** nếu resource đang chạy trên server thật — chỉ đổi tên biến local.
## Nguy hiểm phải dừng lại kiểm tra
| Mẫu | Vì sao nguy hiểm | Xử lý |
|---|---|---|
| `LoadResourceFile` + `loadstring`/`load(` | Tải code rồi thực thi | Dừng, báo người dùng |
| `os.execute`, `io.popen`, `PerformHttpRequest` rồi execute chuỗi nhận được | Chạy lệnh hệ thống / code từ xa | Dừng, báo người dùng |
| `TriggerServerEvent` tên lạ, chuỗi nối động | Kích hoạt từ xa khó truy vết | Liệt kê, hỏi người dùng |
| Gửi `source`/token ra URL lạ | Đánh cắp dữ liệu | Dừng, báo người dùng |
| `while true do ... end` không `Wait` | Treo thread/server lag | Ghi nhận, bỏ qua ở lượt đọc này |
`Citizen.InvokeNative` chuỗi động, `loadstring` nói chung: coi là tín hiệu đỏ cho tới khi chứng minh ngược lại bằng văn bản.
## Lỗi thường gặp
- Chạy thử resource để "xem nó làm gì" — code lạ có thể phá server/DB ngay lần chạy đầu.
- Rename cả biến toàn cục `Config` mà file khác dùng `Config.xxx` — grep thiếu file.
- "Dọn" luôn hàm lạ tưởng code chết — thực ra là handler đăng ký gián tiếp.
- Giải mã chuỗi sai thứ tự byte → đổi event name → resource im lặng hỏng.
- Sửa cả giá/tiền trong lúc deobfuscate (thay đổi behavior trá hình).
## Checklist
- [ ] Không chạy bất kỳ đoạn code nào chưa audit
- [ ] Đã quét bảng nguy hiểm; mọi tín hiệu đỏ đã báo người dùng
- [ ] Chuỗi giải mã được ghi lại; không đổi tên event/export
- [ ] Mỗi hàm có comment vai trò hoặc nhãn `UNVERIFIED`
- [ ] Grep event/export trước–sau trùng khớp; không đổi hằng số
## Tham chiếu
[code-reconstruction](../code-reconstruction/SKILL.md) · [behavior-preservation](../behavior-preservation/SKILL.md) · [code-refactoring](../code-refactoring/SKILL.md) · [debugging](../../core/debugging/SKILL.md)
