---
name: fix-resource
description: Sửa lỗi resource FiveM theo quy trình tái hiện → tìm nguyên nhân gốc → sửa tối thiểu → kiểm chứng. Dùng khi có bug, lỗi console, callback treo, mất tiền/item.
---
# Workflow: Fix Resource
## Mục đích
Sửa đúng nguyên nhân gốc với thay đổi nhỏ nhất, không "tiện tay" refactor hay đổi behavior khác.
## Kích hoạt
Có mô tả lỗi: lỗi đỏ console, mất tiền/item, callback treo, xe không lưu, quyền sai...
## Kiến thức & quy tắc
- Không sửa trước khi tái hiện được bằng đọc code/log: lỗi nằm ở file:dòng nào, điều kiện kích hoạt là gì.
- Phân biệt triệu chứng và nguyên nhân: callback treo thường do lệch hệ đăng ký/gọi hoặc nhánh không trả kết quả — không phải do "mạng".
- Sửa tối thiểu: chỉ dòng gây lỗi (+ dòng phụ thuộc trực tiếp). Phát hiện lỗi khác trong lúc sửa → ghi nhận, tách việc riêng.
- Trước khi sửa, chụp mốc behavior-preservation; sau khi sửa diff mốc phải chỉ chứa thay đổi thuộc lỗi đang fix.
- Đọc [debugging](../../core/debugging/SKILL.md) khi chưa rõ vòng lặp debug (log server/client, tái hiện tối thiểu).
## Quy trình
1. **Analyze lỗi**: mô tả kích hoạt, log/lỗi thấy được, file nghi ngờ. Đọc code quanh đó, đối chiếu framework bằng detect_framework.py nếu chưa rõ.
2. **Plan sửa**: nguyên nhân gốc giả định + bằng chứng file:dòng; phương án sửa tối thiểu; rủi ro đổi behavior.
3. **Develop**: sửa đúng phạm vi đã chốt. Giữ nguyên tên event/callback/API trừ khi chính chúng là nguyên nhân.
4. **Validate**: grep mốc trước/sau; kiểm tra các nhánh trả kết quả (callback), đường lỗi (player nil, thiếu tiền) đi qua an toàn; không còn chuỗi lỗi cũ trong code path.
5. **Report** theo mẫu.
## API
Dùng đúng API framework đích của resource đang sửa (xác định ở bước 1). Không thay framework trong task fix (đó là migrate-resource).
## Ví dụ
```lua
-- Lỗi: nhánh thiếu return khiến client nhận nil (ox_lib bọc handler bằng pcall,
-- thiếu return KHÔNG treo như mẫu cb() của ESX/QBCore — nó trả nil ngay,
-- handler ném lỗi thì trả false). Triệu chứng thật là client không phân biệt được.
-- Trước:
lib.callback.register('garage:server:balance', function(src)
    local Player = exports.qbx_core:GetPlayer(src)
    if Player then return Player.PlayerData.money.bank end
    -- thiếu nhánh else → client nhận nil, tưởng số dư = 0/treo UI ở tầng trên
end)
-- Sau (sửa tối thiểu, thêm đúng nhánh thiếu):
lib.callback.register('garage:server:balance', function(src)
    local Player = exports.qbx_core:GetPlayer(src)
    if not Player then return 0 end
    return Player.PlayerData.money.bank or 0
end)
```
## Mẫu báo cáo cuối (Report)
```markdown
# Đã sửa: <lỗi>
- Nguyên nhân gốc: <mô tả + bằng chứng file:dòng>
- File đã sửa: <danh sách>; thay đổi: <tóm tắt từng chỗ>
- Đối chiếu mốc: event/export/callback còn lại khớp trước/sau (đã grep)
- Hướng dẫn test lại: <bước kích hoạt lỗi cũ xem đã hết chưa>
- Chưa kiểm chứng: <phần chưa chạy game được>
```
## Lỗi thường gặp
- Sửa triệu chứng (thêm `Wait` dài) che mất nguyên nhân (lệch callback).
- Đổi cả tên event khi fix một nhánh — phá resource khác đang nghe.
- Fix xong không kiểm tra đường lỗi (player offline, thiếu item, callback client không trả lời).
- Báo "đã sửa xong" khi mới sửa tĩnh, chưa có cách xác nhận bằng chạy thật — phải ghi rõ.
## Checklist
- [ ] Nguyên nhân gốc có bằng chứng file:dòng, không phải đoán
- [ ] Diff chỉ chứa sửa tối thiểu cho lỗi đó
- [ ] Mọi nhánh callback/event liên quan đều có kết quả xác định
- [ ] Báo cáo có hướng dẫn test lại và phần chưa kiểm chứng
## Tham chiếu
[debugging](../../core/debugging/SKILL.md) · [events-and-callbacks](../../core/events-and-callbacks/SKILL.md) · [common-errors](../../references/common-errors.md) · [behavior-preservation](../../reverse-engineering/behavior-preservation/SKILL.md) · [analyze-resource](../analyze-resource/SKILL.md)
