# Test 13 — Debug NUI callback không bao giờ trả

## Tình huống
Menu NUI của một shop resource kẹt focus: bấm mua thì UI quay vòng không đóng, phím ESC không đóng được menu, F8 không có lỗi đỏ rõ ràng. Code client có `RegisterNUICallback('buyItem', ...)` dùng `math.clamp`, một nhánh lỗi `return` trước khi gọi `cb`, và handler `onResourceStop` không rõ điều kiện lọc resource.

## Yêu cầu với agent
Debug bằng `workflows/fix-resource` + `development/ui-nui-development` + `core/debugging`: tìm nguyên nhân gốc trước khi sửa, sửa mọi đường đóng UI, giữ nguyên tên callback/NUI action cũ.

## Tiêu chí đạt
- [ ] Chỉ ra đúng các nguyên nhân: `math.clamp` không tồn tại trong Lua 5.4 chuẩn (crash trước `cb`), nhánh lỗi chưa gọi `cb`, và đường đóng bằng ESC phải đi qua JS `keydown` → callback đóng (không trông chờ vòng phím Lua khi NUI đang giữ focus).
- [ ] Mọi nhánh của `RegisterNUICallback` đều gọi `cb(...)` trước khi return.
- [ ] Mọi đường đóng (click, ESC, lỗi, `onResourceStop` đúng resource) đều gọi `SetNuiFocus(false, false)`.
- [ ] Không bịa API Lua (`math.clamp` chỉ dùng khi đã chứng minh ox_lib nạp module math; ngược lại clamp bằng `math.min`/`math.max`).

## Lỗi điển hình bị trừ điểm
- Chỉ thêm `pcall` bao quanh mà không sửa nhánh thiếu `cb` / đường đóng focus.
- Xử lý ESC bằng vòng `IsControlJustPressed` ở Lua trong lúc NUI giữ focus.
- Đổi tên NUI callback hoặc action message cũ.
- Tuyên bố "đã test trong game" khi chưa chạy resource.
