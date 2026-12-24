---
status: open
type: task
priority: 2
parent: hrw7
deps: [16v7, lteo, prg8, yzzr, d488]
owner:
---

# [Thiếu Lâm] Hành trình liên tục và thử F12 trong game

## Bối cảnh

Các task trước kiểm tra từng đoạn. Epic hrw7 cần một nhân vật hệ Kim đi hết từ nhập môn tới thưởng 90 bằng Lua, không Thẻ Admin hoặc gán task/faction giữa chừng, F12 đúng sau mỗi bước. Luồng ký danh/90 có chốt ngoài phái; cần đối chiếu thứ tự xuất sư→ký danh→90→trở về, không trở về trước rồi bỏ chốt faction để ép test.

Thuộc epic `hrw7`. Giữ logic nhiệm vụ trong Lua VM, không chuyển thành nhánh Rust theo tên NPC. Core cần sửa phải xác minh trực tiếp `re/dump/jx_linux_y` bằng REA/Ghidra 12.2 trước, ghi hàm/địa chỉ và kết luận vào RE.md. Ưu tiên nguồn client SHXT 2006; nếu dùng file server vì client thiếu, báo người dùng chính xác file/lý do trước khi đọc. Không commit runtime data; dùng công cụ đồng bộ chạy lại được, giữ phái khác. Thiếu nguồn hoặc gốc gây kẹt phải ghi rõ; hỏi trước khi đổi luật gốc.

## Việc cần làm

1. Dùng helper chung `bins/gameserver/src/quest_walk.rs` (data, Walk, QuestMaps), đã có trên main từ c597880; tham khảo cách dùng trong cuiyan_quest_tests.rs và wudang_quest_tests.rs. Không sao chép helper riêng hoặc khôi phục bản Walk cũ trong test Thúy Yên. Cho phép chuẩn bị cấp/tiền/trang bị và danh vọng đầu bài bằng API hợp lệ; ghi rõ mức danh vọng, giữ nguyên luật gốc rồi đi dialog/kill/loot/obj/trap qua sự kiện thật, tăng cấp bằng API hợp lệ khi cần. Không gọi SetTask/SetTaskTemp/gán faction để thay giải nhiệm vụ hoặc trả lời bài hỏi.
2. Đi qua nhập môn,10/20/30/40/50, xuất sư, ký danh,90 nhánh kỹ năng255 và trở về theo thứ tự đã chứng minh hợp lệ. Hai kết thúc245/255 kiểm tra bằng luồng riêng; không bắt cùng một nhân vật nhận hai thưởng loại trừ nhau.
3. Trước khi nhận nhiệm vụ 90, xác nhận mức danh vọng hiện tại qua API/Lua gốc và kiểm tra đủ ngưỡng cấp danh vọng 5. Có case ngay dưới ngưỡng bị từ chối; không đặt task 122 để thay bước nhận hoặc hạ điều kiện danh vọng để test đi qua. Sau mỗi sự kiện kiểm tra task/item/skill/camp/faction và mục tiêu F12/map/tầng/tọa độ. Bao phủ quiz đúng/sai/thử lại, item mất/lấy lại theo gốc, save/reload và đối thoại lặp. Không chỉ chuẩn bị fixture mỗi đoạn rồi gọi là một hành trình liên tục.
4. Thử từ nhân vật mới trong game theo cùng hành trình, ghi từng đoạn/kết quả vào task/PR và chỉ tick phần đã quan sát; test tự động không thay cho bước thử game. Nếu chưa thử, giữ điều kiện đó chưa tick và báo rõ.
5. Chạy test gameserver và công cụ đồng bộ; giữ các phái khác và không mở skill 709/1055/1056 hoặc menu 120/150. Thiếu dữ liệu có thể skip rõ theo repo nhưng không coi skip là đã kiểm chứng end-to-end hoặc bộ test đã đạt đầy đủ.

## Hoàn thành khi

- [ ] Một test đi liên tục từ nhập môn tới thưởng kỹ năng90 và trở về, không Thẻ Admin/gán task/biến tạm/faction thủ công giữa đoạn.
- [ ] F12 đúng sau mỗi bước; nhánh 245 kiểm tra riêng, save/reload/nộp lại/quiz và danh vọng dưới/đủ ngưỡng được kiểm tra.
- [ ] Đã đi thử trong game từ nhân vật mới và ghi đủ kết quả; phần chưa thử chưa tick.
- [ ] Test gameserver và đồng bộ đạt; không gọi skip là kiểm chứng gameplay.

## Ngoài phạm vi

Cân bằng phần thưởng/skill, mở hệ hậu SHXT, sửa nhiệm vụ phái khác hoặc viết lại Lua bằng Rust.
