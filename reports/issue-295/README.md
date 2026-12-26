# Kiểm chứng chuỗi nhiệm vụ Võ Đang — #295

## Vấn đề

Phần triển khai nhiệm vụ và F12 đã merge ở PR #139. Issue còn điều kiện đi hết chuỗi trực tiếp trong client. Đã kiểm thử tự động toàn chuỗi và tiếp tục chơi thực trong client tới khi trả xong nhiệm vụ cấp 30. Các chặng 40–90 và ký danh chưa được xác minh trong client; không coi kiểm thử tự động là bằng chứng đã đi hết chuỗi trong game. Report dựa trên main `20de83a`, không thêm lại code đã có.

## Môi trường và thao tác chuẩn bị

- macOS arm64, client/server native build từ main `20de83a`, cửa sổ 1024×768 (ảnh Retina 2048×1600).
- Cụm QA riêng: Bishop 25622, GameServer 26666, RoleDB tách biệt; container người chơi hiện có không bị thay đổi.
- Ở lượt đầu, nhân vật QA hệ Thổ, nam, tạo mới qua client và nhập môn qua tiếp dẫn; Admin chuẩn bị cấp 60, sau đó người chơi nâng lên 80. Ở lượt review, nhân vật đã lên cấp 100 và có thêm kỹ năng qua Admin, kể cả 365/368 cấp 20. Snapshot ban đầu có task 5 = 5140, chưa có task 129; đây là mốc cũ, không chứng minh thưởng nhiệm vụ 90. Snapshot mới nhất sau trả nhiệm vụ 30 có task 5 = 10240. Xem [bằng chứng chơi thực và giới hạn kiểm tra thưởng](gameplay.md).
- Agent thao tác phần nhiệm vụ 20; sau đó người dùng điều khiển, agent chỉ quan sát, chụp F12 và đọc tiến độ lưu. Đã xác nhận giao áo cấp 20, thu thập đủ Họa Mi thảo và trả nhiệm vụ cấp 30.
- Không sửa task 5/17/31/129 bằng công cụ; tiến độ ghi trong report phải đến từ hội thoại, quái và vật thể trong game.

## Thay đổi

Thêm report, danh sách nguồn, kết quả test và ảnh kiểm chứng. Sau review, sửa riêng test Rust để thiếu script bắt buộc trong `data/server` phải lỗi; không đổi logic gameplay, Lua game hoặc dữ liệu runtime.

## Điều kiện hoàn thành của issue

- [x] **Test đi hết chuỗi bằng script thật, từ nhập môn đến thưởng 90.** Test `sect_quests_run_from_the_entry_to_the_level_90_reward` đạt trên dữ liệu thực; kiểm tra đủ 47 script để loại trường hợp thiếu data và thoát sớm. Xem [test](tests.md).
- [x] **Mọi mục tiêu của F12 có tọa độ, và mọi NPC, quái, vật thể của chuỗi có mặt trên map.** Ba test F12 và `quest_maps_place_each_target_and_connect_both_ways` đạt trên dữ liệu thực.
- **Chạy script đồng bộ lần hai không đổi gì:** issue đã được đánh dấu đạt từ #139. Phiên này chưa chạy lại công cụ đồng bộ với hai bộ nguồn gốc; không ghi nhận thêm một lần đạt và không ghi đè dữ liệu đang dùng.
- [ ] **Đã đi hết chuỗi nhiệm vụ trong game.** Đã ghi nhận nhập môn, cấp 10 và tiến độ/hội thoại/F12 hoàn thành cấp 20, 30. Các chặng còn lại, bao gồm thưởng 90, chưa có đủ bằng chứng chơi thực.

## Test case trong game

Mỗi chặng cần quan sát F12 trước/sau và kết quả hội thoại/thưởng. Cấp độ chuẩn bị bằng Admin chỉ giúp đáp ứng điều kiện QA, không chứng minh chơi từ cấp 1 hoặc xác minh lại mọi ngưỡng cấp.

