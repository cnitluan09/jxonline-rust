---
status: open
type: epic
priority: 2
parent: 0uix
deps: []
owner:
github: 62
---

# [Epic] Điều kiện mặc đồ, độ bền và chỉ số cơ bản

## Bối cảnh

Core trang bị, hao mòn, chỉ số cơ bản, hồi phục tự nhiên và lên cấp cần theo bản gốc, trong phạm vi SHXT đến kỹ năng 9x/HKMP. Epic đã được chia thành bảy task con. PR lập kế hoạch chỉ thêm task và cập nhật epic; status vẫn open, owner để trống lại theo `tasks/README.md`.

Hiện trạng Rust được đối chiếu trên main `61cf9206512892a219bcb2cc969b6c899d2376a2`:

- `bins/gameserver/src/item.rs`: template đồ thường chủ yếu nạp cấp/giới tính và khi tạo còn gán req_str/req_dex=0, req_faction=None. Đồ Hoàng Kim đã nạp thêm một số yêu cầu nhưng chưa đủ thể chất/nội công/ngũ hành.
- `bins/gameserver/src/player.rs`: equip_from_bag_slot/equip_from_store_box thiếu ba điều kiện trên; cần xác minh chỉ số hiện tại/gốc và thứ tự tháo món cũ khi thay đồ. Các đường tạo/lưu/di chuyển item phải giữ yêu cầu, không chỉ thêm chốt ở một lệnh.
- ACTIVATED_BY[10]=[3,9], nhưng chưa đủ chứng cứ rằng thay thành [10,10] sẽ đúng. Mã giả GetEquipEnhance có nhánh ô 10..14 trả 3 trước khi đọc mảng; phải đối chiếu riêng ô ngựa SHXT, không nhập các ô đời sau.
- abrade_equipped chỉ có Attack/Defend với range viết cứng; Defend dùng 64 cho cả giày, chưa có Move. Caller trong combat.rs khi bị NPC đánh chưa recalc bonus sau hao mòn. Cần rà cả PvP, attack, move và Lua.
- Mô tả cũ cho rằng độ bền 0 luôn xóa món đồ chưa đầy đủ: mã giả KItemList::Abrade phân nhánh theo nItemAbradeType/m_bRemoveForItemAbradeToZero và có đường chuyển đồ hỏng. Phải xác minh cấu hình SHXT và các điều kiện túi/hand/khóa/ràng buộc trước khi chọn hành vi.
- damage_min/max cộng scaling_stat/5 + 1, áp % lên base + flat; attack_rating nhân % lên cả eb.ar. resistances cộng nguyên kháng hệ chưa theo cấp. Đây là các nghi vấn cần RE, chưa phải công thức đích đã được khẳng định.
- tick_update/tick_regen cùng chạy mỗi 10 frame trong listen/mod.rs, có nhiều khoản hồi nền/ngồi/trang bị và chốt chiến đấu 54 frame. Cần xác minh để không cộng trùng hoặc bỏ một nguồn hồi hợp lệ.
- attack_interval_ms chưa thể hiện rõ tốc độ nền; cần phân biệt nền, bonus và số khung animation, phối hợp uk2n và 0fcr.
- add_exp giữ EXP dư và while lên nhiều cấp; mã giả DirectAddExp gọi LevelUp một lần, LevelUp đặt EXP về 0. Cần đối chiếu riêng từng nguồn, không đổi phần thưởng/chia tổ đội hoặc giới hạn cấp theo hằng của 6.0.

## Căn cứ và điểm cần xác minh

Nguồn RE duy nhất: `re/dump/jx_linux_y`. Đã đọc mã giả lưu sẵn từ REA/Ghidra 12.2 trong `re/dump/src/KItemList.c`, `KItem.c`, `KPlayer_exp.c` và ghi chép `RE.md`. Phiên lập kế hoạch không có REA MCP, không tuyên bố đã giải biên dịch trực tiếp mới. Các task triển khai phải mở binary bằng REA/Ghidra, xác minh nhánh/enum/offset liên quan rồi mới sửa gameplay và ghi kết quả vào RE.md.

| Hàm | Địa chỉ | Task dùng |
| --- | --- | --- |
| KItemList::EnoughAttrib / CanEquip | 0x080775d0 / 0x080777d0 | Điều kiện mặc |
| KItem::Abrade | 0x08070380 | Hao mòn từng món |
| KItemList::Abrade | 0x0807d830 | Cấu hình, món về 0 và đồng bộ |
| KItemSet::GetAbradeRange | 0x08081de0 | Bảng/tỉ lệ hao mòn |
| KItemList::GetEquipEnhance / GetActiveAttribNum | 0x08078f20 / 0x08079030 | Kích dòng ngũ hành/ngựa |
| KPlayer::SetNpcPhysicsDamage / SetNpcAttackRating | 0x080c38a0 / 0x080c3860 | Chỉ số damage/AR |
| KPlayer::SetBaseSpeedAndRadius / SetBaseResistData | 0x080bf6a0 / 0x080c5210 | Tốc độ nền/kháng |
| KLevelAdd::GetFireResist .. GetPhysicsResist | 0x080db5a0 .. 0x080db760 | Kháng hệ theo cấp |
| KNpc::ProcessState | 0x0809f6f0 | Hồi phục, lịch khung |
| KNpc::DoSit / DoWalk / DoRun | 0x08096cc0 / 0x08096f40 / 0x08097060 | Trạng thái và thể lực |
| KPlayer::LevelUp / DirectAddExp / AddExp | 0x080c8f30 / 0x080c95e0 / 0x080c9ba0 | EXP và lên cấp |

Dữ liệu đã đọc từ client SHXT:

