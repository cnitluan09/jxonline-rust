---
status: blocked
type: task
priority: 2
parent: 0fcr
deps: [y0a9, gftg, 27pu, gpiv, g1p9]
owner:
---

# [Kỹ năng] Hoàn thiện đường buff chủ động theo Lua

## Bối cảnh

Bị chặn bởi PR #132 chưa merge: PR này cung cấp đường hồi phục theo lifereplenish_v cho 269 và module replenishment. Sau khi PR merge, đọc lại code và đổi status sang open; các deps trong tasks vẫn phải done trước khi nhận.

`cast` trong `bins/gameserver/src/listen/commands.rs` còn hồi tức thời viết cứng cho 93/269/332/712 và 89, đồng thời nhánh fallback hồi HP và đầy stamina khi không tìm thấy buff. `g1p9` sở hữu hành vi 93/89/332, PR #132 sở hữu 269; task này tích hợp đường dùng chung sau các phần đó, không làm trùng công thức kỹ năng.

## Việc cần làm

1. RE trực tiếp `KSkill::CastInitiativeSkill` (`0x08107a10`), `CanCastSkill` (`0x08101010`), các nhánh immediate/state/replenishment và caller trong `re/dump/jx_linux_y`. Mã giả đầu mối ở `re/dump/src/KSkill.c`. Xác minh thứ tự ReceiveDamage/SetStateSkillEffect/SetImmediately, thời gian và quan hệ mục tiêu; ghi `RE.md`. Chỉ giữ core SHXT.
2. Sau khi PR #132 merge, đối chiếu implementation thực tế (PR còn dùng bố cục listen.rs cũ) và dùng chung replenishment; không sao chép một bộ timer cho 269. Dùng đường 93/89/332 đã được `g1p9` hoàn tất, giữ các golden case và test Lua của task đó.
3. Chuyển buff chủ động đủ điều kiện SHXT sang thuộc tính từ Lua VM trong `data/client/script/skill/` và định nghĩa `data/client/settings/skills.txt`. Không dịch công thức Lua thành Rust và không dùng ID để chọn phần trăm hồi chung. Tái sử dụng chốt mục tiêu/vũ khí, chi phí, cadence và state từ các deps.
4. Tích hợp target self/ally/enemy theo hành vi gốc đã RE, áp dụng state/immediate effect đúng đối tượng. Bảo đảm buff cấp thấp bị từ chối không thay bonus; lỗi cast không mất tài nguyên hoặc ghi timer ngoài quy tắc gốc.
5. Xóa nhánh hồi HP/stamina mặc định và các nhánh hồi viết cứng đã có implementation thay thế. Với skill không được hỗ trợ/thiếu Lua, trả lỗi rõ; không tái tạo 712 hay kỹ năng hậu SHXT chỉ để xóa một nhánh cũ.
6. Test xuyên suốt buff SHXT của nhiều phái, mục tiêu hợp lệ/sai quan hệ/ngoài tầm, cấp thấp ghi đè, hết tài nguyên, cooldown, Lua lỗi; kiểm tra hồi theo nhịp của 269 và các trường hợp 93/89/332 sau tích hợp. Phối hợp task `fdtu` về ID 150 (ID không phải cấp 150), không nhận các giá trị/curses riêng của task đó.

## Hoàn thành khi

- [ ] PR #132 đã merge, deps đã done và bằng chứng RE trực tiếp được ghi trong `RE.md`.
- [ ] Buff dùng Lua và các đường kiểm tra chung; không còn fallback hồi HP/stamina hoặc công thức hồi theo ID thuộc phạm vi SHXT đã hỗ trợ.
- [ ] Hồi quy 269 và golden case của `g1p9` đạt sau tích hợp, không nhân đôi timer/replenishment.
- [ ] Test self/ally/enemy, ngoài tầm, cấp thấp, chi phí, cooldown và lỗi Lua đạt.
- [ ] `cargo test -p gameserver` đạt; chỉ tick gameplay đã thật sự chạy kiểm tra.

## Ngoài phạm vi

Giá trị riêng của 93/89/332 (`g1p9`), triển khai 269 của PR #132, sát thương (`i4jf`), hình học (`85l6`), skill 120/150+ và mọi hệ hậu SHXT.
