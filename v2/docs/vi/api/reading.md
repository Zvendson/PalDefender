# Đọc

Các địa chỉ này chỉ đọc. Hãy dùng `GET` và đặt các trường vào địa chỉ: `players/profile?Player=steam_76561190000000000&Part=Items`

`Player` là UserId, PlayerUId hoặc tên của một người đang trực tuyến.

## Người chơi {#players}

| Địa chỉ | Trường | Nội dung trả về |
| --- | --- | --- |
| `players/list` | | Mọi người chơi từng xuất hiện |
| `players/find` | `Text`, `Key`, `Limit` | Những người chơi có trong lịch sử |
| `players/profile` | `Player`, `Part`, `Offset`, `Limit` | Một hồ sơ, kể cả khi ngoại tuyến. `Part` là `Overview`, `Items`, `Pals`, `Bases` hoặc `Statistics`. |
| `players/inventory` | `Player` | Vật phẩm của một người chơi đang trực tuyến |
| `players/pals` | `Player` | Pal của họ |
| `players/technologies` | `Player` | Kỹ thuật của họ |
| `players/progression` | `Player` | Cấp độ, điểm và Tượng Lifmunk |
| `players/notes` | `Player` | Ghi chú và cảnh cáo |
| `bans/overview`, `bans/list` | | Lệnh cấm và lý do đã lưu, hoặc chỉ lệnh cấm |
| `gifts/list` | | Quà đang chờ |
| `reports/list` | | Báo cáo |

## Thế giới {#world}

| Địa chỉ | Trường | Nội dung trả về |
| --- | --- | --- |
| `map/overview` | `Offline` | Người chơi và căn cứ cùng vị trí của họ |
| `map/buildings` | `Base`, hoặc `Near` (`x,y`) và `Radius` | Công trình |
| `map/trail` | `Player`, `Since`, `Until`, `Limit` | Một người chơi đã đi những đâu |
| `map/heat` | `Player`, `Kinds`, `Since`, `Until`, `Limit` | Người chơi đã ở đâu, hoặc một việc đã xảy ra ở đâu |
| `zones/list`, `rules/list` | | Vùng và quy tắc cho người chơi |
| `oilrigs/list` | | Những gì đã bị phá hủy trên các giàn khoan dầu |
| `guilds/list` | | Các bang hội cùng thành viên và căn cứ |
| `guilds/details` | `Guild` | Mọi thông tin về một bang hội |
| `guilds/storage` | `Guild`, `Container` | Các thùng chứa của một bang hội, hoặc những gì có trong một thùng. `GuildChest` là rương bang hội. |
| `items/owners` | `Item` | Ai có một vật phẩm: người chơi đang trực tuyến và các thùng chứa |
| `items/offline-owners` | `Item` | Như trên, cho người chơi đang ngoại tuyến |
| `bases/inactive` | `Days` | Các căn cứ không ai dùng trong khoảng thời gian đó |
| `bases/cleanup` | | Tiến độ của việc gỡ bỏ căn cứ không hoạt động |
| `bases/stored` | | Các căn cứ đã lưu |

## Lịch sử và trò chuyện {#history}

| Địa chỉ | Trường | Nội dung trả về |
| --- | --- | --- |
| `history/events` | `Player`, `Text`, `Kinds`, `Since`, `Until`, `Before`, `Limit` | Những gì đã xảy ra, mới nhất ở trên |
| `history/suspects` | | Ai đã bị phát hiện gian lận |
| `messages/chat` | `Before`, `Limit` | Trò chuyện chung |
| `staff-chat/read` | | Trò chuyện đội ngũ |
| `undo/list` | | Những gì có thể hoàn tác |

`Kinds` là một hoặc nhiều giá trị sau, cách nhau bằng dấu phẩy: `Joined`, `Left`, `Chat`, `Command`, `Capture`, `Craft`, `Build`, `Dismantle`, `TechUnlock`, `Death`, `MarketListed`, `MarketBought`, `MarketCancelled`, `LevelUp`, `Summon`, `OilrigBox`, `HelicopterKill`, `AdminAction`.

Thời gian được tính bằng giây kể từ năm 1970.

## Máy chủ {#server}

| Địa chỉ | Trường | Nội dung trả về |
| --- | --- | --- |
| `server/status` | | Người chơi, tốc độ khung hình, ngày và giờ, thời gian hoạt động, các phiên bản |
| `server/version` | | Phiên bản của PalDefender |
| `server/catalog` | | Id và tên của mọi vật phẩm, Pal, NPC và Tượng Lifmunk |
| `creative/list` | | Bộ kit và triệu hồi |
| `events/list` | | Các sự kiện, và lần chạy tiếp theo của từng sự kiện |
| `admins/list` | | Quản trị viên, vai trò và lời mời còn mở |
| `settings/list` | | Các cài đặt. Với webhook, chỉ cho biết đã được đặt hay chưa. |
| `whitelist/list` | | Danh sách trắng |
