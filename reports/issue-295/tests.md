# Test Võ Đang #295

Lượt review sau sửa đường thoát sớm vì thiếu script.

Lệnh: `cargo test -p gameserver wudang_ --locked -- --nocapture`

13 đạt, 0 lỗi, 0 bỏ qua, 431 được lọc; đủ 47 script runtime. Các phép thử thiếu dữ liệu và không có data/server nằm trong [review.md](review.md).

```text
| Bước | Kỳ vọng | Thực tế | Kết quả |
|---|---|---|---|
| Bị động 151 cấp 20 | áp chỉ số SHXT vào nhân vật | ar=72%, shield=0%, speed=0%, attack=0, cast=0, mp=0%, regen=0 | PASS |
| Bị động 152 cấp 20 | áp chỉ số SHXT vào nhân vật | ar=0%, shield=-25%, speed=0%, attack=0, cast=0, mp=0%, regen=0 | PASS |
| Bị động 160 cấp 20 | áp chỉ số SHXT vào nhân vật | ar=0%, shield=0%, speed=60%, attack=0, cast=0, mp=0%, regen=0 | PASS |
| Bị động 166 cấp 30 | áp chỉ số SHXT vào nhân vật | ar=0%, shield=0%, speed=0%, attack=65, cast=65, mp=245%, regen=12 | PASS |
| 159 chọn vòng sáng | +450% chính xác, +800 né tránh, không trừ mana | ar=450%, def=800, mana=5000 | PASS |
| 157 tạo khiên | 99%, 3240 frame, trừ 160 mana, không hồi HP | shield=99%, frames=Some(3240), mana=4840, life=10000 | PASS |
| 157 hết hạn | không còn khiên hoặc trạng thái 157 | shield=0%, states=0 | PASS |
test listen::tests::scenario::wudang::scenario_wudang_passives_and_shield_291 ... ok
| Bước | Kỳ vọng | Thực tế | Kết quả |
|---|---|---|---|
| 153 lightingdamage_v[0] cấp 1 | 1 | client=Some(1), server=Some(1) | PASS |
| 153 lightingdamage_v[0] cấp 20 | 5 | client=Some(5), server=Some(5) | PASS |
| 153 lightingdamage_v[2] cấp 1 | 1 | client=Some(1), server=Some(1) | PASS |
| 153 lightingdamage_v[2] cấp 20 | 75 | client=Some(75), server=Some(75) | PASS |
| 155 physicsenhance_p[0] cấp 1 | 5 | client=Some(5), server=Some(5) | PASS |
| 155 physicsenhance_p[0] cấp 20 | 75 | client=Some(75), server=Some(75) | PASS |
| 155 lightingdamage_v[0] cấp 1 | 6 | client=Some(6), server=Some(6) | PASS |
| 155 lightingdamage_v[0] cấp 20 | 12 | client=Some(12), server=Some(12) | PASS |
| 155 lightingdamage_v[2] cấp 1 | 6 | client=Some(6), server=Some(6) | PASS |
| 155 lightingdamage_v[2] cấp 20 | 115 | client=Some(115), server=Some(115) | PASS |
| 151 addphysicsdamage_p[0] cấp 1 | 25 | client=Some(25), server=Some(25) | PASS |
| 151 addphysicsdamage_p[0] cấp 20 | 215 | client=Some(215), server=Some(215) | PASS |
| 151 attackratingenhance_p[0] cấp 1 | 15 | client=Some(15), server=Some(15) | PASS |
| 151 attackratingenhance_p[0] cấp 20 | 72 | client=Some(72), server=Some(72) | PASS |
| 151 deadlystrikeenhance_p[0] cấp 1 | 6 | client=Some(6), server=Some(6) | PASS |
| 151 deadlystrikeenhance_p[0] cấp 20 | 25 | client=Some(25), server=Some(25) | PASS |
| 152 addlightingmagic_v[0] cấp 1 | 20 | client=Some(20), server=Some(20) | PASS |
| 152 addlightingmagic_v[0] cấp 20 | 915 | client=Some(915), server=Some(915) | PASS |
| 152 manashield_p[0] cấp 1 | -5 | client=Some(-5), server=Some(-5) | PASS |
| 152 manashield_p[0] cấp 20 | -25 | client=Some(-25), server=Some(-25) | PASS |
| 159 attackratingenhance_p[0] cấp 1 | 24 | client=Some(24), server=Some(24) | PASS |
| 159 attackratingenhance_p[0] cấp 20 | 450 | client=Some(450), server=Some(450) | PASS |
| 159 adddefense_v[0] cấp 1 | 97 | client=Some(97), server=Some(97) | PASS |
| 159 adddefense_v[0] cấp 20 | 800 | client=Some(800), server=Some(800) | PASS |
| 164 lightingdamage_v[0] cấp 1 | 5 | client=Some(5), server=Some(5) | PASS |
| 164 lightingdamage_v[0] cấp 20 | 8 | client=Some(8), server=Some(8) | PASS |
| 164 lightingdamage_v[2] cấp 1 | 5 | client=Some(5), server=Some(5) | PASS |
| 164 lightingdamage_v[2] cấp 20 | 175 | client=Some(175), server=Some(175) | PASS |
| 164 stun_p[0] cấp 1 | 20 | client=Some(20), server=Some(20) | PASS |
| 164 stun_p[0] cấp 20 | 55 | client=Some(55), server=Some(55) | PASS |
| 164 stun_p[1] cấp 1 | 1 | client=Some(1), server=Some(1) | PASS |
| 164 stun_p[1] cấp 20 | 20 | client=Some(20), server=Some(20) | PASS |
| 158 physicsenhance_p[0] cấp 1 | 20 | client=Some(20), server=Some(20) | PASS |
| 158 physicsenhance_p[0] cấp 20 | 115 | client=Some(115), server=Some(115) | PASS |
| 158 lightingdamage_v[0] cấp 1 | 10 | client=Some(10), server=Some(10) | PASS |
| 158 lightingdamage_v[0] cấp 20 | 24 | client=Some(24), server=Some(24) | PASS |
| 158 lightingdamage_v[2] cấp 1 | 10 | client=Some(10), server=Some(10) | PASS |
| 158 lightingdamage_v[2] cấp 20 | 225 | client=Some(225), server=Some(225) | PASS |
| 160 fastwalkrun_p[0] cấp 1 | 18 | client=Some(18), server=Some(18) | PASS |
| 160 fastwalkrun_p[0] cấp 20 | 60 | client=Some(60), server=Some(60) | PASS |
| 157 manashield_p[0] cấp 1 | 25 | client=Some(25), server=Some(25) | PASS |
| 157 manashield_p[0] cấp 20 | 99 | client=Some(99), server=Some(99) | PASS |
| 157 manashield_p[1] cấp 1 | 2160 | client=Some(2160), server=Some(2160) | PASS |
| 157 manashield_p[1] cấp 20 | 3240 | client=Some(3240), server=Some(3240) | PASS |
| 165 lightingdamage_v[0] cấp 1 | 1 | client=Some(1), server=Some(1) | PASS |
| 165 lightingdamage_v[0] cấp 20 | 5 | client=Some(5), server=Some(5) | PASS |
| 165 lightingdamage_v[2] cấp 1 | 5 | client=Some(5), server=Some(5) | PASS |
| 165 lightingdamage_v[2] cấp 20 | 752 | client=Some(752), server=Some(752) | PASS |
| 165 stun_p[0] cấp 1 | 5 | client=Some(5), server=Some(5) | PASS |
| 165 stun_p[0] cấp 20 | 20 | client=Some(20), server=Some(20) | PASS |
| 165 skill_misslenum_v[0] cấp 1 | 1 | client=Some(1), server=Some(1) | PASS |
| 165 skill_misslenum_v[0] cấp 20 | 8 | client=Some(8), server=Some(8) | PASS |
| 166 attackspeed_v[0] cấp 1 | 21 | client=Some(21), server=Some(21) | PASS |
| 166 attackspeed_v[0] cấp 30 | 65 | client=Some(65), server=Some(65) | PASS |
| 166 castspeed_v[0] cấp 1 | 21 | client=Some(21), server=Some(21) | PASS |
| 166 castspeed_v[0] cấp 30 | 65 | client=Some(65), server=Some(65) | PASS |
| 166 manamax_p[0] cấp 1 | 35 | client=Some(35), server=Some(35) | PASS |
| 166 manamax_p[0] cấp 30 | 245 | client=Some(245), server=Some(245) | PASS |
| 166 manareplenish_v[0] cấp 1 | 1 | client=Some(1), server=Some(1) | PASS |
| 166 manareplenish_v[0] cấp 30 | 12 | client=Some(12), server=Some(12) | PASS |
| 166 lightingenhance_p[0] cấp 1 | 16 | client=Some(16), server=Some(16) | PASS |
| 166 lightingenhance_p[0] cấp 30 | 100 | client=Some(100), server=Some(100) | PASS |
| 267 physicsenhance_p[0] cấp 1 | 20 | client=Some(20), server=Some(20) | PASS |
| 267 physicsenhance_p[0] cấp 20 | 231 | client=Some(231), server=Some(231) | PASS |
| 267 lightingdamage_v[0] cấp 1 | 6 | client=Some(6), server=Some(6) | PASS |
| 267 lightingdamage_v[0] cấp 20 | 20 | client=Some(20), server=Some(20) | PASS |
| 267 lightingdamage_v[2] cấp 1 | 6 | client=Some(6), server=Some(6) | PASS |
| 267 lightingdamage_v[2] cấp 20 | 386 | client=Some(386), server=Some(386) | PASS |
| 267 attackrating_p[0] cấp 1 | 65 | client=Some(65), server=Some(65) | PASS |
| 267 attackrating_p[0] cấp 20 | 345 | client=Some(345), server=Some(345) | PASS |
| 368 stealmana_p[0] cấp 1 | 1 | client=Some(1), server=Some(1) | PASS |
| 368 stealmana_p[0] cấp 20 | 5 | client=Some(5), server=Some(5) | PASS |
| 267 missle_lifetime_v[0] cấp 1 | 4 | client=Some(4), server=Some(4) | PASS |
| 267 missle_lifetime_v[0] cấp 20 | 4 | client=Some(4), server=Some(4) | PASS |
| 365 lightingdamage_v[0] cấp 1 | 5 | client=Some(5), server=Some(5) | PASS |
| 365 lightingdamage_v[0] cấp 20 | 8 | client=Some(8), server=Some(8) | PASS |
| 365 lightingdamage_v[2] cấp 1 | 5 | client=Some(5), server=Some(5) | PASS |
| 365 lightingdamage_v[2] cấp 20 | 350 | client=Some(350), server=Some(350) | PASS |
| 365 stun_p[0] cấp 1 | 10 | client=Some(10), server=Some(10) | PASS |
| 365 stun_p[0] cấp 20 | 20 | client=Some(20), server=Some(20) | PASS |
| 365 missle_lifetime_v[0] cấp 1 | 8 | client=Some(8), server=Some(8) | PASS |
| 365 missle_lifetime_v[0] cấp 20 | 20 | client=Some(20), server=Some(20) | PASS |
| 368 physicsenhance_p[0] cấp 1 | 8 | client=Some(8), server=Some(8) | PASS |
| 368 physicsenhance_p[0] cấp 20 | 194 | client=Some(194), server=Some(194) | PASS |
| 368 lightingdamage_v[0] cấp 1 | 12 | client=Some(12), server=Some(12) | PASS |
| 368 lightingdamage_v[0] cấp 20 | 35 | client=Some(35), server=Some(35) | PASS |
| 368 lightingdamage_v[2] cấp 1 | 12 | client=Some(12), server=Some(12) | PASS |
| 368 lightingdamage_v[2] cấp 20 | 268 | client=Some(268), server=Some(268) | PASS |
| 368 attackrating_p[0] cấp 1 | 65 | client=Some(65), server=Some(65) | PASS |
| 368 attackrating_p[0] cấp 20 | 345 | client=Some(345), server=Some(345) | PASS |
| 368 missle_lifetime_v[0] cấp 1 | 4 | client=Some(4), server=Some(4) | PASS |
| 368 missle_lifetime_v[0] cấp 20 | 4 | client=Some(4), server=Some(4) | PASS |
| Mana 153 cấp 1 | (0, 15) | (0, 15) | PASS |
| Mana 153 cấp 20 | (0, 20) | (0, 20) | PASS |
| Mana 155 cấp 1 | (0, 10) | (0, 10) | PASS |
| Mana 155 cấp 20 | (0, 15) | (0, 15) | PASS |
| Mana 164 cấp 1 | (0, 60) | (0, 60) | PASS |
| Mana 164 cấp 20 | (0, 70) | (0, 70) | PASS |
| Mana 158 cấp 1 | (0, 10) | (0, 10) | PASS |
| Mana 158 cấp 20 | (0, 25) | (0, 25) | PASS |
| Mana 157 cấp 1 | (0, 60) | (0, 60) | PASS |
| Mana 157 cấp 20 | (0, 160) | (0, 160) | PASS |
| Mana 165 cấp 1 | (0, 70) | (0, 70) | PASS |
| Mana 165 cấp 20 | (0, 130) | (0, 130) | PASS |
| Mana 267 cấp 1 | (0, 15) | (0, 15) | PASS |
| Mana 267 cấp 20 | (0, 40) | (0, 40) | PASS |
| Mana 365 cấp 1 | (0, 60) | (0, 60) | PASS |
| Mana 365 cấp 20 | (0, 150) | (0, 150) | PASS |
| Mana 368 cấp 1 | (0, 35) | (0, 35) | PASS |
| Mana 368 cấp 20 | (0, 60) | (0, 60) | PASS |
| 267 hút mana cấp 1: chênh lệch bảng/Lua | Lua=1, bảng SHXT không khai báo | Lua=1, client/server đều không kích hoạt | PASS |
| 267 hút mana cấp 20: chênh lệch bảng/Lua | Lua=5, bảng SHXT không khai báo | Lua=5, client/server đều không kích hoạt | PASS |
| 368 ngưỡng chiêu con cấp 10 | 371=false, 162=false, cấp con=10 | 371=false, 162=false, cấp=10 | PASS |
| 368 ngưỡng chiêu con cấp 11 | 371=true, 162=false, cấp con=11 | 371=true, 162=false, cấp=11 | PASS |
| 368 ngưỡng chiêu con cấp 15 | 371=true, 162=false, cấp con=15 | 371=true, 162=false, cấp=15 | PASS |
| 368 ngưỡng chiêu con cấp 16 | 371=true, 162=true, cấp con=16 | 371=true, 162=true, cấp=16 | PASS |
| 368 ngưỡng chiêu con cấp 20 | 371=true, 162=true, cấp con=20 | 371=true, 162=true, cấp=20 | PASS |
test listen::tests::scenario::wudang::scenario_wudang_shxt_values_291 ... ok
test wudang_quest_tests::level_90_grant_has_no_skill_after_shxt ... ok
test wudang_quest_tests::herb_quest_fails_when_the_timer_ends_and_can_start_again ... ok
test wudang_quest_tests::joining_gives_only_the_two_entry_skills_at_each_level ... ok
test wudang_quest_tests::lost_quest_items_can_be_found_again ... ok
| Bước | Kỳ vọng | Thực tế | Kết quả |
|---|---|---|---|
| 153 khu an toàn | fail safe_zone, HP/mana không đổi | fail safe_zone | PASS |
| 153 hết mana | fail no_mana, không gây sát thương | fail no_mana | PASS |
| PvE 153 | dummy mất HP, trừ 20 mana lúc cast | HP 200000->199949, mana 5000->4980 | PASS |
| PvP 153 | đối thủ khác phe mất HP | HP 200000->199989 | PASS |
| 155 thiếu kiếm | fail wrong_weapon, không trừ mana | msg Kỹ năng này yêu cầu vũ khí: Kiếm! Hãy mở Hành trang [I] để đổi vũ khí. / fail wrong_weapon | PASS |
| 155 khu an toàn | fail safe_zone, HP/mana không đổi | fail safe_zone | PASS |
| 155 hết mana | fail no_mana, không gây sát thương | fail no_mana | PASS |
| PvE 155 | dummy mất HP, trừ 15 mana lúc cast | HP 200000->199653, mana 5000->4985 | PASS |
| PvP 155 | đối thủ khác phe mất HP | HP 200000->199949 | PASS |
| 164 khu an toàn | fail safe_zone, HP/mana không đổi | fail safe_zone | PASS |
| 164 hết mana | fail no_mana, không gây sát thương | fail no_mana | PASS |
| PvE 164 | dummy mất HP, trừ 70 mana lúc cast | HP 200000->199930, mana 5000->4930 | PASS |
| PvP 164 | đối thủ khác phe mất HP | HP 200000->199987 | PASS |
| 158 thiếu kiếm | fail wrong_weapon, không trừ mana | msg Kỹ năng này yêu cầu vũ khí: Kiếm! Hãy mở Hành trang [I] để đổi vũ khí. / fail wrong_weapon | PASS |
| 158 khu an toàn | fail safe_zone, HP/mana không đổi | fail safe_zone | PASS |
| 158 hết mana | fail no_mana, không gây sát thương | fail no_mana | PASS |
| PvE 158 | dummy mất HP, trừ 25 mana lúc cast | HP 200000->199594, mana 5000->4975 | PASS |
| PvP 158 | đối thủ khác phe mất HP | HP 200000->199916 | PASS |
| 165 khu an toàn | fail safe_zone, HP/mana không đổi | fail safe_zone | PASS |
| 165 hết mana | fail no_mana, không gây sát thương | fail no_mana | PASS |
| PvE 165 | dummy mất HP, trừ 130 mana lúc cast | HP 200000->195947, mana 5000->4870 | PASS |
| PvP 165 | đối thủ khác phe mất HP | HP 200000->199391 | PASS |
| 267 thiếu kiếm | fail wrong_weapon, không trừ mana | msg Kỹ năng này yêu cầu vũ khí: Kiếm! Hãy mở Hành trang [I] để đổi vũ khí. / fail wrong_weapon | PASS |
| 267 khu an toàn | fail safe_zone, HP/mana không đổi | fail safe_zone | PASS |
| 267 hết mana | fail no_mana, không gây sát thương | fail no_mana | PASS |
| PvE 267 | dummy mất HP, trừ 40 mana lúc cast | HP 200000->197345, mana 5000->4960 | PASS |
| PvP 267 | đối thủ khác phe mất HP | HP 200000->199856 | PASS |
| 365 khu an toàn | fail safe_zone, HP/mana không đổi | fail safe_zone | PASS |
| 365 hết mana | fail no_mana, không gây sát thương | fail no_mana | PASS |
| PvE 365 | dummy mất HP, trừ 150 mana lúc cast | HP 200000->198880, mana 5000->4850 | PASS |
| PvP 365 | đối thủ khác phe mất HP | HP 200000->199964 | PASS |
| 368 thiếu kiếm | fail wrong_weapon, không trừ mana | msg Kỹ năng này yêu cầu vũ khí: Kiếm! Hãy mở Hành trang [I] để đổi vũ khí. / fail wrong_weapon | PASS |
| 368 khu an toàn | fail safe_zone, HP/mana không đổi | fail safe_zone | PASS |
| 368 hết mana | fail no_mana, không gây sát thương | fail no_mana | PASS |
| PvE 368 | dummy mất HP, trừ 60 mana lúc cast | HP 200000->197342, mana 5000->4940 | PASS |
| PvP 368 | đối thủ khác phe mất HP | HP 200000->199639 | PASS |
test listen::tests::scenario::wudang::scenario_wudang_pve_pvp_291 ... ok
test wudang_quest_tests::sect_quests_run_from_the_entry_to_the_level_90_reward ... ok
| Bước | Kỳ vọng | Thực tế | Kết quả |
|---|---|---|---|
| PvE 368 cấp 10 | 371=false, 162=false, cùng cấp 10 | 371=false, 162=false, seen={(368, 10)} | PASS |
| PvE 368 cấp 11 | 371=true, 162=false, cùng cấp 11 | 371=true, 162=false, seen={(368, 11), (371, 11)} | PASS |
| PvE 368 cấp 15 | 371=true, 162=false, cùng cấp 15 | 371=true, 162=false, seen={(368, 15), (371, 15)} | PASS |
| PvE 368 cấp 16 | 371=true, 162=true, cùng cấp 16 | 371=true, 162=true, seen={(162, 16), (368, 16), (371, 16)} | PASS |
| PvE 368 cấp 20 | 371=true, 162=true, cùng cấp 20 | 371=true, 162=true, seen={(162, 20), (368, 20), (371, 20)} | PASS |
| PvP 368 cấp 10 | 371=false, 162=false, cùng cấp 10 | 371=false, 162=false, seen={(368, 10)} | PASS |
| PvP 368 cấp 11 | 371=true, 162=false, cùng cấp 11 | 371=true, 162=false, seen={(368, 11), (371, 11)} | PASS |
| PvP 368 cấp 15 | 371=true, 162=false, cùng cấp 15 | 371=true, 162=false, seen={(368, 15), (371, 15)} | PASS |
| PvP 368 cấp 16 | 371=true, 162=true, cùng cấp 16 | 371=true, 162=true, seen={(162, 16), (368, 16), (371, 16)} | PASS |
| PvP 368 cấp 20 | 371=true, 162=true, cùng cấp 20 | 371=true, 162=true, seen={(162, 20), (368, 20), (371, 20)} | PASS |
test listen::tests::scenario::wudang::scenario_wudang_child_events_291 ... ok
test wudang_quest_tests::quest_maps_place_each_target_and_connect_both_ways ... ok
test quest_guide::tests::wudang_guide_covers_registration_return_and_level_90 ... ok
10+20 [] 0: Diệp Tiếp Mỹ: Võ Đang Sơn (213, 189) | Gặp Diệp Tiếp Mỹ ở hồ Thanh Thủy học Đạo Đức Kinh.
10+50 [] 0: Cửa vào Tử Tiêu Đại Điện: Võ Đang Sơn (212, 193) — vào trong gặp Chưởng Môn Đạo Nhất Chân Nhân | Quay về gặp Chưởng Môn Đạo Nhất Chân Nhân trả lời 3 câu hỏi về Đạo Đức Kinh.
20+20 [] 0: Sói đỏ: Hỏa Lang động (188, 191), (204, 181), (210, 190), (218, 199) | Vào Hỏa Lang động ở hậu sơn, đánh sói đỏ tìm Thiên Tàm Đạo Bào (0/1).
20+20 [("66", 1)] 0: Cửa vào Phụ Mẫu Điện: Võ Đang Sơn (202, 193) — vào trong gặp Diêu Thạch Môn (Phụ Mẫu Điện) | Quay về gặp Diêu Thạch Môn (Phụ Mẫu Điện) báo đạo bào đã bị sói cắn rách.
20+40 [] 0: Cửa vào Phụ Mẫu Điện: Võ Đang Sơn (202, 193) — vào trong gặp Diêu Thạch Môn (Phụ Mẫu Điện) | Quay về gặp Diêu Thạch Môn (Phụ Mẫu Điện) để lấy lại đạo bào rách.
20+40 [("66", 1)] 0: Chủ Tạp hóa: Tương Dương (203, 203) | Đem đạo bào rách đến Tương Dương nhờ Chủ Tạp hóa vá.
20+50 [] 0: Sói hoang: Hỏa Lang động (193, 199), (197, 178), (209, 183), (212, 202), (219, 187) | Trở lại Hỏa Lang động đánh sói hoang, cứu con trai Chủ Tạp hóa và lấy Thiên Tàm (0/1).
20+50 [("67", 1)] 0: Chủ Tạp hóa: Tương Dương (203, 203) | Gặp Chủ Tạp hóa Tương Dương nhận Thiên Tàm Đạo Bào đã vá.
20+80 [] 0: Chủ Tạp hóa: Tương Dương (203, 203) | Gặp Chủ Tạp hóa Tương Dương nhận Thiên Tàm Đạo Bào đã vá.
20+80 [("68", 1)] 0: Cửa vào Phụ Mẫu Điện: Võ Đang Sơn (202, 193) — vào trong gặp Diêu Thạch Môn (Phụ Mẫu Điện) | Quay về gặp Diêu Thạch Môn (Phụ Mẫu Điện) giao Thiên Tàm Đạo Bào đã vá.
30+20 [("133", 4)] 0: Quái giữ Họa Mi thảo: Phục Ngưu Sơn Đông (202, 207), (217, 191), (217, 198), (225, 186), (225, 205), (227, 216) | Từ Tương Dương sang Phục Ngưu Sơn Đông, đánh quái lấy 5 cây Họa Mi thảo (4/5). Còn 0 phút.
30+20 [("133", 5)] 0: Cửa vào Thập Phương Điện: Võ Đang Sơn (203, 197) — vào trong gặp Từ Đại Nhạc (Thập Phương Điện) | Quay về gặp Từ Đại Nhạc (Thập Phương Điện) nộp 5 cây Họa Mi thảo trước khi hết giờ.
30+50 [] 0: Cửa vào Thập Phương Điện: Võ Đang Sơn (203, 197) — vào trong gặp Từ Đại Nhạc (Thập Phương Điện) | Quay về gặp Từ Đại Nhạc (Thập Phương Điện) để nhận lại nhiệm vụ, vì đã hết giờ.
40+20 [] 0: Chu Vân Tuyền: Võ Đang Sơn (219, 192) | Mất thư: gặp lại Chu Vân Tuyền để lấy thư khác.
40+20 [("163", 1)] 0: Bạch Ngọc Hổ: Mê cung Kê Quán động (199, 183) | Từ Phục Ngưu Sơn Đông vào Kê Quán động, đánh cả 5 con Bạch Ngọc Hổ của Nhuận Nương (0/5).
40+40 [("163", 1)] 0: Nhuận Nương: Mê cung Kê Quán động (202, 185) | Đã thắng 5 con Bạch Ngọc Hổ, giao thư của chưởng môn cho Nhuận Nương.
40+60 [] 0: Quái Kê Quán động: Mê cung Kê Quán động (191, 173), (202, 176), (212, 171), (220, 183) | Đánh quái trong Kê Quán động tìm hồi thư của Nhuận Nương (0/1).
40+60 [("164", 1)] 0: Chu Vân Tuyền: Võ Đang Sơn (219, 192) | Mang hồi thư của Nhuận Nương về gặp Chu Vân Tuyền.
40+80 [] 0: Chu Vân Tuyền: Võ Đang Sơn (219, 192) | Để quên hồi thư: gặp lại Chu Vân Tuyền để lấy.
40+80 [("164", 1)] 0: Cửa vào Tử Tiêu Đại Điện: Võ Đang Sơn (212, 193) — vào trong gặp Chưởng Môn Đạo Nhất Chân Nhân | Giao hồi thư của Nhuận Nương cho Đạo Nhất Chân Nhân.
50+20 [] 0: Thổ phỉ Thiết Các: Thiên Tâm động (189, 197) | Đi qua Kê Quán động hoặc Phục Ngưu Sơn Tây vào Thiên Tâm động, đánh thổ phỉ lấy lại 1 vạn lượng.
50+50 [] 0: Đặng gia tẩu: Tương Dương (205, 204) | Đem 1 vạn lượng tặng Đặng gia tẩu ở phía bắc thành Tương Dương.
50+80 [] 0: Cửa vào Long Hổ Điện: Võ Đang Sơn (214, 196) — vào trong gặp Đơn Tư Nam (Long Hổ Điện) | Quay về gặp Đơn Tư Nam (Long Hổ Điện) báo đã đem bạc cho dân nghèo.
60+20 [] 0: Bảo rương 1: Võ Đang Sơn (237, 182) | Lên Thái Tử Nham ở hậu sơn đọc lá bùa trên Bảo rương 1 (0/3 chân kinh).
60+20 [] 2: Chủ Dược điếm: Tương Dương (201, 202) | Hỏi Chủ Dược điếm Tương Dương cách trị bệnh dịch (0/3 chân kinh).
60+20 [] 5: Đương Quy: Phục Ngưu Sơn Đông (233, 218), (249, 215) | Hái đủ 5 loại dược liệu ở Phục Ngưu Sơn Đông (0/5).
60+20 [("107", 1), ("134", 2), ("135", 1), ("136", 1)] 5: Chu Sa: Phục Ngưu Sơn Đông (222, 228), (237, 214) | Hái đủ 5 loại dược liệu ở Phục Ngưu Sơn Đông (4/5).
60+20 [("107", 1), ("134", 1), ("135", 1), ("136", 1), ("137", 1)] 5: Chủ Dược điếm: Tương Dương (201, 202) | Giao 5 loại dược liệu cho Chủ Dược điếm Tương Dương.
60+20 [] 8: Bảo rương 1: Võ Đang Sơn (237, 182) | Việc đã xong, mở Bảo rương 1 ở Thái Tử Nham lấy chân kinh (0/3 chân kinh).
60+20 [] 10: Bảo rương 1: Võ Đang Sơn (237, 182) | Việc đã xong, mở Bảo rương 1 ở Thái Tử Nham lấy chân kinh (0/3 chân kinh).
60+20 [("69", 1)] 10: Bảo rương 2: Võ Đang Sơn (236, 179) | Lên Thái Tử Nham ở hậu sơn đọc lá bùa trên Bảo rương 2 (1/3 chân kinh).
60+20 [("69", 1)] 522: Thợ rèn: Tương Dương (193, 200) | Nhờ Thợ rèn Tương Dương rèn binh khí cho quân Tống (1/3 chân kinh).
60+20 [("69", 1)] 1290: Từ Thiết Khoáng: Tương Dương (163, 198), (169, 193), (177, 186) | Lấy đủ 3 loại khoáng thạch ở rừng tây nam Tương Dương (0/3).
60+20 [("69", 1), ("138", 1), ("118", 1), ("121", 1)] 1290: Thợ rèn: Tương Dương (193, 200) | Giao 3 loại khoáng thạch cho Thợ rèn Tương Dương.
60+20 [("69", 1)] 2058: Bảo rương 2: Võ Đang Sơn (236, 179) | Việc đã xong, mở Bảo rương 2 ở Thái Tử Nham lấy chân kinh (1/3 chân kinh).
60+20 [("69", 1), ("70", 1)] 2570: Bảo rương 3: Võ Đang Sơn (234, 177) | Lên Thái Tử Nham ở hậu sơn đọc lá bùa trên Bảo rương 3 (2/3 chân kinh).
60+20 [("69", 1), ("70", 1)] 133642: Tướng giữ thành: Mật đạo Nha môn Tương Dương (218, 201) | Vào mật đạo phía sau nha môn Tương Dương, đánh bại tướng giữ thành (2/3 chân kinh).
60+20 [("69", 1), ("70", 1)] 330250: Bảo rương 3: Võ Đang Sơn (234, 177) | Việc đã xong, mở Bảo rương 3 ở Thái Tử Nham lấy chân kinh (2/3 chân kinh).
60+20 [("69", 1), ("70", 1), ("71", 1)] 657930: Cửa vào Tử Tiêu Đại Điện: Võ Đang Sơn (212, 193) — vào trong gặp Chưởng Môn Đạo Nhất Chân Nhân | Đem 3 quyển chân kinh về giao cho Đạo Nhất Chân Nhân để xuất sư.
test quest_guide::tests::wudang_guide_gives_the_next_target_of_each_step ... ok
test quest_guide::tests::wudang_guide_names_the_giver_of_each_quest_and_the_next_tiger ... ok
test result: ok. 13 passed; 0 failed; 0 ignored; 0 measured; 431 filtered out; finished in 12.14s
```
