# Review PR #588

## Phát hiện và sửa

**Mức trung bình — test có thể báo đạt khi thiếu script.** `walk()` và test map dùng `let Some(...) ... else { return }`. Khi cây `data/server` có mặt nhưng thiếu `wdnpc02`, `wdenemy05` hoặc `战斗_雷决`, helper trả `None`; sáu test thoát mà không chạy assert. Vì build chỉ kiểm tra có thư mục server hay không, cfg CI không đánh dấu bỏ qua trong trường hợp này.

Sửa trong `bins/gameserver/src/wudang_quest_tests.rs`: thêm `quest_data()` yêu cầu đủ script sentinel, trả lỗi rõ cách chuẩn bị bằng công cụ đồng bộ. `walk()` và `disciple()` trả `Walk`; bỏ mọi đường `return` sớm vì thiếu dữ liệu trong sáu test. Giữ nguyên `#[cfg_attr(no_server_data, ignore = "cần data/server")]`.

Không thay helper dùng chung của phái khác, gameplay hoặc file runtime. Không cần RE mới cho sửa test này.

## Ma trận kiểm tra

| Bộ dữ liệu / phiên bản test | Lệnh lọc | Thực tế | Kết luận |
|---|---|---|---|
| Dữ liệu thực đầy đủ, sau sửa | `cargo test -p gameserver wudang_ --locked -- --nocapture` | 13 đạt, 0 lỗi, 0 bỏ qua | Hồi quy Võ Đang đạt |
| Fixture server rỗng, bản cũ `c82c57f` | `cargo test -p gameserver wudang_quest_tests --locked -- --nocapture` | 6 đạt trong 0 giây | Tái hiện báo đạt giả |
| Cùng fixture server rỗng, sau sửa | Cùng lệnh trên | 0 đạt, 6 lỗi, 0 bỏ qua; exit 101 | Từ chối dữ liệu thiếu đúng kỳ vọng |
| Không có cây server, sau sửa | Cùng lệnh trên | 0 đạt, 0 lỗi, 6 bỏ qua; exit 0 | Đúng chế độ CI không có data |

Các fixture đặt trên checkout riêng, không đổi dữ liệu hay khởi động lại client/server đang chạy. Đổi file test giữa bản cũ và mới trong fixture để chứng minh tác động; không force-push hoặc reset nhánh PR.

## Bộ workspace với dữ liệu thực

`cargo test --workspace --locked --no-fail-fast`: 818 đạt / 9 lỗi / 0 bỏ qua, exit 101. Tên và nội dung 9 lỗi giống lượt trước trên code main `20de83a` (đối chiếu sau khi bỏ ID luồng và dòng gợi ý backtrace). Không có lỗi Võ Đang. Không tick bộ đầy đủ đạt; CI không có data không thay thế kết quả này. Hash cả 47 script runtime giữ nguyên.

## Tái lập phép thử dữ liệu thiếu

Chạy trên worktree phụ của commit PR, không dùng checkout có runtime đang chơi:

```sh
git worktree add --detach /tmp/jx295-missing-review HEAD
cd /tmp/jx295-missing-review
mkdir -p data/server
cargo test -p gameserver wudang_quest_tests --locked -- --nocapture
# Kỳ vọng exit 101: cả 6 test báo thiếu script, không báo đạt.
mv data/server server-empty-fixture
touch bins/gameserver/build.rs
cargo test -p gameserver wudang_quest_tests --locked -- --nocapture
# Kỳ vọng exit 0: 6 ignored, cần data/server.
```

Muốn tái hiện bản cũ, dùng file test từ `c82c57f` trong fixture có thư mục server rỗng; kỳ vọng thấy lỗi cũ là 6 test báo đạt.

## Giới hạn bằng chứng trong game

