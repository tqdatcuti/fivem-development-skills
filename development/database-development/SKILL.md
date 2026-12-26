---
name: database-development
description: Thiết kế bảng, khoá identifier/citizenid, tham số hoá, transaction, index, migration an toàn cho resource FiveM. Đọc khi tạo bảng hoặc viết truy vấn mới.
---
# Database Development

## Mục đích

Dữ liệu người chơi tồn tại qua restart, không mất/không dup khi lỗi, và không làm nghẽn server vì truy vấn trong vòng lặp.

## Kích hoạt

Cần thêm bảng mới, thêm cột, viết query đọc/ghi nghiệp vụ (tiền, đồ, xe, ngoại hình...), hoặc sửa schema của resource đã triển khai.

## Kiến thức & quy tắc

- **Phân quyền dữ liệu**: bảng tài khoản/nhân vật thuộc framework (ESX/QBCore/QBX) — resource của bạn **không sửa cấu trúc** bảng đó. Resource tự có bảng tiền tố riêng (vd `myres_accounts`, `myres_vehicles`) nằm cạnh code resource (thư mục `sql/`), triển khai bằng file `.sql` chạy tay hoặc tạo idempotent lúc start phía server.
- Khoá người chơi: `identifier` (license) là định danh tài khoản dùng chung mọi framework; `citizenid` (QBCore/QBX) là định danh nhân vật hiện tại. Bảng gắn với nhân vật dùng `citizenid` làm UNIQUE; bảng gắn với tài khoản dùng `identifier`. Không bao giờ khoá bằng server id hay tên hiển thị.
- Tham số hoá bắt buộc: mọi giá trị biến là `?`. Tên bảng/cột cố định trong code, không bao giờ nhận từ client.
- Ghi nhiều bảng liên quan (trừ tiền + ghi log + cộng điểm) gói trong **transaction** — thành công tất cả hoặc không gì cả.
- Index đặt trên cột dùng trong `WHERE`/`JOIN`/`ORDER BY` thường xuyên; UNIQUE constraint cho khoá nghiệp vụ (một citizenid một dòng...). Thiếu index là nguyên nhân phổ biến nhất khiến query chậm khi server đông.
- Trường truy vấn được để cột riêng; JSON chỉ cho dữ liệu không bao giờ lọc theo (metadata item, appearance). Muốn tìm kiếm/lọc thì phải có cột thật.
- **Không query trong loop/tick**: đọc vào cache lúc load/đổi, ghi định kỳ (autosave mỗi vài phút) và lúc người chơi rời (`playerDropped`). Query trong `Wait(0)` là tự giết server.
- Ghi hàng loạt bằng một lệnh nhiều dòng (`VALUES (?,?), (?,?)`) hoặc transaction thay vì vòng lặp insert từng dòng.
- Charset `utf8mb4` cho tên tiếng Việt có dấu; đặt kiểu tiền là INT (xu) để tránh lỗi float, hoặc DECIMAL nếu bắt buộc — nhất quán một kiểu trong resource.
- Migration an toàn trên server đang chạy: lệnh idempotent (`CREATE TABLE IF NOT EXISTS`; thêm cột phải kiểm tra tồn tại trước — vd truy vấn `INFORMATION_SCHEMA` hoặc bảng phiên bản schema tự quản). Không `DROP`/đổi tên cột trên dữ liệu thật mà không có kế hoạch rollback và sao lưu.

## API

Phía server: oxmysql `MySQL.query/single/insert/update/scalar/prepare/transaction` với `.await` (xem oxmysql); tương đương callback ở mysql-async cho resource legacy.

## Ví dụ

```sql
-- sql/schema.sql (chạy một lần khi triển khai; tạo idempotent an toàn chạy lại)
CREATE TABLE IF NOT EXISTS `myres_accounts` (
  `citizenid` VARCHAR(50) NOT NULL,
  `identifier` VARCHAR(80) NOT NULL,
  `bank` INT NOT NULL DEFAULT 0,
  `updated_at` TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`citizenid`),
  UNIQUE KEY `uq_identifier` (`identifier`),
  KEY `idx_bank` (`bank`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
```

```lua
-- server.lua: tạo bảng idempotent lúc start (chạy phía server, log rõ khi lỗi)
CreateThread(function()
    local ok, err = pcall(function()
        MySQL.query.await([[
            CREATE TABLE IF NOT EXISTS `myres_accounts` (
                `citizenid` VARCHAR(50) NOT NULL,
                `identifier` VARCHAR(80) NOT NULL,
                `bank` INT NOT NULL DEFAULT 0,
                PRIMARY KEY (`citizenid`),
                UNIQUE KEY `uq_identifier` (`identifier`)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        ]])
    end)
    if not ok then print(('[myres] schema lỗi: %s'):format(err)) end
end)

-- ghi nguyên tử: entity của resource là citizenid, không phải server id
-- LƯU Ý: transaction.await chỉ bảo đảm cả hai lệnh cùng commit/rollback theo lỗi thực thi,
-- KHÔNG tự chặn trừ quá số dư. Phải kiểm tra số dư + người nhận tồn tại trước, và
-- thêm điều kiện `bank >= ?` vào lệnh trừ để hai lớp chặn độc lập với nhau.
local function transfer(fromCitizen, toCitizen, amount)
    if type(amount) ~= 'number' or amount <= 0 then return false end

    local sender = MySQL.single.await('SELECT bank FROM myres_accounts WHERE citizenid = ?', { fromCitizen })
    if not sender or sender.bank < amount then return false end
    local recipient = MySQL.single.await('SELECT citizenid FROM myres_accounts WHERE citizenid = ?', { toCitizen })
    if not recipient then return false end

    return MySQL.transaction.await({
        { query = 'UPDATE myres_accounts SET bank = bank - ? WHERE citizenid = ? AND bank >= ?', values = { amount, fromCitizen, amount } },
        { query = 'UPDATE myres_accounts SET bank = bank + ? WHERE citizenid = ?', values = { amount, toCitizen } },
    })
end
```

## Lỗi thường gặp

- Thêm cột bằng `ALTER` mù lúc resource start — lần start thứ hai lỗi `Duplicate column` làm resource chết giữa chừng.
- Query trong tick/loop hoặc trong vòng lặp người chơi → nghẽn DB khi đông người.
- Khóa bảng nghiệp vụ bằng server id → restart là mất dấu vết.
- Nối chuỗi SQL với dữ liệu người chơi (injection, mất dữ liệu toàn bảng).
- Hai lệnh ghi liên quan chạy rời — crash giữa chừng để lại nửa giao dịch.

## Checklist

- [ ] Bảng mới có tiền tố resource, file .sql idempotent  - [ ] UNIQUE + index trên cột khoá/lọc chính
- [ ] Mọi giá trị tham số `?`, ghi liên quan bằng transaction  - [ ] Không query trong loop; cache + autosave có chu kỳ

## Tham chiếu

[oxmysql](../../integrations/oxmysql/SKILL.md) · [mysql-async](../../integrations/mysql-async/SKILL.md) · [performance-optimization](../performance-optimization/SKILL.md)
