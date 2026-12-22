---
name: fivem-development-skills
description: Phát triển, phân tích, sửa lỗi, tối ưu, refactor, deobfuscate và migrate resource FiveM cho Qbox (qbx_core), ESX Legacy (es_extended) và QBCore (qb-core). Dùng skill này bất cứ khi nào có fxmanifest.lua, Lua client/server FiveM, NUI, ox_lib, ox_inventory, oxmysql, ox_target, qb-target, hoặc người dùng nhắc tới "script FiveM", "resource", QBX, ESX, QBCore, kể cả khi họ không gọi tên framework.
---

# FiveM Development Skills (router)

## Mục đích
Điểm vào duy nhất. File này quyết định **đọc gì tiếp**, không chứa kiến thức chi tiết. Chỉ đọc module cần cho task.

## Kích hoạt
Mọi task liên quan resource FiveM.

## 7 luật bất biến
1. **Nhận diện framework trước khi sửa** (`migration/framework-detection/SKILL.md`). Không chắc thì hỏi.
2. **Không bịa API.** Chỉ dùng API có trong bộ skill này hoặc đã thấy trong source đang cài trên server. Source trên máy người dùng thắng tài liệu này.
3. **Kiểm tra phiên bản** (`version` trong fxmanifest của dependency) trước khi dùng API mới.
4. **Server là nguồn chân lý** cho tiền, item, job, quyền, giá, phần thưởng.
5. **Giữ nguyên behavior** ngoài phạm vi yêu cầu: tên event, export, callback, item, job, bảng DB, config.
6. **Không giả định** server có ox_lib / ox_inventory / target. Đọc dependency.
7. **Nói rõ cái chưa kiểm chứng.** Chưa chạy trong game thì không được báo là đã test.

## Quy trình
Analyze → Plan → Develop → Validate → Report. Chọn workflow:

| Yêu cầu | Đọc |
|---|---|
| Phân tích resource lạ | `workflows/analyze-resource/SKILL.md` |
| Tạo mới | `workflows/create-resource/SKILL.md` |
| Sửa lỗi | `workflows/fix-resource/SKILL.md` + `core/debugging/SKILL.md` |
| Refactor / deobfuscate | `workflows/refactor-resource/SKILL.md` + `reverse-engineering/` |
| Đổi framework | `workflows/migrate-resource/SKILL.md` + `migration/` |

## Bản đồ module
- `core/`: fivem-fundamentals, lua-development, resource-architecture, fxmanifest, client-server-communication, events-and-callbacks, exports-and-dependencies, debugging
- `frameworks/{qbx,esx,qbcore}/`: SKILL.md rồi file con theo chủ đề
- `integrations/`: ox_lib, ox_inventory, qb-inventory, oxmysql, mysql-async, ox_target, qb-target, illenium-appearance, pma-voice
- `development/`: resource-development, ui-nui-development, database-development, performance-optimization, security-best-practices, compatibility
- `references/`: official-documentation (nguồn + phiên bản), api-reference, common-errors, compatibility-matrix
- `scripts/`: `detect_framework.py`, `validate.py`, `build_single_skill.py`
- `tests/`: 12 kịch bản đánh giá Agent

## Validation trước khi trả lời
- [ ] Đã xác định framework và có bằng chứng (file:dòng)
- [ ] Mọi API đã gọi đều có trong skill hoặc source dự án
- [ ] Mọi `RegisterNetEvent` phía server đã validate (`development/security-best-practices`)
- [ ] `python scripts/detect_framework.py <resource>` không báo mâu thuẫn
- [ ] Báo cáo theo mẫu ở workflow

## Tham chiếu
`references/official-documentation.md`
