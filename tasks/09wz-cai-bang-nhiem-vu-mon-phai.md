---
status: open
type: epic
priority: 2
parent: 0uix
deps: []
owner:
---

# [Nhiệm vụ] Cái Bang: chuỗi nhiệm vụ môn phái đến cấp 90 và F12

## Bối cảnh

Một nhân vật hệ Hỏa đi từ nhập môn đến thưởng nhiệm vụ 90 chỉ bằng Lua, không Thẻ Admin hoặc gán task bằng tay; F12 chỉ đúng bước tiếp theo. Epic đã chia thành bảy task con. PR lập kế hoạch chỉ cập nhật epic/thêm task, giữ status open và owner để trống lại theo `tasks/README.md`.

Đối chiếu Rust trên main `e5c69e1116f315914733ac1f195838e35274d90b`: `bins/gameserver/src/quest_guide.rs` có bảng NPC/tier Cái Bang nhưng chưa có luồng mục tiêu theo từng bước tương đương Ngũ Độc/Thúy Yên. Hạ tầng mẫu nằm ở active_sect_objective/cuiyan_objective, `bins/gameserver/src/cuiyan_quest_tests.rs` và `scripts/sync_thuy_yen.py`; không sao chép logic nhiệm vụ của phái khác sang Cái Bang.

## Nguồn đã đối chiếu và giới hạn

Đã đọc `data/client/script/global/skills_table.lua` (add_gb). Không thấy script NPC Cái Bang tương ứng trong `data/client/script/`; vì vậy đã thông báo người dùng và đọc đúng bảy file runtime server sau để đối chiếu tiến trình, không lấy chúng làm nguồn core thay cho binary:

- `data/server/script/global/各派接引弟子/丐帮接引弟子.lua`
- `data/server/script/中原南区/丐帮/丐帮/npc/路人_何人我.lua`
- `data/server/script/中原南区/丐帮/丐帮/npc/路人_孟苍浪.lua`
- `data/server/script/中原南区/丐帮/丐帮/npc/路人_罗匡生.lua`
- `data/server/script/中原南区/丐帮/丐帮/npc/路人_魏了翁.lua`
- `data/server/script/中原南区/丐帮/丐帮/npc/路人_佘三丈.lua`
- `data/server/script/西南北区/长江源头/长江源头/npc/路人_界无邪.lua`

Các file này là snapshot dữ liệu runtime, không được commit hoặc coi sự có mặt trên máy hiện tại là đủ tái tạo. Task nền phải ghi nguồn gốc và lệnh đồng bộ trong DATA.md, ưu tiên client SHXT; chỉ dùng server khi client thiếu và đã báo chính xác file/lý do. Script hỗ trợ khác mới chỉ được kiểm kê đường dẫn, chưa được xác minh đầy đủ nội dung/callback trong PR lập kế hoạch.

Nguồn core duy nhất vẫn là `re/dump/jx_linux_y`. Phiên lập kế hoạch không có REA MCP và chưa giải biên dịch trực tiếp mới. Task triển khai nếu cần đổi core phải dùng REA/Ghidra 12.2, xác minh hàm/enum/caller trước, cập nhật RE.md. Điểm tra cứu trong core_functions.txt/lua_functions.txt: LuaGetTaskValue (0x0813aaf0), LuaSetTaskValue (0x08127fb0), LuaGetByte (0x081172a0), LuaSetByte (0x081171e0), LuaAddMagic (0x0813fda0), LuaEnterNewWorld (0x0812e3c0). Không viết lại các nhánh nhiệm vụ Lua bằng Rust.

## Chuỗi và các điểm cần xử lý

Task chính là 8, thường mã hóa cấp*256+bước; ký danh dùng byte 2 task 30 và nhiệm vụ 90 dùng task 128. Bảng sau là mốc đối chiếu, không thay script/callback chi tiết:

