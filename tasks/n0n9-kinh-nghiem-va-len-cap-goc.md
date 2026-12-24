---
status: open
type: task
priority: 2
parent: mxyx
deps: []
owner:
---

# [Chỉ số] Kinh nghiệm dư và luồng lên cấp gốc

## Bối cảnh

`CharacterStats::add_exp` trong `bins/gameserver/src/player.rs` giữ EXP dư và dùng vòng while để lên nhiều cấp trong một lần cộng. `shift_level` cập nhật điểm, max tài nguyên và EXP cấp tiếp; Lua và thưởng chiến đấu có thể dùng các đường khác nhau.

Mã giả lưu sẵn của `KPlayer::LevelUp` đặt m_nExp về 0 ở đầu; `DirectAddExp` kiểm tra ngưỡng rồi gọi LevelUp một lần. Phải xác minh cả AddExp, phân phối tổ đội và Lua trước khi áp cùng quy tắc cho mọi nguồn EXP; không nhập giới hạn cấp hoặc chuyển sinh từ 6.0 vào SHXT.

## Việc cần làm

1. RE trực tiếp `re/dump/jx_linux_y` bằng REA/Ghidra: `KPlayer::LevelUp` (0x080c8f30), `DirectAddExp` (0x080c95e0), `AddExp` (0x080c9ba0) và các Lua API cấp EXP/cấp nhân vật đang hỗ trợ. Đầu mối: `re/dump/src/KPlayer_exp.c`. Ghi `RE.md` thứ tự cập nhật, dư EXP, số lần lên cấp trên mỗi loại yêu cầu, kiểu INT64 và các giới hạn SHXT.
2. Đối chiếu `data/client/settings/npc/player/level_exp.txt`, `level_add.txt` với PlayerTables/next_exp/shift_level. Chỉ đổi giữ/xóa EXP và số lần lên cấp theo chứng cứ; không đổi công thức thưởng theo chênh cấp, tổ đội hay dữ liệu phần thưởng Lua trong task này.
3. Rà caller chiến đấu, team/share, Lua AddExp/DirectAddExp và set_level. Phân biệt cộng EXP với lệnh đặt cấp; bảo toàn mục tiêu/thông báo/số điểm và HP/MP/stamina của từng đường. Kiểm tra save/reload và không nhân đôi thưởng do xử lý lại cùng sự kiện.
4. Test ngưỡng thiếu 1/đúng/vượt, lượng đủ vượt nhiều cấp, tại giới hạn hiện có, giá trị lớn và 0/âm theo luồng gốc. Kiểm tra điểm tiềm năng/kỹ năng, kháng/max tài nguyên sau lên cấp và thông báo nhiệm vụ đúng một lần. Không thay giới hạn cấp SHXT chỉ để khớp hằng 200 của binary 6.0.

## Hoàn thành khi

- [ ] RE trực tiếp và `RE.md` xác nhận quy tắc EXP dư theo từng nguồn và luồng đặt cấp.
- [ ] Test dưới/đúng/vượt ngưỡng và khoản lớn đủ nhiều cấp đạt, không chỉ test một lần tăng nhỏ.
- [ ] Test Lua/chiến đấu/tổ đội, điểm và max tài nguyên/save-reload đạt theo các luồng đã xác minh.
- [ ] Giới hạn cấp hiện có và phần thưởng Lua không bị mở rộng; `cargo test -p gameserver` đạt.

## Ngoài phạm vi

Cân bằng EXP/drop, thay công thức chia tổ đội, phần thưởng nhiệm vụ, chuyển sinh và nâng giới hạn cấp.
