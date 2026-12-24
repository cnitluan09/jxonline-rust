---
status: open
type: task
priority: 2
parent: 09wz
deps: [ny3z, h0r1, wgwz, 4cl1]
owner:
---

# [Cái Bang] Nhiệm vụ 90 và hai nhánh thưởng

## Bối cảnh

Task 128 thuộc chuỗi Giới Vô Tà/La Khuông Sinh, kết thúc 255 khi nhận kỹ năng hoặc 245 khi chỉ nhận danh vọng. Nhận nhiệm vụ còn kiểm tra cấp >=90, danh vọng cấp >=5, faction không phải gaibang và byte 2 task 30=127. Callback Uworld128_get còn có chốt camp/task 75; không bỏ qua vì không có trong bảng tóm tắt.

Nguồn: `script/西南北区/长江源头/长江源头/npc/路人_界无邪.lua`, các `战斗_神秘杀手01.lua` đến `战斗_神秘杀手10.lua` cùng thư mục và `script/中原南区/丐帮/丐帮/npc/路人_罗匡生.lua`. Map 9 thuộc task `4cl1`, phải done trước khi nhận task này.

Tham chiếu epic `09wz`. Chạy Lua gốc qua VM; không viết logic nhiệm vụ trong Rust. Core nào cần sửa phải được xác minh trực tiếp từ `re/dump/jx_linux_y` bằng REA/Ghidra 12.2 trước và ghi `RE.md`. Ưu tiên client SHXT 2006; nếu phải đọc/dùng script server thì báo người dùng chính xác file và lý do client thiếu. Không commit data runtime; mọi chỉnh sửa dữ liệu phải có script đồng bộ chạy lại được và kiểm tra không làm hỏng phái khác.

## Việc cần làm

1. Đối chiếu các nhánh nhận, rượu item 76, thư item 390, phục kích/kill và trả thưởng qua task 128=10/20/30/40/50. Xác minh ai tạo địch, đếm kill/callback chuyển 40 và xử lý rời map/chết, không hardcode số địch hoặc tự tăng task trong Rust.
2. Giữ điều kiện faction khi nhận/trả: main của La Khuông Sinh ưu tiên nhánh môn phái nếu faction==gaibang, nên luồng 90 cần còn ở ngoài phái; không xóa chốt faction để ghép tùy tiện với bước trở về. Phối hợp file La Khuông Sinh với task 30, chỉ sửa nhánh 90. Thưởng dựa trên điều kiện task 8 trong Uworld128_finish: cấp 357/359 ở cấp 1 nếu hợp lệ và chưa có, giữ kỹ năng cũ; xác minh danh vọng cho hai nhánh, không tự đặt lượng thưởng.
3. Đồng bộ Lua an toàn/tiếng Việt, không cấp 714/1073/1074 hoặc menu 120/150. Khi mất thư/rượu/vật phẩm, dùng nhánh lấy lại mà script cho phép; nếu gốc gây kẹt phải ghi lại và hỏi trước khi đổi luật.
4. F12 phải theo task 128 và byte ký danh, không biến mất chỉ vì faction khác/rỗng; phân biệt nhận rượu, giao thư, quay lại cứu, đánh địch và trả thưởng, không hiển thị tiếp sau 245/255. Không dẫn tới map 10 chưa mở.
5. Test đầy đủ hai nhánh thưởng, sai cấp/repute/byte/camp/task75, lấy lại thư, kill đúng địch, gọi callback/thưởng lặp và save/reload giữa bước. Mọi hành vi Lua mới cần đủ API core đã RE; không dịch script thành Rust.

## Hoàn thành khi

- [ ] Map 9 của 4cl1 đã done; chuỗi 128 đi qua đủ sự kiện tới 255 và 245 bằng Lua, không gán task giữa hành trình.
- [ ] 357/359 cấp 1 chỉ được cấp ở nhánh hợp lệ, kỹ năng cũ không bị reset; danh vọng/tiền/vật phẩm không nhân đôi.
- [ ] Test toàn bộ điều kiện nhận, item mất/lấy lại, phục kích/kill và save/reload đạt.
- [ ] F12 đúng mọi bước với faction rỗng/khác, dừng sau hoàn tất; `cargo test -p gameserver` đạt và ghi rõ kiểm tra trong game.

## Ngoài phạm vi

Map 9 do 4cl1, map 10, skill 120/150, công thức chiến đấu và hệ danh vọng mới.
