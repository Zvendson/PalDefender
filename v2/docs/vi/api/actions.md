# Hành động

Các địa chỉ này thực hiện một việc gì đó. Hãy dùng `POST` và gửi các trường dưới dạng JSON. Trường nằm trong ngoặc vuông có thể bỏ qua.

- `Player` là UserId, PlayerUId hoặc tên của một người đang trực tuyến.
- Thay cho `Player`, hầu hết hành động với người chơi đều nhận `Players`: một danh sách tối đa 100 người, hoặc `"Online"` cho mọi người đang trực tuyến. Câu trả lời có một dòng cho từng người trong `Results`.
- `By` là một người chơi đang trực tuyến mà hành động được thực hiện tại vị trí của họ, dành cho những hành động cần một vị trí.
- `"WhenTheyJoin": true` biến thứ bạn tặng thành quà chờ sẵn cho người chơi đang ngoại tuyến.

## Tặng và lấy đi {#give}

| Địa chỉ | Trường |
| --- | --- |
| `players/give-item` | `Player`, `Item`, `Amount` |
| `players/give-items` | `Player`, `Items`: `[{"Item": "Wood", "Count": 5}]` |
| `players/give-pal` | `Player`, `NewPal` |
| `players/give-egg` | `Player`, `Item` (trứng), `NewPal` |
| `players/give-pal-templates` | `Player`, `PalTemplates` (danh sách tên tệp) |
| `players/give-kit` | `Player`, `Kit` |
| `players/give-exp`, `players/set-money` | `Player`, `Amount` |
| `players/set-relic` | `Player`, `Relic`, `Amount` |
| `players/change-status-points`, `players/change-technology-points`, `players/change-ancient-points` | `Player`, `Amount` (số âm là lấy đi) |
| `players/learn-technology`, `players/forget-technology` | `Player`, `Technology` |
| `players/delete-item` | `Player`, `Container`, `Slot`, `Item`, `Amount`, giống như trong hồ sơ |
| `players/delete-items` | `Player`, `Slots`: danh sách gồm các mục như trên, tối đa 200 |
| `players/delete-pal` | `Player`, `Pal` (id của nó trong hồ sơ) |
| `undo/apply` | `Undo` (số của mục) |
| `gifts/cancel` | `Gift` (số của món quà) |

`NewPal` chỉ cần `Species`. Nó cũng nhận `Level`, `Rank`, `Gender`, `Souls`, `Talents`, `Lucky` và `Nickname`.

## Quản lý người chơi {#moderation}

| Địa chỉ | Trường |
| --- | --- |
| `players/kick` | `Player`, `Reason` |
| `players/ban` | `Player`, `Reason`, `[Minutes]` (bỏ qua thì là vĩnh viễn) |
| `players/unban` | `Player`, `Reason` |
| `bans/add`, `bans/remove` | `UserId`, `[Minutes]` khi thêm |
| `bans/add-ip`, `bans/remove-ip` | `Address`, `[Minutes]` khi thêm |
| `bans/lift` | `UserId` hoặc `Address`, `[Reason]` |
| `bans/save-reason`, `bans/delete-reason` | `Reason` |
| `players/warn`, `players/add-note` | `Player`, `Text` |
| `players/delete-note` | `Player`, `Note` (số của ghi chú) |
| `players/hurt` | `Player`, `Amount`, `[Percent]`, `[IgnoreShield]`, `[LeaveAlive]`, `[Cause]`, `[Attacker]` |
| `players/kill` | `Player`, `[KeepItems]`, `[Cause]`, `[Attacker]` |
| `reports/take`, `reports/reopen` | `Report` (số của báo cáo) |
| `reports/close` | `Report`, `[Text]` |
| `whitelist/add`, `whitelist/remove` | `Entry`: một UserId, một địa chỉ IP hoặc một mẫu |
| `whitelist/switch` | `On` |

`Cause` là `Attack`, `Fall`, `Poison`, `Burn`, `Drown` hoặc `Temperature`.

## Tin nhắn {#messages}

| Địa chỉ | Trường |
| --- | --- |
| `messages/broadcast` | `Text`: một dòng trong khung chat cho mọi người |
| `messages/alert` | `Text`: một thông báo lớn cho mọi người |
| `messages/send` | `Player`, `Text`, `[AsNotice]` hoặc `[AsAlert]` |
| `messages/send-as` | `UserIDs`, `Message`, `SendType` |
| `staff-chat/write` | `Text` |

