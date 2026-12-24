---
status: open
type: task
priority: 2
parent: hrw7
deps: [mv2x, prg8, yzzr]
owner:
---

# [Thiếu Lâm] Chuỗi task 122 và hai nhánh thưởng 90

## Bối cảnh

Nguồn dưới script/: `西北南区/华山/npc/路人_季笛风.lua`, `路人_常百里.lua`, `战斗_托尔汉.lua` cùng thư mục; `中原北区/少林派/达摩堂/npc/路人_玄悲.lua`, `中原北区/少林派/罗汉堂/npc/路人_玄难.lua`. Hai NPC Hoa Sơn đều có nhánh bắt đầu; nhận khi cấp>=90, byte 2 task 38=127, danh vọng cấp>=5 và faction không shaolin; callback còn kiểm tra camp/task 75.

Các mốc đã thấy ở NPC là 10/20/30/50/55/60/65/70 rồi255/245; producer chiến đấu của mốc60 chưa được đối chiếu trong PR lập kế hoạch. Item392 có các nhánh cấp/lấy lại/xóa. Không suy rằng nói chuyện ở một NPC duy nhất là xong toàn chuỗi.

Thuộc epic `hrw7`. Giữ logic nhiệm vụ trong Lua VM, không chuyển thành nhánh Rust theo tên NPC. Core cần sửa phải xác minh trực tiếp `re/dump/jx_linux_y` bằng REA/Ghidra 12.2 trước, ghi hàm/địa chỉ và kết luận vào RE.md. Ưu tiên nguồn client SHXT 2006; nếu dùng file server vì client thiếu, báo người dùng chính xác file/lý do trước khi đọc. Không commit runtime data; dùng công cụ đồng bộ chạy lại được, giữ phái khác. Thiếu nguồn hoặc gốc gây kẹt phải ghi rõ; hỏi trước khi đổi luật gốc.

## Việc cần làm

1. Truy đủ chuỗi Hoa Sơn→Huyền Bi→Huyền Nan→Huyền Bi→Hoa Sơn/chiến đấu→Huyền Bi→Huyền Nan theo script/callback. Xác minh mỗi mốc, producer địch/task60, thời điểm dùng392 và lấy lại khi mất; không tự đặt số kill/timer/địch trong Rust.
2. Hai NPC Hoa Sơn phải dùng chung tiến trình task 122: bắt đầu ở người này rồi nói với người kia không tạo hai nhiệm vụ, hai đợt thưởng hoặc vượt bước. Test điều kiện cấp/repute/byte/faction/camp/task 75 và rời map/chết/save-reload giữa đoạn.
3. Huyền Bi/Huyền Nan ưu tiên nhánh khi đang shaolin, nên cần giữ thứ tự ngoài phái để làm 90; không xóa chốt faction. U122_prise dựa task 7>=70*256 và !=75*256 để phân nhánh: nhánh kỹ năng318/319/321 cấp1 nếu chưa có rồi255, nhánh danh vọng245 theo gốc. Giữ cấp/EXP kỹ năng cũ, thưởng không lặp.
4. F12 theo task 122/byte ký danh khi ngoài phái: đúng từng NPC, item, địch và vị trí; có bước55/65 và đường lấy lại392; dừng ở245/255. Không chỉ hiển thị tier hoặc NPC giao nhiệm vụ đầu tiên.
5. Dùng công cụ đồng bộ chung, giữ nhánh20/xuất sư cùng file; không cấp709/1055/1056/menu 120/150. Test hai kết thúc bằng luồng riêng hợp lệ, không ép một nhân vật nhận cả hai hoặc đặt task thủ công để đi qua bước chưa triển khai.

## Hoàn thành khi

- [ ] Chuỗi122 đi qua sự kiện/dialog/chiến đấu gốc tới255 và245 trên các luồng riêng; hai NPC bắt đầu không tạo trùng tiến trình.
- [ ] 318/319/321 cấp1 đúng nhánh, giữ kỹ năng cũ, item 392 và danh vọng không bị nhân đôi hoặc mất trái gốc.
- [ ] Test toàn bộ chốt nhận, lấy lại392, kill/callback và save/reload đạt; không gán task/faction giữa luồng.
- [ ] F12 đúng cả khi ngoài phái, dừng sau hoàn tất; test Lua/guide và `cargo test -p gameserver` đạt.

## Ngoài phạm vi

Công thức kỹ năng90, thay hệ danh vọng, skill 120/150 và đổi phái.
