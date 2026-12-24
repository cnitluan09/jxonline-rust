---
status: open
type: task
priority: 2
parent: 0fcr
deps: []
owner:
---

# [Kỹ năng] Chi phí thi triển theo dữ liệu SHXT

## Bối cảnh

`SkillDef::mana_cost` trong `bins/gameserver/src/player.rs` suy chi phí từ cấp yêu cầu. `mana_cost_at_level` đọc `skill_cost_v` nhưng vẫn quay về công thức này; `cast` trong `listen/commands.rs` còn gọi trực tiếp `mana_cost`. Các đường đánh thường/PvP và thi triển chưa dùng chung quy tắc trừ tài nguyên.

Đối chiếu `data/client/settings/skills.txt`: 704 dòng, 685 dòng `SkillCostType=0`, 18 dòng loại 2, một dòng loại 1 (kỹ năng 210, `CostValue=50`); 251 dòng khai báo `skill_cost_v` (255 ô LvlSetting, có dòng khai báo lặp). Chưa kết luận loại 1/2 tương ứng tài nguyên nào chỉ từ con số trong bảng. Không lấy dữ liệu của bản server đời sau để điền phần thiếu.

## Việc cần làm

1. Trước khi sửa hành vi, mở `re/dump/jx_linux_y` bằng REA/Ghidra và xác minh `KNpc::Cost` (`0x080903f0`), `KNpc::DoSkill` (`0x0809c320`), `KSkill::GetSkillCost` (`0x08107e70`), `GetSkillCostType` (`0x08107e80`), `AddMagicAttribute` (`0x081023e0`). Ghi vào `RE.md` ánh xạ loại chi phí, so sánh ở biên tài nguyên bằng chi phí, thứ tự kiểm tra/trừ và cách xử lý giá trị âm/0. Mã giả lưu sẵn trong `re/dump/src/KSkill.c`, `KNpc_combat.c` chỉ là đầu mối; `KNpc::Cost` cần giải biên dịch trực tiếp.
2. Nạp `SkillCostType`, `CostValue` từ bảng client; lấy giá trị theo cấp qua Lua VM khi có `skill_cost_v`. Xác minh thứ tự ghi đè ở `AddMagicAttribute`, cả khi một dòng có nhiều LvlSetting cùng tên; phân biệt giá trị 0 hợp lệ với trường chưa nạp. Không viết lại biểu thức Lua hoặc suy chi phí theo cấp yêu cầu trong Rust.
3. Dùng chung bước kiểm tra và trừ chi phí cho `cast`, đánh NPC, PvP và đường thi triển khác có gọi `KNpc::Cost` tương ứng. Kiểm tra riêng kỹ năng 210/nhảy trước khi gộp: chỉ áp dụng cùng đường nếu luồng gốc chứng minh điều đó. Kỹ năng thiếu định nghĩa hoặc Lua lỗi phải báo lỗi rõ, không dùng mức mặc định 4/6 hay trừ một phần tài nguyên.
4. Giữ thứ tự kiểm tra điều kiện trước khi trừ; mỗi lần thi triển hợp lệ chỉ trừ một lần, missile con/nhịp hào quang không tự thành lần thi triển mới. Phối hợp PR #132 về `mana_cost_at_level`; không sửa phần hồi phục 269 ở task này.
5. Kiểm tra riêng lệnh `aura` trong `bins/gameserver/src/listen/commands.rs`: hiện lệnh này đặt active_aura và gọi apply_aura_buff_now mà không đi qua đường cast. Truy dấu bản gốc để phân biệt chọn/tắt vòng sáng với thi triển có tiêu hao; dùng cùng quy tắc đã xác minh khi hai lệnh thực hiện cùng một hành động. Không tự thu chi phí ở thao tác chỉ chọn/tắt nếu bản gốc không thu, và không cho đổi từ cast sang aura để né chi phí phải trả.
6. Kiểm thử bằng bảng client và Lua VM thật ở các cấp 1/10/20, thêm trường hợp chi phí 0, thiếu dữ liệu, sát biên tài nguyên và từng loại chi phí. Giới hạn mẫu gameplay trong SHXT (đến kỹ năng 9x).

## Hoàn thành khi

- [ ] Có ghi chép RE trực tiếp xác nhận loại chi phí, biên so sánh và thứ tự trừ trong `RE.md`.
- [ ] Giá trị theo Lua và `CostValue` được kiểm tra, gồm trường hợp 0 và khai báo thuộc tính lặp đúng thứ tự gốc; không còn công thức chi phí theo cấp yêu cầu trong các đường đã chuyển đổi.
- [ ] Test từng loại tài nguyên, thiếu/đủ/vừa bằng chi phí, Lua lỗi và thi triển thất bại không mất tài nguyên đạt.
- [ ] Test các đường cast/aura/đánh NPC/PvP và kiểm tra kỹ năng 210 đạt; không trừ lặp khi tạo missile con.
- [ ] `cargo test -p gameserver` đạt với dữ liệu SHXT cần thiết; ghi rõ test nào chưa chạy.

## Ngoài phạm vi

Công thức hồi phục, sát thương, hình học vùng ảnh hưởng và cadence/cooldown. Không bật kỹ năng 120/150+ hoặc tính năng hậu SHXT.
