---
status: open
type: task
priority: 2
parent: bdwa
deps: [pf5d, dr0m]
owner:
---

# [Đường Môn] Nhiệm vụ 30/40 và biến tạm chiến đấu

## Bối cảnh

Nguồn dưới script/西南北区/: `唐门/祭祖厅/npc/tmnpc08/tmnpc08.lua`, `唐门/火器房/npc/tmnpc09/tmnpc09.lua`, `唐门/医药房/npc/tmnpc10/tmnpc10.lua`, `青城山/青城山/npc/tmnpc11/tmnpc11.lua` và producer địch/obj trong manifest nền.

Nhiệm vụ30 nhận ở tmnpc08, nhưng tmnpc09 trả thưởng khi task 2=30*256+50..60 và có42; về 40*256/thêm 47/50/54/343. Nhiệm vụ40 có TaskTemp(4)==31 ở tmnpc11 và cần đủ năm item 43..47 trước khi về tmnpc10 nhận 345.

Thuộc epic `bdwa`. Giữ nhiệm vụ trong Lua VM; không viết nhánh Rust theo ID/tên NPC để thay script. Nếu cần sửa core, xác minh trực tiếp `re/dump/jx_linux_y` qua REA/Ghidra 12.2 và ghi RE.md trước khi đổi hành vi. Ưu tiên client SHXT; dùng file server khi client thiếu phải báo người dùng chính xác file/lý do trước khi đọc. Không commit runtime data, dùng công cụ đồng bộ tái lập và giữ phái khác. Thiếu nguồn hoặc script gốc gây kẹt phải ghi rõ; hỏi trước khi đổi luật.

## Việc cần làm

1. Truy đủ chuỗi cấp 30: producer item 42, các bước+20/+50/+60, map/obj/địch và nộp tmnpc09. Thưởng qua add_tm(40), không tự thêm ở tmnpc08 vì đó là NPC nhận. Giữ nhánh 90/Skill150Dialog cùng filetmnpc08 khi patch, không để menu đời sau tiếp cận.
2. Nhiệm vụ40: đi các mốc40*256+20/+40/+60/+80 qua NPC/kill/loot. Truy năm đối tượng đặt TaskTemp(4) và xác minh ý nghĩa giá trị31 trước khi dùng, không suy thành31 lần kill hoặc gán biến tạm. Nộp đủ 43..47 theo gốc rồi trả50*256/thêm 345.
3. Test TaskTemp(4) đúng phạm vi nhân vật, hai người xen kẽ, lặp kill/loot, thiếu một loại item và reset/relogin theo gốc. Không thay drop/rate hoặc luật của NPC bằng Rust. Nếu gốc gây kẹt thật, ghi và hỏi trước khi đổi.
4. F12 đúng NPC trả khác NPC nhận, map/tầng, item/đối tượng còn thiếu; không lộ dữ liệu trả lời hoặc tự hoàn tất. Giữ task 124 Võ Đang trong tmnpc10 và task 123 trong tmnpc08 bằng diff/smoke-load; end-to-end123 thuộc task 90, không tạo dependency kiểm thử ngược.

## Hoàn thành khi

- [ ] Cấp30 chạy producer/item 42, đúng NPC trả và task 40*256/thưởng 47/50/54/343.
- [ ] Cấp40 giải thích/kiểm tra TaskTemp(4)=31, đủ 43..47 và các bước tới 50*256/thưởng 345; test hai người/lặp/thiếu item đạt.
- [ ] F12 đúng từng bước; nhánh 123/124 được bảo toàn, không chờ đoạn90 để hoàn tất task này.
- [ ] Test Lua/guide và `cargo test -p gameserver` đạt.

## Ngoài phạm vi

Triển khai nhiệm vụ90/task 124, công thức skill/bẫy và hệ đạn.