- `data/client/settings/item/meleeweapon.txt`, `armor.txt`: yêu cầu sức mạnh có giá trị dương lần lượt 60/236 dòng; armor có 40 dòng ngũ hành và 36 dòng môn phái. Phân biệt giá trị yêu cầu dương với enum 0 hợp lệ, không coi mọi trường 0 là thiếu.
- `data/client/settings/item/abraderate.ini`: Attack Weapon=256; Defend Head/Body/Belt/Cuff=320, Foot=0; Move Foot=2560, Horse=5120. Phải xác minh thời điểm/random range trước khi chuyển sang xác suất; không kéo cột Mask vào slot SHXT.
- `data/client/settings/npc/player/basevalue.ini`: AttackFrame=18, CastFrame=18, HurtFrame=12, RunSpeed=10, WalkSpeed=5. Số khung không phải bonus tốc độ, không thay cho việc RE tốc độ nền.

Chỉ dùng Lua/bảng client khi có. Nếu task con phải dựa vào file trong thư mục server vì client không có (đặc biệt cấu hình độ bền), báo người dùng chính xác file/lý do trước khi đọc. Không hardcode script Lua vào Rust. Không mở chuyển sinh, partner, skill 120/150+, đồ Bạch Kim hay ô trang bị đời sau.

## Việc cần làm

| Task | Phạm vi một PR | deps |
| --- | --- | --- |
| [hlf0](hlf0-dieu-kien-mac-trang-bi.md) | Điều kiện mặc và bảo toàn yêu cầu item | Không |
| [olco](olco-hao-mon-va-do-ben-khong.md) | Hao mòn, đồ hỏng, cập nhật bonus | Không |
| [xx55](xx55-kich-hoat-ngu-hanh-cua-ngua.md) | Kích hoạt ngũ hành ô ngựa | Không |
| [6ec9](6ec9-sat-thuong-va-chinh-xac.md) | Sát thương và chính xác cơ bản | Không |
| [ov1i](ov1i-toc-do-va-khang-co-ban.md) | Tốc độ nền, hồi phục trúng đòn, kháng theo cấp | uk2n |
| [xp0g](xp0g-hoi-phuc-tu-nhien-theo-khung.md) | Hồi tự nhiên theo trạng thái/khung | Không |
| [n0n9](n0n9-kinh-nghiem-va-len-cap-goc.md) | EXP dư và luồng lên cấp | Không |

Các task không deps có thể nhận độc lập; task tốc độ nền chờ uk2n hoàn tất để giữ hiệu lực bonus Lua. Mỗi task phải tự có bằng chứng RE/test và ghi rõ phần chưa kiểm tra. Trường hợp nghi vấn đã đúng gốc thì giữ hành vi, thêm chứng cứ và hồi quy, không sửa chỉ để có thay đổi code.

Phối hợp các phạm vi đang có:

- `lfn4`/PR #205 giữ đồ tím; `7y61`/PR #159 giữ thuộc tính ngựa Phiên Vũ và bộ Định Quốc. Không triển khai lại phần của họ; khi merge cần giữ trường/schema và test tương ứng.
- `i4jf` giữ AppendSkillEffect/sát thương kỹ năng, `gwc4`/PR #194 giữ bị động Thiên Nhẫn. Task damage cơ bản chỉ cung cấp đầu vào, tránh cộng hai lần bonus.
- `uk2n`/PR #198 giữ bonus attackspeed_v/castspeed_v; `0fcr`/PR #210 giữ cadence/cooldown và lịch aura. Task tốc độ nền không nhận lại clock hoặc giá trị 252; khi các task mới của 0fcr có trên main phải đọc lại để phối hợp.
- `g1p9` và PR #132 giữ hồi kỹ năng/replenishment; task hồi tự nhiên không đổi lịch skill/potion/aura. Các quy tắc curse/poison/kháng tối đa của task combat đã hoàn tất phải được giữ.

## Kiểm tra phần lập kế hoạch

- [x] Đối chiếu Rust, bảng client và mã giả lưu sẵn; phân biệt điểm đã thấy với phần cần RE trực tiếp.
- [x] Chia bảy task con có phạm vi, nguồn, deps và điều kiện kiểm tra riêng; không sửa code game.
- [x] Kiểm tra ID, slug, frontmatter, liên kết và đồ thị deps sau khi tạo file; đối chiếu số liệu client và địa chỉ hàm trong core_functions.txt.
- [x] Đã chạy `cargo test -p gameserver` trên baseline nêu trên: 238 passed, 2 failed, 0 ignored. Hai lỗi ở test Thúy Yên mới trên main: joining_gives_only_the_two_entry_skills_at_each_level và level_90_grant_has_no_skill_after_shxt. Mã gameserver không đổi trong PR này; chưa đánh dấu bộ test đạt.

## Hoàn thành khi

- [ ] Kiểm tra đủ điều kiện mặc đồ mà dữ liệu có: sức mạnh, thân pháp, thể chất, nội công, cấp, ngũ hành, giới tính, môn phái.
- [ ] Tỉ lệ mòn đọc từ abraderate.ini, có lịch Move và xử lý độ bền 0 theo cấu hình SHXT đã xác minh; bonus/inventory đồng bộ đúng.
- [ ] Mỗi điểm nghi lệch được sửa kèm test, hoặc được ghi là đúng bản gốc trong RE.md.
- [ ] Mọi task con đã done và các kiểm tra gameplay tương ứng đạt.

## Ngoài phạm vi

Sát thương kỹ năng thuộc i4jf; cadence/cooldown thuộc 0fcr; giá trị vật phẩm/bị động đã thuộc 7y61/lfn4/uk2n/gwc4. PR lập kế hoạch không đổi gameplay hoặc đánh dấu epic done; không sửa lỗi nhiệm vụ Thúy Yên ngoài phạm vi chỉ để làm bộ test xanh.
