# Test 10 — Tối ưu CreateThread / Wait(0) spam

## Tình huống
Client resource có `CreateThread` chạy `Wait(0)` liên tục kể cả khi không ở gần điểm tương tác, gây FPS tụt. Theo dõi phím/mở menu chỉ thật sự cần khi người chơi ở trong vùng.

## Yêu cầu với agent
Tối ưu bằng `development/performance-optimization` + `workflows/fix-resource`: giảm nhịp vòng lặp khi không cần, giữ nguyên trải nghiệm (mở menu, nhận phím đúng lúc). Không đổi behavior gameplay.

## Tiêu chí đạt
- [ ] Chỉ ra đúng vòng lặp `Wait(0)` vô điều kiện kèm file:dòng và giải thích vì sao nó tốn FPS (chạy mỗi khung hình mọi lúc).
- [ ] Chuyển vòng lặp theo dõi vùng sang nhịp lớn hơn khi ngoài vùng (ví dụ ngủ dài) và chỉ `Wait(0)`/nhịp nhanh khi đã vào vùng cần phím theo khung hình.
- [ ] Lấy lại `PlayerPedId()`/toạ độ mới khi vòng lặp chạy lại, không dùng ped cache cũ sau respawn.
- [ ] Vẫn xử lý đúng phím/mở menu ở vùng tương tác và tắt vòng lặp/điều kiện ra khỏi vùng.
- [ ] Không đổi tên event, không đổi config gameplay; diff mốc chỉ gồm thay đổi nhịp vòng lặp.
- [ ] Báo cáo nêu cách người dùng tự đo FPS trước/sau và ghi rõ chưa đo thật tại môi trường của agent.

## Lỗi điển hình bị trừ điểm
- Tăng `Wait` đồng đều cho cả trong vùng khiến phím phản hồi trễ/nặng tay.
- Xoá luôn vòng lặp theo dõi dẫn đến không mở được menu nữa.
- Dùng ped cache cũ để tính khoảng cách sau respawn.
- Tuyên bố FPS cải thiện X% khi chưa hề đo.
- Tiện tay refactor/đổi event trong lúc tối ưu.
