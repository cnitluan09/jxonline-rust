---
status: open
type: epic
priority: 2
parent: 0uix
deps: []
owner:
---

# [Nhiệm vụ] Thiếu Lâm: chuỗi nhiệm vụ môn phái đến cấp 90 và F12

## Bối cảnh

Một nhân vật hệ Kim đi từ nhập môn đến thưởng 90 bằng Lua, không Thẻ Admin hoặc gán task/faction giữa chừng; F12 đúng từng bước. Epic đã được chia thành bảy task con. PR lập kế hoạch chỉ cập nhật epic/thêm task; epic giữ open và owner để trống lại theo `tasks/README.md`.

Hiện trạng Rust được đối chiếu trên main `273dce205eb9996b325e18fc492b122831157910`: `bins/gameserver/src/quest_guide.rs` có tên NPC/tier Thiếu Lâm nhưng chưa có luồng mục tiêu từng bước tương đương Ngũ Độc/Thúy Yên. Hạ tầng mẫu là active_sect_objective/cuiyan_objective, `bins/gameserver/src/cuiyan_quest_tests.rs` và `scripts/sync_thuy_yen.py`; chỉ tái sử dụng hạ tầng, không sao chép luật nhiệm vụ phái khác.

Lượt review đối chiếu thêm main `0493a216cfe1133e0c9818431c6cac0f07c9bd78`: test môn phái đã dùng helper chung `bins/gameserver/src/quest_walk.rs` (data, Walk, QuestMaps), được tách ra từ c597880. Task tích hợp phải dùng helper này, tham khảo hai bộ test Thúy Yên/Võ Đang thay vì sao chép Walk cũ. Mô tả hiện trạng và kết quả full test ở baseline 273dce2 phía trên vẫn là ghi nhận lịch sử, chưa được coi là kết quả test main mới.

## Nguồn đã đối chiếu

Đã đọc add_sl từ `data/client/script/global/skills_table.lua`. Client có Lua kỹ năng nhưng không có các script NPC tương ứng; đã thông báo người dùng trước khi đọc đúng mười file sau từ `data/server/script/` để đối chiếu tiến trình:

- `global/各派接引弟子/少林接引弟子.lua`
- `中原北区/少林派/方丈禅室/npc/路人_方丈玄因.lua`
- `中原北区/少林派/达摩堂/npc/路人_玄悲.lua`
- `中原北区/少林派/少林派/npc/路人_玄觉.lua`
- `中原北区/少林派/藏经阁/npc/路人_玄慈.lua`
- `中原北区/少林派/罗汉堂/npc/路人_玄难.lua`
- `中原北区/少林派/少林派/npc/路人_知客僧.lua`
- `中原北区/少林派/少林派/npc/路人_澄心.lua`
- `西北南区/华山/npc/路人_季笛风.lua`
- `西北南区/华山/npc/路人_常百里.lua`

Đây là snapshot runtime, không phải nguồn được commit hoặc bằng chứng rằng máy khác đã có đủ dữ liệu. Task nền phải ghi provenance/lệnh tái tạo, ưu tiên client và chỉ lấy server khi client thiếu với thông báo chính xác file/lý do. Các script hỗ trợ khác mới kiểm kê đường dẫn, chưa được đọc đầy đủ nội dung/callback trong PR lập kế hoạch.

Nguồn core duy nhất là `re/dump/jx_linux_y`. Phiên lập kế hoạch không có REA MCP, chưa tuyên bố giải biên dịch trực tiếp mới. Khi task triển khai cần đổi core, dùng REA/Ghidra 12.2 xác minh trước và cập nhật RE.md. Đầu mối core_functions.txt/lua_functions.txt: LuaGetTaskValue (0x0813aaf0), LuaSetTaskValue (0x08127fb0), LuaGetByte (0x081172a0), LuaSetByte (0x081171e0), LuaAddMagic (0x0813fda0), LuaEnterNewWorld (0x0812e3c0). Không chuyển các nhánh nhiệm vụ Lua thành Rust theo ID/tên NPC.

## Chuỗi và các điểm cần xử lý

Task chính là 7, thường mã hóa cấp*256+bước. Ký danh dùng byte 2 task 38, nhiệm vụ 90 dùng task 122. Các mốc sau để đối chiếu, không thay thế script/producer chi tiết:

