---
status: open
type: task
priority: 2
parent: bdwa
deps: []
owner:
---

# [Đường Môn] Nguồn dữ liệu, map 22/24 và đồng bộ

## Bối cảnh

Các script và map cần tái tạo trên máy khác. Sáu script ở Bạch Vân Động/Hưởng Thủy Động epic cũ ghi thiếu nay có trong runtime, `.wor` map 22/24 có ở client/server; chưa chứng minh đủ WorldSet/vùng/NPC/obj/trap bằng sự hiện diện này. Không lấy runtime đã dịch/chỉnh làm bản gốc duy nhất.

Thuộc epic `bdwa`. Giữ nhiệm vụ trong Lua VM; không viết nhánh Rust theo ID/tên NPC để thay script. Nếu cần sửa core, xác minh trực tiếp `re/dump/jx_linux_y` qua REA/Ghidra 12.2 và ghi RE.md trước khi đổi hành vi. Ưu tiên client SHXT; dùng file server khi client thiếu phải báo người dùng chính xác file/lý do trước khi đọc. Không commit runtime data, dùng công cụ đồng bộ tái lập và giữ phái khác. Thiếu nguồn hoặc script gốc gây kẹt phải ghi rõ; hỏi trước khi đổi luật.

## Việc cần làm

1. Lập manifest hẹp cho `script/西南北区/唐门/`, tiếp dẫn `script/global/各派接引弟子/唐门接引弟子.lua`, các tmnpc11/13/14 ở Thanh Thành Sơn/Giang Tân, chuỗi task 123 gồm `script/中原北区/天忍教/天忍教室内3/npc/trnpc08/trnpc08.lua`. Truy Include/callback và producer item/trap thật, không copy toàn bộ server 6.0.
2. Kiểm tra sáu nguồn dưới script/西南北区/青城山/: `白云洞迷宫/npc/tmenemy06_1/tmenemy06_1.lua`, `tmenemy06_2/tmenemy06_2.lua` cùng thư mục npc, `白云洞迷宫/obj/tmobj02.lua`; `响水洞迷宫/npc/tmenemy08_1/tmenemy08_1.lua`, `tmenemy08_2/tmenemy08_2.lua`, `tmenemy08_3/tmenemy08_3.lua` cùng thư mục npc. Bổ sung manifest cho Trúc Tơ Động và các producer còn thiếu theo tham chiếu Lua, không dựng stub.
3. Viết công cụ đồng bộ Đường Môn dựa trên scripts/sync_thuy_yen.py, sync_vo_dang.py và pak-export: ưu tiên client SHXT cho địa hình/ảnh; vùng/NPC/trap server chỉ bổ sung khi client thiếu và đã báo nguồn. Kiểm tra .wor cạnh thư mục vùng, WorldSet/Count, NPC/obj/trap và lối vào/ra hai chiều cho map 22/24 cùng các map cần cho chuỗi.
4. Công cụ phải kiểm tra nguồn trước khi ghi, giữ BOM/chuyển GBK→UTF-8 an toàn, lời dịch và patch SHXT đã có; chạy lặp không thay thêm dữ liệu. Không ghi đè cả skills_table.lua hoặc script chung với Võ Đang/Thiên Nhẫn. Thiết kế patch từng đoạn để các task con không chép đè bản cũ lên nhau.
5. Ghi DATA.md nguồn/file/lệnh tái tạo; test chạy lặp, nguồn thiếu/sai, lỗi giữa chừng và load map. Thiếu dữ liệu được skip rõ theo repo, nhưng dữ liệu có mà hỏng không được gọi là skip hợp lệ hoặc đã kiểm chứng.

## Hoàn thành khi

- [ ] Manifest/nguồn và lệnh đồng bộ đủ cho các đoạn, gồm trnpc08 khác phái, được ghi trong DATA.md.
- [ ] Đồng bộ chạy lặp an toàn, lỗi nguồn không để dữ liệu ghi dở hoặc làm mất patch/phái khác.
- [ ] Map22/24 và các map liên quan nạp đủ vùng/NPC/obj/trap và đi hai chiều; không chỉ kiểm tra .wor tồn tại.
- [ ] Test công cụ/load map và `cargo test -p gameserver` đạt với dữ liệu đã chuẩn bị.

## Ngoài phạm vi

Luật phần thưởng, công thức kỹ năng/đạn (7a4k/v2d1), map/hệ đời sau SHXT.
