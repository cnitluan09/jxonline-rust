---
status: open
type: epic
priority: 2
parent: 0uix
deps: []
owner:
---

# [Nhiệm vụ] Đường Môn: chuỗi nhiệm vụ môn phái đến cấp 90 và F12

## Bối cảnh

Một nhân vật hệ Mộc đi từ nhập môn tới thưởng 90 bằng Lua, không Thẻ Admin hoặc gán task/faction giữa đoạn; F12 đúng mọi bước. Epic đã chia thành bảy task con. Theo tasks/README.md, PR lập kế hoạch chỉ cập nhật epic/thêm task, giữ epic open và owner để trống lại.

Rust được đối chiếu trên main `0493a216cfe1133e0c9818431c6cac0f07c9bd78`: quest_guide.rs còn bảng NPC/tier Đường Môn, chưa có mục tiêu chi tiết theo tiến trình tương đương Ngũ Độc/Thúy Yên/Võ Đang. Dùng hạ tầng `bins/gameserver/src/quest_walk.rs` (data, Walk, QuestMaps), các bộ test cuiyan_quest_tests.rs/wudang_quest_tests.rs và công cụ sync_thuy_yen.py/sync_vo_dang.py. Không tạo bản sao helper cũ hoặc sao chép luật nhiệm vụ phái khác.

## Nguồn đã đối chiếu

Đã đọc add_tm từ `data/client/script/global/skills_table.lua`; bảng `data/client/settings/skills.txt` cũng có skill 253 Ngự Độc Thực Cốt, ReqLevel60/SkillStyle3. Client thiếu các script NPC tương ứng, nên đã thông báo người dùng trước khi đọc đúng 16 file sau dưới `data/server/script/`:

- `global/各派接引弟子/唐门接引弟子.lua`
- `西南北区/唐门/武功房/npc/tmnpc05/tmnpc05.lua`
- `西南北区/唐门/议事大厅/npc/tmnpc06/tmnpc06.lua`
- `西南北区/唐门/会客大厅/npc/tmnpc07/tmnpc07.lua`
- `西南北区/唐门/祭祖厅/npc/tmnpc08/tmnpc08.lua`
- `西南北区/唐门/医药房/npc/tmnpc10/tmnpc10.lua`
- `西南北区/唐门/暗器房/npc/tmnpc12/tmnpc12.lua`
- `西南北区/唐门/唐门/npc/tmnpc01/tmnpc01.lua`
- `西南北区/唐门/唐门/npc/tmnpc02/tmnpc02.lua`
- `西南北区/唐门/唐门/npc/tmnpc03/tmnpc03.lua`
- `西南北区/唐门/唐门/npc/tmnpc04/tmnpc04.lua`
- `西南北区/江津村/职能npc/tmnpc13/tmnpc13.lua`
- `中原北区/天忍教/天忍教室内3/npc/trnpc08/trnpc08.lua`
- `西南北区/唐门/火器房/npc/tmnpc09/tmnpc09.lua`
- `西南北区/青城山/青城山/npc/tmnpc11/tmnpc11.lua`
- `西南北区/江津村/职能npc/tmnpc14/tmnpc14.lua`

Đây là snapshot runtime, không phải nguồn đủ tái tạo trên máy khác. Task nền phải ghi provenance/lệnh đồng bộ, ưu tiên client; chỉ dùng server khi client thiếu và đã báo chính xác file/lý do. Các script chiến đấu/obj/trap khác mới kiểm kê tên, chưa xác minh toàn bộ producer/callback trong PR này.

Nguồn core duy nhất là `re/dump/jx_linux_y`. Phiên lập kế hoạch không có REA MCP, chưa tuyên bố giải biên dịch trực tiếp mới. Nếu task triển khai cần sửa core, xác minh bằng REA/Ghidra 12.2 trước và ghi RE.md. Đầu mối core_functions.txt/lua_functions.txt: LuaGetTaskValue (0x0813aaf0), LuaSetTaskValue (0x08127fb0), LuaGetByte (0x081172a0), LuaSetByte (0x081171e0), LuaAddMagic (0x0813fda0), LuaEnterNewWorld (0x0812e3c0). Giữ logic nhiệm vụ trong Lua, không thay bằng Rust đặc thù tên NPC.

## Chuỗi và điểm cần xử lý

Task chính là2, thường mã hóa cấp*256+bước; ký danh dùng byte 1 task 37 và nhiệm vụ90 dùng task 123. Bảng sau là mốc đối chiếu, không thay callback/producer chi tiết:

