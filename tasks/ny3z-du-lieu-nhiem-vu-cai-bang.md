---
status: open
type: task
priority: 2
parent: 09wz
deps: []
owner:
---

# [Cái Bang] Nguồn dữ liệu và đồng bộ chuỗi nhiệm vụ

## Bối cảnh

Các task nhiệm vụ cần nguồn script, vùng NPC/trap và map tái tạo được trên máy khác. Epic cũ ghi thiếu nhiều file nhưng kiểm kê tại lúc lập kế hoạch cho thấy phần lớn script đã có trong runtime, và `.wor` của 9/177/178/180 có ở cả client/server. Sự hiện diện của `.wor` chưa chứng minh map được đăng ký hoặc vùng server nạp đủ.

Còn chưa thấy `script/江南区/临安/御花园/npc/路人_曹公公.lua` ở data/client hoặc data/server; không dựng lời thoại/hành vi thay thế chỉ từ NPC cùng tên ở map khác.

Tham chiếu epic `09wz`. Chạy Lua gốc qua VM; không viết logic nhiệm vụ trong Rust. Core nào cần sửa phải được xác minh trực tiếp từ `re/dump/jx_linux_y` bằng REA/Ghidra 12.2 trước và ghi `RE.md`. Ưu tiên client SHXT 2006; nếu phải đọc/dùng script server thì báo người dùng chính xác file và lý do client thiếu. Không commit data runtime; mọi chỉnh sửa dữ liệu phải có script đồng bộ chạy lại được và kiểm tra không làm hỏng phái khác.

## Việc cần làm

1. Lập manifest theo chuỗi SHXT: tiếp dẫn `script/global/各派接引弟子/丐帮接引弟子.lua`; `script/中原南区/丐帮/` gồm NPC/trap/obj của bản đồ môn phái và địa đạo; NPC Dương Châu, lính Kim ở Thục Cương Sơn, sát thủ ở Long Cung Động, NPC/vệ sĩ Ngự Hoa Viên và chuỗi 90 ở Trường Giang Nguyên Đầu. Truy Include và callback được các script thực sự dùng; không đồng bộ toàn bộ sự kiện server 6.0.
2. Đối chiếu đường dẫn thực tế và tên không phân biệt hoa thường/BOM/GBK. Tìm file Cao Công Công bị thiếu từ client SHXT trước, sau đó nguồn server hợp lệ; ghi provenance, file nào chỉ kiểm kê và file nào đã đối chiếu nội dung. Thiếu nguồn thì giữ task open/ghi blocker, không tạo stub trả thành công. Không tự sửa nhiệm vụ làm người chơi kẹt nếu script gốc đúng là như vậy; báo và hỏi người dùng trước khi đổi luật.
3. Viết công cụ đồng bộ riêng Cái Bang dựa trên hạ tầng `scripts/sync_thuy_yen.py` và pak-export, có kiểm tra trước khi ghi, chạy lại an toàn, từ chối nguồn/định dạng không nhận diện. Đồng bộ map 177 (Ngự Hoa Viên), 178 (địa đạo Ngự Hoa Viên), 180 (Long Cung Động) khi manifest chứng minh còn thiếu vùng/đăng ký. Map 9 thuộc `4cl1`, không triển khai lại ở đây. Không mở map 10.
4. Nguồn địa hình/ảnh từ client; vùng server/NPC/trap chỉ lấy từ server khi client thiếu và đã thông báo. Kiểm tra hai chiều lối đi, tọa độ NPC/obj/trap, tên file .wor nằm cạnh thư mục vùng. Cập nhật WorldSet.ini/Count không trùng và không làm mất map hiện có. Giữ dữ liệu đã dịch/chỉnh SHXT của các phái khác.
5. Thiết kế các bản vá dữ liệu của task con dùng chung công cụ/manifest, tránh mỗi task sao chép bản skills_table.lua rồi ghi đè nhau. Không thay add_gb hoặc luật nhiệm vụ trong PR nền nếu chưa thuộc luồng được test. Ghi DATA.md lệnh tái tạo và nguồn chính xác; test thiếu nguồn phải báo/skip rõ, không xanh giả khi có đủ dữ liệu mà hỏng.

## Hoàn thành khi

- [ ] Manifest và nguồn tái tạo được ghi trong DATA.md, gồm đúng file Cao Công Công; thiếu nguồn phải giữ task open, không dùng stub hoặc tick là đã kiểm chứng chuỗi.
- [ ] Đồng bộ chạy hai lần không đổi thêm dữ liệu, không ghi dở khi nguồn thiếu/sai; không sửa các phái khác.
- [ ] Map 177/178/180 cần cho chuỗi nạp đủ NPC/trap/vùng và đi hai chiều; không làm trùng công việc map 9 của 4cl1.
- [ ] Có test công cụ đồng bộ và load map; `cargo test -p gameserver` đạt với dữ liệu đã chuẩn bị, không tick phần chưa kiểm tra.

## Ngoài phạm vi

Nội dung phần thưởng, công thức kỹ năng, map 9/12/23 của 4cl1, map 10 và hệ hậu SHXT.
