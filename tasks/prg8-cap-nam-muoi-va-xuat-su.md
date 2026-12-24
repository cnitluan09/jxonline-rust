---
status: open
type: task
priority: 2
parent: hrw7
deps: [mv2x, lteo]
owner:
---

# [Thiếu Lâm] Cấp 50, xuất sư và trở về

## Bối cảnh

Nguồn dưới script/: `中原北区/少林派/藏经阁/npc/路人_玄慈.lua`, `中原北区/少林派/少林派/npc/路人_澄心.lua`, `中原北区/少林派/罗汉堂/npc/路人_玄难.lua`, `中原北区/少林派/方丈禅室/npc/路人_方丈玄因.lua`. Task 7 qua 50*256+10/+20/+30, nộp item 28 về 60*256; Trừng Tâm có nhánh dùng item 123.

Xuất sư nhận từ 60*256 khi cấp >=50, trả bốn món 217/215/216/214 rồi về 70*256/faction rỗng/camp4. Trở về cần cấp60, 50.000 lượng, các chốt task 3 và bước 70*256+10/+20; không nhầm nhãn tier60 thành điều kiện xuất sư cấp60.

Thuộc epic `hrw7`. Giữ logic nhiệm vụ trong Lua VM, không chuyển thành nhánh Rust theo tên NPC. Core cần sửa phải xác minh trực tiếp `re/dump/jx_linux_y` bằng REA/Ghidra 12.2 trước, ghi hàm/địa chỉ và kết luận vào RE.md. Ưu tiên nguồn client SHXT 2006; nếu dùng file server vì client thiếu, báo người dùng chính xác file/lý do trước khi đọc. Không commit runtime data; dùng công cụ đồng bộ chạy lại được, giữ phái khác. Thiếu nguồn hoặc gốc gây kẹt phải ghi rõ; hỏi trước khi đổi luật gốc.

## Việc cần làm

1. Truy producer item 123/28 và NPC/trap/obj của nhiệm vụ 50, không gán task để thay sự kiện. Xác minh các mốc +10/+20/+30 trong script, trả đúng 60*256 và add_sl(60) cho 11/19/271.
2. Xuất sư: lấy đủ bốn chứng vật qua callback gốc; thiếu một món không được trả. Đúng điều kiện mới chuyển 70*256, faction rỗng/camp4 và phần thưởng gốc. Giữ các nhánh 90 cùng file Huyền Nan, kiểm tra bảo toàn bằng diff/smoke-load thay vì chờ end-to-end 90.
3. Trở về: đi đủ bước theo phương trượng, chỉ Pay(50000) một lần khi hoàn tất, về 80*256/faction shaolin/camp1 và add_sl(70) cho 21/273. Không nhận lại phần chuyển phái hoặc đái nghệ đầu sư. Bản vá giữ skill đã học cùng cấp/EXP và loại hook/menu đời sau.
4. F12 đúng NPC/item còn thiếu, điều kiện cấp/tiền và trạng thái ngoài phái. Test không đủ cấp/tiền/item, nộp lại, mất đồ/lấy lại theo gốc và save/reload; không để hồi quy nhánh 90 ngăn task này hoàn tất trước task 90.
5. Dùng công cụ đồng bộ chung; kiểm tra hành trình xuất sư/trở về riêng. Thứ tự kết hợp với ký danh/90 thuộc task tích hợp: có thể cần làm 90 trước khi trở về vì chốt faction, không xóa chốt để ép luồng đi qua.

## Hoàn thành khi

- [ ] Chuỗi 50 qua Lua/producer item đúng mốc và thưởng 11/19/271, không đặt task giữa luồng.
- [ ] Xuất sư ở cấp50 với đủ bốn món; thiếu/sai item không trả; faction/camp đúng gốc.
- [ ] Trở về với 50.000 lượng chỉ trừ một lần, task/camp/skill 21/273 đúng, giữ kỹ năng cũ.
- [ ] F12, save/reload, Lua và `cargo test -p gameserver` đạt; nhánh 90 được bảo toàn.

## Ngoài phạm vi

Triển khai ký danh/90, đổi phái, skill 120/150 và giá trị chiến đấu.
