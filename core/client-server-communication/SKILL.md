---
name: client-server-communication
description: Ranh giới tin cậy client/server và chọn event, callback hay statebag. Đọc trước khi thiết kế luồng dữ liệu mới.
---
# Client–Server Communication
## Mục đích
Chọn đúng kênh và không tin client.
## Kích hoạt
Thiết kế tính năng cần cả hai phía.
## Kiến thức & quy tắc
| Nhu cầu | Dùng |
|---|---|
| Báo một việc, không cần trả lời | net event |
| Cần kết quả | callback |
| Trạng thái nhiều người cùng đọc | statebag / GlobalState |
| Cùng phía, khác resource | export hoặc local event |

- Client gửi **ý định** (`buy`, itemId), server tự tính giá, khoảng cách, job, số dư.
- Không broadcast `-1` khi chỉ một người cần. Payload lớn dùng `TriggerLatentClientEvent`.
- Không gửi theo frame.
## API
`TriggerServerEvent`, `TriggerClientEvent`, `RegisterNetEvent`, `lib.callback`.
## Ví dụ
```lua
-- server: client chỉ gửi mã hàng
local Shop = {
    coords = vec3(25.7, -1347.3, 29.5),
    prices = { water = 10, bread = 15 },
}

---@return boolean
local function canBuy(src, itemName)
    if type(itemName) ~= 'string' or not Shop.prices[itemName] then return false end
    local ped = GetPlayerPed(src)
    return ped ~= 0 and #(GetEntityCoords(ped) - Shop.coords) <= 3.0
end
```
## Lỗi thường gặp
`TriggerServerEvent('pay', 5000)` — client tự chọn số tiền.
## Checklist
- [ ] Không có tham số giá/phần thưởng từ client  - [ ] Đúng kênh  - [ ] Target tối thiểu
## Tham chiếu
[events-and-callbacks](../events-and-callbacks/SKILL.md) · [security](../../development/security-best-practices/SKILL.md)