| Đoạn | Trạng thái kết thúc | Kỹ năng/điều kiện |
| --- | --- | --- |
| Nhập môn | task 7=10*256 | Hệ Kim/camp0/cấp>=10; các chốt task 3/7/75, HaveMagic29; chỉ thêm10/14 còn thiếu |
| 10 | 20*256 | Item26, thêm4/6/8 |
| 20 | 30*256 | Nhận ở20*256+64, trả tại+128; thêm15 |
| 30 | 40*256 | Item27 tại30*256+20; thêm16 |
| 40 | 50*256 | Bắt đầu+10, qua bước+50 và bài hỏi năm câu; thêm20 |
| 50 | 60*256 | Qua+10/+20/+30, Trừng Tâm dùng123, nộp28; thêm11/19/271 |
| Xuất sư | 70*256, faction rỗng, camp4 | Cấp>=50, bốn món217/215/216/214 |
| Trở về | 80*256, faction shaolin, camp1 | Cấp>=60,50.000 lượng, điều kiện task 3 và bước+10/+20; thêm21/273 |
| Ký danh | byte 2 task 38=127 | Khi chưa ở shaolin; đi0→10→20 với chứng thư219; danh vọng theo Lua |
| 90 | task 122=255 hoặc245 | 318/319/321 cấp1 ở nhánh kỹ năng hợp lệ, hoặc chỉ danh vọng |

Các điểm quan trọng cho task con:

- Tiếp dẫn go gọi add_sl(GetLevel()), có thể cấp vượt tiến trình khi nhập môn cấp cao. Ngưỡng add_sl của client là mốc nhiệm vụ 10/20/30/40/50/60/70/90, không phải quyền bỏ qua nhiệm vụ theo cấp nhân vật. Giữ cấp/EXP skill đã có, không reset bằng thao tác cấp lại.
- Nhiệm vụ 20 cần truy producer từ+64 tới+128; không tự diễn giải các số đó thành số lần kill. Nhiệm vụ 40 dùng TaskTemp(43): đúng năm câu mới thưởng, cuối lần kiểm tra xóa biến tạm; test sai/thử lại và hai người làm xen kẽ.
- Phương trượng còn Include/menu liên quan lv120skill/đái nghệ đầu sư. Loại đường đời sau được tiếp cận, không chỉ xóa AddMagic. GetSex trong lời thoại của Tri Khách Tăng không đủ chứng minh điều kiện giới tính của nhập môn/ký danh; theo nhánh thực thi được đối chiếu, không tự thêm chốt từ văn cảnh.
- Hai NPC Hoa Sơn đều bắt đầu task 122 với cấp>=90, byte ký danh127, repute level>=5, ngoài shaolin; callback còn chốt camp/task 75. Huyền Bi/Huyền Nan ưu tiên nhánh đang shaolin nên cần giữ thứ tự ngoài phái khi đi 90.
- Các mốc90 đã thấy ở NPC là10/20/30/50/55/60/65/70. Cần đọc thêm producer chiến đấu của mốc60, quy tắc item 392 và nhánh lấy lại. Không coi bảng tóm tắt là toàn bộ tiến trình hoặc tự tạo địch/kill thay script.
- Hành trình cần kiểm chứng: nhập môn→10..50→xuất sư→ký danh→90 khi ngoài phái→trở về. Nhánh255 và245 kiểm tra bằng luồng riêng theo gốc, không ép cùng một nhân vật nhận hai thưởng hoặc bỏ chốt faction để ghép test.
- F12 phải hiện theo task 7/122/byte ký danh cả khi faction rỗng/khác, đúng item/NPC/map/tầng/tọa độ và dừng nhánh 90 ở245/255; không chỉ ghi NPC giao nhiệm vụ theo tier.

## Dữ liệu/map cần tái tạo

Kiểm kê lại thấy `maps/西北南区/剑阁西北/金光洞迷宫.wor` (map 4) có ở cả data/client và data/server, cạnh thư mục vùng. Chưa coi file tồn tại là WorldSet/vùng/NPC/trap đã đủ hoặc map đi được trong game.

Bốn script dưới đây trước kia ghi thiếu nay có trong runtime nhưng không ở client script; các file chiến đấu mới chỉ kiểm kê, phải đọc nội dung/callback ở task triển khai:

- `script/西北南区/剑阁西北/金光洞迷宫/npc/战斗_sll30_盗经人01.lua`.
- `script/西北南区/华山/npc/路人_季笛风.lua`.
- `script/西北南区/华山/npc/路人_常百里.lua`.
- `script/西北南区/华山/npc/战斗_托尔汉.lua`.

Task nền còn phải truy đủ nguồn producer item 26/27/28/123/219, bốn chứng vật xuất sư, tiến độ nhiệm vụ 20 và NPC/obj/trap của bài hỏi 40. Không tạo stub khi thiếu nguồn. Dữ liệu phải được đồng bộ tái lập; giữ sửa đổi phái khác và không copy toàn bộ thư mục sự kiện server 6.0.