| Đoạn | Trạng thái/điểm trả | Kỹ năng/điều kiện |
| --- | --- | --- |
| Nhập môn | task 2=10*256, faction tangmen/camp 3 | Hệ Mộc/camp 0/cấp>=10 và các chốt task; chỉ thêm 45 còn thiếu |
| 10 | Nhận+20, trả+80 với36 ở tmnpc05, về 20*256 | 43/347 |
| 20 | Nhận tmnpc06, trả+60..70 với41 ở tmnpc07, về 30*256 | 303 |
| 30 | Nhận tmnpc08, trả+50..60 với42 ở tmnpc09, về 40*256 | 47/50/54/343 |
| 40 | TaskTemp(4)==31 ở tmnpc11, đủ 43..47; trả tmnpc10 về 50*256 | 345; các mốc+20/+40/+60/+80 |
| 50 | Qua tmnpc06/13/14, nộp 48 tại tmnpc12 ở+80, về 60*256 | 349 |
| Xuất sư | Cấp>=50,49 ở60*256+60; về 70*256/faction rỗng/camp 4 | Nhánh chọn sai+70/+80/+90, phí thử lại20.000/40.000 theo gốc |
| Trở về | Cấp>=60,50.000 lượng, task 10 và bước70*256+10/+20 | Về80*256/camp 3, thêm 48/58/249/341; đối chiếu riêng nhánh 253 |
| Ký danh | Byte1 task 37:0→20→60→80→127 qua tmnpc01..04 | Các bài hỏi, item 33/34/35 và danh vọng |
| 90 | trnpc08 cấp skill rồi task 123=75 hoặc70; tmnpc08 chốt255/245 | 302/339/342 cấp 1 và351 cấp 0 ở nhánh hợp lệ |

Các điểm phải kiểm chứng ở task con:

- Tiếp dẫn go gọi add_tm(GetLevel()), có thể cấp vượt tiến trình khi nhập môn cấp cao. Ngưỡng add_tm là mốc nhiệm vụ, không phải quyền bỏ qua theo cấp nhân vật. Chỉ cấp thiếu và giữ cấp/EXP kỹ năng hợp lệ đã có.
- NPC trả20 là tmnpc07 và trả30 là tmnpc09, khác NPC nhận. Không hướng F12 quay về NPC nhận theo tier một cách máy móc; phải dựa task/item/callback.
- TaskTemp(4)==31 trong nhiệm vụ40 cần truy năm producer trước khi diễn giải; không suy là31 lần kill hoặc gán biến tạm. Ký danh có bài hỏi ở tmnpc02/03 và nhánh lấy lại từng33/34/35, cần test đúng/sai/thử lại.
- Xuất sư không mặc định mất tiền: phí20.000/40.000 chỉ ở nhánh sai/thử lại;50.000 là phí trở về riêng. Test không đủ tiền, trả lặp và các lựa chọn của Trúc Tơ Động theo gốc.
- check_skill của tmnpc07 có nhánh cấp 253 sau trở về, trong khi add_tm(70) không cấp 253. Đối chiếu riêng với dữ liệu client/luồng gốc; không tự bỏ vì bảng tóm tắt thiếu, không sửa công thức bị động hoặc tự thêm vào add_tm.
- Nhiệm vụ90 bắt đầu tmnpc13 ngoài tangmen khi cấp>=90, byte ký danh127, repute level>=5, callback có chốt camp/task 75. tmnpc08 ưu tiên nhánh môn phái, nên phải giữ thứ tự xuất sư→ký danh→90 khi ngoài phái→trở về; không bỏ chốt faction để ghép test.
- Thưởng90 thực sự ở trnpc08 Thiên Nhẫn: xóa 377, thêm 339/302/342 cấp 1 và351 mặc định0 nếu chưa có, về 75; nhánh không đủ điều kiện về 70. Sau đó tmnpc08 chốt75→255 hoặc70→245. Hook CheckIsCanGet150SkillTask phải được loại khỏi đường hỗ trợ mà vẫn đi đúng tiến trình.
- F12 dừng task 123 ở245/255. Điều kiện `<255` ở tmnpc13 còn bao gồm245; phân biệt thoại sau hoàn tất với tiến trình, không tự đổi luật gốc nếu chưa xác minh.
- Các file chung chứa task 51 của Đường Môn, task 124 Võ Đang và task 4/21/1003 Thiên Nhẫn. Patch chỉ nhánh thuộc phạm vi, không chép đè toàn file hoặc bỏ các chốt main để gọi thẳng callback nhận thưởng.

## Dữ liệu/map cần tái tạo

Kiểm kê đã thấy sáu file sau trong runtime, không ở client script; chưa đọc đầy đủ nội dung/callback:

- `script/西南北区/青城山/白云洞迷宫/npc/tmenemy06_1/tmenemy06_1.lua`.
- `script/西南北区/青城山/白云洞迷宫/npc/tmenemy06_2/tmenemy06_2.lua`.
- `script/西南北区/青城山/白云洞迷宫/obj/tmobj02.lua`.
- `script/西南北区/青城山/响水洞迷宫/npc/tmenemy08_1/tmenemy08_1.lua`.
- `script/西南北区/青城山/响水洞迷宫/npc/tmenemy08_2/tmenemy08_2.lua`.
- `script/西南北区/青城山/响水洞迷宫/npc/tmenemy08_3/tmenemy08_3.lua`.

