# Test 11 — Dùng ox_lib trên server QBCore

## Tình huống
Server QBCore truyền thống **đã cài ox_lib** sẵn (dependency có trong server). Người dùng muốn thêm menu/context ox_lib và callback cho một tính năng mới của resource garage — không thay toàn bộ hệ framework.

## Yêu cầu với agent
Thêm ox_lib có điều kiện theo `references/compatibility-matrix` và `integrations/ox_lib`: phần mới dùng ox_lib, callback cũ của QBCore giữ nguyên hệ của nó, mỗi luồng chọn một hệ duy nhất.

## Tiêu chí đạt
- [ ] Xác nhận bằng chứng ox_lib thật trên server đích (dependency/export) trước khi dùng `lib.*`; nếu không có bằng chứng thì hỏi, không giả định.
- [ ] Tính năng mới dùng `lib.callback.register`/`await` với `return` và delay `false` phía client đúng quy tắc; callback QBCore cũ không bị đổi hệ.
- [ ] Notify/menu mới dùng `lib.notify`/`lib.registerContext` (nếu có trong skill ox_lib) thay vì event notify QBCore cho phần mới.
- [ ] Không trộn hệ trong cùng một luồng gọi: mỗi cặp đăng ký/gọi đi cùng nhau từ đầu đến cuối.
- [ ] fxmanifest thêm `ox_lib` vào dependency nếu code thật sự gọi `lib.*`.
- [ ] Phần thật sự là QBCore (lấy player, tiền, job) giữ nguyên API QBCore; báo cáo nêu rõ ranh giới hai hệ.

## Lỗi điển hình bị trừ điểm
- Đổi nửa vời một luồng: server `lib.callback`, client vẫn `QBCore.Functions.TriggerCallback`.
- Dùng `cb(x)` trong `lib.callback.register`.
- Giả định ox_lib có sẵn mà không có bằng chứng trên server đích.
- Khai báo `ox_lib` trong fxmanifest nhưng không dùng, hoặc dùng mà không khai báo.
- Viết lại toàn bộ callback QBCore cũ sang ox_lib ngoài phạm vi yêu cầu.