## Việc cần làm

| Task | Phạm vi một PR | deps |
| --- | --- | --- |
| [mv2x](mv2x-du-lieu-nhiem-vu-thieu-lam.md) | Nguồn script/map 4, manifest và đồng bộ | Không |
| [16v7](16v7-nhap-mon-va-nhiem-vu-dau.md) | Nhập môn, nhiệm vụ 10/20, F12 | mv2x |
| [lteo](lteo-nhiem-vu-ba-muoi-bon-muoi.md) | Cấp 30/40, bài hỏi và F12 | mv2x, 16v7 |
| [prg8](prg8-cap-nam-muoi-va-xuat-su.md) | Cấp 50, xuất sư/trở về và F12 | mv2x, lteo |
| [yzzr](yzzr-ky-danh-de-tu-thieu-lam.md) | Ký danh, byte 2 task 38 và F12 | mv2x |
| [d488](d488-nhiem-vu-chin-muoi-thieu-lam.md) | Chuỗi task 122 và hai nhánh thưởng 90, F12 | mv2x, prg8, yzzr |
| [vash](vash-hanh-trinh-thieu-lam-va-f12.md) | Hành trình liên tục, hồi quy và thử game | 16v7, lteo, prg8, yzzr, d488 |

Sau task nền, ký danh có thể nhận riêng; các đoạn chính nối deps để giữ luồng và hạn chế xung đột script chung. Mỗi task chức năng cập nhật F12 cho đoạn mình làm. Task cuối kiểm tra toàn hành trình và thử game; không bắt task trước kiểm chứng nhiệm vụ 90 chưa triển khai, chỉ bảo toàn nhánh ngoài phạm vi bằng diff/smoke-load.

## Quy tắc chung

- Script gốc quyết định luật/item/phần thưởng. Mất item chỉ lấy lại theo nhánh gốc; nếu gốc gây kẹt, ghi vào task và hỏi người dùng trước khi thay luật.
- Giữ byte khác của task 38 khi SetByte(GetTask(38),2,...); không ghi đè cả số. Không gán task/faction/TaskTemp thủ công giữa hành trình để giả lập đã giải xong.
- Không cấp709/1055/1056 hoặc menu skill 120/150; không chuyển phái/đái nghệ đầu sư hoặc nhập tính năng hậu SHXT.
- Không commit data runtime. Mọi chỉnh dữ liệu cần công cụ đồng bộ chạy lại/kiểm tra được; giữ dữ liệu đã dịch và không ghi đè skills_table.lua toàn bộ chỉ để sửa add_sl.
- Thiếu dữ liệu có thể skip rõ theo repo, nhưng không tick là đã kiểm chứng. Test tự động không thay cho thử trong game.

## Kiểm tra phần lập kế hoạch

- [x] Đối chiếu Rust, add_sl client và mười script NPC server đã báo; phân biệt nội dung đã đọc với kiểm kê.
- [x] Chia bảy task có phạm vi, nguồn, deps, F12 và điều kiện kiểm tra riêng; epic vẫn open/owner trống.
- [x] Kiểm tra ID/slug/frontmatter/liên kết và đồ thị deps; đối chiếu tập kỹ năng add_sl client, địa chỉ core và danh sách nguồn đã đọc.
- [x] Chạy cargo test -p gameserver trên baseline nêu trên: 261 passed,2 failed,0 ignored. Hai lỗi cuiyan_quest_tests::joining_gives_only_the_two_entry_skills_at_each_level và cuiyan_quest_tests::level_90_grant_has_no_skill_after_shxt còn tồn tại; PR không sửa gameserver, chưa tick bộ test đạt.

## Hoàn thành khi

- [ ] Mọi task con đã done, có đủ nguồn/callback/map được kiểm chứng.
- [ ] Một test chạy liền nhân vật từ nhập môn đến thưởng 90 và trở về hợp lệ, không sửa task/faction/biến tạm bằng tay giữa hành trình.
- [ ] Đã thử trong game, F12 đúng ở mọi bước; chỉ tick phần đã quan sát.

## Ngoài phạm vi

Skill 120/150; chuyển phái/đái nghệ đầu sư; script 桃花岛,南岳镇,global/pgaming và hệ hậu SHXT; công thức kỹ năng Thiếu Lâm. PR lập kế hoạch chỉ thay file tasks, không sửa gameplay hoặc đánh dấu epic done.
