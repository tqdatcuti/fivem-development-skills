---
name: oxmysql
description: Truy vấn DB bằng oxmysql: query/single/insert/update/prepare/transaction dạng await và callback. Đọc khi resource cần đọc ghi MySQL phía server.
---
# oxmysql

## Mục đích

Chạy SQL phía server có tham số hoá, lấy kết quả kiểu promise (`.await`) hoặc callback, và gộp nhiều lệnh ghi nguyên tử bằng transaction.

## Kích hoạt

- **Dấu hiệu nhận diện**: fxmanifest có `dependencies { 'oxmysql' }` (hoặc `dependency 'oxmysql'`); server.cfg có biến `mysql_connection_string`; code dùng global `MySQL.` hoặc `exports.oxmysql:`.
- **Không giả định luôn có sẵn**: oxmysql là driver DB rời. Nếu server dùng mysql-async thì API khác hẳn (xem mysql-async). Kiểm tra `GetResourceState('oxmysql')` ở server trước khi gọi, và đảm bảo connection string đã đặt — resource helper không tự kết nối thay.

## Kiến thức & quy tắc

- API chính là global `MySQL.*` do oxmysql bơm vào môi trường server của resource đã khai dependency: `MySQL.query.await`, `MySQL.single.await`, `MySQL.insert.await`, `MySQL.update.await`, `MySQL.scalar.await`, `MySQL.prepare.await`, `MySQL.transaction.await`. Dạng callback (không `.await`) vẫn tồn tại song song.
- Qua exports (`exports.oxmysql:query(...)`) cũng có các hàm cùng tên; cách gọi dạng `.await` qua exports cú pháp hơi khác global — kiểm tra trong docs/source oxmysql của version cài, ưu tiên dùng global `MySQL.*.await` cho dễ đọc.
- **Luôn tham số hoá** bằng dấu `?`: giá trị đi kèm trong bảng tham số, driver tự escape. Tuyệt đối không nối chuỗi SQL bằng `..` với dữ liệu người chơi (SQL injection). Placeholder `??` cho tên bảng/cột (identifier) được `query/single/scalar/insert/update` hỗ trợ (escape thành `` `tên` ``) nhưng **`prepare` cấm `??` và named placeholder** — chỉ nhận `?`. Dù hỗ trợ, identifier lấy từ dữ liệu ngoài phải whitelist trong code, không truyền thẳng.
- `insert.await` trả insert id; `update.await` trả số dòng bị ảnh hưởng; `single.await` trả một dòng hoặc `nil`; `query.await` trả bảng các dòng.
- `prepare.await(sql, params)` **thực thi ngay** truy vấn vừa prepare rồi trả kết quả (SELECT trả cột/hàng/mảng tùy số cột) — nó không trả về một statement handle để execute lại sau. Dùng cho truy vấn lặp nóng cần tốc độ prepared statement phía MySQL; chỉ dùng placeholder `?`.
- `transaction.await(queries, values?)` nhận danh sách `{ query = ..., values = {...} }` (định dạng "specific", mỗi lệnh tham số riêng; hoặc mảng string + bảng `values` dùng chung) và trả boolean thành công — cả loạt cùng commit, một lệnh lỗi thì rollback toàn bộ. Không có field `type` trong entry lệnh. Lưu ý transaction chỉ bảo đảm tính nguyên tử theo lỗi thực thi, không tự chặn nghiệp vụ (âm tiền, ghi 0 dòng vẫn commit) — xem mẫu transfer đã guard ở database-development.
- Khoá người chơi: truy vấn theo `identifier` (license, dùng chung mọi framework) hoặc `citizenid` (QBCore/QBX, theo nhân vật). Không bao giờ khoá bằng server id — id đó đổi mỗi lần vào server.
- Chỉ chạy phía **server**. Schema của resource đặt cạnh resource (file `.sql`) và tạo bảng idempotent (`CREATE TABLE IF NOT EXISTS`) lúc khởi động server-side hoặc chạy tay một lần khi triển khai — xem database-development.

## API

`MySQL.query.await(single...)`, `MySQL.single.await`, `MySQL.insert.await`, `MySQL.update.await`, `MySQL.scalar.await`, `MySQL.prepare.await`, `MySQL.transaction.await`, các dạng callback tương ứng `MySQL.query(sql, params, cb)`..., và `exports.oxmysql:query/single/insert/update/prepare/transaction`.

## Ví dụ

```lua
-- server.lua
local function getBank(citizenid)
    local row = MySQL.single.await('SELECT bank FROM myres_accounts WHERE citizenid = ?', { citizenid })
    return row and row.bank or 0
end

local function ensureAccount(citizenid, identifier)
    MySQL.insert.await(
        'INSERT IGNORE INTO myres_accounts (citizenid, identifier, bank) VALUES (?, ?, ?)',
        { citizenid, identifier, 0 }
    )
end

local function transfer(fromCitizen, toCitizen, amount)
    if type(amount) ~= 'number' or amount <= 0 then return false end
    local sender = MySQL.single.await('SELECT bank FROM myres_accounts WHERE citizenid = ?', { fromCitizen })
    if not sender or sender.bank < amount then return false end -- transaction không tự chặn âm tiền
    return MySQL.transaction.await({
        { query = 'UPDATE myres_accounts SET bank = bank - ? WHERE citizenid = ? AND bank >= ?', values = { amount, fromCitizen, amount } },
        { query = 'UPDATE myres_accounts SET bank = bank + ? WHERE citizenid = ?', values = { amount, toCitizen } },
    })
end

-- callback vẫn hợp lệ (đừng trộn hai phía trong cùng luồng khó debug)
MySQL.query('SELECT citizenid FROM myres_accounts WHERE identifier = ?', { identifier }, function(rows)
    if rows and rows[1] then print(rows[1].citizenid) end
end)
```

## Lỗi thường gặp

- Nối chuỗi `'... citizenid = "' .. citizenid .. '"'` — injection, luôn dùng `?`.
- Quên `.await` nhưng lại dùng kết quả như giá trị trả về trực tiếp (callback form trả về qua hàm cb, không return).
- Dùng trong vòng tick/loop mỗi frame thay vì cache rồi ghi định kỳ — xem performance-optimization.
- Khoá bản ghi bằng server id hoặc tên nhân vật hiển thị thay vì citizenid/identifier.
- Ghi hai bảng liên quan bằng hai lệnh rời — hỏng một nửa khi crash; dùng transaction.

## Checklist

- [ ] Mọi giá trị là tham số `?`, không nối chuỗi  - [ ] Transaction cho ghi nhiều bảng liên quan
- [ ] Khoá theo citizenid/identifier, không theo server id  - [ ] Schema có file .sql + tạo idempotent

## Tham chiếu

[mysql-async](../mysql-async/SKILL.md) · [database-development](../../development/database-development/SKILL.md) · https://overextended.dev/oxmysql
