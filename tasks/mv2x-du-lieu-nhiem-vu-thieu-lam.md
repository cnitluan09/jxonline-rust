---
status: open
type: task
priority: 2
parent: hrw7
deps: []
owner:
---

# [Thiếu Lâm] Nguồn dữ liệu, map 4 và đồng bộ

## Bối cảnh

Các task cần script/NPC/obj/trap tái tạo được trên máy khác, không chỉ dựa vào runtime hiện tại. Kiểm kê đã thấy `.wor` map 4 ở `maps/西北南区/剑阁西北/金光洞迷宫.wor` tại client và server; bốn script epic cũ ghi thiếu cũng hiện có ở runtime. Chưa kiểm chứng WorldSet, vùng server và đường đi chỉ bằng sự tồn tại của file.

Thuộc epic `hrw7`. Giữ logic nhiệm vụ trong Lua VM, không chuyển thành nhánh Rust theo tên NPC. Core cần sửa phải xác minh trực tiếp `re/dump/jx_linux_y` bằng REA/Ghidra 12.2 trước, ghi hàm/địa chỉ và kết luận vào RE.md. Ưu tiên nguồn client SHXT 2006; nếu dùng file server vì client thiếu, báo người dùng chính xác file/lý do trước khi đọc. Không commit runtime data; dùng công cụ đồng bộ chạy lại được, giữ phái khác. Thiếu nguồn hoặc gốc gây kẹt phải ghi rõ; hỏi trước khi đổi luật gốc.

## Việc cần làm

1. Lập manifest cho `script/中原北区/少林派/` (NPC/trap/obj các nhà và khu vực), `script/global/各派接引弟子/少林接引弟子.lua`, chuỗi liên quan ở Kiếm Các Tây Bắc/Hoa Sơn. Truy Include/callback thực sự dùng, không copy toàn bộ sự kiện 6.0. Ưu tiên client; server chỉ bổ sung phần client không có với thông báo/provenance.
2. Đối chiếu bốn file dưới script/: `西北南区/剑阁西北/金光洞迷宫/npc/战斗_sll30_盗经人01.lua`; `西北南区/华山/npc/路人_季笛风.lua`, `路人_常百里.lua`, `战斗_托尔汉.lua` cùng thư mục Hoa Sơn. Tìm đủ nguồn cho các producer item/trạng thái của cấp 10/20/40/50, xuất sư và ký danh; không dựng stub khi nguồn thiếu.
3. Viết công cụ đồng bộ riêng Thiếu Lâm dựa trên `scripts/sync_thuy_yen.py`/pak-export: manifest hẹp, kiểm tra nguồn/định dạng trước khi ghi, giữ BOM/GBK→UTF-8 và lời dịch, chạy hai lần an toàn. Không ghi đè toàn bộ skills_table.lua; thiết kế để task con thêm bản vá Lua riêng mà không làm mất phái khác.
4. Kiểm tra map 4 và các map/nhà Hoa Sơn, Thiếu Lâm cần cho chuỗi có WorldSet/Count không trùng, đủ vùng NPC/trap/obj, .wor nằm cạnh thư mục vùng và lối vào/ra hai chiều. Địa hình/ảnh ưu tiên client, vùng server chỉ lấy khi client thiếu và đã báo. Không mở map khác chỉ vì có trong server 6.0.
5. Ghi DATA.md lệnh tái tạo, nguồn và giới hạn. Test công cụ với chạy lặp, thiếu/sai nguồn, lỗi giữa chừng và map load. Thiếu dữ liệu có thể skip rõ theo repo, nhưng dữ liệu đã có mà hỏng không được bỏ qua hoặc gọi skip là đã kiểm chứng.

## Hoàn thành khi

- [ ] Manifest và nguồn/lệnh tái tạo được ghi rõ trong DATA.md, mọi Include/callback cần cho chuỗi có nguồn hợp lệ.
- [ ] Công cụ đồng bộ chạy lặp không thay thêm dữ liệu; nguồn thiếu/sai không để bản ghi dở hoặc sửa phái khác.
- [ ] Map 4 và các map liên quan nạp đủ vùng/NPC/trap; đi hai chiều và tọa độ được kiểm tra, không chỉ có .wor.
- [ ] Test đồng bộ/load map và `cargo test -p gameserver` đạt với dữ liệu chuẩn bị; phần chưa kiểm tra giữ chưa tick.

## Ngoài phạm vi

Luật phần thưởng, công thức kỹ năng, các map/sự kiện hậu SHXT và sửa toàn bộ hệ pak-export.
