---
status: open
type: task
priority: 2
parent: bdwa
deps: [pf5d]
owner:
---

# [Đường Môn] Nhập môn và nhiệm vụ 10/20

## Bối cảnh

Tiếp dẫn gọi add_tm(GetLevel()), có thể cấp vượt tiến trình khi nhân vật nhập môn cấp cao. Client `data/client/script/global/skills_table.lua` cấp 45 ở ngưỡng10, 43/347 ở20, 303 ở30. Camp của Đường Môn là3 theo script, không dùng camp 1 của các phái khác.

Nguồn dưới script/: `global/各派接引弟子/唐门接引弟子.lua`; `西南北区/唐门/武功房/npc/tmnpc05/tmnpc05.lua`, `议事大厅/npc/tmnpc06/tmnpc06.lua` và `会客大厅/npc/tmnpc07/tmnpc07.lua` tương đối từ 唐门. Task chính là2, cần đối chiếu producer theo manifest nền.

Thuộc epic `bdwa`. Giữ nhiệm vụ trong Lua VM; không viết nhánh Rust theo ID/tên NPC để thay script. Nếu cần sửa core, xác minh trực tiếp `re/dump/jx_linux_y` qua REA/Ghidra 12.2 và ghi RE.md trước khi đổi hành vi. Ưu tiên client SHXT; dùng file server khi client thiếu phải báo người dùng chính xác file/lý do trước khi đọc. Không commit runtime data, dùng công cụ đồng bộ tái lập và giữ phái khác. Thiếu nguồn hoặc script gốc gây kẹt phải ghi rõ; hỏi trước khi đổi luật.

## Việc cần làm

1. Đối chiếu hệ Mộc/camp 0/cấp>=10, task 2/10, giáo dục Uworld1000, last faction/SetRevPos và các chốt thực tế. Nhập môn chỉ thêm 45 còn thiếu ở cấp 10/60/90, giữ kỹ năng hợp lệ đã có cùng cấp/EXP, không dùng cấp làm quyền bỏ nhiệm vụ.
2. Nhiệm vụ10 nhận 10*256+20, kết thúc ở tmnpc05 khi+80 và có item 36, trả20*256/thêm 43/347. Truy đủ producer/obj/trap, không gán task để bỏ qua. Nhiệm vụ20 nhận 20*256+20 ở tmnpc06, qua các bước +60/+70 và item 41, nhưng tmnpc07 mới trả30*256/thêm 303; đừng mặc định trả tại NPC giao.
3. Đồng bộ/việt hóa Lua bằng công cụ chung, loại hook/menu120/150 khỏi đường hỗ trợ. Giữ nhánh task 51 trong tmnpc05/06/07, nhánh xuất sư/trở về/90 chưa triển khai bằng diff/smoke-load, không bắt task này chờ end-to-end các đoạn sau.
4. F12 trong bins/gameserver/src/quest_guide.rs phải theo bước/item còn thiếu, đúng NPC/map/tầng/tọa độ từ index vùng; test sai cấp/hệ/camp/tiến độ, item mất/lấy lại theo gốc và nộp lặp không thêm thưởng. Không sửa hệ đạn hoặc skill damage.

## Hoàn thành khi

- [ ] Nhập môn cấp 10/60/90 chỉ thêm 45 còn thiếu và camp 3 đúng gốc, giữ kỹ năng cũ; chốt điều kiện được test.
- [ ] Hai nhiệm vụ chạy Lua/producer từ nhận tới trả, task/item/skill đúng; nhiệm vụ20 trả đúng tmnpc07, không SetTask thủ công.
- [ ] F12 đúng từng bước, mất item/nộp lại được kiểm tra; không cấp 710/1069 hoặc menu120/150.
- [ ] Test Lua/guide và `cargo test -p gameserver` đạt; nhánh ngoài phạm vi được bảo toàn.

## Ngoài phạm vi

Triển khai task 51, cấp 30 trở lên, đổi phái và công thức kỹ năng.
