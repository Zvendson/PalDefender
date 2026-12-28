# Mọi tệp

Mọi thứ PalDefender lưu giữ đều nằm trong thư mục `PalDefender`: ở `Pal/Binaries/Win64` trên Windows, ở `Pal/Binaries/Linux` trên Linux.

| Tệp hoặc thư mục | Nội dung |
| --- | --- |
| `Config.json` | Các [cài đặt](settings.md) |
| `AdminClient.json` | [Vai trò](roles.md), quản trị viên, lời mời và khóa của máy chủ. Đừng bao giờ chia sẻ tệp này. |
| `AdminClientOwnerPassword.txt` | Mật khẩu dùng một lần cho chủ sở hữu đầu tiên, cho đến khi nó được dùng |
| `Banlist.json` | Các [lệnh cấm](moderation.md#bans) |
| `WhiteList.json` | [Danh sách trắng](moderation.md#whitelist) |
| `Moderation.json` | Lý do đã lưu, ghi chú và cảnh cáo |
| `Reports.json`, `StaffChat.json`, `Gifts.json` | Báo cáo, trò chuyện đội ngũ, và quà cho người chơi đang ngoại tuyến |
| `Players.json` | Mọi người chơi từng vào, cùng tên, địa chỉ IP và thời gian chơi. Khi tắt `savePlayerIPs`, địa chỉ IP không được lưu. |
| `Zones.json`, `PlayerRules.json` | [Vùng và quy tắc cho người chơi](zones-and-rules.md) |
| `Events.json` | [Sự kiện](events.md) |
| `Kits.json` | [Bộ kit](../client/creative.md#kits) |
| `Undo.json` | Những gì quản trị viên đã tặng và xóa gần đây |
| `History.db` | [Lịch sử](logs-and-discord.md#history) |
| `StoredBases/` | [Căn cứ đã lưu](bases.md) |
| `DeletedBases/` | Những gì từng có trong mỗi căn cứ bị phá hủy, để đọc |
| `Pals/Templates/` | [Mẫu Pal](pal-templates.md) |
| `Pals/Summons/` | [Triệu hồi](summons.md) |
| `Pals/ImportRules/` | [Quy tắc nhập](import-rules.md) |
| `Pals/Deleted/` | Bản sao của mọi Pal mà quản trị viên đã xóa |
| `RESTAPI/` | Cài đặt và token của [REST API](../api/index.md) |
| `Logs/` | Các [tệp nhật ký](logs-and-discord.md#logs) |
| `Crashes/` | Một báo cáo cho mỗi lần [sập](logs-and-discord.md#crashes) |

## Chỉnh sửa bằng tay {#editing}

- Sau khi thay đổi `Config.json`, `WhiteList.json` hoặc `Banlist.json`, hãy viết `/reloadcfg`.
- `Zones.json`, `PlayerRules.json`, `Events.json` và `Moderation.json` được tự động đọc lại.
- Nếu một tệp có lỗi, PalDefender sẽ báo trong nhật ký, giữ những gì nó đang có và không ghi đè lên tệp của bạn.

## Sao lưu {#backups}

Thỉnh thoảng hãy sao chép cả thư mục, tốt nhất là khi máy chủ đang tắt. Thư mục này gắn với thế giới của máy chủ: căn cứ đã lưu, quà và hoàn tác không dùng được ở thế giới khác, ngoại trừ [bản sao căn cứ](bases.md#copy).
