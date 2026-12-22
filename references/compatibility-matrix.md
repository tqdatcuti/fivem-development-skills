# Compatibility Matrix — Framework × Thư viện phổ biến

Tài liệu tham chiếu (không phải skill): mức độ theo từng ô là **khuyên dùng / mặc định / chạy được qua bridge / không dùng**, kèm điều kiện bắt buộc. "Mặc định" nghĩa là core cài sẵn dùng cơ chế đó; vẫn phải đọc fxmanifest server đích trước khi giả định.

Chú thích mức:

- **Mặc định**: đi kèm/mặc định của core đó trên phần lớn server.
- **Khuyên dùng**: cộng đồng/core khuyến nghị, native cho framework đó.
- **Bridge**: chạy được qua lớp tương thích/adapter, có điều kiện và rủi ro đổi hành vi.
- **Không dùng**: không có cơ chế tương đương hoặc xung đột trực tiếp.

## Ma trận

| Thư viện | QBX (`qbx_core`) | ESX (`es_extended`) | QBCore (`qb-core`) |
|---|---|---|---|
| **ox_lib** | **Mặc định/Khuyên dùng** — callback, notify, context/menu của hệ Qbox dựa trên ox_lib. Điều kiện: có `ox_lib` trong dependency server đích. | **Bridge/Khuyên dùng có điều kiện** — thêm ox_lib song song được (callback, notify, context), nhưng callback framework ESX vẫn tồn tại riêng; không trộn hệ. Điều kiện: thống nhất hệ callback từng luồng. | **Bridge** — thêm ox_lib được, callback/notify có thể dùng song song với hệ QBCore từng phần. Điều kiện: mỗi luồng chọn một hệ callback duy nhất hai phía. |
| **ox_inventory** | **Khuyên dùng** — inventory phổ biến trên hệ Qbox; item có slot/metadata rõ ràng. Điều kiện: server đích thay inventory mặc định bằng ox_inventory; khai báo `ox_inventory` dependency. | **Bridge (thay thế)** — thay inventory ESX mặc định bằng ox_inventory được, nhưng phải đổi toàn bộ lời gọi add/remove/count sang `exports.ox_inventory`, và map item/metadata. Điều kiện: migrate inventory có chủ đích, báo thay đổi dữ liệu. | **Bridge (thay thế)** — thay qb-inventory bằng ox_inventory được với cùng điều kiện như ESX; chữ ký `AddItem` khác qb-inventory. Điều kiện: đổi đồng bộ mọi lời gọi item trong resource. |
| **qb-inventory** | **Không dùng (trực tiếp)** — inventory của hệ QBX là ox_inventory (hoặc cơ chế riêng theo server); qb-inventory là của hệ QBCore. chạy qua bridge chỉ khi server đích thật sự cài và cấu hình nó. Điều kiện: xác nhận inventory mặc định của server đích trước. | **Không dùng** — ESX có inventory riêng; qb-inventory không phải cơ chế ESX, ghép vào là chồng hệ không cần thiết. | **Mặc định** — inventory đi kèm hệ QBCore truyền thống (slot + info). Điều kiện: nếu server thay bằng ox_inventory thì chuyển sang hàng ox_inventory ở trên. |
| **oxmysql** | **Khuyên dùng** — truy vấn async với tham số hoá, dùng cho schema qbx_core. Điều kiện: tên bảng/cột theo schema server đích, luôn dùng placeholder/`prep`. | **Khuyên dùng** — ESX hiện đại dùng oxmysql thay mysql-async cũ; giữ nguyên tên bảng ESX khi còn trên ESX. Điều kiện: tránh nối chuỗi SQL. | **Khuyên dùng** — như QBX nhưng schema QBCore. Điều kiện: đối chiếu bảng/cột bản QBCore đang cài. |
| **target (ox_target)** | **Khuyên dùng** — `ox_target` là lựa chọn của hệ Qbox/Overextended. Điều kiện: khai báo dependency, tên export đúng bản đang cài. | **Bridge** — ox_target thêm vào ESX được (target là lớp tương tác, tách khỏi core), nhưng resource cũ dùng target khác phải đổi lời gọi. Điều kiện: một hệ target duy nhất trên server. | **Bridge** — ox_target thay qb-target được; đổi lời gọi `AddBoxZone`/`addLocalEntity`... theo API ox_target. Điều kiện: không chạy hai hệ target cùng lúc. |
| **target (qb-target)** | **Không dùng** — qb-target thuộc hệ QBCore; trên QBX chỉ chạy qua compat khi server đích cấu hình, không phải hướng khuyến nghị. | **Không dùng** — không phải cơ chế ESX; ESX server thường dùng target riêng hoặc ox_target qua bridge. | **Mặc định/Khuyên dùng (truyền thống)** — target đi kèm hệ QBCore cũ. Điều kiện: nếu server chuyển ox_target thì đổi theo hàng ox_target. |
| **appearance** | **Khuyên dùng: illenium-appearance** (phổ biến trên QBX/QBCore) — đổi trang phục/face qua export của resource appearance server đích. Điều kiện: đúng tên export và metadata nhân vật của bản đang cài. | **Theo server** — ESX dùng resource appearance riêng của server (skinchanger truyền thống hoặc illenium khi đã cài). Điều kiện: xác nhận resource appearance thật trên server, không giả định. | **Khuyên dùng: illenium-appearance** như QBX. Điều kiện: tương thích metadata/skin của bản QBCore đang cài. |
| **voice (pma-voice)** | **Khuyên dùng** — pma-voice là lựa chọn voice phổ biến, độc lập với core. Điều kiện: cấu hình kênh/range theo server. | **Khuyên dùng** — như QBX, độc lập với core. Điều kiện: không chạy hai hệ voice cùng lúc. | **Khuyên dùng** — như QBX. Điều kiện: tương tự. |

## Điều kiện áp dụng chung

1. Ma trận là định hướng, **server đích thắng**: chỉ lớp "khuyên dùng/mặc định" khi dependency thật sự xuất hiện trong fxmanifest server đích.
2. Hàng "Bridge" luôn kèm việc đổi lời gọi API trong resource — không phải chỉ thêm dependency.
3. Hai hệ cùng loại (hai inventory, hai target, hai voice) không chạy song song trên một server.
4. Inventory thay đổi là thay đổi dữ liệu (slot/metadata): phải nêu trong báo cáo migrate, không trình bày như tương thích vô hình.
5. Cần chi tiết API từng tổ hợp: xem thư mục `../integrations/` và skill framework tương ứng.

## Tham chiếu nội bộ

- [api-reference.md](api-reference.md) — API inventory/money/job theo framework
- [official-documentation.md](official-documentation.md) — docs ox_lib/ox_inventory/oxmysql/ox_target (Overextended)
- [framework-detection](../migration/framework-detection/SKILL.md) — nhận diện framework trước khi áp ma trận
