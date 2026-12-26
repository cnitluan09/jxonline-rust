# Kiểm thử trong client — tiếp tục chuỗi Võ Đang

Đây là phiên chơi thực trên client/server đã mở, cùng nhân vật QA có trang bị được người dùng chuẩn bị. Agent thao tác tiếp phần nhiệm vụ 20; sau đó người dùng điều khiển game, agent chỉ quan sát, chụp ảnh và đối chiếu tiến độ lưu. Không gán task, vật phẩm nhiệm vụ hoặc gọi thẳng callback bằng công cụ.

Role đã có cấp 100 và kỹ năng qua Admin trước phiên này. Kết quả dùng để xác minh đường nhiệm vụ/hội thoại/F12, không chứng minh chơi lên cấp hoặc luyện kỹ năng từ đầu.

## Nhiệm vụ cấp 20

- Đem đạo bào rách đến Chủ Tạp hóa Tương Dương; F12 chỉ đúng NPC (203,203). Tìm đường đúng ô NPC báo không tìm thấy đường, nhưng đi ô kế bên (202,203) rồi bấm NPC đối thoại được.
- Qua hội thoại, F12 đổi sang đánh sói hoang và tìm Thiên Tàm.
- Đến Hỏa Lang động. Xuống ngựa bằng M để dùng Thiên Địa Vô Cực; chọn đúng sói hoang nhiệm vụ có tên `野狼`, cấp 30. Hạ quái và nhận thông báo cứu con trai Chủ Tạp hóa, được 1 Thiên Tàm.
- Về tạp hóa, qua các trang thoại nhận Thiên Tàm Đạo Bào đã vá. F12 chuyển sang giao áo về Diêu Thạch Môn ở Phụ Mẫu điện.
- Người chơi giao áo: snapshot lưu tại map 81 cho thấy task 5 = **7680**; các vật phẩm 66/67/68 đều 0. Nhiệm vụ 20 hoàn thành. Snapshot cho thấy 159 có cấp 0; nhân vật đã được chuẩn bị trước nên không dùng riêng trạng thái kỹ năng để chứng minh phần thưởng mới.

[Snapshot sau chặng 20, không có thông tin tài khoản](gameplay/progress-after-20.json).

### F12 trước khi giao áo rách

![Đạo bào rách](gameplay/20-robes-f12.png)

### F12 sau hội thoại tạp hóa

![Mục tiêu sói hoang](gameplay/20-wolves-f12.png)

### Hạ sói hoang và nhận Thiên Tàm

![Thiên Tàm](gameplay/20-thien-tam-f12.png)

### Nhận áo đã vá

![Trả áo về Phụ Mẫu điện](gameplay/20-return-robe-f12.png)

## Nhiệm vụ cấp 30

Đã thấy task 5 = 7700 và timer 2 đang chạy. Người chơi đã đến map 90 Phục Ngưu Sơn Đông; ảnh F12 cho thấy 0/5 Họa Mi thảo, còn 716 phút và đủ sáu vị trí quái. Sau đó thu thập đủ 5 cây: dữ liệu lưu có vật phẩm 133 = 5; F12 chuyển sang quay về gặp Từ Đại Nhạc ở Thập Phương điện để nộp trước khi hết giờ. Đã xác nhận người chơi trả nhiệm vụ cho Từ Đại Nhạc: ảnh client tại Thập Phương điện hiện thông báo phong Tuần Sơn Đạo Nhân, học Bát Cập Nhi Phục/Kiếm Phi Kinh Thiên; F12 chuyển sang **có thể nhận nhiệm vụ cấp 40**, gặp Chu Vân Tuyền tại Võ Đang Sơn (219,192). Dữ liệu lưu: **task 5 = 10240**, vật phẩm **133 = 0**, **timer_task_id = 0**, **timer_rest_frames = 0**.

Kỹ năng 164/158 có cấp 0 cả trước và sau trả; nhân vật đã được chuẩn bị bằng Admin. Không tick riêng điều kiện cấp mới/nâng cấp kỹ năng chỉ từ thông báo hội thoại. Script NPC gọi `add_wd(40)`; bảng kỹ năng chỉ `AddMagic` nếu `HaveMagic` trả -1.

[Snapshot sau chặng 30, không có thông tin tài khoản](gameplay/progress-after-30.json).

![Trả nhiệm vụ 30, thông báo thưởng và F12 mở chặng 40](gameplay/30-complete-f12.png)

![F12 Họa Mi thảo và thời gian còn lại](gameplay/30-herbs-start-f12.png)

![Đủ 5 cây và F12 chuyển sang trả nhiệm vụ](gameplay/30-herbs-five-f12.png)

## Các chặng tiếp theo

Chỉ đánh dấu khi quan sát được kết quả nhiệm vụ trong client và đối chiếu tiến độ lưu; không suy ra từ test tự động hoặc từ kỹ năng đã được cấp qua Admin. Chưa tick điều kiện đi hết chuỗi tới thưởng 90.
