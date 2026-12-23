# Official Documentation — Nguồn chính thức & quy tắc xác minh

Tài liệu tham chiếu (không phải skill): bảng URL docs chính thức của FiveM và các framework/thư viện dùng trong bộ skill này, kèm quy tắc xác minh phiên bản trước khi dùng API. Nếu offline hoặc không truy cập được: **không bịa** — chỉ dùng API đã có trong bộ skill này hoặc đã nhìn thấy trong source đang cài, và nêu rõ phần chưa xác minh được.

## Bảng URL chính thức

| Chủ đề | URL chính thức |
|---|---|
| FiveM natives (client/server API gốc) | https://docs.fivem.net/natives/ |
| FiveM resource / fxmanifest | https://docs.fivem.net/docs/scripting-reference/resource-manifest/resource-manifest/ |
| FiveM events (game events, client/server events) | https://docs.fivem.net/docs/scripting-manual/working-with-events/ |
| Qbox (qbx_core) documentation | https://docs.qbox.re/ |
| QBCore documentation | https://docs.qbcore.org/ |
| ESX Legacy documentation | https://docs.esx-framework.org/ |
| ox_lib documentation | https://overextended.dev/ox_lib |
| ox_inventory documentation | https://overextended.dev/ox_inventory |
| oxmysql documentation | https://overextended.dev/oxmysql |
| ox_target documentation | https://overextended.dev/ox_target |
| Overextended (trang chủ các thư viện ox_*) | https://overextended.dev/ |

> URL trên là entry point chính thức đã biết; khi mở được docs, luôn đối chiếu thêm **version** của resource đang cài trên server người dùng (xem quy tắc bên dưới) — docs mới nhất có thể mô tả API chưa có trên server cũ hơn hoặc ngược lại.

## Hai nhánh ox
`ox_lib`, `oxmysql`... hiện có nhánh `overextended` và nhánh `CommunityOx` (tài liệu: https://coxdocs.dev), số phiên bản khác nhau. Đọc `repository` và `version` của bản đang cài trước khi chọn tài liệu.

## Quy tắc xác minh version

1. Đọc `version` trong `fxmanifest.lua` của dependency thật trên máy người dùng (hoặc server đích) trước khi dùng bất kỳ API nào có dấu hiệu mới (callback, target option, inventory metadata...).
2. Đối chiếu chữ ký hàm ở ba nguồn theo thứ tự thắng: (1) source đang cài trên máy người dùng, (2) bộ skill này, (3) docs trực tuyến đúng version. Source trên máy thắng docs.
3. API chỉ có ở docs version mới hơn bản đang cài → không dùng; ghi "cần nâng cấp <dependency> lên bản X" nếu người dùng muốn dùng.
4. Hàm đổi tên/đổi chữ ký giữa các version (điển hình: callback ox_lib các bản, API inventory) → grep source đang cài để lấy đúng chữ ký, không copy ví dụ từ docs khác version.

## Quy tắc khi offline / không xác minh được

- Không bịa tên hàm, tên event, tham số hay giá trị mặc định. Thiếu bằng chứng thì nói rõ "chưa xác minh được API này trên bản đang cài".
- Chỉ dùng tập API tối thiểu đã có trong `references/api-reference.md` của bộ skill và đã thấy trong code người dùng gửi.
- Mọi đoạn code dùng API chưa xác minh được phải được đánh dấu trong báo cáo cuối là chưa kiểm chứng, kèm hướng dẫn người dùng cách tự kiểm tra (mở file của dependency tương ứng, tìm tên hàm).

## Cảnh báo thực hành

- Nhiều bài viết/video hướng dẫn trên mạng mô tả API của bản cũ hoặc fork riêng — không lấy làm bằng chứng.
- Tên resource giống nhau không có nghĩa cùng API: `qb-target` và `ox_target` khác hệ; `qb-inventory` và `ox_inventory` khác model slot/metadata.
- Khi docs và source đang cài mâu thuẫn, tin source đang cài và ghi nhận mâu thuẫn trong báo cáo.

## Tham chiếu nội bộ

- [api-reference.md](api-reference.md) — bảng tra nhanh API đúng framework
- [compatibility-matrix.md](compatibility-matrix.md) — mức tương thích ox_lib/ox_inventory/target/voice...
- [framework-detection](../migration/framework-detection/SKILL.md) — nhận diện framework trước khi tra docs
