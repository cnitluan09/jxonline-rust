---
status: open
type: task
priority: 2
parent: 09wz
deps: [ny3z]
owner:
---

# [Cái Bang] Nhập môn và nhiệm vụ cấp 10, 20

## Bối cảnh

Tiếp dẫn hiện gọi add_gb(GetLevel()), có thể cấp kỹ năng vượt nhiệm vụ cho người nhập môn cấp cao. Script nguồn có nhánh nhập môn hệ Hỏa/camp 0/cấp >=10, đưa task 8 về 10*256. add_gb trong `data/client/script/global/skills_table.lua` cấp 119/122 ở ngưỡng 10, 115/116 ở ngưỡng 20 và 129 ở ngưỡng 30.

Nguồn NPC dưới `script/`: `global/各派接引弟子/丐帮接引弟子.lua`, `中原南区/丐帮/丐帮/npc/路人_何人我.lua`, `路人_孟苍浪.lua` và `战斗_孟远才.lua` cùng thư mục; các NPC Dương Châu trong manifest nền.

Tham chiếu epic `09wz`. Chạy Lua gốc qua VM; không viết logic nhiệm vụ trong Rust. Core nào cần sửa phải được xác minh trực tiếp từ `re/dump/jx_linux_y` bằng REA/Ghidra 12.2 trước và ghi `RE.md`. Ưu tiên client SHXT 2006; nếu phải đọc/dùng script server thì báo người dùng chính xác file và lý do client thiếu. Không commit data runtime; mọi chỉnh sửa dữ liệu phải có script đồng bộ chạy lại được và kiểm tra không làm hỏng phái khác.

## Việc cần làm

1. Đối chiếu toàn bộ nhánh nhận/trả, item và callback nhiệm vụ 10/20 trước khi vá; script gốc quyết định điều kiện. Nhập môn chỉ nhận bộ nhập môn ở cả cấp 10/60/90, không dùng cấp nhân vật làm mốc đã làm nhiệm vụ. Xử lý Uworld1000 giáo dục và SetRevPos theo gốc, không dùng Thẻ Admin.
2. Nhiệm vụ 10: lần lượt giải các bước tìm/nộp vật phẩm 76..80 theo script thực tế, kết thúc task 8=20*256 và cấp 115/116. Nhiệm vụ 20: luồng Mạnh Viễn Tài chuyển đến 20*256+20 trước khi Mạnh Thương Lãng trả thưởng, kết thúc 30*256 và cấp 129. Không gán task bằng tay để thay callback chiến đấu/đối thoại.
3. Dùng cơ chế đồng bộ của task nền cho bản vá Lua, giới hạn đúng các nhánh SHXT; lời thoại tiếng Việt và loại lựa chọn/Include skill 120/150, đổi phái/đái nghệ đầu sư khỏi đường đi được hỗ trợ. Không sửa giá trị chiến đấu của skill và không reset cấp/EXP của kỹ năng đã có khi gọi lại.
4. Thêm mục tiêu theo từng bước cho Cái Bang trong `bins/gameserver/src/quest_guide.rs`: đúng NPC/obj/item còn thiếu, đúng bản đồ/tọa độ từ index vùng; không chỉ quay lại NPC giao nhiệm vụ. Test cả không đủ điều kiện, mất đồ và nộp lại theo đúng khả năng của script.

## Hoàn thành khi

- [ ] Nhân vật hệ Hỏa nhập môn ở cấp 10/60/90 chỉ được cấp thêm kỹ năng nhập môn 119/122 còn thiếu; kỹ năng đã có giữ nguyên cấp/EXP, không cấp 714/1073/1074. Test riêng nhân vật chưa có kỹ năng và nhân vật đã có kỹ năng hợp lệ trước khi nhập môn.
- [ ] Chạy Lua từ nhận tới trả cả nhiệm vụ 10/20, đúng item, task và kỹ năng, không sửa task bằng tay trong luồng test.
- [ ] F12 đúng mục tiêu từng bước, gồm lấy lại item nếu gốc cho phép; gọi lại không nhân đôi thưởng.
- [ ] Test Lua/guide và `cargo test -p gameserver` đạt; ghi rõ phần đã thử trong game.

## Ngoài phạm vi

Cấp 30 trở lên, ký danh, đổi phái và công thức kỹ năng.
