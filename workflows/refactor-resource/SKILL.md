---
name: refactor-resource
description: Refactor hoặc deobfuscate resource FiveM theo đợt nhỏ có diff review — đổi tên, tách module, tách hàm — giữ nguyên hành vi. Dùng khi code chạy nhưng khó đọc.
---
# Workflow: Refactor Resource
## Mục đích
Cải thiện độ đọc được/cấu trúc của resource đang chạy mà không đổi hành vi quan sát được, từng đợt nhỏ kiểm chứng được.
## Kích hoạt
Code obfuscated/minified, tên biến máy sinh, file một cục, hàm dài, lặp logic — nhưng người dùng vẫn xác nhận resource đang chạy đúng.
## Kiến thức & quy tắc
- Refactor và fix là hai việc khác nhau: phát hiện bug trong lúc refactor thì tách việc, không sửa trá hình.
- Đọc [reverse-engineering/](../../reverse-engineering/code-refactoring/SKILL.md) và [behavior-preservation](../../reverse-engineering/behavior-preservation/SKILL.md) trước khi sửa.
- Mỗi đợt: một file, một loại thay đổi, một mục tiêu viết thành một dòng. Xong một đợt phải đối chiếu mốc mới được sang đợt tiếp.
- Code lạ/chưa hiểu: không chạy thử, không xoá. Dấu hiệu backdoor (loadstring từ xa, os.execute...) thì dừng đợt refactor, báo cáo riêng.
- Thứ tự ưu tiên đợt: (1) format/tách khối đọc, (2) rename local theo ngữ cảnh, (3) local hoá API lặp, (4) tách hàm thuần, (5) tách module file — chỉ khi bằng chứng load order rõ.
## Quy trình
1. **Analyze**: cấu trúc hiện tại, danh sách bất biến (event/export/callback/config/SQL/item/job) chụp mốc grep.
2. **Plan**: chia đợt refactor, mỗi đợt ghi mục tiêu + phạm vi file. Đợt nào chạm tên toàn cục phải grep toàn resource trước.
3. **Develop** từng đợt: sửa đúng phạm vi; code không hiểu giữ nguyên + comment `UNCHANGED:`; thay đổi ngoài phạm vi tự revert.
4. **Validate** từng đợt: chạy lại grep mốc, diff phải trống ngoài các mục thuộc phạm vi đợt. Lệch bất biến ngoài phạm vi = dừng, tìm nguyên nhân.
5. **Report** theo mẫu, liệt kê từng đợt và kết quả đối chiếu.
## Thứ tự đợt mẫu cho một resource obfuscated
1. Đợt 0 (chỉ đọc): chụp mốc + danh mục entry point, không sửa dòng nào.
2. Đợt 1 (format): tách khối minified thành hàm/file đọc được, chưa đổi tên.
3. Đợt 2 (rename vòng 1): đặt tên vai trò cho local (`src`, `Player`, `cb`) theo vị trí truyền tham số.
4. Đợt 3 (rename vòng 2): đặt tên ngữ nghĩa (`price`, `reward`) khi đã thấy chỗ dùng; giữ `UNCHANGED:` ở đoạn chưa chắc.
5. Đợt 4 (local hoá/tách hàm): chỉ khi hai đợt rename đã đối chiếu mốc xong.
Mỗi đợt kết thúc bằng grep đối chiếu mốc; lệch bất biến ngoài phạm vi đợt là dừng và revert đợt đó trước khi đi tiếp.

## API
Không thêm API mới. Giữ nguyên mọi lời gọi API sẵn có; chỉ đổi tổ chức/tên nội bộ.
## Ví dụ
```lua
-- Đợt 2 (chỉ rename local trong một handler): diff review được vì chỉ đổi tên
-- Trước: local L1_1=exports.qbx_core:GetPlayer(A0_2); L1_1.Functions.AddMoney('cash',-500)
-- Sau:
local Player = exports.qbx_core:GetPlayer(src)
Player.Functions.AddMoney('cash', -500) -- event 'shop:server:buy' và giá 500 giữ nguyên
```
## Mẫu báo cáo cuối (Report)
```markdown
# Đã refactor: <resource>
- File đã sửa: <danh sách theo đợt>; mỗi đợt: mục tiêu + loại thay đổi
- Bất biến đã đối chiếu: event/export/callback/config/SQL khớp mốc (grep trước/sau)
- Đoạn giữ nguyên vì chưa chắc: <danh sách UNCHANGED>
- Chưa kiểm chứng: <chưa chạy game>; hướng dẫn test: <các luồng nghiệp vụ cần kiểm tra lại>
```
## Lỗi thường gặp
- Trộn rename + tách hàm + sửa logic trong một đợt → diff không review nổi.
- Đổi tên biến toàn cục khi resource khác đang dùng.
- Xoá hàm "không ai gọi" tưởng code chết — có thể đăng ký gián tiếp qua chuỗi.
- Refactor xong không đối chiếu mốc, báo cáo cảm tính "vẫn chạy tốt".
## Checklist
- [ ] Mốc bất biến đã chụp trước đợt đầu
- [ ] Mỗi đợt một loại thay đổi, một phạm vi file; diff sạch ngoài phạm vi
- [ ] Đoạn chưa hiểu giữ nguyên + `UNCHANGED:`; tín hiệu nguy hiểm đã báo riêng
- [ ] Báo cáo theo đợt kèm kết quả đối chiếu grep
## Tham chiếu
[code-refactoring](../../reverse-engineering/code-refactoring/SKILL.md) · [lua-deobfuscation](../../reverse-engineering/lua-deobfuscation/SKILL.md) · [code-reconstruction](../../reverse-engineering/code-reconstruction/SKILL.md) · [behavior-preservation](../../reverse-engineering/behavior-preservation/SKILL.md) · [analyze-resource](../analyze-resource/SKILL.md)
