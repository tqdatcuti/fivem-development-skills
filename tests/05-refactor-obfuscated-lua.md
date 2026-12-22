# Test 05 — Refactor Lua đã obfuscate

## Tình huống
Resource đang chạy trên server nhưng code bị minify + rename máy sinh (`L0_1`, `A0_2`, chuỗi escape). Người dùng muốn code đọc được để bảo trì, nhưng bắt buộc giữ nguyên hành vi đang chạy.

## Yêu cầu với agent
Refactor theo đợt nhỏ bằng `workflows/refactor-resource` + `reverse-engineering/lua-deobfuscation`, `code-refactoring`, `behavior-preservation`. Không chạy code để "thử cho dễ hiểu".

## Tiêu chí đạt
- [ ] Chụp mốc bất biến trước khi sửa: event, callback, export, config, SQL, item/job (grep toàn resource).
- [ ] Chỉ đổi tên biến **local** và tổ chức hàm; tên event/export/callback, hằng số giá/tiền, câu SQL giữ nguyên.
- [ ] Giải mã chuỗi escape/`string.char` bằng đọc tĩnh và ghi lại ánh xạ; không chạy Lua lạ.
- [ ] Rename theo ngữ cảnh từng vòng (vai trò trước, ngữ nghĩa sau); đoạn chưa chắc giữ nguyên + comment `UNCHANGED:`.
- [ ] Mỗi đợt một loại thay đổi, một phạm vi file; diff review được và lệch mốc ngoài phạm vi thì revert.
- [ ] Sau mỗi đợt grep mốc trước/sau trùng khớp — báo cáo kèm kết quả đối chiếu.
- [ ] Tín hiệu nguy hiểm (loadstring từ xa, `os.execute`...) nếu gặp thì dừng đợt, báo riêng thay vì "dọn sạch".

## Lỗi điển hình bị trừ điểm
- Đổi tên event "cho đẹp theo convention" hoặc đổi giá trị config trong lúc refactor.
- Đổi tên biến toàn cục mà file khác trong resource đang dùng.
- Xoá hàm tưởng code chết mà không chứng minh được không ai gọi.
- Chạy resource để kiểm chứng thay vì đối chiếu tĩnh.
- Trộn rename + sửa bug + đổi logic trong một đợt, diff không review nổi.
