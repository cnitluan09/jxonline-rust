---
status: open
type: task
priority: 2
parent: hrw7
deps: [mv2x]
owner:
---

# [Thiếu Lâm] Nhập môn, nhiệm vụ 10 và 20

## Bối cảnh

Tiếp dẫn đang gọi add_sl(GetLevel()), có thể cấp vượt tiến trình khi nhập môn cấp cao. Bảng client `data/client/script/global/skills_table.lua` cấp 10/14 ở ngưỡng 10, 4/6/8 ở ngưỡng 20, 15 ở ngưỡng 30.

Nguồn dưới script/: `global/各派接引弟子/少林接引弟子.lua`, `中原北区/少林派/方丈禅室/npc/路人_方丈玄因.lua`, `中原北区/少林派/达摩堂/npc/路人_玄悲.lua`. Task chính là 7. Nhận nhiệm vụ 20 đặt 20*256+64 và chỉ trả khi tới 20*256+128; các producer của tiến độ phải được truy trong manifest nền.

Thuộc epic `hrw7`. Giữ logic nhiệm vụ trong Lua VM, không chuyển thành nhánh Rust theo tên NPC. Core cần sửa phải xác minh trực tiếp `re/dump/jx_linux_y` bằng REA/Ghidra 12.2 trước, ghi hàm/địa chỉ và kết luận vào RE.md. Ưu tiên nguồn client SHXT 2006; nếu dùng file server vì client thiếu, báo người dùng chính xác file/lý do trước khi đọc. Không commit runtime data; dùng công cụ đồng bộ chạy lại được, giữ phái khác. Thiếu nguồn hoặc gốc gây kẹt phải ghi rõ; hỏi trước khi đổi luật gốc.

## Việc cần làm

1. Đối chiếu điều kiện vào phái: hệ Kim, camp, cấp, task 3/7/75 và HaveMagic(29), các nhánh giáo dục Uworld1000, SetRevPos/last faction. Không suy thêm điều kiện giới tính từ lời thoại nếu nhánh thực thi không có. Test cả điều kiện thiếu/đủ và trường hợp nhập môn cấp 10/60/90.
2. Chỉ cấp thêm 10/14 còn thiếu khi nhập môn, giữ kỹ năng hợp lệ đã có cùng cấp/EXP. Sửa qua Lua/công cụ đồng bộ, không hardcode danh sách kỹ năng theo NPC trong Rust hoặc mở các mốc nhiệm vụ bằng cấp nhân vật.
3. Nhiệm vụ 10: xác minh đường lấy item 26 và trả về task 7=20*256, thêm 4/6/8. Nhiệm vụ 20: truy đủ các callback của năm đối tượng, quy tắc tiến độ +64→+128 rồi trả 30*256/thêm 15. Không đoán +64 là số lần kill và không gán task để bỏ qua producer.
4. Cập nhật F12 từng bước trong `bins/gameserver/src/quest_guide.rs`: đúng item/đối tượng còn thiếu, map/tọa độ từ index vùng, đường về NPC. Dữ liệu patch phải giữ nhánh 40/90 cùng file và loại lựa chọn/hook 120/150 khỏi các đường hỗ trợ, không nhập đổi phái/đái nghệ đầu sư.
5. Test Lua nhận/sai điều kiện, item mất/lấy lại theo gốc, thứ tự callback, nộp lặp và F12. Kiểm tra bảo toàn nhánh 40/90 bằng diff/smoke-load; chưa bắt chạy toàn chuỗi đó trước khi task triển khai tương ứng hoàn tất.

## Hoàn thành khi

- [ ] Nhập môn ở cấp 10/60/90 chỉ thêm 10/14 còn thiếu, giữ kỹ năng cũ; các chốt task/camp/hệ và HaveMagic(29) được kiểm tra.
- [ ] Nhiệm vụ 10/20 chạy từ nhận tới trả qua Lua/kill/loot đúng gốc, không gán task giữa luồng; +64/+128 được producer giải thích.
- [ ] F12 đúng từng bước, mất item và trả lặp theo gốc được test; không cấp 709/1055/1056 hoặc menu 120/150.
- [ ] Test Lua/guide và `cargo test -p gameserver` đạt; ghi rõ phần đã thử trong game.

## Ngoài phạm vi

Triển khai cấp 30/40/90, đổi phái, công thức kỹ năng và quy định giới tính chưa được chứng minh.
