---
status: open
type: task
priority: 2
parent: 0fcr
deps: []
owner:
---

# [Kỹ năng] Điều kiện mục tiêu, vũ khí và kiểu thi triển

## Bối cảnh

`SkillDef` trong `bins/gameserver/src/player.rs` đã có các cờ self/ally/enemy nhưng chưa nạp `TargetOnly` và `TargetNoNpc`. `listen/commands.rs` có các chốt vũ khí/ngựa rời rạc. Cần đối chiếu cả cast, đánh NPC và PvP để tránh lọt điều kiện qua đường khác.

Bảng `data/client/settings/skills.txt` có 148 dòng `TargetOnly=1`, hai dòng `TargetNoNpc=1`, không có dòng `TargetObj=1`. Getter `IsTargetObj` trong mã giả không đủ chứng minh server cần một chốt mới cho đồ vật.

## Việc cần làm

1. RE trực tiếp `KSkill::CanCastSkill` (`0x08101010`), `KNpc::DoSkill` (`0x0809c320`), `DoOrdinSkill` (`0x0809c160`) và luồng nhận yêu cầu cast trong `re/dump/jx_linux_y`. Ghi `RE.md` ma trận mục tiêu/tọa độ, quan hệ, tầm xa, vũ khí, ngựa, trạng thái cấm và loại kỹ năng có thể chủ động thi triển.
2. Mã giả `re/dump/src/KSkill.c` cho thấy TargetSelf có thể đổi mục tiêu tọa độ về bản thân, TargetOnly chặn tọa độ khi không có TargetSelf; còn có TargetNoNpc và kiểm tra quan hệ. Xác minh chính xác loại NPC và relation trước khi chuyển sang Rust. Không đưa partner hay CreateNpc đời sau vào phạm vi SHXT.
3. Kiểm tra lại quy đổi `EqtLimit` (tay không, vũ khí cận/xa) và `HorseLimit` với enum/DWARF. Hợp nhất các chốt dùng chung cho cast/attack/PvP nhưng giữ hành vi đặc thù có chứng cứ của từng đường. Bảo đảm lỗi mục tiêu xảy ra trước bước trừ tài nguyên.
4. Nạp các cờ cần thiết từ dữ liệu SHXT. Truy dấu cách `TargetObj` được dùng ở client/protocol/server; chỉ thêm hạn chế nếu có bằng chứng server SHXT, không tự tạo đường cast đồ vật. Tương tự, không suy chính sách mục tiêu trung lập từ cờ chỉ có ở bản 6.0.
5. Xác minh dispatch của kỹ năng bị động, aura và buff trước khi chặn cast. Riêng điều kiện style trong DoSkill không đủ để suy ra toàn bộ whitelist chủ động; không dùng danh sách ID viết cứng thay cho luồng gốc.
6. Bao phủ cả lệnh `aura` trong `bins/gameserver/src/listen/commands.rs`, hiện chỉ kiểm tra học skill/còn sống/is_aura trước khi bật trực tiếp. Đối chiếu bản gốc để tách thao tác chọn/tắt và thi triển; các điều kiện tương ứng phải nhất quán với cast, không mở đường né chốt bằng cách đổi lệnh. Không chặn thao tác tắt chỉ vì nhân vật không đủ điều kiện bật.
7. Thêm test ma trận mục tiêu self/ally/enemy, NPC/người chơi/tọa độ, sai vũ khí/ngựa, ngoài tầm, bị cấm và kỹ năng bị động. Phối hợp hình học `85l6` và PR #133, không sửa công thức bán kính/missile của họ.

## Hoàn thành khi

- [ ] RE trực tiếp và `RE.md` xác nhận ma trận mục tiêu, dispatch và cách quy đổi vũ khí/ngựa.
- [ ] Test các cờ TargetOnly/TargetSelf/TargetNoNpc, quan hệ, tọa độ và ngoài tầm đạt.
- [ ] Yêu cầu bị từ chối không trừ tài nguyên hay khởi động cooldown; không đi vòng qua attack/PvP/aura; thao tác chỉ chọn/tắt được kiểm tra theo luồng gốc.
- [ ] Kết luận về TargetObj dựa trên dấu vết thực thi và dữ liệu SHXT, không chỉ getter.
- [ ] `cargo test -p gameserver` đạt; không có skill ID whitelist hoặc hệ partner đời sau mới.

## Ngoài phạm vi

Sát thương, giá trị chi phí, timer/cooldown, hình học AoE và kỹ năng hậu SHXT.
