---
status: open
type: task
priority: 2
parent: mxyx
deps: [uk2n]
owner:
---

# [Chỉ số] Tốc độ nền và kháng ngũ hành theo cấp

## Bối cảnh

`attack_interval_ms` trong `bins/gameserver/src/player.rs` đưa eb.attack_speed/eb.cast_speed vào action_total_frames, chưa thể hiện rõ tốc độ nền. `resistances` cộng nguyên giá trị hệ từ bảng, chưa có hệ số theo cấp. Cần xác minh lại nhận định cũ về tốc độ nền 20/20 và hồi phục trúng đòn 6, không sửa bằng một hằng mới thiếu chứng cứ.

Phụ thuộc `uk2n`: task đó nối attackspeed_v/castspeed_v từ bị động Lua vào nhịp đánh. Task này sở hữu phần nền và kháng hệ; cần giữ các bonus đã làm, không triển khai lại giá trị 252.

## Việc cần làm

1. Mở `re/dump/jx_linux_y` bằng REA/Ghidra và xác minh `KPlayer::SetBaseSpeedAndRadius` (0x080bf6a0), `SetBaseResistData` (0x080c5210), `KLevelAdd::GetFireResist` (0x080db5a0), GetColdResist (0x080db610), GetPoisonResist (0x080db680), GetLightResist (0x080db6f0), GetPhysicsResist (0x080db760). Các hàm này chưa có đầy đủ mã giả lưu sẵn; ghi `RE.md` phần nền, tỷ lệ theo cấp, làm tròn, giới hạn và nhánh SHXT không chuyển sinh.
2. Dùng bảng client `data/client/settings/npc/player/basevalue.ini`, `level_add.txt` và định nghĩa hệ đang được PlayerTables nạp. Phân biệt số khung animation với tốc độ tăng thêm, tốc độ nền với bonus trang bị/Lua. Không đưa tốc độ nền hai lần vào action_total_frames.
3. Áp kháng cơ bản theo cấp đúng công thức đã RE rồi cộng bonus và giới hạn hiện có. Kiểm tra cấp thấp/biên và đủ năm hệ; không sửa kháng tối đa hoặc curse/PK của các task combat đã hoàn tất.
4. Tốc độ nền phải tới các consumer nhịp đánh/thi triển; hồi phục khi trúng đòn phải tới hurt_frames/no_hurt theo gốc. Phối hợp 0fcr/PR #210 (cadence 27pu khi task đó xuất hiện trên main) để tránh sửa hai bộ clock; giữ test uk2n khi chuyển cadence, không nhận phần cooldown của epic đó.
5. Test bảng client, chỉ số nền không đồ, có bonus Lua/trang bị, cấp đổi lên/xuống và save/reload. Nếu một nhận định cũ đã đúng gốc, ghi kết luận có chứng cứ thay vì ép thay code.

## Hoàn thành khi

- [ ] RE trực tiếp và `RE.md` xác nhận tốc độ nền, hồi phục và kháng theo cấp của core SHXT.
- [ ] Test đủ năm hệ ở nhiều cấp và biên làm tròn, cộng bonus trước clamp đúng gốc đạt.
- [ ] Test nhịp vật lý/phép và hồi phục trúng đòn không cộng nền/bonus hai lần; hồi quy uk2n đạt.
- [ ] Đổi cấp, save/reload giữ chỉ số đúng; `cargo test -p gameserver` đạt.

## Ngoài phạm vi

Cooldown và chốt cast của 0fcr, giá trị bị động 252, kháng tối đa và hệ chuyển sinh/partner.
