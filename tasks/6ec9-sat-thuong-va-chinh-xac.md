---
status: open
type: task
priority: 2
parent: mxyx
deps: []
owner:
---

# [Chỉ số] Sát thương vật lý và chính xác cơ bản

## Bối cảnh

`damage_min/max` trong `bins/gameserver/src/player.rs` cộng scaling_stat/5 + 1 và áp dmg_pct lên cả base damage lẫn flat_dmg. Đường tay không đang dùng strength; ranged dùng dexterity. `attack_rating` cộng eb.ar trước khi nhân eb.ar_pct. Đây là các điểm cần xác minh, không phải công thức đích được phép suy đoán.

Epic `i4jf` sở hữu AppendSkillEffect/sát thương kỹ năng; task này chỉ sửa chỉ số cơ bản đưa vào pipeline đó, không sửa hiệu ứng hay hệ số riêng của skill.

## Việc cần làm

1. RE trực tiếp `re/dump/jx_linux_y` bằng REA/Ghidra: `KPlayer::SetNpcPhysicsDamage` (0x080c38a0), `SetNpcAttackRating` (0x080c3860), `SetBaseAttackRating` (0x080bf640) và các hàm cập nhật strength/dexterity. `re/dump/src/KPlayer_exp.c` có caller nhưng chưa chứa đầy đủ các hàm tính này; phải decompile, ghi `RE.md` thứ tự cộng/nhân/làm tròn, min/max và loại vũ khí.
2. Đối chiếu dữ liệu cơ bản client trong `data/client/settings/npc/player/` và thuộc tính trang bị/skill đã áp vào EquipBonuses. Phân biệt base/flat/% và chỉ số gốc/hiện tại; không đổi đồng thời parser hoặc giá trị Lua để ép khớp một kết quả.
3. Sửa damage_min/max và attack_rating theo công thức đã xác minh. Bao phủ tay không, cận chiến, tầm xa, vũ khí hỏng, cộng strength/dex, flat/% dương/âm và thứ tự làm tròn. Kiểm tra nơi snapshot missile, PvE/PvP và stat_line dùng cùng đầu vào, không cộng bonus hai lần.
4. Giữ sát thương tối thiểu, kháng và tỷ lệ trúng đã được các task combat hoàn tất; chỉ đổi nếu lỗi bắt nguồn trực tiếp từ chỉ số cơ bản với bằng chứng mới. Phối hợp i4jf, `gwc4`/PR #194 về bị động để không bỏ hoặc nhân đôi bonus Lua.

## Hoàn thành khi

- [ ] RE trực tiếp và `RE.md` ghi công thức damage/AR, thứ tự flat/% và quy tắc tay không/cận/xa.
- [ ] Test phân biệt thứ tự cộng/nhân và làm tròn với số không chia hết đạt; không chỉ kiểm tra số 0.
- [ ] Test vũ khí hỏng, thay đồ và bonus chỉ số đạt; stat_line và snapshot PvE/PvP nhất quán.
- [ ] Hồi quy combat hiện có và `cargo test -p gameserver` đạt; không sửa hệ số skill riêng.

## Ngoài phạm vi

AppendSkillEffect, công thức kỹ năng/Lua, kháng/trọng kích/chí mạng và cân bằng trang bị.