| Đoạn | Kết thúc | Kỹ năng/điều kiện cần kiểm tra |
| --- | --- | --- |
| Nhập môn | task 8=10*256 | Hệ Hỏa, camp 0, cấp >=10; chỉ 119/122 |
| 10 | 20*256 | 115/116; vật phẩm 76..80 theo script |
| 20 | 30*256 | 129; Mạnh Viễn Tài → Mạnh Thương Lãng, có mốc 20*256+20 |
| 30 | 40*256 | 124/274; nhánh trả có 30*256+40 và item 81 |
| 40 | 50*256 | 277; các bước +10/+20 theo script |
| 50 | 60*256 | 125/128; Ngự Hoa Viên/địa đạo |
| Xuất sư | 70*256, faction rỗng, camp 4 | Cấp >=50; chín túi từ các tầng địa đạo |
| Trở về | 80*256, faction gaibang, camp 1 | Cấp >=60, 50.000 lượng, điều kiện task 4 và bước +10/+20; 130/360 |
| Ký danh | byte 2 task 30=127 | Người không ở Cái Bang; giữ các byte khác, danh vọng theo Lua |
| 90 | task 128=255 hoặc 245 | 357/359 cấp 1 ở nhánh hợp lệ, hoặc chỉ danh vọng |

Các phát hiện phải được task con xử lý/kiểm chứng:

- Tiếp dẫn go gọi add_gb(GetLevel()) nên nhập môn ở cấp cao có thể nhận vượt tiến trình. add_gb của client phân theo mốc nhiệm vụ 10/20/30/40/50/60/70/90; chỉ gọi lại không được reset kỹ năng đã có hoặc mở skill hậu SHXT.
- Hà Nhân Ngã còn Include/menu liên quan lv120skill, đái nghệ đầu sư; Ngụy Liễu Ông có Skill150Dialog. Các đường hỗ trợ phải loại lựa chọn/hook đời sau, không chỉ xóa một AddMagic.
- Giới Vô Tà nhận 90 khi cấp >=90, repute level >=5, không ở Cái Bang, byte ký danh=127; callback nhận còn kiểm tra camp/task 75. La Khuông Sinh ưu tiên nhánh faction gaibang trước nhánh task 128. Không đặt trở về trước khi nhận/trả 90 rồi xóa chốt faction để ép test đi qua.
- Thứ tự cần kiểm chứng cho một hành trình là nhập môn → 10..50 → xuất sư → ký danh → 90 khi ngoài phái → trở về. Hai nhánh thưởng 245/255 cần hành trình riêng theo điều kiện gốc, không gán task/faction giữa chừng. Nếu gốc gây kẹt thật, ghi lại và hỏi trước khi đổi luật.
- F12 phải nhận diện task đang chạy khi faction rỗng/khác, không chỉ tier hoặc NPC giao nhiệm vụ; kiểm tra đúng tầng/tọa độ, item còn thiếu, và dừng ở 245/255.

## Dữ liệu/map cần tái tạo

Kiểm kê lại đã thấy các file `.wor` sau ở cả data/client và data/server: `maps/西南北区/长江源头/长江源头.wor`, `maps/江南区/临安/御花园.wor`, `maps/江南区/临安/御花园山洞.wor`, `maps/江南区/罗霄山/龙宫洞迷宫.wor`. Chúng nằm cạnh thư mục vùng; không tìm bên trong thư mục rồi kết luận thiếu. Chưa dùng sự hiện diện này để tick map đã nạp đủ vùng/NPC/trap/WorldSet hoặc đã đi được trong game.

Các đường dẫn `script/` dưới đây trước kia ghi là thiếu, nay kiểm kê có trong runtime nhưng không ở client script; nội dung cần được task tương ứng xác minh:

- `中原南区/扬州/npc/扬州_路人_丐帮赵舵主.lua`, `扬州_路人_张浚.lua`, `扬州_路人_醉半仙.lua` cùng thư mục.
- `中原南区/蜀冈山/蜀冈山/npc/战斗_gbl30_金兵.lua`.
- `江南区/罗霄山/龙宫洞迷宫/npc/战斗_gbl40_金国剌客.lua`.
- `江南区/临安/御花园山洞/npc/路人_曹公公.lua`, `战斗_皇宫卫士.lua` cùng thư mục.

Riêng `script/江南区/临安/御花园/npc/路人_曹公公.lua` chưa thấy ở client/runtime; phải tìm nguồn, không dựng stub hay thay NPC cùng tên chưa chứng minh. Manifest nền phải kiểm tra thêm toàn bộ script địch/obj/trap liên quan, đặc biệt `战斗_神秘杀手01.lua` đến `10.lua` ở khu vực Trường Giang Nguyên Đầu, trước khi đánh dấu nguồn đầy đủ.

Map 9 vẫn do `4cl1`/PR #211 phụ trách và task con 90 có deps trực tiếp `4cl1`. Task nền của epic này chỉ nhận map 177/178/180 khi kiểm tra thấy thiếu thành phần; không làm trùng map 9/12/23, không mở map 10.

