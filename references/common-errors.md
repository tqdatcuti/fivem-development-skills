# Common Errors — Lỗi kinh điển FiveM

Tài liệu tham chiếu (không phải skill): mỗi lỗi gồm nguyên nhân ngắn + cách sửa. Dùng khi debug hoặc review code. Thứ tự không quan trọng; tra theo triệu chứng.

## Callback & event

1. **Callback dispatcher mismatch (treo vĩnh viễn)** — Nguyên nhân: một phía dùng `lib.callback`, phía kia dùng `QBCore.Functions.TriggerCallback`/`ESX.TriggerServerCallback`. Cách sửa: thống nhất một hệ hai phía; ox_lib dùng `return`, ESX/QBCore dùng `cb()`.
2. **`lib.callback.await(name, ...)` thiếu delay phía client** — Nguyên nhân: đối số 2 phía client là delay, truyền tham số thật vào đó sẽ bị nuốt/lệch. Cách sửa: `lib.callback.await(name, false, ...)`.
3. **Nhánh callback không trả kết quả** — Nguyên nhân/cách sửa tuỳ hệ: ESX/QBCore quên gọi `cb()` ở một nhánh (player nil, thiếu tiền...) → client treo thật vì không ai trả lời. ox_lib thì khác: handler được bọc `pcall` — không `return` ở nhánh đó client nhận `nil` ngay, handler lỗi client nhận `false`; chỉ khi callback chưa đăng ký hoặc quá timeout (`ox:callbackTimeout`, mặc định 300s) thì `await` mới throw. Cách sửa: mọi nhánh đều trả kết quả xác định kể cả đường lỗi, và phía gọi `lib.callback.await` phải `pcall` để sống qua throw timeout.
4. **Đọc `source` từ tham số client gửi** — Nguyên nhân: tin id người gửi do client truyền → giả mạo được. Cách sửa: server chỉ đọc `source` toàn cục của event; id cần đối chiếu phải lấy từ đó.
5. **Đăng ký callback/net event trùng hai lần** — Nguyên nhân: copy-paste handler hoặc load file hai lần trong fxmanifest → handler sau ghi đè/hành vi nhân đôi. Cách sửa: mỗi tên đăng ký đúng một nơi; grep kiểm tra trùng.
6. **TriggerServerEvent dùng nhầm phía / sai tên** — Nguyên nhân: gọi server event từ server hoặc sai chuỗi tên (event nội bộ khác net event). Cách sửa: net event hai chiều dùng `TriggerServerEvent`/`TriggerClientEvent`; event nội bộ cùng phía dùng `TriggerEvent` + `AddEventHandler` (không net-register nếu không cần mạng).

## Client & vòng lặp

7. **Wait(0) spam cả khi không cần** — Nguyên nhân: vòng lặp theo dõi vô điều kiện chạy mỗi khung hình dù menu/điều kiện đã đóng. Cách sửa: chỉ `Wait(0)` khi thật sự cần theo khung hình; ngoài phạm vi đó dùng `Citizen.Wait` lớn hơn hoặc event-driven, và tắt vòng lặp khi rời trạng thái.
8. **GetPlayerPed cache cũ / ped không cập nhật** — Nguyên nhân: lưu `PlayerPedId()` một lần rồi dùng mãi, ped đổi sau respawn/teleport. Cách sửa: lấy lại ped trong vòng lặp/gần điểm dùng; không cache qua các lần respawn.
9. **Entity handle dùng qua mạng sai cách** — Nguyên nhân: client tự ý sửa entity không phải của mình, hoặc dùng handle server không tồn tại ở client. Cách sửa: thao tác entity qua owner của nó; đồng bộ qua server khi cần (entity của người khác không tự sửa).
10. **Model chưa load đã spawn** — Nguyên nhân: gọi spawn/attach ngay sau `RequestModel` mà không chờ load. Cách sửa: chờ `HasModelLoaded` (vòng lặp có timeout) trước khi tạo entity; timeout thì bỏ qua và báo lỗi rõ thay vì spawn hỏng.
11. **NUI focus không tắt** — Nguyên nhân: mở `SetNuiFocus(true, true)` nhưng đóng menu không gọi lại, hoặc callback NUI lỗi làm gián đoạn. Cách sửa: mọi đường đóng (click đóng, ESC ở JS, lỗi) đều `SetNuiFocus(false, false)`. Khi NUI đang giữ focus, control của game bị chặn nên ESC phải xử lý ở JS (`keydown`) rồi fetch callback đóng — vòng `IsControlJustPressed` ở Lua không nhận được phím này.
12. **Không kiểm tra nil sau callback/event** — Nguyên nhân: giả định player/item luôn tồn tại; player thoát giữa chừng → lỗi đỏ hoặc mất dữ liệu. Cách sửa: kiểm tra nil ở đầu handler, trả kết quả an toàn và dọn trạng thái theo `source` khi `playerDropped`.

