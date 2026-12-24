---
status: open
type: task
priority: 2
parent: mxyx
deps: []
owner:
---

# [Trang bị] Nạp và kiểm tra đủ điều kiện mặc

## Bối cảnh

`ItemCatalog` trong `bins/gameserver/src/item.rs` chỉ lấy cấp/giới tính cho đồ thường; đường tạo item thường gán req_str/req_dex bằng 0 và req_faction=None. Đồ Hoàng Kim có nạp thêm sức mạnh/thân pháp/môn phái nhưng chưa đủ tám loại điều kiện. `equip_from_bag_slot` và `equip_from_store_box` trong `bins/gameserver/src/player.rs` chưa kiểm tra thể chất, nội công và ngũ hành.

Dữ liệu ưu tiên: `data/client/settings/item/meleeweapon.txt`, `armor.txt` và bảng trang bị SHXT tương ứng. Đếm yêu cầu sức mạnh có giá trị dương: 60 dòng meleeweapon và 236 dòng armor. Armor có 40 dòng yêu cầu ngũ hành (37), 36 dòng môn phái (39). Giá trị 0 có thể hợp lệ với enum giới tính/ngũ hành/môn phái, không dùng quy tắc >0 chung cho mọi trường.

## Việc cần làm

1. Mở `re/dump/jx_linux_y` bằng REA/Ghidra 12.2 trước khi sửa gameplay: xác minh `KItemList::EnoughAttrib` (0x080775d0), `CanEquip` (0x080777d0), đường tạo/nạp thuộc tính yêu cầu. Mã giả đầu mối: `re/dump/src/KItemList.c`. Ghi `RE.md` ánh xạ 32..39, điều kiện >=/==, chỉ số hiện tại hay gốc, thời điểm tính khi đổi đồ; nhánh môn phái cuối cùng phải đối chiếu SHXT trước khi giữ. Không lấy các case chuyển sinh/giá trị trang bị đời sau.
2. Nạp và bảo toàn đủ sức mạnh, thân pháp, thể chất, nội công, cấp, ngũ hành, giới tính, môn phái từ client qua template, instance, tạo đồ/drop/shop/Lua và lưu role. Không hardcode điều kiện theo tên/ID, không sửa item đã lưu mà không xác minh quy tắc gốc. Nếu schema đổi, thêm mặc định tương thích và test round-trip dữ liệu cũ.
3. Dùng chung hàm kiểm tra cho mặc từ túi, rương và đường thao tác trang bị khác có thể đi vòng qua hai hàm này. Kiểm tra cả thay nhẫn/slot cụ thể, món đang thay có bonus giúp đủ điều kiện, túi không còn chỗ cho món cũ. Khi từ chối, không di chuyển/mất/nhân đôi đồ hoặc đổi bonus.
4. Xác minh quy tắc thay đồ có loại bonus món cũ trước khi xét yêu cầu hay không; không tự sửa thành hệ tự tháo dây chuyền trang bị nếu gốc không có. Ghi rõ enum 0 hợp lệ và cách xử lý trường thiếu/không hỗ trợ.
5. Phối hợp `lfn4`/PR #205 về item tím và `7y61`/PR #159 về ngựa: giữ các trường/thuộc tính đã có, chỉ thêm điều kiện core SHXT. Không nhập logic Lua tạo đồ vào Rust.

## Hoàn thành khi

- [ ] RE trực tiếp và `RE.md` xác nhận tám điều kiện, thứ tự đổi đồ và chỉ số dùng để kiểm tra.
- [ ] Test dưới/bằng/trên ngưỡng số học và enum đúng/sai gồm 0 hợp lệ đạt với dữ liệu client.
- [ ] Đồ thường/Hoàng Kim giữ đủ yêu cầu qua tạo/nạp/lưu; role cũ đọc được nếu schema đổi.
- [ ] Test mặc từ túi/rương, đổi slot/nhẫn, đổi món có bonus và túi đầy đạt; thất bại không đổi inventory/bonus.
- [ ] `cargo test -p gameserver` đạt; chỉ tick điều kiện thực sự kiểm tra.

## Ngoài phạm vi

Cân bằng yêu cầu, giao diện vật phẩm, khảm nạm, đồ Bạch Kim và các điều kiện chuyển sinh đời sau.
