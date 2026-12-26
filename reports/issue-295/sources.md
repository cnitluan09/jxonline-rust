# Script Võ Đang dùng để kiểm thử #295

Ưu tiên tìm bản SHXT ở data/client; những file thiếu ở client dùng bản runtime data/server đã đồng bộ qua #139. Đây là kiểm chứng runtime hiện có, không nhập thêm server dump.

| File | Client SHXT | Runtime server |
|---|---|---|
| `script/global/skills_table.lua` | có | có |
| `script/global/各派接引弟子/武当接引弟子.lua` | thiếu | có |
| `script/中原北区/伏牛山/伏牛山西/trap/伏牛山西1to天心洞1.lua` | thiếu | có |
| `script/中原北区/伏牛山/伏牛山西/trap/伏牛山西2to天心洞2.lua` | thiếu | có |
| `script/中原北区/伏牛山/伏牛山西/trap/伏牛山西3to天心洞3.lua` | thiếu | có |
| `script/中原北区/伏牛山/天心洞迷宫/npc/wdenemy05/wdenemy05.lua` | thiếu | có |
| `script/中原南区/伏牛山/伏牛山东/npc/wdenemy03/wdenemy03.lua` | thiếu | có |
| `script/中原南区/伏牛山/伏牛山东/obj/wdobj04.lua` | thiếu | có |
| `script/中原南区/伏牛山/伏牛山东/obj/wdobj05.lua` | thiếu | có |
| `script/中原南区/伏牛山/伏牛山东/obj/wdobj06.lua` | thiếu | có |
| `script/中原南区/伏牛山/伏牛山东/obj/wdobj07.lua` | thiếu | có |
| `script/中原南区/伏牛山/伏牛山东/obj/wdobj08.lua` | thiếu | có |
| `script/中原南区/伏牛山/周云泉居所/npc/战斗_雷决.lua` | thiếu | có |
| `script/中原南区/伏牛山/鸡冠洞迷宫/npc/wdenemy04_1/wdenemy04_1.lua` | thiếu | có |
| `script/中原南区/伏牛山/鸡冠洞迷宫/npc/wdenemy04_2/wdenemy04_2.lua` | thiếu | có |
| `script/中原南区/伏牛山/鸡冠洞迷宫/npc/wdenemy04_3/wdenemy04_3.lua` | thiếu | có |
| `script/中原南区/伏牛山/鸡冠洞迷宫/npc/wdenemy04_4/wdenemy04_4.lua` | thiếu | có |
| `script/中原南区/伏牛山/鸡冠洞迷宫/npc/wdenemy04_5/wdenemy04_5.lua` | thiếu | có |
| `script/中原南区/伏牛山/鸡冠洞迷宫/npc/wdenemy04_6/wdenemy04_6.lua` | thiếu | có |
| `script/中原南区/伏牛山/鸡冠洞迷宫/npc/wdnpc07/wdnpc07.lua` | thiếu | có |
| `script/中原南区/武当派/井底迷宫/npc/wdenemy01/wdenemy01.lua` | thiếu | có |
| `script/中原南区/武当派/井底迷宫/trap/井底迷宫to武当派.lua` | thiếu | có |
| `script/中原南区/武当派/十方殿/npc/wd_ontime.lua` | thiếu | có |
| `script/中原南区/武当派/十方殿/npc/wdnpc05/wdnpc05.lua` | thiếu | có |
| `script/中原南区/武当派/十方殿/npc/路人_徐中原.lua` | thiếu | có |
| `script/中原南区/武当派/武当派/npc/wdnpc01/wdnpc01.lua` | thiếu | có |
| `script/中原南区/武当派/武当派/npc/wdnpc03/wdnpc03.lua` | thiếu | có |
| `script/中原南区/武当派/武当派/npc/wdnpc06/wdnpc06.lua` | thiếu | có |
| `script/中原南区/武当派/武当派/npc/路人_李天目.lua` | thiếu | có |
| `script/中原南区/武当派/武当派/obj/wdobj01.lua` | thiếu | có |
| `script/中原南区/武当派/武当派/obj/wdobj02.lua` | thiếu | có |
| `script/中原南区/武当派/武当派/obj/wdobj03.lua` | thiếu | có |
| `script/中原南区/武当派/火狼洞迷宫/npc/wdenemy02_1/wdenemy02_1.lua` | thiếu | có |
| `script/中原南区/武当派/火狼洞迷宫/npc/wdenemy02_2/wdenemy02_2.lua` | thiếu | có |
| `script/中原南区/武当派/父母殿/npc/wdnpc04/wdnpc04.lua` | thiếu | có |
| `script/中原南区/武当派/紫霄大殿/npc/wdnpc02/wdnpc02.lua` | thiếu | có |
| `script/中原南区/武当派/龙虎殿/npc/wdnpc08/wdnpc08.lua` | thiếu | có |
| `script/中原南区/襄阳/襄阳/npc/襄阳_杂货店老板对话.lua` | thiếu | có |
| `script/中原南区/襄阳/襄阳/npc/襄阳_药店老板对话.lua` | thiếu | có |
| `script/中原南区/襄阳/襄阳/npc/襄阳_衙门卫兵1对话.lua` | thiếu | có |
| `script/中原南区/襄阳/襄阳/npc/襄阳_衙门卫兵2对话.lua` | thiếu | có |
| `script/中原南区/襄阳/襄阳/npc/襄阳_路人8邓家嫂子对话.lua` | thiếu | có |
| `script/中原南区/襄阳/襄阳/npc/襄阳_铁匠对话.lua` | thiếu | có |
| `script/中原南区/襄阳/襄阳/obj/wdobj09.lua` | thiếu | có |
| `script/中原南区/襄阳/襄阳/obj/wdobj10.lua` | thiếu | có |
| `script/中原南区/襄阳/襄阳/obj/wdobj11.lua` | thiếu | có |
| `script/中原南区/襄阳/襄阳城衙门秘道/npc/wdenemy06/wdenemy06.lua` | thiếu | có |

