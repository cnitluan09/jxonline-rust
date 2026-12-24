---
status: open
type: epic
priority: 2
parent: 0uix
deps: []
owner:
github: 60
---

# [Epic] Chi phí kỹ năng, buff chủ động và điều kiện thi triển

## Bối cảnh

Chi phí thi triển, buff/hồi phục và điều kiện mục tiêu cần chạy theo dữ liệu và core gốc, giới hạn SHXT đến kỹ năng 9x. Epic đã được chia thành sáu task con; PR lập kế hoạch không sửa code game. Epic giữ `open`, owner để trống cho đến khi mọi phần gameplay được kiểm chứng.

Hiện trạng được kiểm tra trên main `8b335f327f9ff40f1087565aec9b666e2cc9194e`:

- `bins/gameserver/src/player.rs`: `mana_cost` suy chi phí từ cấp yêu cầu; `mana_cost_at_level` đọc `skill_cost_v` nhưng còn fallback sang công thức này. Chưa có mô hình chi phí tài nguyên đầy đủ theo SkillCostType/CostValue.
- `listen/commands.rs`: cast vẫn gọi `mana_cost`, có hồi viết cứng cho 93/269/332/712 và 89 cùng fallback hồi HP/stamina. 93/89/332 thuộc `g1p9`; 269 đang được PR #132 xử lý. Không đưa 712 vào SHXT để giữ tương thích nhánh cũ.
- Nhịp đánh dùng Instant với hệ số 0.85/tối thiểu 150 ms ở một số đường; cast thông thường chưa có chốt chung. TimePerCast/TimePerCastOnHorse được nạp nhưng chưa thực thi đầy đủ.
- `apply_skill_state` đổi cả cấp và thời gian khi cấp mới cao hơn. Caller có thể bỏ qua kết quả áp dụng rồi vẫn thay bonus. Lua AddSkillState chưa chuyển đủ cờ qua outcome.
- Chưa nạp TargetOnly/TargetNoNpc. TargetObj cần truy dấu thực thi, không thể suy rằng getter tương đương điều kiện server.
- Lệnh `aura` trong `listen/commands.rs` bật trực tiếp qua apply_aura_buff_now, không đi qua cast. Các task chi phí/mục tiêu/cadence phải phân biệt chọn/tắt với thi triển theo bản gốc; task lịch aura kiểm tra cả nhánh immediate.
- `aura.rs`: `npc_missing_poison` làm phát thêm ngoài lịch đang dùng. Pha/chu kỳ gốc cần được xác minh trước khi thay.

## Căn cứ và giới hạn xác minh

Nguồn RE duy nhất là `re/dump/jx_linux_y`. Khi lập kế hoạch đã đọc mã giả lưu sẵn trong `re/dump/src/KSkill.c`, `KSkillList.c`, `KNpc_combat.c` và ghi chép `RE.md`; đây không phải một lượt giải biên dịch trực tiếp mới. Phiên lập kế hoạch không có REA MCP. Mỗi task con phải mở binary qua REA/Ghidra và xác minh các nhánh liên quan trước khi sửa gameplay, cập nhật `RE.md` với hàm/địa chỉ và kết luận.

| Hàm | Địa chỉ | Điểm cần xác minh |
| --- | --- | --- |
| KSkill::CanCastSkill | 0x08101010 | Mục tiêu, quan hệ, vũ khí/ngựa và tầm |
| KSkill::CastInitiativeSkill | 0x08107a10 | Buff, thuộc tính state/immediate |
| KSkill::AddMagicAttribute | 0x081023e0 | Chi phí và delay theo thuộc tính |
| KNpc::Cost | 0x080903f0 | Loại tài nguyên, biên và thứ tự trừ |
| KNpc::DoSkill / DoOrdinSkill | 0x0809c320 / 0x0809c160 | Dispatch và nhịp hành động |
| KNpc::SetNextSkillCastTime | 0x0809b720 | Delay theo hành động/ngựa |
| KSkillList::CheckCD / CanCast | 0x080fc600 / 0x080fc680 | Điều kiện theo skill và thời điểm |
| KSkillList::SetNextCastTime | 0x080fc780 | Hạn cast và LastCastDelay |
| KNpc::SetStateSkillEffect | 0x080a11b0 | Cấp, thời gian và cờ trạng thái |
| KNpc::CastAura / ProcessState | 0x0809f4a0 / 0x0809f6f0 | Lịch phát và pha aura |

Mã giả nhánh state thông thường cho thấy cùng cấp làm mới thời gian, cấp thấp bị bỏ qua, cấp cao thay thuộc tính/cấp nhưng không gán lại thời gian còn lại. Force và nStateType có nhánh riêng. Phải đối chiếu DWARF/offset state trước khi sửa test hoặc implementation; không khái quát quy tắc này sang toàn bộ curse/poison.