`SendType` là `PlayerChat`, `PlayerGuildChat`, `PlayerGlobalChat`, `PlayerLogNormal`, `PlayerLogImportant`, `PlayerLogVeryImportant` hoặc `PlayerAlert`.

![Một cảnh báo trong game](../../assets/server/alert.webp)

## Dịch chuyển {#teleport}

| Địa chỉ | Trường |
| --- | --- |
| `players/teleport-to`, `players/bring` | `Player`, `By` |
| `map/teleport-to-base` | `Base`, `By` |
| `map/teleport-to-point` | `Where`: `[x, y]` hoặc `[x, y, height]`, `By` |
| `map/go-back` | `By` |
| `players/watch`, `players/stop-watching` | `Player` (chỉ khi theo dõi), `By` |

## Tạo Pal và NPC {#spawn}

| Địa chỉ | Trường |
| --- | --- |
| `creative/spawn-pal` | `NewPal`, `Amount`, `Spawn`, `By` trừ khi `Spawn` có `Where` |
| `creative/spawn-npc` | `Npc`, `Level`, `Amount`, `Spawn`, `By` trừ khi `Spawn` có `Where` |
| `creative/summon` | `Summon` (tên tệp) |
| `creative/save-kit` | `Kit`: `{"Name", "Items", "Pals"}` |
| `creative/delete-kit` | `Kit` |
| `oilrigs/reset` | `Rig` (`Lv30`, `Lv55`, `Lv60`, `All`), `[Part]` (`Everything`, `Cannons`, `GasTanks`, `Enemies`, `Helicopter`), `[Object]` |
| `oilrigs/restore-launchers` | |

`Spawn` nhận `Where`, `Scale`, `Uncapturable`, `NoDrops`, `StandsStill`, `BossBattle` và `BossName`.

## Bang hội và căn cứ {#guilds}

| Địa chỉ | Trường |
| --- | --- |
| `guilds/create` | `Player` (trưởng bang hội), `Name` |
| `guilds/rename` | `Guild`, `Name` |
| `guilds/set-rank` | `Player`, `Guild`, `Rank` (`Master`, `SubMaster`, `Member`, `Guest`) |
| `guilds/join`, `guilds/leave` | `Player`, `Guild` |
| `guilds/add-item` | `Guild`, `Container`, `Item`, `Amount`, `By` |
| `guilds/delete-item` | `Guild`, `Container`, `Slot`, `Item`, `Amount` |
| `map/destroy-base` | `Base` |
| `map/destroy-building` | `Building` |
| `bases/store` | `Base`, `[Distance]` (số mét xung quanh, tối đa 500) |
| `bases/put-back` | `Stored` (`Id` của nó), `[Force]` |
| `bases/place-copy` | `Stored`, `Guild`, `Where` hoặc `By`, `[Turn]` (độ), `[WithItems]`, `[Force]` |
| `bases/delete-stored` | `Stored` |
| `bases/destroy-inactive` | `Bases` (tối đa 200 id), `Days` |
| `bases/stop-cleanup` | |

## Máy chủ {#server}

| Địa chỉ | Trường |
| --- | --- |
| `zones/save`, `rules/save` | [Vùng hoặc quy tắc](../server/zones-and-rules.md). Không có số thì đó là một mục mới. |
| `zones/delete`, `zones/switch` | `Zone`, `On` để bật tắt |
| `rules/delete`, `rules/switch` | `Rule`, `On` để bật tắt |
| `events/save` | `Name`, `Enabled`, `Schedule`, `MinPlayers`, `Steps`, `[Event]` để thay đổi một sự kiện có sẵn |
| `events/delete`, `events/run` | `Event` |
| `events/switch` | `Event`, `On` |
| `settings/change` | `Changes`: danh sách gồm `Key`, `Now` và `[Was]` |
| `server/reload-config` | |
| `admins/invite` | `Role`, `UserId`, `Lifetime` |
| `admins/cancel-invite` | `InviteId` |
| `admins/revoke` | `Key` |
| `roles/assign` | `UserId`, `Role`, `[Name]` |
| `roles/remove-account`, `roles/reset-password` | `UserId` |
| `roles/create` | `Role`, `Grants`, `[Denies]`, `[AsksPassword]` |
| `roles/change` | `Role`, `Grants`, `[NewName]`, `[Denies]`, `[AsksPassword]` |
| `roles/delete` | `Role` |