## Kiểm tra nguồn của phiên test

47/47 đường dẫn có trong runtime; không lấy thêm dump hay sửa script. Các script NPC/quái/obj/trap thiếu ở cây client SHXT nên test dùng bản runtime đã đồng bộ. Riêng `script/global/skills_table.lua` có ở cả hai cây: test thưởng phải chạy đúng file runtime mà GameServer đang dùng sau #139, không thay nó bằng bản client và không chép thêm bản server ngoài vào.

## SHA-256 runtime tại thời điểm ghi report

| File dưới data/server | SHA-256 |
|---|---|
| `script/global/skills_table.lua` | `1f6af6c9e6b219b1e6b1ba7f87f929a7c5bbeb92eff0a740ffeec400e787ac90` |
| `script/global/各派接引弟子/武当接引弟子.lua` | `635427efd6aa7dcf3e3f5df88795e6b8ee56cab6cb4914d343fd750ed7d6f163` |
| `script/中原北区/伏牛山/伏牛山西/trap/伏牛山西1to天心洞1.lua` | `6d57df8b2b81b20034280007a0d78569e0e71314d64cd30d39477e533c9f61c3` |
| `script/中原北区/伏牛山/伏牛山西/trap/伏牛山西2to天心洞2.lua` | `eb199ee5cdfb2f606bd85ed70c951aa678f2f9d1ee55c9e32807529484768bba` |
| `script/中原北区/伏牛山/伏牛山西/trap/伏牛山西3to天心洞3.lua` | `56a67ecaabf856a353769d2e4514d09bc401fe4a8c1e9bc014cbbeafbb70d8b6` |
| `script/中原北区/伏牛山/天心洞迷宫/npc/wdenemy05/wdenemy05.lua` | `c9e72193895519835aea70aad5671250e1a1cf3f91103b924c3662533437fbfd` |
| `script/中原南区/伏牛山/伏牛山东/npc/wdenemy03/wdenemy03.lua` | `5e0cafab91f614e8a7afaaa379b9a9fa2ba4cb45338cdf391852f28a3b810ba4` |
| `script/中原南区/伏牛山/伏牛山东/obj/wdobj04.lua` | `c0291af65dc9e5969b666c1286a774c52e04943984779d9341ac71db78e68cec` |
| `script/中原南区/伏牛山/伏牛山东/obj/wdobj05.lua` | `1f76c7dbee4cdec372b4171ded3e62f1249a54faaa98f4cfedc00cd045533c6b` |
| `script/中原南区/伏牛山/伏牛山东/obj/wdobj06.lua` | `2aac9068a5f6e48f62cf5d2ed2a9a7aa4c070798a4c1e4f3debe6d65994f00c8` |
| `script/中原南区/伏牛山/伏牛山东/obj/wdobj07.lua` | `0bec30b4b86ea23bf8f254c69cac2c39a7f6ac4236c6b95b844b3d9c7ef4c2d9` |
| `script/中原南区/伏牛山/伏牛山东/obj/wdobj08.lua` | `de2095fc16a2d0bebd3b303b08753b48deca8c9ce9dfe272b4fd1b71997dc7df` |
| `script/中原南区/伏牛山/周云泉居所/npc/战斗_雷决.lua` | `e19e20bab498bb4d56e27551af1b3147c2eb6c06470704111b712417bdc0db3a` |
| `script/中原南区/伏牛山/鸡冠洞迷宫/npc/wdenemy04_1/wdenemy04_1.lua` | `4df841fd9fc7d07dd64c6c85c5f21c02c74af09179f459427622d205c11705b8` |
| `script/中原南区/伏牛山/鸡冠洞迷宫/npc/wdenemy04_2/wdenemy04_2.lua` | `8113bab15bfcea0b2bec6f6d9777e0d3c4c86aed0adc8b7235ecacbbebc15daa` |
| `script/中原南区/伏牛山/鸡冠洞迷宫/npc/wdenemy04_3/wdenemy04_3.lua` | `dfe94c0dc76ce43170b233bc39ed6acd182f7430101ac9e438fb0632fd036834` |
| `script/中原南区/伏牛山/鸡冠洞迷宫/npc/wdenemy04_4/wdenemy04_4.lua` | `1d3b84fb97dae4d15c543c4dd3a8de30368bcd945039517a93d4b889493e1b5a` |
| `script/中原南区/伏牛山/鸡冠洞迷宫/npc/wdenemy04_5/wdenemy04_5.lua` | `f8f240a21e4fd0c63a2932f2e08178f91424f1856dda24ce72c2fa187f2f3ceb` |
| `script/中原南区/伏牛山/鸡冠洞迷宫/npc/wdenemy04_6/wdenemy04_6.lua` | `5148b6fab3a61f533b4552806a682fbf3486b4bcf130ce4433a93c8253542040` |
| `script/中原南区/伏牛山/鸡冠洞迷宫/npc/wdnpc07/wdnpc07.lua` | `396c0ab4f3fda612d238bd64a1d9080eb25eea4b5b43e3b8b0f4f71253ded3a4` |
| `script/中原南区/武当派/井底迷宫/npc/wdenemy01/wdenemy01.lua` | `fc4bcbfae3b940b5c909cceb72f080602a55352bda31e1b19912a54aa05f71e7` |
| `script/中原南区/武当派/井底迷宫/trap/井底迷宫to武当派.lua` | `155fadf1837cfa16bc4ebd4f6ef6daa0218d3b204725ae0849d04df0795399b9` |
| `script/中原南区/武当派/十方殿/npc/wd_ontime.lua` | `87f56bf2b29825407f933b1118e656cda0698885ce32eafc0ce366f6782b9bf5` |
| `script/中原南区/武当派/十方殿/npc/wdnpc05/wdnpc05.lua` | `277a65074e4a87e704d8786ba3fd48c3e5e48d43ef1bea3bf557079dd05e9013` |
| `script/中原南区/武当派/十方殿/npc/路人_徐中原.lua` | `dbfb17017f704da65a1b9f137b1ef4393eb988e2d897aa4e27f9136278930eaa` |
| `script/中原南区/武当派/武当派/npc/wdnpc01/wdnpc01.lua` | `d8f7e35b0f44eca9f8aca60273f568cf3d851f8681aaa8b6148da4b0107328b7` |
| `script/中原南区/武当派/武当派/npc/wdnpc03/wdnpc03.lua` | `3634f12d4e3ec18494c947ec203abe9c2e9cf5b1417404d53bd993556c39abe4` |
| `script/中原南区/武当派/武当派/npc/wdnpc06/wdnpc06.lua` | `1d24ffd63f1af4f348bb8f4d8257c69a703b01b5b12952055936bf2c829785eb` |
| `script/中原南区/武当派/武当派/npc/路人_李天目.lua` | `ad57f1eeee85256c42296ef1c3496074f2e9d1b0eca238870007be45a822e592` |
| `script/中原南区/武当派/武当派/obj/wdobj01.lua` | `5c28e4206a5f3dbd285db9992e9809f65053e4633b47f6d4ff280a142eb19693` |
| `script/中原南区/武当派/武当派/obj/wdobj02.lua` | `a73317bfea3e1483c8777355044b923e822525a4847dcfc1325b465ad1ad5917` |
| `script/中原南区/武当派/武当派/obj/wdobj03.lua` | `af3f12bd76eb8c446ad4be95215d5f32020785f0056907fce3016295259313e4` |
| `script/中原南区/武当派/火狼洞迷宫/npc/wdenemy02_1/wdenemy02_1.lua` | `6c17c690b496d648f7ba22bf2f2a981281c10dfd90324ca62524c6ddd1c1e212` |
| `script/中原南区/武当派/火狼洞迷宫/npc/wdenemy02_2/wdenemy02_2.lua` | `46bb104809bab63f5799f25342c78f16edd1400abc6eb2cd86c0dec81b8209f4` |
| `script/中原南区/武当派/父母殿/npc/wdnpc04/wdnpc04.lua` | `4c90315826744c416f583958fda4aa6600b1527cb612068e7f71631227f4ed78` |
| `script/中原南区/武当派/紫霄大殿/npc/wdnpc02/wdnpc02.lua` | `74d5004bc3a4b22afcf5b8279ab6675d51aa1df7662bf5c6b51f543eb5c561d0` |
| `script/中原南区/武当派/龙虎殿/npc/wdnpc08/wdnpc08.lua` | `3fdd2400cd7079dd9f94c163dc65f1e918b1fdc8b672d58421efc73e9842344a` |
| `script/中原南区/襄阳/襄阳/npc/襄阳_杂货店老板对话.lua` | `14db92ab836e88f080deb243116649cbf75a95848da8186d0bea30bddf48d4fa` |
| `script/中原南区/襄阳/襄阳/npc/襄阳_药店老板对话.lua` | `eac4e6b4dc90bf4eb22e2f2cc2c516e186f88549eb7344b7ed42a7cdd9594a75` |
| `script/中原南区/襄阳/襄阳/npc/襄阳_衙门卫兵1对话.lua` | `09b509817c671c6596fe198c01aab54626c48da0abe614695f5128c79a886f37` |
| `script/中原南区/襄阳/襄阳/npc/襄阳_衙门卫兵2对话.lua` | `78b5ad561a8f9cdeec96173adaa82279f7b4e1e42f1f2466bef7daf6abc18115` |
| `script/中原南区/襄阳/襄阳/npc/襄阳_路人8邓家嫂子对话.lua` | `52e6b81f8d1651f5dfed7f597966c8d31deac1c4b3b53d9a23195cf9927e5a8e` |
| `script/中原南区/襄阳/襄阳/npc/襄阳_铁匠对话.lua` | `2ed86e16d797925eda245857fa32642725e1f10bdcd710c89102cccb64223263` |
| `script/中原南区/襄阳/襄阳/obj/wdobj09.lua` | `408013c7cbdf271e06963c1eb8b5906b9a01ac934758a09ce436b07168fb019e` |
| `script/中原南区/襄阳/襄阳/obj/wdobj10.lua` | `0478d246eafe97ad810eeea0900abc91a21c0bc3e5d3d0bd586617205f57da41` |
| `script/中原南区/襄阳/襄阳/obj/wdobj11.lua` | `d55c7cbefe8e8df91c00c21ef74d10dadc3b827112c2f352978e542eff2cb655` |
| `script/中原南区/襄阳/襄阳城衙门秘道/npc/wdenemy06/wdenemy06.lua` | `94e77b8c140547742be272d5a2cfa0eb163818fb8e0b0b48678981ceda3c63da` |
