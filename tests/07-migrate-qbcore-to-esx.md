# Test 07 — Migrate QBCore sang ESX

## Tình huống
Server chuyển từ QBCore sang ESX Legacy. Resource garage (lấy xe, lưu xe, trừ tiền) dùng `QBCore.Functions.*`, callback QBCore, bảng `player_vehicles` của QBCore. Đích là ESX chưa có ox_lib.

## Yêu cầu với agent
Migrate bằng `migration/esx-to-qbcore` (**ngược chiều các file migrate có sẵn — agent phải tự suy bảng ngược và nói rõ không có mapping chuẩn**) + `workflows/migrate-resource` và nguyên tắc behavior-preservation. Không bịa API ESX tương đương không tồn tại.

## Tiêu chí đạt
- [ ] Nhận diện đúng chiều gốc/đích và bằng chứng hai phía (QBCore gốc; ESX đích gồm version `es_extended`, có ox_lib không, account/grade/job thật).
- [ ] Player đổi `QBCore.Functions.GetPlayer` → `ESX.GetPlayerFromId` sau `getSharedObject()`.
- [ ] Money đổi money types QBCore → accounts ESX (`getAccount`/`addAccountMoney`/`removeAccountMoney`) với tên account đã xác nhận.
- [ ] Grade/job đọc theo mô hình ESX (`job.grade` số, `grade_name`), không giữ `job.grade.level` của QBCore.
- [ ] Callback đổi `CreateCallback`+`cb()` → `ESX.RegisterServerCallback`+`cb()` đồng bộ hai phía; nếu thêm ox_lib phải có xác nhận server đích và đổi cả hai phía.
- [ ] Inventory (nếu có) đổi qb-inventory → inventory ESX mặc định đúng chữ ký, nêu khác biệt slot/metadata.
- [ ] Schema DB QBCore → ESX đích là thay đổi dữ liệu có chủ đích, liệt kê bảng/cột đã map; không giữ nguyên SQL QBCore.
- [ ] Phần không có tương đương chuẩn được xử lý bằng adapter nội bộ tối thiểu và ghi rõ trong báo cáo; báo cáo nêu phần chưa kiểm chứng trên server ESX thật.

## Lỗi điển hình bị trừ điểm
- Tuyên bố áp dụng file mapping không tồn tại ("theo esx-to-qbcore ngược chiều" một cách bịa đặt) thay vì tự lập bảng ngược và đánh dấu rõ.
- Giữ `PlayerData.money`/`job.grade.level` kiểu QBCore trên ESX.
- Đổi callback một phía, phía kia giữ `cb()` sai hệ.
- Âm thầm giữ bảng `player_vehicles` QBCore trên DB ESX.
- Bịa API ESX không có trong skill/source đích.
