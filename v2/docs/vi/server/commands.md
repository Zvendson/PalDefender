# Lệnh

Viết lệnh trong khung chat của game, hoặc gửi qua [RCON](rcon.md) mà không có dấu gạch chéo.

- `<this>` là bắt buộc, `[this]` có thể bỏ qua.
- **Người chơi** nghĩa là một UserId như `steam_76561190000000000` hoặc `gdk_2535400000000000`, hoặc một PlayerUId. `/iwantplayerlist` hiện chúng trong danh sách người chơi của game, và hồ sơ trong cửa sổ cũng vậy.
- **RCON** cho biết lệnh có dùng được ở đó không. RCON không có nhân vật trong game, nên luôn cần một vị trí hoặc một người chơi.
- **Quyền** là thứ mà một [vai trò](roles.md) cần có để dùng lệnh.

!!! tip "Tìm các id ở đâu?"
    [paldeck.cc](https://paldeck.cc/) liệt kê id của [vật phẩm](https://paldeck.cc/items), [Pal](https://paldeck.cc/pals), [kỹ thuật](https://paldeck.cc/technology), [công trình](https://paldeck.cc/buildings), [kỹ năng bị động](https://paldeck.cc/passives) và [kỹ năng](https://paldeck.cc/skills). Trong cửa sổ, bạn chọn mọi thứ theo tên.

![Các câu trả lời của PalDefender trong khung chat](../../assets/server/chat.png)

## Dành cho mọi người chơi {#players}

| Lệnh | Nó làm gì |
| --- | --- |
| `/w <player> <message>`, `/whisper` | Nhắn riêng cho một người chơi. Ở đây dùng tên cũng được. |
| `/r <message>`, `/reply` | Trả lời người vừa nhắn cho bạn gần nhất. |
| `/report <player> <reason>` | Báo cáo một người chơi với quản trị viên. |
| `/setlogin <password>` | Cho người chơi có vai trò: chọn mật khẩu. |
| `/login <password>` | Cho người chơi có vai trò: đăng nhập. |
| `/adminlogin <password>` | Đăng nhập bằng mật khẩu quản trị của máy chủ, giống như `/AdminPassword`. |

## Quản lý người chơi {#moderation}

| Lệnh | Nó làm gì | RCON | Quyền |
| --- | --- | :-: | --- |
| `/kick <player> [reason]` | Đuổi một người chơi. | ✓ | `Players.Kick` |
| `/ban <player> [reason]` | Cấm một người chơi vĩnh viễn. | ✓ | `Players.Ban` |
| `/tempban <player> <length> [reason]` | Cấm trong một thời gian, chẳng hạn `30m`, `12h`, `7d` hoặc `2w`. | ✓ | `Players.Ban` |
| `/ipban <player> [reason]` | Cấm địa chỉ IP của một người chơi đang trực tuyến. | ✓ | `Players.Ban` |
| `/banip <address>` | Cấm một địa chỉ IP. | ✓ | `Players.Ban` |
| `/unban <player> [reason]` | Gỡ một lệnh cấm. | ✓ | `Players.Unban` |
| `/unbanip <address>` | Gỡ lệnh cấm của một địa chỉ IP. | ✓ | `Players.Unban` |
| `/getip <player>` | Hiện địa chỉ IP của một người chơi. | ✓ | `Players.ViewIdentity` |
| `/whitelist_add <player>` | Thêm một người chơi vào danh sách trắng. | ✓ | `Whitelist.Add` |
| `/whitelist_remove <player>` | Xóa một người chơi khỏi danh sách trắng. | ✓ | `Whitelist.Remove` |
| `/whitelist_get` | Hiện danh sách trắng. | ✓ | `Whitelist.View` |
| `/spectate` | Bật chế độ khán giả của game. | | `Commands.UseOthers` |
| `/imcheater` | Thử trên chính bạn những gì xảy ra với kẻ gian lận. | | `Commands.UseOthers` |

## Người chơi {#characters}

| Lệnh | Nó làm gì | RCON | Quyền |
| --- | --- | :-: | --- |
| `/tp …` | Dịch chuyển, xem [bên dưới](#tp). | ✓ | `Players.TeleportTo`, `Players.Bring`, `Map.TeleportToPoint` |
| `/getpos [player]` | Hiện vị trí của bạn hoặc của một người chơi. | ✓ | `Map.View` |
| `/hurt <player> <amount> [attacker]` | Lấy đi máu: số điểm như `50`, hoặc tỷ lệ như `25%`. | ✓ | `Players.Hurt` |
| `/kill <player> [attacker]` | Giết một người chơi. | ✓ | `Players.Kill` |
| `/give_exp <player> <amount>` | Tặng kinh nghiệm. | ✓ | `Players.GiveExp` |
| `/givestats <player> [amount]` | Tặng điểm chỉ số chưa dùng. Số âm sẽ lấy đi. | ✓ | `Players.ChangeStatusPoints` |
| `/givetechpoints <player> [amount]` | Tặng điểm kỹ thuật. | ✓ | `Players.ChangeTechnologyPoints` |
| `/givebosstechpoints <player> [amount]` | Tặng điểm kỹ thuật cổ đại. | ✓ | `Players.ChangeAncientPoints` |
| `/learntech <player> <technology>` | Dạy một kỹ thuật, hoặc `all` là tất cả. | ✓ | `Players.LearnTechnology` |
| `/unlearntech <player> <technology>` | Lấy đi một kỹ thuật, hoặc `all` là tất cả. | ✓ | `Players.ForgetTechnology` |
| `/renameplayer <player> <name>` | Đổi tên một người chơi. | ✓ | `Commands.UseOthers` |
| `/setguildleader <player>` | Đưa một người chơi lên làm trưởng bang hội của họ. | ✓ | `Guilds.SetRank` |

Những lệnh sau làm điều tương tự cho chính bạn và không cần người chơi: `/giveme_exp`, `/givemestats`, `/givemetechpoints`, `/givemebosstechpoints`.

## Vật phẩm {#items}

| Lệnh | Nó làm gì | RCON | Quyền |
| --- | --- | :-: | --- |
| `/give <player> <item> [amount]` | Tặng một vật phẩm. | ✓ | `Players.GiveItem` |
| `/giveitems <player> <item>[:<amount>] …` | Tặng nhiều vật phẩm, chẳng hạn `Wood:50 Stone:20`. | ✓ | `Players.GiveItem` |
| `/giveme <item> [amount]` | Tặng cho chính bạn một vật phẩm. | | `Players.GiveItem` |
| `/delitem <player> <item> [amount]` | Xóa một vật phẩm. `all` xóa toàn bộ số lượng. | ✓ | `Players.DeleteItem` |
| `/delitems <player> <item>[:<amount>] …` | Xóa nhiều vật phẩm. | ✓ | `Players.DeleteItem` |
| `/clearinv <player> <container> …` | Dọn sạch `items`, `keyitems`, `armor`, `weapons`, `food`, `dropslot` hoặc `all`. | ✓ | `Players.DeleteItem` |
| `/give_relic <player> <type> [amount]` | Tặng Tượng Lifmunk thuộc một [loại](#relics). | ✓ | `Players.SetRelic` |
| `/giveme_relic <type> [amount]` | Tặng Tượng Lifmunk cho chính bạn. | | `Players.SetRelic` |

## Pal {#pals}

| Lệnh | Nó làm gì | RCON | Quyền |
| --- | --- | :-: | --- |
| `/givepal <player> <Pal> [level]` | Tặng một Pal. | ✓ | `Players.GivePal` |
| `/givemepal <Pal> [level]` | Tặng cho chính bạn một Pal. | | `Players.GivePal` |
| `/givepal_j <player> <template>` | Tặng một Pal từ [mẫu](pal-templates.md). | ✓ | `Players.GivePal` |
| `/givemepal_j <template>` | Tặng cho chính bạn một Pal từ mẫu. | | `Players.GivePal` |
| `/giveegg <player> <egg> <Pal> [level]` | Tặng một quả [trứng](#eggs) có Pal đó bên trong. | ✓ | `Players.GiveEgg` |
| `/givemeegg <egg> <Pal> [level]` | Tặng cho chính bạn một quả trứng như vậy. | | `Players.GiveEgg` |
| `/giveegg_j <player> <egg> <template> [level]` | Tặng một quả trứng có Pal từ mẫu. | ✓ | `Players.GiveEgg` |
| `/givemeegg_j <egg> <template> [level]` | Tặng cho chính bạn một quả trứng như vậy. | | `Players.GiveEgg` |
| `/jetragon`, `/catwaifu` | Tặng cho chính bạn một con Jetragon rất mạnh, hoặc một Pal giúp nhân vật của bạn mạnh hơn. | | `Players.GivePal` |
| `/exportpals [player]` | Lưu mọi Pal của một người chơi thành mẫu. | ✓ | `Commands.UseOthers` |
| `/deletepals <player> [filter]` | Xóa Pal, xem [bên dưới](#deletepals). | ✓ | `Players.DeletePal` |

## Tạo Pal và NPC {#spawning}

| Lệnh | Nó làm gì | RCON | Quyền |
| --- | --- | :-: | --- |
| `/spawnpal <Pal> [X Y Z] [level]` | Tạo một Pal gần bạn hoặc tại một vị trí. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex <Pal> [X Y Z] [level]` | Như trên, và đếm xem ai gây bao nhiêu sát thương. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_j <template> [X Y Z]` | Tạo một Pal từ [mẫu](pal-templates.md). | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex_j <template> [X Y Z]` | Như trên, và đếm sát thương. | ✓ | `Creative.SpawnPal` |
| `/spawnnpc <NPC> [X Y Z] [level]` | Tạo một NPC. | ✓ | `Creative.SpawnNpc` |
| `/summon <file>` | Chạy một lần [triệu hồi](summons.md) kèm phần thưởng của nó. | ✓ | `Creative.Summon` |
| `/resetoilrig <rig> [part]` | Đặt lại giàn khoan dầu, xem [bên dưới](#resetoilrig). | | `Creative.ResetOilrig` |

## Căn cứ {#bases}

| Lệnh | Nó làm gì | RCON | Quyền |
| --- | --- | :-: | --- |
| `/getnearestbase [X Y Z]` | Cho biết căn cứ gần nhất là của ai. | ✓ | `Bases.View` |
| `/gotonearestbase [X Y Z]` | Dịch chuyển bạn đến căn cứ đó. | | `Map.TeleportToBase` |
| `/killnearestbase [X Y Z]` | Phá hủy căn cứ đó. PalDefender lưu nó trước. | ✓ | `Bases.DestroyBase` |
| `/storebase [meters] [X Y]` | [Lưu](bases.md) căn cứ gần nhất. | ✓ | `Bases.Store` |
| `/storedbases` | Liệt kê 10 căn cứ đã lưu mới nhất. | ✓ | `Bases.ViewStored` |
| `/putbackbase <number or last> [force]` | Khôi phục một căn cứ đã lưu. | ✓ | `Bases.PutBack` |
| `/placebase <number or last> [degrees] [items] [force]` | Dựng một bản sao tại nơi bạn đứng, cho bang hội của bạn. | | `Bases.PlaceCopy` |
| `/findbases …` | Tìm các căn cứ không ai dùng, xem [bên dưới](#findbases). | ✓ | `Commands.UseOthers` |
| `/exportguilds` | Ghi mọi bang hội vào `PalDefender/guildexport.json`. | ✓ | `Commands.UseOthers` |

## Máy chủ {#server}

| Lệnh | Nó làm gì | RCON | Quyền |
| --- | --- | :-: | --- |
| `/version` | Hiện phiên bản của game và của PalDefender. | ✓ | `Server.View` |
| `/reloadcfg` | Đọc lại các cài đặt, danh sách trắng và các lệnh cấm. | ✓ | `Commands.UseOthers` |
| `/pgbroadcast <message>` | Viết cho mọi người trong khung chat. | ✓ | `Messages.Broadcast` |
| `/alert <message>` | Hiện một thông báo lớn cho mọi người. | ✓ | `Messages.Alert` |
| `/send <type> <player> <message>` | Viết cho một người chơi: `msg`, `log`, `ilog`, `vilog` hoặc `alert`. | ✓ | `Messages.SendToPlayer` |
| `/settime <hour>` | Đặt thời gian: `0` đến `23`, `day` hoặc `night`. | ✓ | `Commands.UseOthers` |
| `/togglepvp` | Bật hoặc tắt PvP cho đến khi máy chủ khởi động lại. | | `Commands.UseOthers` |
| `/setting …` | Đọc và thay đổi các cài đặt của game đang chạy, xem [bên dưới](#setting). | ✓ | `Commands.UseOthers` |
| `/setadmin <player>` | Cho một người chơi làm quản trị viên của game, hoặc thu hồi quyền đó. Quyền này hết khi họ rời đi. | ✓ | `Commands.UseOthers` |
| `/addadminip <address>` | Thêm một địa chỉ vào `adminIPs`. | ✓ | `Commands.UseOthers` |
| `/iwantplayerlist` | Hiện id của mọi người chơi trong menu của game. | ✓ | `Commands.UseOthers` |
| `/gettechids`, `/getskinids` | Liệt kê id của các kỹ thuật hoặc trang phục. | ✓ | `Commands.UseOthers` |
| `/getrconcmds` | Liệt kê các lệnh dành cho RCON. | chỉ RCON | |

![Một cảnh báo](../../assets/server/alert.webp)

## Chính bạn {#self}

| Lệnh | Nó làm gì | Quyền |
| --- | --- | --- |
| `/godmode [on or off]` | Không gì làm bạn bị thương, và bạn không cần thức ăn. | `Cheats.GodMode` |
| `/admingun`, `/agun` | Tặng một khẩu súng phá hủy mọi thứ nó bắn trúng. Súng biến mất khi bạn chết hoặc rời đi. Hãy cúi người khi bắn một chiếc rương để xóa luôn những gì bên trong. | `Commands.UseOthers` |
| `/bypass [on or off]` | Tắt [quy tắc của vùng và quy tắc cho người chơi](zones-and-rules.md#bypass) đối với bạn. | `Zones.Bypass`, `Rules.Bypass` |
| `/adminlogout` | Kết thúc quyền quản trị của bạn. | |

## Thêm về một số lệnh {#more-about-some-commands}

### /tp {#tp}

| Lệnh | Ai đi đến đâu |
| --- | --- |
| `/tp <player>` | Bạn, đến chỗ người chơi |
| `/tp <player> <player>` | Người chơi thứ nhất, đến chỗ người thứ hai |
| `/tp <X> <Y> [Z]` | Bạn, đến vị trí đó trên bản đồ |
| `/tp <player> <X> <Y> [Z]` | Người chơi, đến vị trí đó |
| `/tp home` | Bạn, đến căn cứ gần nhất của bang hội mình |
| `/tp oilrig`, `/tp oilrig:Lv60` | Bạn, đến một giàn khoan dầu: `Lv30`, `Lv55` hoặc `Lv60` |

Nếu không có `Z`, PalDefender tự tìm mặt đất.

### /deletepals {#deletepals}

!!! danger "Nếu không có bộ lọc, mọi Pal của người chơi sẽ bị xóa"
    Bộ lọc mà PalDefender không hiểu sẽ không xóa gì cả.

| Bộ lọc | Ví dụ |
| --- | --- |
| `ID` | `ID Anubis, PinkLizard` |
| `Nick` | `Nick Fluffy` |
| `Gender` | `Gender male` |
| `Level`, `Rank` | `Level>10`, `Rank<=3`, `Level!=50` |
| `Lucky` | `Lucky true` |
| `Passives` | `Passives CraftSpeed_up1,Rare` |
| `Limit` | `Limit 3` xóa nhiều nhất ba con |

```text
/deletepals steam_76561190000000000 ID Anubis Level<20 Limit 3
```

### /resetoilrig {#resetoilrig}

`<rig>` là `lv30`, `lv55`, `lv60` hoặc `all`. `[part]` là `cannons`, `gastanks`, `enemies` hoặc `helicopter`; nếu không có, cả giàn khoan được đặt lại từ đầu. `/resetoilrig launchers` dựng lại các bệ phóng tên lửa đã bị phá hủy của thế giới mở, điều mà game không bao giờ làm.

Người chơi đang ở giàn khoan chỉ thấy bình gas mới sau khi đã rời đi rồi quay lại.

### /findbases {#findbases}

```text
/findbases [empty|inactive|unused|all] [days=30] [builds<=5]
/findbases visit inactive days=14
/findbases next
/findbases kill next
```

`visit` đưa bạn đến căn cứ đầu tiên tìm được, `next` đến căn cứ tiếp theo, còn `kill` phá hủy căn cứ bạn đang nhìn. Cửa sổ làm điều tương tự với một danh sách, xem [căn cứ không hoạt động](bases.md#inactive).

### /setting {#setting}

```text
/setting list death
/setting PalDeathPenaltyTime get
/setting PalDeathPenaltyTime set 10
```

Lệnh này chỉ thay đổi game đang chạy và mất tác dụng sau khi khởi động lại. Game của người chơi có thể vẫn hiện giá trị cũ. Để thay đổi lâu dài, hãy dùng `PalWorldSettings.ini`.

### Trứng {#eggs}

Tên của trứng gồm `PalEgg_`, nguyên tố và kích thước từ `01` đến `05`, chẳng hạn `PalEgg_Dragon_05`. Các nguyên tố là `Normal`, `Fire`, `Water`, `Leaf`, `Electricity`, `Ice`, `Earth`, `Dark` và `Dragon`.

### Tượng Lifmunk {#relics}

`CapturePower`, `HungerReduction`, `SwimSpeed`, `FoodDecayReduction`, `JumpPower`, `GliderSpeed`, `ClimbSpeed`, `StatusAilmentResist`, `StaminaReduction`, `SphereHoming`, `ExpBonus`, `RainbowPassiveRate`, `MoveSpeed`