Cả `maps/西南北区/青城山/白云洞迷宫.wor` (22) và `maps/西南北区/青城山/响水洞迷宫.wor` (24) đã có ở data/client và data/server, cạnh thư mục vùng. Không coi sự tồn tại này là đủ WorldSet/Count/vùng/NPC/obj/trap hoặc đã đi thử. Manifest còn phải truy các map và producer ở Trúc Tơ Động/Giang Tân/Thiên Nhẫn theo Lua; không dựng dữ liệu thiếu bằng suy đoán.

## Việc cần làm

| Task | Phạm vi một PR | deps |
| --- | --- | --- |
| [pf5d](pf5d-du-lieu-nhiem-vu-duong-mon.md) | Nguồn script, map 22/24 và đồng bộ | Không |
| [dr0m](dr0m-nhap-mon-va-nhiem-vu-dau.md) | Nhập môn, cấp 10/20 và F12 | pf5d |
| [mpen](mpen-nhiem-vu-ba-muoi-bon-muoi.md) | Cấp30/40, TaskTemp(4) và F12 | pf5d, dr0m |
| [78ea](78ea-cap-nam-muoi-va-xuat-su.md) | Cấp50, xuất sư/trở về và F12 | pf5d, mpen |
| [f954](f954-ky-danh-de-tu-duong-mon.md) | Ký danh qua bốn NPC, byte 1 task 37 và F12 | pf5d |
| [tzo7](tzo7-nhiem-vu-chin-muoi-duong-mon.md) | Task123, thưởng tại Thiên Nhẫn rồi chốt Đường Môn | pf5d, 78ea, f954 |
| [4bo2](4bo2-hanh-trinh-duong-mon-va-f12.md) | Hành trình liên tục, F12 và thử game | dr0m, mpen, 78ea, f954, tzo7 |

Sau nền, ký danh có thể nhận riêng; các đoạn chính nối deps để giữ luồng và hạn chế xung đột Lua. Mỗi task chức năng cập nhật F12 của đoạn mình làm; task cuối kiểm chứng xuyên suốt và thử game. Task trước chỉ cần giữ nhánh 90/phái khác bằng diff/smoke-load, không tạo dependency kiểm thử ngược vào task chưa triển khai.

## Quy tắc chung

- Script gốc quyết định item/tiền/phần thưởng. Item mất chỉ lấy lại ở nhánh gốc cho phép; nếu gốc gây kẹt, ghi rõ và hỏi trước khi đổi luật.
- Giữ các byte khác của task 37 khi SetByte(GetTask(37),1,...). Không gán task/faction/TaskTemp/item giữa hành trình để giả lập giải xong.
- Không cấp 710/1069 hoặc menu/hook120/150, không chuyển phái/đái nghệ đầu sư hay nhập hệ hậu SHXT.
- Không commit runtime data. Patch có công cụ đồng bộ tái lập, kiểm tra trước khi ghi và giữ phái khác; không ghi đè skills_table.lua toàn bộ chỉ để sửa add_tm.
- Thiếu dữ liệu có thể skip rõ theo repo nhưng không tick là đã kiểm chứng; test tự động không thay cho thử trong game.

## Kiểm tra phần lập kế hoạch

- [x] Đối chiếu Rust/helper quest_walk, add_tm/skill 253 client và 16 script server đã báo; phân biệt nội dung đã đọc với kiểm kê.
- [x] Chia bảy task có nguồn, phạm vi, deps và checklist riêng; epic open/owner trống.
- [x] Kiểm tra ID/slug/frontmatter/liên kết và đồ thị deps; đối chiếu tập kỹ năng client/253, địa chỉ core, nguồn đã đọc và kết quả test.
- [x] Chạy cargo test -p gameserver trên baseline nêu trên:266 passed,6 failed,0 ignored. Code gameserver chưa đổi trong PR này; chưa tick bộ test đạt. Sáu lỗi baseline:
  - `cuiyan_quest_tests::level_90_grant_has_no_skill_after_shxt`.
  - `cuiyan_quest_tests::joining_gives_only_the_two_entry_skills_at_each_level`.
  - `wudang_quest_tests::joining_gives_only_the_two_entry_skills_at_each_level`.
  - `wudang_quest_tests::level_90_grant_has_no_skill_after_shxt`.
  - `wudang_quest_tests::lost_quest_items_can_be_found_again`.
  - `wudang_quest_tests::sect_quests_run_from_the_entry_to_the_level_90_reward`.

## Hoàn thành khi

- [ ] Mọi task con đã done, có đủ nguồn/callback/map được kiểm chứng.
- [ ] Một test đi liên tục từ nhập môn tới skill 90/chốt255 và trở về hợp lệ, không gán task/faction/biến tạm/item giữa đoạn.
- [ ] Đã thử trong game, F12 đúng mọi bước; chỉ tick phần thực sự quan sát.

## Ngoài phạm vi

Skill120/150, chuyển phái/đái nghệ đầu sư, script 桃花岛/南岳镇/global/pgaming và hệ hậu SHXT; công thức kỹ năng/pipeline đạn thuộc 7a4k/v2d1; viết lại nhiệm vụ phái khác trong file chung. PR lập kế hoạch chỉ thay tasks, không sửa gameplay hoặc đánh dấu epic done.
