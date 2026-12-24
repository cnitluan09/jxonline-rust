---
status: open
type: task
priority: 2
parent: 09wz
deps: [d5vh, 4da3, h0r1, wgwz, 1vsf]
owner:
---

# [Cái Bang] Hành trình liên tục và hồi quy F12

## Bối cảnh

Các task trước kiểm tra từng đoạn. Epic 09wz cần một nhân vật hệ Hỏa đi từ nhập môn đến thưởng 90 bằng Lua, không Thẻ Admin hay sửa task giữa chừng, và F12 đúng xuyên suốt. Đường ký danh/90 có điều kiện không ở Cái Bang, nên phải chọn thứ tự xuất sư/ký danh/trở về theo script đã đối chiếu, không dùng fixture bỏ qua xung đột điều kiện.

Tham chiếu epic `09wz`. Chạy Lua gốc qua VM; không viết logic nhiệm vụ trong Rust. Core nào cần sửa phải được xác minh trực tiếp từ `re/dump/jx_linux_y` bằng REA/Ghidra 12.2 trước và ghi `RE.md`. Ưu tiên client SHXT 2006; nếu phải đọc/dùng script server thì báo người dùng chính xác file và lý do client thiếu. Không commit data runtime; mọi chỉnh sửa dữ liệu phải có script đồng bộ chạy lại được và kiểm tra không làm hỏng phái khác.

## Việc cần làm

1. Viết integration test dựa trên hạ tầng `bins/gameserver/src/cuiyan_quest_tests.rs`, Lua VM, world/map và quest_guide. Cho phép chuẩn bị cấp/tiền/trang bị đầu bài và mô phỏng kill/loot/talk/trap qua sự kiện thật; không gọi SetTask bằng tay hoặc gán faction để đi qua một đoạn. Tăng cấp bằng API hợp lệ khi cần mở đoạn kế tiếp và kiểm tra điều kiện chưa đủ trước đó.
2. Chạy nhập môn và nhiệm vụ 10/20/30/40/50, rồi kiểm chứng thứ tự hợp lệ xuất sư → ký danh → nhiệm vụ 90 khi faction rỗng → trở về. Không đặt trở về trước bước nhận/trả 90 vì các NPC đang phân nhánh theo faction; phải đối chiếu lại mọi callback của gốc trước khi chốt test. Test các nhánh cần thứ tự khác bằng hành trình riêng; không đổi điều kiện Lua chỉ để một test tuyến tính đi qua được. Hành trình chính của cựu đệ tử Cái Bang phải tới nhánh kỹ năng 255; nhánh danh vọng 245 dùng hành trình/fixture riêng đúng điều kiện, không buộc cùng một nhân vật nhận cả hai thưởng loại trừ nhau. Không dùng việc phải có hai kết thúc làm lý do gán task thủ công.
3. Sau mỗi sự kiện kiểm tra task/item/skill/faction/camp và mục tiêu F12 cùng map/tọa độ/tầng. Có save/reload giữa đoạn, đối thoại lặp, item thiếu/lấy lại theo gốc và không rơi vào nhánh hậu SHXT.
4. Chạy trong game từ nhân vật mới theo cùng hành trình, ghi kết quả vào task/PR và chỉ tick những bước đã thực sự quan sát. Nếu chưa thử game hoặc thiếu dữ liệu, giữ checklist tương ứng chưa tick và báo rõ; không coi unit test thay cho kiểm tra trong game.
5. Chạy bộ test gameserver và công cụ đồng bộ Cái Bang, kiểm tra dữ liệu phái khác không bị thay, skill120/150 không xuất hiện. Dữ liệu thiếu có thể skip rõ theo quy tắc repo, nhưng không được gọi skip là đã kiểm chứng end-to-end.

## Hoàn thành khi

- [ ] Một test đi liên tục từ nhập môn đến thưởng kỹ năng 90 (255), kiểm tra cả bước trở về hợp lệ, không Thẻ Admin/SetTask thủ công. Nhánh 245 được kiểm tra riêng, không nhận hai kết thúc trên cùng một nhân vật.
- [ ] F12 được kiểm tra sau mỗi bước, cả khi xuất sư/không ở phái; save/reload và nộp lặp đạt.
- [ ] Đã đi thử trong game và ghi đủ bước/kết quả, không chỉ chạy unit test.
- [ ] Bộ test gameserver và test đồng bộ đạt; không tick yêu cầu mà dữ liệu thiếu hoặc chỉ skip.

## Ngoài phạm vi

Thay phần thưởng, mở kỹ năng 120/150, rewrite Lua thành Rust hoặc sửa nhiệm vụ phái khác.