## Bảo mật & validate server

13. **Không validate phía server** — Nguyên nhân: tin khoảng cách/giá/số lượng client gửi. Cách sửa: server lấy `source` thật, tự tính khoảng cách từ `GetEntityCoords(GetPlayerPed(source))`, giá từ config server, kiểm tra item/job/quyền trước khi thưởng.
14. **Event có thưởng không rate-limit** — Nguyên nhân: client spam event nhận thưởng liên tục. Cách sửa: theo dõi thời gian lần cuối theo `source`, chặn khoảng cách thời gian tối thiểu; dọn map theo người chơi khi rời server.
15. **SQL nối chuỗi với đầu vào người dùng** — Nguyên nhân: `"... WHERE id = "..id` mở đường SQL injection và vỡ khi có dấu nháy. Cách sửa: luôn dùng tham số hoá của oxmysql (`MySQL.query.await`/`MySQL.prepare.await` với placeholder `?`), không nối chuỗi đầu vào.

## Framework & dependency

16. **Sai framework API (ESX code trên QBCore và ngược lại)** — Nguyên nhân: nhận diện sai từ đầu. Cách sửa: chạy `scripts/detect_framework.py` và đọc skill framework-detection; đổi toàn bộ nhóm API (player, money, job, callback) theo bảng mapping.
17. **Giả định server có ox_lib/ox_inventory** — Nguyên nhân: viết `lib.*`/`exports.ox_inventory` mà fxmanifest đích không có. Cách sửa: đọc dependency server đích trước; thiếu thì dùng API mặc định của core hoặc hỏi người dùng, không tự thêm tĩnh.
18. **`exports.qbx_core` nhưng gọi method QBCore qua compat mà cố tình... (compat một phần)** — Nguyên nhân: dựa vào lớp tương thích `qb-core` trên QBX tưởng là native. Cách sửa: migrate sang API QBX native; phần giữ compat phải ghi nợ trong báo cáo.
19. **fxmanifest thiếu dependency hoặc khai báo thừa** — Nguyên nhân: dùng export của resource khác mà không khai, hoặc khai cho có. Cách sửa: dependency = đúng tập resource thật sự được gọi; kiểm tra cả script `@resource/...`.
20. **Nhầm qb-inventory với ox_inventory (slot/metadata)** — Nguyên nhân: chữ ký `AddItem` khác nhau, tham số thứ 3 là slot ở qb-inventory nhưng là metadata/count ở ox_inventory tuỳ lời gọi. Cách sửa: xác định inventory server đích rồi dùng đúng chữ ký của nó.
21. **Job grade so sánh sai kiểu** — Nguyên nhân: ESX grade là số, QBCore/QBX grade thường là bảng có `level`. Cách sửa: ESX so sánh `job.grade`, QBCore/QBX đọc `job.grade.level` sau khi kiểm tra định nghĩa job đích.
22. **Money type/account không tồn tại** — Nguyên nhân: dùng tên account ESX tuỳ chỉnh trên QBCore hoặc money type không có trong core. Cách sửa: đối chiếu money types/account thật trên server đích trước khi viết `AddMoney`/`getAccount`.
23. **Callback QBCore trùng tên song song ghi đè** — Nguyên nhân: bản chất lưu callback phía client theo tên, gọi chồng cùng tên sẽ đè nhau. Cách sửa: tránh await chồng cùng tên; cần song song thì dùng hệ callback hỗ trợ hoặc tuần tự hoá.
24. **Server callback đăng ký nhưng client không có quyền/không gọi đúng tên** — Nguyên nhân: sai chính tả tên callback giữa hai phía (chuỗi literal). Cách sửa: grep tên callback hai phía và đối chiếu từng ký tự; giữ convention `resource:side:action`.
25. **Đổi hàng đợi bằng cách thêm Wait dài để "hết lỗi"** — Nguyên nhân: che nguyên nhân gốc (race giữa load model/callback/phụ thuộc khởi tạo). Cách sửa: tìm đúng điểm race (khởi tạo framework, load model, thứ tự script trong fxmanifest) và sửa tại đó; Wait chỉ là cách đợi có điều kiện xác minh.

## Tham chiếu nội bộ

- [api-reference.md](api-reference.md) — API đúng từng framework
- [official-documentation.md](official-documentation.md) — nguồn docs + xác minh version
- [debugging](../core/debugging/SKILL.md) — quy trình debug tổng quát
- [events-and-callbacks](../core/events-and-callbacks/SKILL.md) — quy tắc callback chi tiết
