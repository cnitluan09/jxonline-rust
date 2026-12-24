---
status: open
type: task
priority: 2
parent: 0fcr
deps: [y0a9, gftg, uk2n]
owner:
---

# [Kỹ năng] Nhịp hành động và cooldown theo khung

## Bối cảnh

`listen/commands.rs` dùng `Instant` và ngưỡng 85%/tối thiểu 150 ms ở một số đường đánh, trong khi cast thông thường chưa có chốt chung. `SkillDef` đã nạp `TimePerCast`/`TimePerCastOnHorse` nhưng chưa áp dụng đầy đủ. Bảng client có 275 dòng `TimePerCast` khác 0.

Phụ thuộc `uk2n` vì task đó nối attackspeed_v/castspeed_v từ Lua vào `compute_equip_bonuses`/`attack_interval_ms`. Khi chuyển cơ chế thời gian phải giữ đầu vào và hồi quy của uk2n; không triển khai lại công thức/chỉ số riêng của 252.

Nhịp hành động của nhân vật và cooldown từng kỹ năng là hai ràng buộc khác nhau; đổi kỹ năng không được trở thành cách vượt nhịp hành động.

## Việc cần làm

1. Mở `re/dump/jx_linux_y` bằng REA/Ghidra và RE trực tiếp `KNpc::DoSkill` (`0x0809c320`), `DoOrdinSkill` (`0x0809c160`), `SetNextSkillCastTime` (`0x0809b720`), `KSkillList::CanCast` (`0x080fc680`), `CheckCD` (`0x080fc600`), `SetNextCastTime` (`0x080fc780`), `KSkill::GetDelayPerCast` (`0x08107e90`). `SetNextSkillCastTime` chưa có mã giả lưu sẵn, cần giải biên dịch. Ghi `RE.md` thời điểm bắt đầu, tốc độ đánh/thi triển, ngựa, loại kỹ năng và chính sách lỗi.
2. Mã giả `re/dump/src/KSkillList.c` kiểm tra `now < NextCastTime`, ghi hạn `now + delay`, có `LastCastDelay`; tại đúng hạn có thể cast. Xác minh độ rộng/tràn DWORD và các sửa đổi delay từ Lua trước khi chọn phép toán Rust.
3. Dùng thời gian mô phỏng của world (18 khung/giây) cho ràng buộc tương ứng trong bản gốc; bỏ hệ số 0.85/150 ms ở đường đã được thay thế. Không lấy một mốc Instant chung làm cooldown mọi skill và không bỏ nhịp hành động khi đổi skill.
4. Nối sau kiểm tra `gftg` và chi phí `y0a9`: mỗi yêu cầu được chấp nhận chỉ ghi timer và trừ chi phí một lần theo đúng thứ tự gốc. Yêu cầu sai, thiếu tài nguyên hoặc đang cooldown không làm thay đổi timer/tài nguyên ngoài hành vi đã RE. Missile con và pulse aura không khởi động cast mới.
5. Kiểm tra lệnh `aura` bên cạnh cast/attack/PvP: xác minh thao tác chọn/tắt có đi qua nhịp hành động/cooldown trong bản gốc hay không. Nếu có, dùng cùng chốt; nếu không, giữ ngoại lệ có chứng cứ và bảo đảm đổi lệnh không tạo lần thi triển/pulse miễn phí ngoài lịch.
6. Test gửi dồn cùng khung, trước/đúng/sau hạn, đổi xen kẽ kỹ năng, TimePerCast=0, trên/dưới ngựa và thi triển thất bại. Dùng clock khung điều khiển được; không dùng sleep để chứng minh cadence.

## Hoàn thành khi

- [ ] Có RE trực tiếp về nhịp hành động, cooldown từng skill, ngựa, đơn vị khung và biên timer trong `RE.md`.
- [ ] Test spam cast/attack/PvP/aura và đổi skill không vượt cadence gốc đạt.
- [ ] Test trước/đúng/sau hạn, delay 0 và timer theo ngựa đạt bằng clock xác định.
- [ ] Test lỗi mục tiêu/chi phí không ghi timer sai hoặc trừ lặp đạt; missile con/aura không tạo cast mới.
- [ ] Hồi quy tốc độ từ Lua của `uk2n` đạt sau khi đổi clock/cadence, không mất hiệu lực attackspeed_v/castspeed_v.
- [ ] `cargo test -p gameserver` đạt.

## Ngoài phạm vi

Cân bằng tốc độ, công thức sát thương và thay đổi thời gian Lua. Không tự đặt cooldown tối thiểu khi dữ liệu hợp lệ bằng 0.
