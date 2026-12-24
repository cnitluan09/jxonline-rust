---
status: done
type: task
priority: 2
parent: 0mwk
deps: []
owner: cnitluan09
github: 109
---

# [Kỹ năng] Nga My: bỏ skill sau SHXT (712, 1061, 1062, 1114)

## Bối cảnh

`add_em(90)` đang thêm 712, 1061, 1062 và 1114. Bốn skill này ra đời sau SHXT.

## Việc cần làm

- Bỏ bốn skill khỏi `add_em` trong `script/global/skills_table.lua`.
- Cùng file có 712 trong danh sách cấp 9 của Nga My. Kiểm tra nơi dùng danh sách, rồi bỏ 712 nếu nó cấp skill cho người chơi.
- Bỏ 712 khỏi danh sách Nga My của Thẻ Admin: `bins/gameserver/src/player.rs:1328`.
- `bins/gameserver/src/admin_card.rs:18` ghi 712 là skill 120 của Nga My, cho một nút riêng. Hỏi người dùng trước khi đổi nút này, vì nó áp dụng cho mọi phái.

`data/` không nằm trong git. Thay đổi dữ liệu phải đi kèm script đồng bộ chạy lại được trong `scripts/`, và test tự bỏ qua khi thiếu dữ liệu. PR #129 (`scripts/sync_thuy_yen.py`) là mẫu.

Không sửa nhân vật đã lưu: ai đã có các skill này thì vẫn giữ.

## Hoàn thành khi

- [x] `add_em(90)` không cho skill nào trong bốn skill trên, và vẫn cho 328, 380, 332.
- [x] Danh sách skill Nga My của Thẻ Admin không có 712.
- [x] Phái khác không đổi.
- [x] Có test cho các điểm trên, `cargo test -p gameserver` đạt.

## Triển khai và đối chiếu

- Nhận task bằng commit owner và push lên fork trước khi triển khai; draft PR gửi vào repo gốc.
- Đã được phép ẩn và chặn cấp 120 riêng cho Nga My trên Thẻ Admin; giữ nguyên các phái khác.
- `sect_skill_list` của ba tên `峨嵋派`, `emei`, `ngami` còn 18 kỹ năng: đến 9x và Khinh Công `210`.
- Thẻ Admin không hiện nút 120 cho Nga My, không cấp `712` qua mở khóa toàn bộ và từ chối callback 120 cũ sau khi đổi phái. Giữ nguyên việc chặn 120 của Thiên Nhẫn đã có trên `main` qua task `u33b`.
- Đối chiếu bản client SHXT của `script/global/skills_table.lua`: không có bốn kỹ năng đời sau;
  `332` được khôi phục khi task tạm `20 = 332`. Không thay quy tắc cấp của các kỹ năng SHXT trong runtime.
- Cần đọc cùng file phía server vì bản runtime 6.0 có bốn nhánh cấp bổ sung và bảng hỗ trợ không có trong client SHXT.
  `HoTroSkill` đọc `tbAllSkill.emei[9]` và cấp từng kỹ năng trong danh sách, nên phải loại `712` ở đó.
- Sau khi đồng bộ dữ liệu, chạy:

```sh
python3 scripts/sync_emei_shxt.py data/server
python3 scripts/sync_emei_shxt.py data/server --check
```

- Công cụ chỉ sửa hàm `add_em` và nhánh `emei` trong bảng hỗ trợ; giữ nguyên byte ngoài hai khối này,
  BOM/CRLF, bảng định nghĩa kỹ năng và role đã lưu. Nếu gặp dạng chưa nhận diện thì từ chối trước khi ghi.
- Test Thẻ Admin dùng bảng giả lập có đủ bốn kỹ năng đời sau, kiểm tra cả ba tên Nga My,
  cấp 9x, mở khóa, callback cũ, toàn bộ chín phái còn lại và round-trip role đã có các kỹ năng này.
- Test Nga My được tách vào `bins/gameserver/src/listen/tests/emei.rs` và `bins/gameserver/src/lua_vm/tests/emei.rs`.
- Test Lua VM chạy script SHXT gốc và runtime đã đồng bộ, kiểm tra không cấp mới/nâng cấp bốn kỹ năng đời sau,
  vẫn có `328`, `380`, `332`. Test tự bỏ qua khi không có dữ liệu.
- Nhánh dựng kỹ năng cho tài khoản thử nghiệm/VIP giữ nguyên cấp và EXP của bốn kỹ năng Nga My đã có, kể cả cấp 0. Các kỹ năng này không làm vòng dựng kỹ năng lặp lại; kỹ năng chưa nhận diện vẫn được xử lý như trước và nhân vật mới không được cấp kỹ năng đời sau. Có test cho ba tên Nga My và chín phái khác.
- Công cụ nhận diện khai báo `tbAllSkill` thụt lề hoặc xuống dòng sau dấu `=`; nếu có tham chiếu bảng nhưng không nhận diện được khai báo thì từ chối trước khi ghi.
- Test Python kiểm tra chỉ sửa Nga My, BOM/CRLF, dữ liệu SHXT không cần đổi, tính lặp lại,
  `--check`, giữ nguyên file khi gặp lệnh phụ trên cùng dòng hoặc danh sách hỗ trợ chưa nhận diện.

Kết quả kiểm chứng:

- `cargo test -p gameserver`: 235 test đạt, 0 lỗi, không bỏ qua test; gồm năm test `vuwa`.
- `python3 -m unittest discover -s scripts -p 'test_sync_emei_shxt.py'`: mười test đạt.
- `python3 -m unittest discover -s scripts -p 'test_sync_*shxt.py'`: 17 test đạt, gồm cả bảy test đồng bộ Thiên Nhẫn từ `u33b`.
- `python3 scripts/sync_emei_shxt.py data/server --check`: 0 file cần sửa sau khi áp dụng.
- `git diff --check`: đạt.

## Ngoài phạm vi

Skill sau SHXT của phái khác.
