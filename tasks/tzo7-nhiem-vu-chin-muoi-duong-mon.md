---
status: open
type: task
priority: 2
parent: bdwa
deps: [pf5d, 78ea, f954]
owner:
---

# [Đường Môn] Task123 và thưởng ở NPC Thiên Nhẫn

## Bối cảnh

Nguồn dưới script/: `西南北区/江津村/职能npc/tmnpc13/tmnpc13.lua`, `西南北区/唐门/祭祖厅/npc/tmnpc08/tmnpc08.lua`, `中原北区/天忍教/天忍教室内3/npc/trnpc08/trnpc08.lua` và producer trong manifest. Nhận tại tmnpc13 khi cấp>=90, byte 1 task 37=127, repute level>=5, chưa làm và ngoài tangmen; callback còn kiểm tra camp/task 75.

trnpc08 mới cấp 339/302/342 ở cấp 1, 351 theo AddMagic mặc định0 rồi task 123=75; nhánh không được skill về 70. Sau đó về tmnpc08 mới chốt255/245 và thưởng khác. Trả ở NPC Đường Môn một lần không thể thay hai giai đoạn này.

Thuộc epic `bdwa`. Giữ nhiệm vụ trong Lua VM; không viết nhánh Rust theo ID/tên NPC để thay script. Nếu cần sửa core, xác minh trực tiếp `re/dump/jx_linux_y` qua REA/Ghidra 12.2 và ghi RE.md trước khi đổi hành vi. Ưu tiên client SHXT; dùng file server khi client thiếu phải báo người dùng chính xác file/lý do trước khi đọc. Không commit runtime data, dùng công cụ đồng bộ tái lập và giữ phái khác. Thiếu nguồn hoặc script gốc gây kẹt phải ghi rõ; hỏi trước khi đổi luật.

## Việc cần làm

1. Truy đủ mốc10/20/30/40/50/60, item 379/380/377, producer địch/obj và nhánh lấy lại. Không tự đặt kill/timer/địch bằng Rust hoặc SetTask để bỏ qua. Giữ chốt ngoài phái: tmnpc08 ưu tiên nhánh nhiệm vụ khi faction==tangmen nên thứ tự cần được chứng minh trước khi kết hợp trở về.
2. Test nhánh skill ở trnpc08 dựa task 2>=70*256 và !=75*256: chỉ thêm 339/302/342 cấp 1 và351 cấp 0 nếu chưa có; giữ cấp/EXP skill cũ, xóa 377, về 75. Nhánh khác không cấp skill, về 70. Loại lời gọi CheckIsCanGet150SkillTask và menu/hook150 khỏi đường được hỗ trợ mà vẫn đi tới 75, không chỉ xóa AddMagic.
3. Trở lại tmnpc08 để75→255 hoặc70→245, xác minh tiền/danh vọng thực tế và trả lặp không nhân đôi. tmnpc13 có điều kiện `<255` vẫn bao gồm245: phân biệt thoại sau hoàn tất với tiến trình thực; F12 dừng ở245/255, không tự thay luật nếu chưa chứng minh lỗi cần sửa.
4. Giữ nhiệm vụ Thiên Nhẫn/task 1003/4/21 trong trnpc08, task 2 cấp 30 trong tmnpc08 và cấp 50/task 51 ở các NPC chung. Đi qua main và lựa chọn thực sự hiển thị, không gọi callback nhận thưởng trực tiếp để né ưu tiên task 1003/nhiệm vụ khác. Bản vá không chép đè toàn file hoặc vô tình cấp skill cho người sai nhánh; kiểm tra diff/smoke-load và hồi quy có sẵn của các phái đó.
5. F12 theo task 123/item khi ngoài phái, chỉ đúng Thiên Nhẫn ở bước cấp skill rồi Đường Môn ở bước chốt. Test dưới/đủ cấp danh vọng5 bằng API gốc, cấp/byte/faction/camp/task 75, mất thư/sách và lấy lại, chết/rời map/save-reload, gọi lại từng bước. Hai kết thúc dùng luồng riêng, không bắt một nhân vật nhận cả hai.

## Hoàn thành khi

- [ ] Task123 đi qua producer/đối thoại thật tới 255 và245 trên các luồng riêng, không gán task/faction giữa chừng.
- [ ] Skill339/302/342 cấp 1 và351 cấp 0 chỉ cấp ở trnpc08 nhánh hợp lệ, giữ kỹ năng cũ; tiền/item/danh vọng không lặp.
- [ ] Bỏ hook150 nhưng vẫn đi75→255 đúng; taskThiên Nhẫn/nhánh khác trong file chung được bảo toàn.
- [ ] F12 đúng NPC/vị trí từng giai đoạn, danh vọng dưới/đủ ngưỡng và save/reload được kiểm tra; `cargo test -p gameserver` đạt.

## Ngoài phạm vi

Viết lại nhiệm vụ Thiên Nhẫn/task 51, công thức skill/đạn và hệ120/150.
