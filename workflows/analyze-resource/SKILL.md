---
name: analyze-resource
description: Phân tích resource FiveM lạ — framework, entry point, event, dependency, rủi ro — và xuất báo cáo trước khi sửa bất kỳ dòng nào. Dùng khi nhận resource chưa rõ nguồn.
---
# Workflow: Analyze Resource
## Mục đích
Hiểu resource trước khi đụng vào: framework gì, chạy phần nào, gọi gì, nguy hiểm gì. Đầu ra là báo cáo, không phải code sửa.
## Kích hoạt
Nhận resource mới/lạ, script tải về, bản decompile, hoặc người dùng hỏi "resource này làm gì".
## Kiến thức & quy tắc
- Analyze là giai đoạn 1/5 (Analyze → Plan → Develop → Validate → Report). Không sửa code trong giai đoạn này.
- Mọi kết luận phải kèm bằng chứng `file:dòng`. Không có bằng chứng thì ghi "chưa xác định".
- Đọc theo thứ tự: fxmanifest → dependency thật → entry point → event/export/callback → DB → NUI → code nguy hiểm.
- Phân biệt "code có gọi" và "code có chạy": hàm không ai gọi, nhánh không tới được phải ghi nhận riêng, không trình bày như hành vi thật.
- Code obfuscated: áp dụng quy trình đọc tĩnh an toàn ở [lua-deobfuscation](../../reverse-engineering/lua-deobfuscation/SKILL.md) — không chạy thử.
## Quy trình
1. Liệt kê cấu trúc: cây thư mục, file `.lua` theo client/server/shared (theo fxmanifest), công việc của từng file.
2. Chạy `scripts/detect_framework.py <resource>`; ghi framework + điểm + xung đột (nếu có) kèm bằng chứng.
3. Danh mục entry point: net event (hai chiều), local event, callback (hệ nào), export định nghĩa/gọi, NUI callback, usable item, vòng lặp `CreateThread`.
4. Dependency thật: resource khác được gọi qua `exports.`, event framework, hay chỉ khai báo thừa trong fxmanifest.
5. Dữ liệu: bảng/câu SQL, item/job/money dùng tới, config quan trọng.
6. Rủi ro: mẫu nguy hiểm (loadstring từ xa, os.execute, gửi dữ liệu ra ngoài), điểm không validate server, `Wait(0)` spam, đoạn không hiểu được.
7. Xuất báo cáo theo mẫu dưới — đây là sản phẩm của giai đoạn này.
## Phân loại rủi ro nhanh (để xếp vào báo cáo)
| Mức | Dấu hiệu điển hình | Ghi vào báo cáo |
|---|---|---|
| Cao | Tải code từ xa rồi thực thi, `os.execute`, gửi token/dữ liệu người chơi ra URL lạ | Dừng phân tích sâu, khuyến nghị không cài, chờ người dùng quyết định |
| Trung bình | Event server có thưởng chưa validate khoảng cách/giá, SQL nối chuỗi, `Wait(0)` vô điều kiện | Liệt kê file:dòng, đề xuất đưa vào giai đoạn fix riêng |
| Thấp | Dependency thừa, hàm không ai gọi, config trùng lắp | Ghi nhận để dọn ở đợt refactor sau, không tự sửa trong Analyze |
Phân loại này chỉ để ưu tiên xử lý ở giai đoạn sau; Analyze không tự sửa theo mức rủi ro.

## API
Đọc tĩnh là chính: `fxmanifest.lua`, grep `RegisterNetEvent|AddEventHandler|exports\.|exports\[|MySQL\.|RegisterNUICallback|CreateThread` (phải gồm cả dạng bracket `exports['qb-core']:` — chỉ quét `exports\.` sẽ sót).
## Ví dụ (mẫu báo cáo Analyze)
```markdown
# Analyze: <resource>
- Framework: QBX (điểm cao, bằng chứng fxmanifest:5 `qbx_core`, server/main.lua:12 `exports.qbx_core:GetPlayer`) — chưa xung đột
- Entry point: server `shop:server:buy` (server/main.lua:40), callback `shop:server:balance` lib.callback (server/main.lua:55)
- Dependency thật: qbx_core, ox_lib; ox_inventory chỉ khai báo, không thấy lời gọi — nghi thừa
- Dữ liệu: bảng `player_vehicles` (server/garage.lua:22); item `bread`; job `police` grade>=1
- Rủi ro: chưa thấy validate khoảng cách ở shop:server:buy — xem gợi ý fix ở giai đoạn Plan
- Chưa xác minh: không chạy trong game; hành vi runtime có thể khác phân tích tĩnh
```
## Lỗi thường gặp
- Kết luận framework chỉ từ tên thư mục/resource.
- Bỏ qua file shared khi liệt kê entry point → tưởng config của client.
- Nhảy thẳng vào sửa trong lúc phân tích (sửa xong mất mốc đối chiếu).
- Báo cáo không có file:dòng nên người đọc không kiểm chứng được.
## Checklist
- [ ] Đã có danh mục entry point + dependency thật + dữ liệu chạm tới
- [ ] Framework kèm bằng chứng và mức chắc chắn
- [ ] Rủi ro được liệt kê riêng, đoạn không hiểu ghi `UNVERIFIED`
- [ ] Chưa sửa dòng code nào; mốc behavior-preservation đã sẵn sàng cho giai đoạn sau
## Tham chiếu
[framework-detection](../../migration/framework-detection/SKILL.md) · [lua-deobfuscation](../../reverse-engineering/lua-deobfuscation/SKILL.md) · [behavior-preservation](../../reverse-engineering/behavior-preservation/SKILL.md) · [create-resource](../create-resource/SKILL.md)
