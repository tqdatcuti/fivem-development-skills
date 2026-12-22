---
name: pma-voice
description: Voice bằng pma-voice: chế độ thì thầm/thường/hét, radio, submix. Đọc khi code đụng tới thoại, kênh radio hoặc âm lượng.
---
# pma-voice

## Mục đích

Điều khiển thoại trong game: đổi độ xa nghe nói, đưa người chơi vào kênh radio/cuộc gọi, chỉnh thuộc tính tiếng (mix) qua export của pma-voice thay vì tự động vào Mumble.

## Kích hoạt

- **Dấu hiệu nhận diện**: `ensure pma-voice` trong server.cfg; gọi bằng `exports['pma-voice']:`; convar/khoá voice do resource này đảm nhiệm.
- **Không giả định luôn có sẵn**: voice là resource rời, quản lý cả radio của server. Kiểm tra `GetResourceState('pma-voice')` và cấu hình voice ranges trong pma-voice bản cài trước khi dựa vào số mét cụ thể.

## Kiến thức & quy tắc

- Chế độ proximity: ba mức thì thầm — thường — hét, chọn bằng `setVoiceProperty('mode', 1..3)` phía client; tầm nghe mặc định tham khảo lần lượt khoảng 2.5m / 8m / 20m nhưng **lấy đúng số trong config/voice ranges của bản cài**, không hardcode theo trí nhớ.
- Client export `setTalkingMode(mode)` cũng tồn tại ở một số bản — kiểm tra trong fxmanifest client của bản cài, chọn một cách gọi thống nhất trong resource của bạn.
- Radio: phía **server** đưa người chơi vào kênh bằng export cộng/trừ của pma-voice (vd `addPlayerToRadio(source, channel)` / `removePlayerFromRadio(source)`), phía client đặt kênh nghe hiện tại bằng export đặt kênh radio của bản cài (kênh 0 = tắt). Chữ ký chính xác từng export — kiểm tra source bản cài.
- Submix: hiệu ứng âm thanh theo ngữ cảnh (radio, điện thoại...) định nghĩa trong bản cài (thường qua thuộc tính `submix` khi đặt `setVoiceProperty('submix', ...)`, hoặc cấu hình submix riêng của resource). Tên submix có sẵn khác nhau theo version/server — kiểm tra danh sách trong pma-voice cài trên server.
- Sự kiện thay đổi mode: pma-voice có thể phát event/statebag báo chế độ giọng hiện tại — **kiểm tra trong source bản cài** (tên event/statebag và khoảng cách trạng thái), đừng giả định một tên cố định.
- Mọi thay đổi kênh radio nhạy cảm về quyền (cảnh sát kênh riêng...) đều quyết ở server: client chỉ xin, server kiểm tra job/nhóm rồi mới cộng vào kênh.

## API

Client: `exports['pma-voice']:setVoiceProperty(property, value)` (vd `'mode'`, `'submix'`), đặt kênh radio của bản cài, export chế độ nói của bản cài nếu có. Server: `addPlayerToRadio`, `removePlayerFromRadio` và các export kênh radio tương ứng của bản cài. Đối chiếu danh sách export trong `fxmanifest.lua` của pma-voice version cài.

## Ví dụ

```lua
-- client.lua: chuyển chế độ thường -> hét, rồi quay lại thường khi cần
exports['pma-voice']:setVoiceProperty('mode', 3)

-- server.lua: đưa cảnh sát vào kênh radio 1 (kiểm tra job phía server trước)
RegisterNetEvent('myres:server:joinRadio', function(channel)
    local src = source
    if type(channel) ~= 'number' or channel ~= math.floor(channel) then return CancelEvent() end
    if channel < 1 or channel > 10 then return CancelEvent() end

    -- TODO: lấy job thật của src từ framework phía server; kênh 1 chỉ dành cho cảnh sát
    exports['pma-voice']:addPlayerToRadio(src, channel)
end)

RegisterNetEvent('myres:server:leaveRadio', function()
    exports['pma-voice']:removePlayerFromRadio(source)
end)
```

## Lỗi thường gặp

- Hardcode tầm mét của ba mode theo trí nhớ thay vì config của server.
- Tin `channel` client gửi mà không kiểm tra kiểu/khoảng/nhóm được phép — ai cũng chui vào kênh cảnh sát.
- Nhầm phía: gọi export radio phía server ở client (export không tồn tại phía đó sẽ lỗi thầm).
- Giả định tên event báo mode cố định giữa các version pma-voice.

## Checklist

- [ ] Đã đọc voice ranges/config của pma-voice bản cài  - [ ] Kênh radio quyết định ở server (kiểm tra quyền)
- [ ] Validate channel là số nguyên trong khoảng  - [ ] Export đúng phía client/server

## Tham chiếu

[security](../../development/security-best-practices/SKILL.md) · [compatibility](../../development/compatibility/SKILL.md)
