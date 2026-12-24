---
status: open
type: task
priority: 2
parent: 0fcr
deps: []
owner:
---

# [Kỹ năng] Nhịp phát vòng sáng theo bản gốc

## Bối cảnh

`npc_missing_poison` trong `bins/gameserver/src/aura.rs` khiến `tick_auras` phát thêm khi một NPC chưa có độc, ngoài điều kiện khung chia hết cho 10. Việc một mục tiêu mới vào vùng không đủ chứng minh được phép phát thêm ngoài lịch gốc.

Task này chỉ xử lý lịch phát. Hình học AoE đang thuộc `85l6`/PR #196; khả năng hồi phục 93/89/332 thuộc `g1p9`. Không nhận lại các phạm vi đó.

## Việc cần làm

1. RE trực tiếp `KNpc::CastAura` (`0x0809f4a0`), `ProcessState` (`0x0809f6f0`) và các caller trong `re/dump/jx_linux_y`. Hai hàm này cần giải biên dịch, không chỉ suy từ mã Rust. Xác minh chu kỳ, pha theo world hay theo nhân vật/state, thời điểm bật/tắt và vùng an toàn; ghi vào `RE.md`.
2. Thay điều kiện phát thêm `npc_missing_poison` bằng lịch gốc đã xác minh. Không mặc định giữ `world_frame % 10` nếu bản gốc dùng pha riêng. Mục tiêu mới vào vùng nhận tác dụng ở nhịp hợp lệ kế tiếp, trừ khi bản gốc có ngoại lệ được chứng minh.
3. Phân biệt nhịp aura với timer tick/stack/decay của poison trên mục tiêu; giữ các quy tắc PK, miễn dịch và stacking đã được xác minh. Giữ cách tính hình học đang có, đối chiếu lại khi `85l6` merge.
4. Kiểm tra bật lại, đổi cấp, chết/hồi sinh, ra/vào vùng an toàn và nhiều mục tiêu không tự tạo thêm pulse. Không trừ chi phí mỗi pulse nếu chưa có bằng chứng từ luồng gốc.
5. Kiểm tra `apply_aura_buff_now` và cả hai đường bật bằng cast/aura trong `listen/commands.rs`. Phân biệt áp dụng buff ngay cho bản thân với phát tác dụng ra xung quanh; đối chiếu bản gốc trước khi giữ/bỏ nhánh immediate. Gửi lặp lệnh bật/đổi cùng aura không được sinh thêm pulse ngoài quy tắc đã RE.
6. Viết test điều khiển khung cho lịch phát, mục tiêu mới, pause/resume và độc đang chạy độc lập; tránh test chỉ kiểm tra lại biểu thức modulo của implementation.

## Hoàn thành khi

- [ ] Có RE trực tiếp và `RE.md` về chu kỳ, pha và chuyển trạng thái aura.
- [ ] Test một/nhiều mục tiêu mới và gửi lặp cast/aura không gây pulse ngoài lịch đạt; nhánh immediate được đối chiếu bản gốc.
- [ ] Test bật/tắt, đổi cấp, chết/hồi sinh và vùng an toàn theo bản gốc đạt.
- [ ] Hồi quy poison/PK và hình học hiện có đạt; lịch tick độc độc lập không bị đổi.
- [ ] `cargo test -p gameserver` đạt.

## Ngoài phạm vi

Bán kính, giá trị buff/hồi phục, sát thương độc và triển khai lại các kỹ năng của `g1p9`.