| Chặng | Thao tác | Kết quả cần thấy | Bằng chứng hiện tại |
|---|---|---|---|
| Nhập môn | Nhân vật Thổ đủ cấp, chưa có phái; nói với Võ Đang Đạo Nhân → Gia nhập Võ Đang | Phái Võ Đang; task 5 = 2560; chỉ mở 153, 155 | Đã thấy hội thoại, thông báo gia nhập và F12 cấp 10 |
| Ký danh | Chưa ở Võ Đang: Thanh Phong → đáy giếng 82 → lấy thùng nước → trả | Byte thấp task 31 = 127, tăng danh vọng | Chưa xác minh trong client |
| Cấp 10 | Đạo Nhất Chân Nhân → Diệp Tiếp Mỹ → trả lời 3 câu hỏi → nhận thưởng | task 5 = 5120; thêm 152, 151 | RoleDB QA lưu đúng task 5120 và bốn kỹ năng đã mở |
| Cấp 20 | Diêu Thạch Môn ở Phụ Mẫu điện → Hỏa Lang động 83 → Tạp hóa Tương Dương → sói → giao áo | Thêm 159; task 5 = 7680 | Đã giao áo: task 7680, vật phẩm 66/67/68 = 0; kỹ năng 159 đã có trong nhân vật chuẩn bị nên chưa chứng minh cấp mới |
| Cấp 30 | Từ Đại Nhạc → 5 Họa Mi thảo, timer 2 còn hạn → trả | Thêm 164, 158; task 5 = 10240; dừng timer | Đã trả: task 10240, item 133 = 0, timer dừng; chat thông báo thưởng, F12 mở chặng 40. 164/158 đã có cấp 0 trước đó, chưa chứng minh cấp mới |
| Cấp 40 | Chu Vân Tuyền → 5 Bạch Ngọc Hổ → Nhuận Nương → thư hồi âm → chưởng môn | Thêm 160; task 5 = 12800 | Chưa xác minh trong client |
| Cấp 50 | NPC Long Hổ điện → thổ phỉ map 42 → Đặng gia tẩu → trả | 1 vạn lượng nhiệm vụ được giao; thêm 157; task 5 = 15360 | Chưa xác minh trong client |
| Xuất sư | Chưởng môn → ba Bảo rương và ba việc riêng → giao ba chân kinh | Task 17 theo từng byte; task 5 = 17920, không còn phái, phe 4 | Chưa xác minh trong client |
| Trùng phản | Đủ cấp 60 và 5 vạn lượng → chưởng môn → nhận trở lại | Trừ 5 vạn; task 5 = 20480; thêm 165, 166, 267 | Chưa xác minh trong client |
| Cấp 90 | Rời phái, ký danh, danh vọng cấp 5, đủ cấp 90 → Lý Thiên Mục/Chu Vân Tuyền → cửa Thiên Tâm động → Lôi Quyết → trả | Task 129 = 255; 365 và 368 cấp 1; không có 716/1078/1079 | Chưa xác minh trong client |

Tên NPC và tọa độ cụ thể theo F12 của runtime; bảng này không thay thế F12 hoặc tự suy ra mục tiêu.

## Kiểm tra tự động

- [x] Build `client`, `gameserver`, `bishop`, `goddess`: đạt.
- [x] `cargo test -p gameserver wudang_ --locked -- --nocapture`: **13 đạt, 0 lỗi, 0 bỏ qua** sau sửa guard. Bằng chứng ở [tests.md](tests.md), gồm bảng scenario và đầu ra F12; [review.md](review.md) ghi phép thử thiếu/không có dữ liệu.
- [ ] `cargo test --workspace --locked --no-fail-fast` đạt: **818 đạt / 9 lỗi / 0 bỏ qua**, exit 101. Lượt review sau sửa test vẫn có đúng 9 lỗi và nội dung lỗi giống lượt trước trên cây code trùng main `20de83a`; không có lỗi Võ Đang. Ô bộ đầy đủ vẫn chưa tick.

Các test lỗi ngoài nhóm Võ Đang:

- `jail_tests::bail_out_early_and_visit_then_leave`
- `listen::tests::scenario::cuiyan::scenario_pve_pvp_cuiyan_skills_131`
- `lua_vm::tests::six_sects::six_sects_gaibang_lua_stops_at_90`
- `lua_vm::tests::six_sects::six_sects_kunlun_lua_keeps_630_and_stops_at_90`
- `lua_vm::tests::six_sects::six_sects_shaolin_lua_stops_at_90`
- `lua_vm::tests::six_sects::six_sects_tangmen_lua_stops_at_90`
- `lua_vm::tests::six_sects::six_sects_tianwang_lua_stops_at_90`
- `lua_vm::tests::six_sects::six_sects_wudu_lua_stops_at_90`
- `player::tests::cuiyan_9x_req_level_is_80`

## Review và test bổ sung

Đã sửa test Võ Đang báo đạt khi thiếu script. Bản cũ trên fixture `data/server` rỗng: 6 đạt / 0 lỗi trong 0 giây. Bản đã sửa: 0 đạt / 6 lỗi đúng kỳ vọng; bỏ hẳn cây server: 6 bỏ qua đúng cfg CI. Xem [bằng chứng và cách tái lập](review.md).

## Bằng chứng chơi thực mới

Đã lưu ảnh F12, thông báo trả nhiệm vụ và snapshot không có thông tin tài khoản tại [gameplay.md](gameplay.md).

![Trả nhiệm vụ cấp 30 và F12 mở cấp 40](gameplay/30-complete-f12.png)

## Ảnh kiểm chứng

Nhập môn và F12 mở mục tiêu nhiệm vụ cấp 10:

![Nhập môn và F12](01-entry-f12.png)

## Ảnh hưởng và phần chưa làm

Không đổi trạng thái issue, không tick hoàn thành trong game, chưa đóng #295. PR dùng `Refs #295` cho tới khi đủ bằng chứng thưởng 90. Kiểm tra lại tính lặp của script đồng bộ cần nguồn SHXT và server gốc; không dùng cây runtime đã sửa làm giả nguồn gốc. Không triển khai kỹ năng hoặc hệ thống ngoài phạm vi SHXT.

Danh sách chính xác và hash các file đã dùng nằm trong [nguồn kiểm thử](sources.md). Các bản script server được dùng vì client thiếu các script NPC/quái/obj/trap tương ứng; không nhập thêm server dump và không sửa logic nhiệm vụ.
