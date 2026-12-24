---
status: open
type: task
priority: 2
parent: 09wz
deps: [ny3z, 4da3]
owner:
---

# [Cái Bang] Cấp 50, xuất sư và trùng phản sư môn

## Bối cảnh

Luồng của Hà Nhân Ngã và Xa Tam Trượng chuyển task 8 qua 50*256,60*256,70*256,80*256. Xuất sư yêu cầu cấp 50 dù mốc task là 60*256; trở về yêu cầu cấp 60 và 50.000 lượng. Không dùng nhãn tier F12 để suy thành xuất sư cấp 60.

Nguồn: `script/中原南区/丐帮/丐帮/npc/路人_何人我.lua`, `路人_佘三丈.lua`, NPC/trap/obj năm tầng `script/中原南区/丐帮/地下迷宫*` và NPC/vệ sĩ Ngự Hoa Viên trong manifest nền.

Tham chiếu epic `09wz`. Chạy Lua gốc qua VM; không viết logic nhiệm vụ trong Rust. Core nào cần sửa phải được xác minh trực tiếp từ `re/dump/jx_linux_y` bằng REA/Ghidra 12.2 trước và ghi `RE.md`. Ưu tiên client SHXT 2006; nếu phải đọc/dùng script server thì báo người dùng chính xác file và lý do client thiếu. Không commit data runtime; mọi chỉnh sửa dữ liệu phải có script đồng bộ chạy lại được và kiểm tra không làm hỏng phái khác.

## Việc cần làm

1. Đối chiếu nhiệm vụ 50 và các nhánh Ngự Hoa Viên/địa đạo trước khi vá: trạng thái nhận 50*256+10, trả về 60*256, cấp 125/128 theo add_gb(60). Thiếu đúng file Cao Công Công thì không thay bằng script cùng tên chưa chứng minh; phối hợp task nền hoặc giữ blocker rõ.
2. Xuất sư: từ 60*256 nhận bước +10, thu đủ chín túi 211/201/208/209/210/206/207/200/205 qua sự kiện rương/địch/trap gốc. Trả đủ mới về 70*256, faction rỗng/camp 4. Không chỉ DelItem chín ID trong test rồi gán task hoàn tất.
3. Trở về: xác minh điều kiện task 4 liên quan, đi các bước 70*256+10/+20, chỉ trừ 50.000 lượng khi hoàn thành hợp lệ, về 80*256/camp 1/faction gaibang và add_gb(70) cho 130/360. Không nhận phần chuyển từ phái khác/đái nghệ đầu sư; gọi lại không trừ tiền hoặc cấp điểm lặp.
4. F12 hướng dẫn đúng từng bước, lối đi/tầng và túi còn thiếu; khi không đủ tiền/cấp ghi đúng điều kiện. Test hành trình Lua, portal/trap, túi mất/lấy lại nếu script cho phép và giữ kỹ năng đã học cùng cấp/EXP.

## Hoàn thành khi

- [ ] Chuỗi 50/xuất sư/trở về chạy đúng task/faction/camp/tiền/kỹ năng qua Lua, xuất sư được ở cấp 50 theo gốc.
- [ ] Chín túi được lấy qua callback đúng tầng; thiếu một túi hoặc tiền không được hoàn tất sai.
- [ ] F12 đúng tầng/NPC/vật phẩm/điều kiện và gọi lại không nhân đôi thưởng/trừ tiền.
- [ ] Test Lua/guide/map và `cargo test -p gameserver` đạt, ghi rõ kết quả thử trong game.

## Ngoài phạm vi

Ký danh và thưởng 90, đổi phái/đái nghệ đầu sư, skill 120/150.
