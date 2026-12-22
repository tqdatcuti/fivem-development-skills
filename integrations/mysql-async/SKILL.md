---
name: mysql-async
description: API DB cũ kiểu callback MySQL.Async.fetchAll/insert/execute của mysql-async. Đọc khi gặp resource ESX legacy hoặc cần chuyển sang oxmysql.
---
# mysql-async

## Mục đích

Nhận diện và đọc được code DB cũ của các resource ESX đời đầu, đồng thời biết đường chuyển đổi sang oxmysql mà không phá dữ liệu.

## Kích hoạt

- **Dấu hiệu nhận diện**: fxmanifest có `shared_script '@mysql-async/lib/MySQL.lua'` hoặc `dependencies { 'mysql-async' }`; code dùng `MySQL.Async.` / `MySQL.Sync.`; server.cfg có `mysql_connection_string` cho mysql-async.
- **Không giả định luôn có sẵn**: mysql-async là driver cũ, ít bảo trì. Resource mới nên dùng oxmysql; chỉ gặp mysql-async khi sửa resource legacy. Kiểm tra `GetResourceState('mysql-async')` trên server đích.

## Kiến thức & quy tắc

- API là **callback style**, không có `.await`: `MySQL.Async.fetchAll(query, params, cb)` lấy nhiều dòng, `fetchScalar` lấy một giá trị, `insert` lấy insert id qua cb, `execute` chạy lệnh ghi và cb nhận số dòng ảnh hưởng.
- `MySQL.Sync.` là biến thể đồng bộ giả (chặn chờ bằng coroutine) — chỉ dùng chỗ thật sự cần giá trị ngay trong luồng, tránh lạm dụng vì nó khoá luồng chờ DB.
- **Không trộn mysql-async với oxmysql trong cùng một luồng ghi/query**: mỗi driver dùng pool kết nối riêng, transaction không đi qua được cả hai, và thứ tự commit giữa hai driver không được đảm bảo. Một resource chọn một driver cho mọi truy vấn; chuyển đổi thì chuyển toàn bộ resource trong một lần sửa.
- Vẫn tham số hoá bằng `?` như oxmysql — thói quen nối chuỗi SQL tồn tại nhiều trong code cũ, khi sửa phải thay bằng tham số.
- Khi nào còn gặp: resource ESX cũ (xmas0r ESX legacy), bản fork chưa migrate. Server chạy cả hai driver cho hai nhóm resource khác nhau là bình thường, nhưng giao dịch xuyên hai resource đó không nguyên tử.
- Bảng chuyển đổi khi migrate một resource (giữ nguyên SQL và tham số `?`, chỉ đổi cách gọi):
  - `MySQL.Async.fetchAll(sql, params, cb)` → `MySQL.query.await(sql, params)`
  - `MySQL.Async.fetchScalar(sql, params, cb)` → `MySQL.scalar.await(sql, params)`
  - `MySQL.Async.insert(sql, params, cb)` → `MySQL.insert.await(sql, params)`
  - `MySQL.Async.execute(sql, params, cb)` → `MySQL.update.await(sql, params)`
  - `MySQL.Sync.*` (trả trực tiếp) → dạng `.await` tương ứng ở oxmysql, đặt trong coroutine/thread sẵn có của luồng gọi.
- Sau khi chuyển toàn bộ, gỡ dependency mysql-async khỏi fxmanifest của resource đó và test khởi động lại resource độc lập, không cần restart cả server.

## API

`MySQL.Async.fetchAll(sql, params, cb)`, `MySQL.Async.fetchScalar(sql, params, cb)`, `MySQL.Async.insert(sql, params, cb)`, `MySQL.Async.execute(sql, params, cb)`, `MySQL.Sync.fetchAll/fetchScalar/insert/execute` (trả trực tiếp).

## Ví dụ

```lua
-- code legacy với mysql-async (chỉ sửa tối thiểu khi bắt buộc duy trì bản cũ)
MySQL.Async.fetchAll('SELECT bank FROM myres_accounts WHERE citizenid = ?', { citizenid }, function(rows)
    if rows and rows[1] then print(rows[1].bank) end
end)

-- chuyển đổi từng hàm sang oxmysql (một resource đổi toàn bộ, không trộn)
local row = MySQL.single.await('SELECT bank FROM myres_accounts WHERE citizenid = ?', { citizenid })
if row then print(row.bank) end
```

## Lỗi thường gặp

- Nhồi `.await` vào API mysql-async — không tồn tại, lỗi runtime khó thấy vì callback không chạy.
- Trộn `MySQL.Async.insert` ở nửa đầu luồng và `MySQL.query.await` ở nửa sau — mất tính nguyên tử và khó debug thứ tự ghi.
- Lạm dụng `MySQL.Sync` trong event handler nóng khiến server chờ DB ngay giữa xử lý.
- Copy pattern nối chuỗi SQL từ code cũ sang resource mới.

## Checklist

- [ ] Xác định đúng driver server đang chạy  - [ ] Một resource chỉ một driver
- [ ] Khi migrate: thay toàn bộ Async/Sync, giữ nguyên tham số `?`  - [ ] Test cả nhánh lỗi DB (cb nhận nil/rỗng)

## Tham chiếu

[oxmysql](../oxmysql/SKILL.md) · [database-development](../../development/database-development/SKILL.md)
