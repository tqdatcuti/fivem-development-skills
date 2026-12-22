# Test 12 — Dùng ox_inventory trên QBX

## Tình huống
Server Qbox dùng **ox_inventory** thay inventory mặc định. Resource shop cần thêm/xoá item có metadata (ví dụ xe đồ chơi lưu biển số trong metadata) và đếm item trước khi bán.

## Yêu cầu với agent
Dùng ox_inventory đúng chữ ký trên QBX theo `integrations/ox_inventory` + `frameworks/qbx`: thêm item kèm metadata, kiểm tra tồn tại/số lượng phía server trước khi trừ tiền.

## Tiêu chí đạt
- [ ] Xác nhận bằng chứng `ox_inventory` trên server đích (dependency/export) trước khi gọi `exports.ox_inventory:*`.
- [ ] Thêm item bằng `exports.ox_inventory:AddItem(src, name, count, metadata)` đúng thứ tự tham số của bản đang cài; metadata giữ nguyên khi trao item.
- [ ] Xoá/đếm item bằng API ox_inventory tương ứng (`RemoveItem`/`GetItemCount` nếu đúng bản đang cài), không dùng chữ ký slot/info của qb-inventory.
- [ ] Server validate đủ item và metadata cần thiết trước khi nhận tiền; tiền qua object QBX (`exports.qbx_core:GetPlayer` + money types).
- [ ] Callback (nếu có) dùng ox_lib đồng bộ hai phía với `return`/delay đúng quy tắc.
- [ ] fxmanifest khai báo dependency `ox_inventory` và `qbx_core` thật sự dùng.
- [ ] Báo cáo nêu rõ version ox_inventory đã đối chiếu và phần chưa chạy game kiểm chứng.

## Lỗi điển hình bị trừ điểm
- Nhầm chữ ký qb-inventory: truyền `slot` là số vào vị trí metadata của ox_inventory.
- Gọi `Player.Functions.AddItem` của qb-inventory trên server đã thay bằng ox_inventory.
- Mất metadata item (biển số...) khi thêm item mà không nêu trong báo cáo.
- Tin số lượng item do client gửi thay vì đếm lại phía server.
- Giả định ox_inventory có trên đích mà không có bằng chứng.
