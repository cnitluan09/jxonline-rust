---
status: open
type: task
priority: 2
parent: bdwa
deps: [dr0m, mpen, 78ea, f954, tzo7]
owner:
---

# [Đường Môn] Hành trình liên tục và thử F12 trong game

## Bối cảnh

Epic bdwa cần một nhân vật hệ Mộc từ nhập môn đến thưởng 90 bằng Lua, không Thẻ Admin/gán task giữa đoạn và F12 đúng xuyên suốt. Luồng ký danh/90 cần ngoài phái, thưởng 90 ở trnpc08 rồi mới quay tmnpc08; không ép trở về môn phái trước bước90 rồi bỏ chốt faction.

Thuộc epic `bdwa`. Giữ nhiệm vụ trong Lua VM; không viết nhánh Rust theo ID/tên NPC để thay script. Nếu cần sửa core, xác minh trực tiếp `re/dump/jx_linux_y` qua REA/Ghidra 12.2 và ghi RE.md trước khi đổi hành vi. Ưu tiên client SHXT; dùng file server khi client thiếu phải báo người dùng chính xác file/lý do trước khi đọc. Không commit runtime data, dùng công cụ đồng bộ tái lập và giữ phái khác. Thiếu nguồn hoặc script gốc gây kẹt phải ghi rõ; hỏi trước khi đổi luật.

## Việc cần làm

1. Dùng helper chung `bins/gameserver/src/quest_walk.rs` (data, Walk, QuestMaps), ví dụ cuiyan_quest_tests.rs/wudang_quest_tests.rs. Cho phép chuẩn bị cấp/tiền/trang bị/danh vọng đầu bài bằng API hợp lệ và ghi rõ fixture; sau đó đi dialog/kill/loot/obj/trap thật, tăng cấp qua API khi cần. Không tạo bản sao Walk, không gán task/faction/TaskTemp hoặc item để thay giải nhiệm vụ giữa đoạn.
2. Chứng minh hành trình nhập môn→10..50→xuất sư→ký danh→90 nhánhskill75→255→trở về phù hợp mọi điều kiện gốc. Nhánh70→245 chạy luồng riêng; không ép một nhân vật nhận hai kết thúc. Kiểm tra phí thử lại xuất sư và50.000 trở về là hai loại khác, giữ kỹ năng cũ.
3. Sau mỗi sự kiện đối chiếu task/item/skill/camp/faction và F12/map/tầng/tọa độ. Có bài hỏi sai/thử lại, item mất/lấy lại theo gốc, save/reload và đối thoại lặp. Danh vọng phải đủ ngưỡng cấp 5 để nhận 90, có case ngay dưới ngưỡng bị chặn; không hạ luật hoặc đặt task 123 để vượt bước.
4. Chạy hành trình từ nhân vật mới trong game, ghi từng đoạn/kết quả vào task/PR và chỉ tick phần đã quan sát; unit test không thay cho thử game. Nếu chưa thử hoặc thiếu dữ liệu, giữ checklist tương ứng chưa tick.
5. Chạy gameserver, test công cụ đồng bộ và hồi quy vùng script chung Võ Đang/Thiên Nhẫn. Giữ hệ đạn đã có, không cấp 710/1069/hook120/150. Thiếu dữ liệu có thể skip rõ theo repo, nhưng không gọi skip là kiểm chứng end-to-end.

## Hoàn thành khi

- [ ] Một test đi liên tục từ nhập môn tới skill 90/chốt255 và trở về, không Thẻ Admin/gán task/faction/biến tạm thủ công giữa đoạn.
- [ ] F12 đúng sau mỗi bước, hai nơi trả90 và các nhánh phí/bài hỏi/item/save-reload được kiểm tra; nhánh 245 có luồng riêng.
- [ ] Đã đi thử trong game từ nhân vật mới và ghi kết quả từng đoạn; chỉ tick phần thật sự quan sát.
- [ ] Test gameserver/công cụ/hồi quy script chung đạt; không coi skip là kiểm chứng gameplay.

## Ngoài phạm vi

Cân bằng kỹ năng/phần thưởng, sửa nhiệm vụ phái khác, mở hệ hậu SHXT hoặc viết lại Lua bằng Rust.
