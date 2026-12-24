---
status: open
type: task
priority: 2
parent: mxyx
deps: []
owner:
---

# [Trang bị] Kiểm chứng kích hoạt ngũ hành của ngựa

## Bối cảnh

`ACTIVATED_BY[10]` trong `bins/gameserver/src/item.rs` hiện là [3,9]; `equip_active_count` trong `bins/gameserver/src/player.rs` dùng các cặp slot để đếm dòng kích hoạt; `compute_equip_bonuses` gọi nó và hiện chỉ tính bonus ngựa khi đang cưỡi. Mô tả epic cũ đề nghị [10,10] nhưng chưa đủ bằng chứng rằng chỉ đổi cặp slot sẽ đúng.

Mã giả `KItemList::GetEquipEnhance` có nhánh `nPlace - 10U < 5` trả 3 trước khi tra ms_ActivedEquip; vì vậy phải xác minh nhánh SHXT cho ô ngựa và mảng tĩnh thật, không suy kết quả từ một cặp slot. `7y61` sở hữu thuộc tính ngựa Phiên Vũ và bỏ bộ Định Quốc, task này không làm lại phần đó.

## Việc cần làm

1. RE trực tiếp `re/dump/jx_linux_y` bằng REA/Ghidra: `KItemList::GetEquipEnhance` (0x08078f20), GetActiveAttribNum (0x08079030), ms_ActivedEquip và caller áp thuộc tính. Đầu mối: `re/dump/src/KItemList.c`. Đối chiếu enum slot bằng DWARF và phạm vi SHXT; ghi `RE.md` nhánh ngựa, quan hệ hệ nhân vật/trang bị và số dòng được kích hoạt.
2. Kiểm tra các đường thường/Hoàng Kim và ảnh hưởng set/suite có thuộc SHXT; không bê nguyên các ô 11..14 đời sau. Nếu [3,9] đang lệch, sửa cơ chế nhỏ nhất có chứng cứ, không chỉ thay hằng bằng [10,10] rồi tự chứng minh bằng test cùng hằng.
3. Đối chiếu dữ liệu client `data/client/settings/item/horse.txt` và quy tắc hiện tại của `7y61`/PR #159 khi đã merge; không sửa giá trị item hoặc tạo fallback ngựa mới. Test thay đổi hệ nhân vật, hệ ngựa, có/không các món áo/giày để phân biệt các mô hình kích hoạt. Kiểm tra thêm lên/xuống ngựa và ngựa hỏng để giữ điều kiện áp bonus; việc thay số dòng được kích hoạt không được tự làm bonus có hiệu lực lúc chưa cưỡi nếu bản gốc không cho phép.
4. Nếu kết quả Rust đã đúng gốc sau các PR khác, giữ code và ghi chứng cứ/test hồi quy trong RE.md; không tạo thay đổi hành vi chỉ để có diff.

## Hoàn thành khi

- [ ] RE trực tiếp xác nhận ô ngựa và thứ tự nhánh/mảng kích hoạt; cập nhật `RE.md`.
- [ ] Test hệ nhân vật/ngựa và thay áo/giày chứng minh quy tắc gốc, không lặp lại hằng implementation.
- [ ] Hồi quy kích dòng của các ô SHXT khác, đồ Hoàng Kim và thuộc tính ngựa hiện có đạt.
- [ ] Test lên/xuống ngựa và ngựa hỏng theo hành vi gốc đạt; không cộng bonus ngoài điều kiện được phép.
- [ ] `cargo test -p gameserver` đạt. Nếu kết luận code hiện tại đã đúng, vẫn phải có chứng cứ RE và test hồi quy; lỗi baseline chưa giải quyết phải ghi rõ và giữ điều kiện test đạt chưa tick.

## Ngoài phạm vi

Giá trị ngựa Phiên Vũ và bộ Định Quốc (`7y61`), bộ trang bị đời sau, khảm nạm hoặc ô trang bị mới.
