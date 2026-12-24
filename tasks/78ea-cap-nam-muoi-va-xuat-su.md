---
status: open
type: task
priority: 2
parent: bdwa
deps: [pf5d, mpen]
owner:
---

# [Đường Môn] Cấp50, xuất sư và trở về

## Bối cảnh

Nguồn dưới script/: `西南北区/唐门/暗器房/npc/tmnpc12/tmnpc12.lua`, `议事大厅/npc/tmnpc06/tmnpc06.lua`, `会客大厅/npc/tmnpc07/tmnpc07.lua` tương đối từ 唐门; `西南北区/江津村/职能npc/tmnpc13/tmnpc13.lua`, `tmnpc14/tmnpc14.lua` cùng thư mục职能npc và producer trong manifest.

Cấp50 dùng item 48 và các bước+20/+40/+60/+80. Xuất sư cấp>=50 dùng item 49 tại60*256+60; chọn sai có các nhánh+70/+80/+90 với phí thử lại20.000/40.000. Trở về cấp>=60 cần50.000 lượng, về 80*256/faction tangmen/camp 3; khác với phí thử lại xuất sư.

Thuộc epic `bdwa`. Giữ nhiệm vụ trong Lua VM; không viết nhánh Rust theo ID/tên NPC để thay script. Nếu cần sửa core, xác minh trực tiếp `re/dump/jx_linux_y` qua REA/Ghidra 12.2 và ghi RE.md trước khi đổi hành vi. Ưu tiên client SHXT; dùng file server khi client thiếu phải báo người dùng chính xác file/lý do trước khi đọc. Không commit runtime data, dùng công cụ đồng bộ tái lập và giữ phái khác. Thiếu nguồn hoặc script gốc gây kẹt phải ghi rõ; hỏi trước khi đổi luật.

## Việc cần làm

1. Truy luồng cấp 50 qua Nghị Sự Sảnh/Giang Tân, item 48 và các callback đã tham chiếu trước khi trả tmnpc12 về 60*256/thêm 349. Giữ nhánh 123 tại tmnpc13 và task 51 ở tmnpc06/07, không đổi ưu tiên điều kiện nếu chưa có chứng cứ.
2. Xuất sư: đối chiếu Trúc Tơ Động, lựa chọn item 49/nhánh sai và các producer chuyển+60/+70/+80/+90. Lấy/nộp đúng mới về 70*256/faction rỗng/camp 4. Test trả phí20.000/40.000 ở đúng nhánh, thiếu tiền, thử lại nhiều lần và không trừ lặp qua dialog cũ; không biến hai khoản này thành phí xuất sư bắt buộc.
3. Trở về: giữ các chốt task 10/cấp/camp và bước70*256+10/+20, chỉ trừ50.000 khi hợp lệ, về 80*256/camp 3 và add_tm(70) cho48/58/249/341. Đối chiếu riêng check_skill cấp 253: client SHXT skills.txt có253/ReqLevel60/SkillStyle3, nhưng không trong add_tm(70); không tự bỏ nhánh vì bảng tóm tắt thiếu, không tự thêm vào add_tm hoặc sửa giá trị bị động ngoài nhiệm vụ.
4. Dùng patch Lua/công cụ chung, giữ kỹ năng đã học cùng cấp/EXP, không nhận phần đổi phái/đái nghệ đầu sư và không mở menu120/150. F12 đúng bước, vật phẩm, cấp/tiền và vị trí kể cả sau xuất sư.
5. Test thiếu/đủ item 48/49, các lựa chọn thành công/thất bại, phí riêng biệt, save/reload và nộp lại. Bảo toàn nhánh 90/task 51 bằng diff/smoke-load; hành trình kết hợp90 phải giữ điều kiện ngoài phái, không ép trở về trước rồi bỏ chốt faction.

## Hoàn thành khi

- [ ] Cấp50 đi Lua/producer đúng bước, item 48 và thưởng 349; không gán task giữa luồng.
- [ ] Xuất sư thành công và nhánh sai/thử lại20.000/40.000 được kiểm tra, không ép trả phí ở luồng đúng.
- [ ] Trở về 50.000 chỉ trừ một lần, task/camp/skill đúng; nhánh 253 được đối chiếu riêng và giữ trong phạm vi nhiệm vụ, không thay cân bằng.
- [ ] F12/save-reload/nộp lại và `cargo test -p gameserver` đạt; ghi rõ phần thử game.

## Ngoài phạm vi

Task51/123 đầy đủ, đổi phái, công thức/balance skill 253 và hệ hậu SHXT.
