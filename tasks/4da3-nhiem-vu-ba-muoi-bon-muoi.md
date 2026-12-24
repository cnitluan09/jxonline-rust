---
status: open
type: task
priority: 2
parent: 09wz
deps: [ny3z, d5vh]
owner:
---

# [Cái Bang] Nhiệm vụ cấp 30 và 40

## Bối cảnh

Task 8 đi từ 30*256 đến 50*256 qua La Khuông Sinh/Ngụy Liễu Ông. add_gb(40) cấp 124/274, add_gb(50) cấp 277. Lua của La Khuông Sinh cũng chứa thưởng 90; task này không sửa nhánh đó.

Nguồn: `script/中原南区/丐帮/丐帮/npc/路人_罗匡生.lua`, `路人_魏了翁.lua`; `中原南区/蜀冈山/蜀冈山/npc/战斗_gbl30_金兵.lua`; `江南区/罗霄山/龙宫洞迷宫/npc/战斗_gbl40_金国剌客.lua` và các NPC Dương Châu trong manifest nền.

Tham chiếu epic `09wz`. Chạy Lua gốc qua VM; không viết logic nhiệm vụ trong Rust. Core nào cần sửa phải được xác minh trực tiếp từ `re/dump/jx_linux_y` bằng REA/Ghidra 12.2 trước và ghi `RE.md`. Ưu tiên client SHXT 2006; nếu phải đọc/dùng script server thì báo người dùng chính xác file và lý do client thiếu. Không commit data runtime; mọi chỉnh sửa dữ liệu phải có script đồng bộ chạy lại được và kiểm tra không làm hỏng phái khác.

## Việc cần làm

1. Truy nhánh nhận/nộp/kill/drop và vật phẩm của nhiệm vụ 30/40, ghi ma trận task/đối tượng/điều kiện theo script thực tế. Giữ thứ tự 30*256+10 và các bước sau; La Khuông Sinh nộp item 81 rồi chuyển 40*256. Ngụy Liễu Ông có bước 40*256+10/+20 rồi chuyển 50*256; xác minh item và sự kiện để không nhảy bước.
2. Bản vá dữ liệu dùng công cụ chung từ task nền, giữ các nhánh SHXT và lời thoại tiếng Việt; không làm nhánh Skill150Dialog có thể gọi qua menu được hỗ trợ. Không tạo kill/drop bằng Rust đặc thù tên NPC. Nếu thiếu Lua API core, RE trực tiếp binary trước khi sửa VM.
3. F12 theo item/mục tiêu còn thiếu, chỉ đúng map Thục Cương Sơn hoặc Long Cung Động và đường về NPC trả. Dùng NPC index/tọa độ vùng, không tọa độ bịa hoặc dùng cửa vào nhà làm vị trí NPC ngoài trời.
4. Test nhận/sai cấp/sai tiến độ, kill/drop đúng NPC, mất đồ/lấy lại theo gốc, trả thưởng lặp và chuyển tầng. Có thể chuẩn bị fixture đầu nhiệm vụ, nhưng trong luồng nhiệm vụ không sửa task bằng tay. Giữ luồng 90 trong cùng file của La Khuông Sinh: kiểm tra bản vá không sửa điều kiện/callback/thưởng của nhánh đó và script vẫn nạp được. Chưa yêu cầu chạy toàn chuỗi 90 hoặc nạp map 9 ở task này; kiểm tra end-to-end 90 thuộc 1vsf/njza sau khi deps hoàn tất.

## Hoàn thành khi

- [ ] Hai nhiệm vụ chạy qua Lua đúng task/item/kill/drop; thưởng chỉ 124/274 rồi 277 theo mốc.
- [ ] F12 đúng từng bước, vị trí/tầng và mục tiêu còn thiếu; không bật lựa chọn 120/150.
- [ ] Test trả lặp/mất đồ/sai điều kiện đạt; bản vá giữ nguyên nhánh 90 và script nạp được, không phụ thuộc task 1vsf/njza chưa triển khai; `cargo test -p gameserver` đạt.

## Ngoài phạm vi

Thưởng 90, nhiệm vụ cấp 50/60 và công thức chiến đấu.
