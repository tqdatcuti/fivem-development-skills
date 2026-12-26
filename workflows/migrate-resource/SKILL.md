---
name: migrate-resource
description: Điều phối migrate resource FiveM giữa ESX, QBCore và QBX theo Analyze→Plan→Develop→Validate→Report, dùng bảng mapping ở migration/. Dùng khi đổi framework đích.
---
# Workflow: Migrate Resource
## Mục đích
Chuyển resource sang framework đích bằng mapping có sẵn, giữ behavior gameplay, thay đổi dữ liệu/API nào có chủ đích đều phải báo rõ.
## Kích hoạt
Người dùng yêu cầu đổi framework (ESX→QBX, ESX→QBCore, QBCore→QBX, QBCore→ESX) hoặc port resource sang server framework khác.
## Kiến thức & quy tắc
- Migate là thay đổi có chủ đích lớn nhất: API framework, schema DB, inventory model có thể khác bản gốc. "Giữ nguyên behavior" ở đây là giữ **nghiệp vụ** (giá, item, job, luồng), không phải giữ từng dòng API.
- Đọc mapping tương ứng ở [migration/](../../migration/esx-to-qbx/SKILL.md) trước khi sửa: [framework-detection](../../migration/framework-detection/SKILL.md), [esx-to-qbx](../../migration/esx-to-qbx/SKILL.md), [esx-to-qbcore](../../migration/esx-to-qbcore/SKILL.md), [qbcore-to-qbx](../../migration/qbcore-to-qbx/SKILL.md), [qbcore-to-esx](../../migration/qbcore-to-esx/SKILL.md).
- Phải xác nhận môi trường đích trước: version core, ox_lib/ox_inventory có không, định nghĩa job/item/money thật, schema DB đích. Thiếu thông tin đích thì hỏi, không đoán.
- QBX compat `qb-core` chỉ là cầu tạm: migrate QBCore→QBX phải hướng tới API QBX native + lib.callback, giữ compat phải ghi nợ trong báo cáo.
- Event/callback/export **nội bộ của resource** giữ nguyên tên; chỉ khác biệt API framework mới được phép lệch mốc — và phải liệt kê.
## Quy trình
1. **Analyze**: framework gốc bằng `scripts/detect_framework.py` + bằng chứng; chụp mốc behavior-preservation bản gốc; xác nhận đích (core version, ox_lib/ox_inventory, job/item/money/schema).
2. **Plan**: bảng mapping áp dụng cho resource này (hàng nào dùng API đích nào, hàng nào cần adapter), thay đổi schema DB dự kiến, dependency đích.
3. **Develop**: đổi init code, player object, money, job, inventory, callback (đồng bộ hai phía), notify, usable item, vehicle, SQL theo mapping. Viết adapter cho phần không có tương đương, giữ chữ ký gọi cũ trong resource.
4. **Validate**: không còn chuỗi framework gốc trong code đích (trừ comment); grep mốc nghiệp vụ (event/export nội bộ khớp bản gốc); `detect_framework.py` phải ra framework đích; checklist của file migration tương ứng đạt.
5. **Report** theo mẫu, đặc biệt nêu thay đổi dữ liệu có chủ đích và phần chưa kiểm chứng trên server đích thật.
## Điểm dừng bắt buộc trước khi Develop
- Chưa xác nhận được môi trường đích (version core, ox_lib/ox_inventory, định nghĩa job/item/money, schema DB) → dừng ở Plan, hỏi người dùng. Đoán môi trường đích bằng kinh nghiệm chung là nguyên nhân migrate hỏng phổ biến nhất.
- Bảng mapping có hàng áp dụng cho resource này nhưng API đích không tồn tại trên bản core đang cài → viết adapter hoặc báo nợ, không bịa tên hàm đích.
- Thay đổi schema DB chưa được người dùng duyệt → không tự đổi tên bảng/cột trong SQL; liệt kê đề xuất map bảng vào Plan trước.

## API
Theo bảng mapping của file migration tương ứng — không tự thêm API ngoài bảng đó và skill framework đích.
## Ví dụ (mẫu đoạn Plan)
```markdown
- Player: ESX.GetPlayerFromId → exports.qbx_core:GetPlayer (server/shop.lua:14)
- Callback: ESX.RegisterServerCallback + cb → lib.callback.register + return (đồng bộ client shop.lua:80 await)
- Inventory: addInventoryItem → exports.ox_inventory:AddItem (đã xác nhận server đích có ox_inventory)
- DB: users(account) → players(money) — thay đổi dữ liệu có chủ đích, cần duyệt
```
## Mẫu báo cáo cuối (Report)
```markdown
# Đã migrate: <resource> <gốc> → <đích>
- File đã sửa/tạo: <danh sách>
- API đã đổi: <theo bảng mapping> ; adapter tự viết: <danh sách hoặc "không có">
- Dependency: <trước → sau>
- Thay đổi dữ liệu có chủ đích: <schema/money/job/inventory khác bản gốc>
- Chưa kiểm chứng: <chưa chạy trên server đích/DB thật>; hướng dẫn test: <luồng nghiệp vụ cần chạy lại>
```
## Lỗi thường gặp
- Migrate một nửa: phía server đổi callback, phía client giữ `cb()` cũ → treo.
- Giữ SQL/schema gốc trên DB đích khác schema → mất dữ liệu im lặng.
- Dựa vào compat QBX rồi tuyên bố đã migrate QBCore→QBX xong.
- Không xác nhận ox_lib/ox_inventory ở đích mà viết code dùng chúng.
## Checklist
- [ ] Framework gốc/đích có bằng chứng; môi trường đích đã xác nhận
- [ ] Toàn bộ hàng bảng mapping đã áp dụng hoặc có adapter báo rõ
- [ ] Không còn API gốc trong code đích; mốc nghiệp vụ khớp bản gốc
- [ ] Thay đổi dữ liệu có chủ đích được liệt kê trong báo cáo
## Tham chiếu
[framework-detection](../../migration/framework-detection/SKILL.md) · [esx-to-qbx](../../migration/esx-to-qbx/SKILL.md) · [esx-to-qbcore](../../migration/esx-to-qbcore/SKILL.md) · [qbcore-to-qbx](../../migration/qbcore-to-qbx/SKILL.md) · [qbcore-to-esx](../../migration/qbcore-to-esx/SKILL.md) · [behavior-preservation](../../reverse-engineering/behavior-preservation/SKILL.md) · [analyze-resource](../analyze-resource/SKILL.md)
