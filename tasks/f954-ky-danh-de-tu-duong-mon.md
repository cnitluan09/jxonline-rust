---
status: open
type: task
priority: 2
parent: bdwa
deps: [pf5d]
owner:
---

# [Đường Môn] Ký danh qua bốn NPC và byte 1 task 37

## Bối cảnh

Nguồn: `script/西南北区/唐门/唐门/npc/tmnpc01/tmnpc01.lua` tới `tmnpc04/tmnpc04.lua` (cùng npc). Ký danh dùng byte 1 task 37, qua0→20→60→80→127 và các item 33/34/35. tmnpc02/03 có ba câu hỏi mỗi người và nhánh lấy lại vật phẩm; không chỉ gọi thẳng callback thưởng.

Thuộc epic `bdwa`. Giữ nhiệm vụ trong Lua VM; không viết nhánh Rust theo ID/tên NPC để thay script. Nếu cần sửa core, xác minh trực tiếp `re/dump/jx_linux_y` qua REA/Ghidra 12.2 và ghi RE.md trước khi đổi hành vi. Ưu tiên client SHXT; dùng file server khi client thiếu phải báo người dùng chính xác file/lý do trước khi đọc. Không commit runtime data, dùng công cụ đồng bộ tái lập và giữ phái khác. Thiếu nguồn hoặc script gốc gây kẹt phải ghi rõ; hỏi trước khi đổi luật.

## Việc cần làm

1. Đối chiếu nhận ký danh cấp>=10 khi chưa tangmen, thứ tự bốn NPC, các callback đúng/sai và producer item 33/34/35. Giữ GetByte/SetByte(GetTask(37),1,...), test sentinel các byte khác. Không suy rằng byte của Đường Môn giống byte 2 của phái khác.
2. Chạy bài hỏi qua Say/Talk/Select với đáp án đúng/sai/thử lại; giữ lời Việt và không viết bảng đáp án/chấm điểm trong Rust. Truy nhánh lấy lại từng33/34/35 sau khi mất đúng theo gốc, không tự cấp lại ở mọi trạng thái.
3. Đủ item và byte 80 mới nộp tmnpc04 về 127, xóa đúng item và danh vọng từ Lua. Test nộp lại, item thiếu, nói sai NPC và hai nhân vật xen kẽ; không đặt byte hoặc item bằng tay trong luồng đi qua bài hỏi.
4. F12 theo byte/item/callback ở cả khi faction rỗng/khác, hướng đúng NPC tiếp theo và đồ còn thiếu, không chỉ hiện khi tangmen. Nếu core byte/dialog cần đổi, RE trực tiếp trước; test thiếu dữ liệu không được gọi là đã kiểm chứng ký danh.

## Hoàn thành khi

- [ ] Một luồng Lua qua đủ bốn NPC/bài hỏi, byte 0→20→60→80→127, đúng item/danh vọng và giữ byte khác.
- [ ] Test sai/thử lại/mất và lấy lại từng33/34/35/nộp lặp đạt, không gán task giữa luồng.
- [ ] F12 đúng khi ngoài phái; test Lua/dialog/byte/guide và `cargo test -p gameserver` đạt.

## Ngoài phạm vi

Xuất sư/trở về, nhiệm vụ90, ký danh phái khác và thiết kế câu hỏi mới.
