---
name: exports-and-dependencies
description: Tạo và gọi export, kiểm tra resource đã chạy, ràng buộc phiên bản. Đọc khi tích hợp resource khác.
---
# Exports & Dependencies
## Mục đích
Gọi chéo resource an toàn.
## Kích hoạt
`exports`, `dependency`, resource tùy chọn.
## Kiến thức & quy tắc
- Cú pháp: `exports.resource:Name(args)` hoặc `exports['qb-core']:Name(args)`. Dấu `:` bắt buộc.
- Gọi export của resource chưa start → lỗi. Phụ thuộc cứng: khai báo `dependencies`. Tùy chọn: `GetResourceState(n) == 'started'`.
- Object lấy qua export bị copy/funcref; dữ liệu có thể cũ sau khi resource kia restart.
- Export server nhạy cảm: kiểm `GetInvokingResource()` nếu cần giới hạn.
- `provide` khiến một resource đóng giả tên khác (QBX → `qb-core`).
## API
`exports('Name', fn)`, `GetInvokingResource`, `GetResourceMetadata`.
## Ví dụ
```lua
local function optionalNotify(src, message)
    if GetResourceState('ox_lib') == 'started' then
        TriggerClientEvent('ox_lib:notify', src, { description = message })
    else
        TriggerClientEvent('chat:addMessage', src, { args = { message } })
    end
end

exports('IsBusy', function(src)
    return Player(src).state.busy == true
end)

local oxVersion = GetResourceMetadata('ox_lib', 'version', 0)
```
## Lỗi thường gặp
`exports.qb-core` (cú pháp sai: là phép trừ); dùng `.` thay `:`.
## Checklist
- [ ] Dependency khai báo  - [ ] Resource tùy chọn có kiểm tra  - [ ] Không đổi chữ ký export cũ
## Tham chiếu
[fxmanifest](../fxmanifest/SKILL.md)