Client/server của phiên QA đã mở sẵn. Snapshot RoleDB chỉ giữ tên nhân vật QA, cấp/hệ/phái, các task và kỹ năng liên quan; không có mật khẩu hoặc thông tin tài khoản. Snapshot review ban đầu có task 5 = 5140; phiên chơi tiếp đã hoàn thành chặng 20 và 30, snapshot sau trả 30 có task 5 = 10240, item 133 = 0 và timer dừng. F12 đã chuyển sang có thể nhận cấp 40. Xem [ảnh và snapshot mới](gameplay.md). Ký danh và chặng 40–90 chưa xác minh trong client. 365/368 có cấp 20 từ chuẩn bị Admin; 159/164/158 đã có cấp 0, nên không suy ra phần thưởng cấp mới từ trạng thái sau trả. Không tick điều kiện đi hết chuỗi, tiếp tục dùng `Refs #295`.

### Dữ liệu thiếu sau sửa

```text
test wudang_quest_tests::quest_maps_place_each_target_and_connect_both_ways ... FAILED
test wudang_quest_tests::level_90_grant_has_no_skill_after_shxt ... FAILED
test wudang_quest_tests::herb_quest_fails_when_the_timer_ends_and_can_start_again ... FAILED
test wudang_quest_tests::sect_quests_run_from_the_entry_to_the_level_90_reward ... FAILED
test wudang_quest_tests::lost_quest_items_can_be_found_again ... FAILED
test wudang_quest_tests::joining_gives_only_the_two_entry_skills_at_each_level ... FAILED
test result: FAILED. 0 passed; 6 failed; 0 ignored; 0 measured; 438 filtered out; finished in 0.00s
```

### Bản cũ với dữ liệu thiếu

```text
test wudang_quest_tests::sect_quests_run_from_the_entry_to_the_level_90_reward ... ok
test wudang_quest_tests::lost_quest_items_can_be_found_again ... ok
test wudang_quest_tests::joining_gives_only_the_two_entry_skills_at_each_level ... ok
test wudang_quest_tests::level_90_grant_has_no_skill_after_shxt ... ok
test wudang_quest_tests::quest_maps_place_each_target_and_connect_both_ways ... ok
test wudang_quest_tests::herb_quest_fails_when_the_timer_ends_and_can_start_again ... ok
test result: ok. 6 passed; 0 failed; 0 ignored; 0 measured; 438 filtered out; finished in 0.00s
```

### Không có data/server

```text
test wudang_quest_tests::herb_quest_fails_when_the_timer_ends_and_can_start_again ... ignored, cần data/server
test wudang_quest_tests::joining_gives_only_the_two_entry_skills_at_each_level ... ignored, cần data/server
test wudang_quest_tests::level_90_grant_has_no_skill_after_shxt ... ignored, cần data/server
test wudang_quest_tests::lost_quest_items_can_be_found_again ... ignored, cần data/server
test wudang_quest_tests::quest_maps_place_each_target_and_connect_both_ways ... ignored, cần data/server
test wudang_quest_tests::sect_quests_run_from_the_entry_to_the_level_90_reward ... ignored, cần data/server
test result: ok. 0 passed; 0 failed; 6 ignored; 0 measured; 438 filtered out; finished in 0.00s
```

## Lượt review sau chơi thực cấp 30

- Sửa report và mô tả PR còn ghi phạm vi cũ chỉ tới cấp 10. Bổ sung ảnh nhiệm vụ 20/30 và snapshot sau trả, giữ nguyên các điều kiện chưa kiểm chứng.
- Kiểm tra lại diff Rust: thay đổi chỉ làm dữ liệu bắt buộc thiếu phải báo lỗi, không thay gameplay hoặc callback Lua.
- PR chưa có review/inline comment mới cần xử lý tại thời điểm kiểm tra. Không merge main.
- Chạy lại `cargo test -p gameserver wudang_ --locked -- --nocapture`: **13 đạt / 0 lỗi / 0 bỏ qua**. Không đổi code sau lượt workspace 818 đạt / 9 lỗi đã lưu, nên không chạy lại toàn workspace cho cập nhật ảnh/report.