## Việc cần làm

| Task | Phạm vi một PR | deps |
| --- | --- | --- |
| [ny3z](ny3z-du-lieu-nhiem-vu-cai-bang.md) | Nguồn script/map và công cụ đồng bộ | Không |
| [d5vh](d5vh-nhap-mon-va-nhiem-vu-dau.md) | Nhập môn, nhiệm vụ 10/20, F12 | ny3z |
| [4da3](4da3-nhiem-vu-ba-muoi-bon-muoi.md) | Nhiệm vụ 30/40, F12 | ny3z, d5vh |
| [h0r1](h0r1-xuat-su-va-tro-ve.md) | Cấp 50, xuất sư và trở về, F12 | ny3z, 4da3 |
| [wgwz](wgwz-ky-danh-de-tu-cai-bang.md) | Ký danh và byte 2 task 30, F12 | ny3z |
| [1vsf](1vsf-nhiem-vu-chin-muoi-cai-bang.md) | Task 128 và hai nhánh thưởng 90, F12 | ny3z, h0r1, wgwz, 4cl1 |
| [njza](njza-hanh-trinh-cai-bang-va-f12.md) | Hành trình liên tục, hồi quy và thử trong game | d5vh, 4da3, h0r1, wgwz, 1vsf |

Mỗi task chức năng phải cập nhật F12 cho đoạn mình làm; task cuối kiểm chứng toàn hành trình và thử game, không dồn mọi F12 tới cuối mới có kiểm tra. Sau khi task nền xong, ký danh có thể nhận riêng; các đoạn chính nối deps để giữ luồng và hạn chế xung đột script chung.

## Quy tắc chung

- Script gốc quyết định điều kiện/tiền/vật phẩm/phần thưởng. Giữ các byte không liên quan của task 30; không coi SetByte là thao tác ghi đè cả task.
- Nguồn dữ liệu thiếu phải báo rõ/ghi blocker, không tự sáng tác script. Nếu gốc làm mất đồ không thể lấy lại, hỏi người dùng trước khi sửa thành một luật mới.
- Không cấp 714/1073/1074 hoặc hiện menu skill 120/150, không chuyển phái/đái nghệ đầu sư hoặc nhập hệ đời sau.
- Data runtime không nằm trong git; bản vá có công cụ đồng bộ tái lập/kiểm tra được. Giữ các phái khác và dữ liệu đã dịch; không ghi đè skills_table.lua toàn bộ chỉ để sửa add_gb.
- Test thiếu dữ liệu có thể skip rõ theo repo, nhưng không tick là đã kiểm chứng. Test hành trình không thay cho thử trong game.

## Kiểm tra phần lập kế hoạch

- [x] Đối chiếu Rust, add_gb từ client và bảy script NPC server đã báo nguồn; phân biệt nội dung đã đọc với kiểm kê đường dẫn.
- [x] Chia bảy task với deps, phạm vi, nguồn và kiểm tra riêng; giữ 4cl1 cho map 9, F12 và hành trình liên tục có đầu việc rõ.
- [x] Kiểm tra ID/slug/frontmatter/liên kết và đồ thị deps; task 90 phụ thuộc trực tiếp 4cl1; đối chiếu địa chỉ hàm và tập kỹ năng add_gb client.
- [x] Chạy cargo test -p gameserver: 251 passed, 2 failed, 0 ignored trên baseline nêu trên. Hai lỗi là joining_gives_only_the_two_entry_skills_at_each_level và level_90_grant_has_no_skill_after_shxt trong cuiyan_quest_tests. Không sửa gameserver trong PR này và chưa tick bộ test đạt.

## Hoàn thành khi

- [ ] Mọi task con đã done và có đủ nguồn dữ liệu/callback đã kiểm chứng.
- [ ] Một test chạy liền một nhân vật từ nhập môn đến thưởng 90, không sửa task/faction bằng tay giữa hành trình.
- [ ] Đã thử trong game, F12 đúng ở mọi bước; những bước chưa quan sát giữ chưa tick.

## Ngoài phạm vi

Skill 120/150; đổi phái/đái nghệ đầu sư; script 桃花岛, 南岳镇, global/pgaming và hệ hậu SHXT; công thức kỹ năng Cái Bang; map 10 và công việc map của 4cl1. PR lập kế hoạch chỉ sửa file tasks, không đánh dấu gameplay done.
