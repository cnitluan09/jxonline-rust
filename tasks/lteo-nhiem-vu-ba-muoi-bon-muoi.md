---
status: open
type: task
priority: 2
parent: hrw7
deps: [mv2x, 16v7]
owner:
---

# [Thiếu Lâm] Cấp 30 và bài hỏi năm câu cấp 40

## Bối cảnh

Nguồn dưới script/: `中原北区/少林派/少林派/npc/路人_玄觉.lua`, `中原北区/少林派/方丈禅室/npc/路人_方丈玄因.lua`, `西北南区/剑阁西北/金光洞迷宫/npc/战斗_sll30_盗经人01.lua`. Nhiệm vụ 30 nộp item 27 ở 30*256+20 để về 40*256 và cấp 16.

Nhiệm vụ 40 bắt đầu 40*256+10, đi qua các NPC trung gian trước mốc +50. Hàm L40_sele3_result chỉ nhận đúng khi TaskTemp(43)==5, sau đó xóa biến tạm; phải kiểm tra câu trả lời qua dialog/callback, không đặt biến tạm là 5 để lấy thưởng.

Thuộc epic `hrw7`. Giữ logic nhiệm vụ trong Lua VM, không chuyển thành nhánh Rust theo tên NPC. Core cần sửa phải xác minh trực tiếp `re/dump/jx_linux_y` bằng REA/Ghidra 12.2 trước, ghi hàm/địa chỉ và kết luận vào RE.md. Ưu tiên nguồn client SHXT 2006; nếu dùng file server vì client thiếu, báo người dùng chính xác file/lý do trước khi đọc. Không commit runtime data; dùng công cụ đồng bộ chạy lại được, giữ phái khác. Thiếu nguồn hoặc gốc gây kẹt phải ghi rõ; hỏi trước khi đổi luật gốc.

## Việc cần làm

1. Truy NPC/trap/địch/map 4 cho item 27 và callback chuyển +20, đồng bộ từ nguồn nền. Kiểm tra kill đúng/sai đối tượng, item mất/lấy lại, nộp về 40*256 và add_sl(40), không tự đặt drop/rate bằng Rust.
2. Truy các bước Tịch/Diệt Nhị Tăng và quiz trong script trước khi chốt luồng 40. Chạy đủ năm câu bằng lựa chọn Say/Talk; test đúng hết, sai một/nhiều câu, thử lại và reset TaskTemp(43). Không tự viết lại nội dung/công thức chấm câu hỏi trong Rust.
3. Kiểm tra biến tạm thuộc đúng nhân vật: hai người làm bài xen kẽ không cộng chung điểm; save/relogin và dialog cũ không được vượt tiến độ trái quy tắc gốc. Nếu thiếu Lua API core phải RE trước khi sửa.
4. Năm câu đúng mới chuyển 50*256 và cấp 20 qua add_sl(50). F12 phải hướng đúng giai đoạn, NPC/tầng/map 4 rồi quay về phương trượng; không hiển thị đáp án hoặc tự đánh dấu hoàn tất thay người chơi.
5. Giữ các nhánh nhập môn/trở về/120 loại bỏ của phương trượng từ task trước, tránh overwrite file toàn bộ. Kiểm tra bảo toàn các nhánh ngoài phạm vi bằng diff/smoke-load; không bắt chạy nhiệm vụ 90 chưa được triển khai.

## Hoàn thành khi

- [ ] Nhiệm vụ 30 đi qua producer item 27 và trả đúng task/skill, map 4 nạp được từ task nền.
- [ ] Quiz 40 kiểm tra đúng/sai/thử lại/reset biến tạm và hai nhân vật xen kẽ, chỉ đúng năm câu mới nhận 20.
- [ ] F12 đúng mục tiêu/vị trí theo từng bước; item mất/lấy lại và nộp lặp được kiểm tra.
- [ ] Test Lua/dialog/guide và `cargo test -p gameserver` đạt.

## Ngoài phạm vi

Nhập môn, xuất sư/trở về, công thức skill 16/20 và thiết kế bài hỏi mới.