Đã kiểm tra `data/client/settings/skills.txt` của client SHXT: 704 dòng; SkillCostType 0 có 685 dòng, loại 2 có 18 dòng, loại 1 có một dòng (ID 210, CostValue 50); 251 dòng có skill_cost_v (255 ô LvlSetting, có dòng khai báo lặp); 275 dòng TimePerCast khác 0; 148 dòng TargetOnly=1, hai dòng TargetNoNpc=1 và không dòng nào TargetObj=1. Ánh xạ loại chi phí và biên tài nguyên phải xác nhận bằng KNpc::Cost, không đoán từ bảng.

Ưu tiên Lua/bảng trong `data/client/`. Nếu task con cần dùng file từ thư mục server vì client không có, phải báo người dùng chính xác file và lý do trước khi dựa vào nó. Không chuyển biểu thức Lua thành Rust. Loại bỏ hook partner hoặc hệ hậu SHXT trong binary 6.0.

## Việc cần làm

| Task | Phạm vi một PR | deps | Trạng thái khi lập kế hoạch |
| --- | --- | --- | --- |
| [y0a9](y0a9-chi-phi-skill-theo-du-lieu.md) | Chi phí theo Lua/bảng và loại tài nguyên | Không | open |
| [gftg](gftg-dieu-kien-muc-tieu-ky-nang.md) | Mục tiêu, vũ khí/ngựa, kiểu thi triển | Không | open |
| [27pu](27pu-nhip-va-cooldown-thi-trien.md) | Nhịp hành động và cooldown từng skill | y0a9, gftg, uk2n | open, chờ deps |
| [gpiv](gpiv-ghi-de-trang-thai-ky-nang.md) | State overwrite và cờ Lua | Không | open |
| [sg7b](sg7b-nhip-phat-vong-sang.md) | Lịch phát aura, không đổi hình học | Không | open |
| [wew3](wew3-buff-chu-dong-theo-lua.md) | Tích hợp buff Lua, bỏ fallback hồi | y0a9, gftg, 27pu, gpiv, g1p9 | blocked bởi PR #132 |

Thứ tự triển khai: nhận các task không deps; hoàn tất chi phí/mục tiêu và uk2n trước cadence; sau khi PR #132 merge và các deps hoàn tất mới tích hợp buff. `blocked` chỉ biểu thị chặn ngoài tracker; chờ task deps vẫn là `open`. Không nhận đồng thời các task dùng chung file nếu chưa phối hợp rõ.

Phối hợp ngoài epic:

- `g1p9` giữ hành vi 93/89/332 và 282; không tạo task con lặp lại. wew3 phụ thuộc g1p9 và tái sử dụng test của nó.
- [PR #132](https://github.com/huynq55-v3/jxonline-rust/pull/132) giữ phần hồi 269/replenishment. Sau merge phải đọc lại bản thực tế trước khi mở chặn wew3; không sao chép module cũ hay tự đánh dấu PR là đã hoàn tất.
- `85l6`/[PR #196](https://github.com/huynq55-v3/jxonline-rust/pull/196) giữ hình học AoE; sg7b chỉ thay lịch phát. Theo dõi [PR #133](https://github.com/huynq55-v3/jxonline-rust/pull/133) khi sửa chung đường missile/target.
- `uk2n` giữ phần nối attackspeed_v/castspeed_v của bị động 252 vào nhịp đánh. 27pu phụ thuộc uk2n để chuyển clock/cadence mà vẫn giữ hiệu lực và test tốc độ từ Lua, không lặp công thức chỉ số.
- `fdtu` giữ kỹ năng Thiên Ma Giải Thể ID 150 và các curses riêng. ID 150 không đồng nghĩa cấp kỹ năng 150; task con không tự thay giá trị của kỹ năng đó.

## Kiểm tra phần lập kế hoạch

- [x] Đối chiếu hiện trạng Rust, bảng client và mã giả lưu sẵn; ghi rõ điểm cần RE trực tiếp.
- [x] Chia thành sáu task con có phạm vi, nguồn tham chiếu, deps và điều kiện kiểm tra riêng; tránh trùng g1p9/PR #132.
- [x] Kiểm tra ID, tên file, frontmatter, liên kết task và đồ thị phụ thuộc mới không tạo vòng lặp.
- [x] Chạy `cargo test -p gameserver`: 230 passed, 0 failed, 0 ignored trên baseline nêu trên; PR này chỉ thay file tasks.

## Hoàn thành khi

- [ ] Gửi cast liên tục không vượt được nhịp của bản gốc.
- [ ] Không còn chi phí và phần hồi viết cứng theo mã kỹ năng trong phạm vi SHXT được hỗ trợ.
- [ ] Mọi task con đã done, đã tích hợp phần liên quan của g1p9 và PR #132, và các test gameplay tương ứng đạt.

## Ngoài phạm vi

Sát thương thuộc `i4jf`, hình học thuộc `85l6`, giá trị kỹ năng đã thuộc g1p9/fdtu. Không thêm skill 120/150+, đồ Bạch Kim, partner hoặc các hệ hậu SHXT khác. PR lập kế hoạch chỉ cập nhật epic và thêm task con; không sửa gameplay hoặc tự đánh dấu epic done.
