# Người chơi và việc quản lý

Lệnh cấm, cảnh cáo, báo cáo, danh sách trắng, tên và khung chat. Tất cả đều dùng được trong [cửa sổ](../client/moderation.md), bằng [lệnh](commands.md) và qua [REST API](../api/index.md).

## Lệnh cấm {#bans}

![Ai bị cấm, và đến khi nào](../../assets/client/bans.png)

- Lệnh cấm là vĩnh viễn, hoặc kết thúc sau thời gian bạn chọn: `/tempban <player> 7d Griefing`
- Người chơi đọc được lý do và thời điểm kết thúc khi họ thử vào.
- Lệnh cấm IP cũng chặn mọi người khác dùng chung địa chỉ đó, chẳng hạn cả một gia đình. Hãy ưu tiên cấm tài khoản.
- Các lệnh cấm nằm trong `PalDefender/Banlist.json`. Lệnh cấm đã hết hạn vẫn ở đó dưới dạng không còn hiệu lực.

## Cảnh cáo và ghi chú {#warnings}

Cảnh cáo được hiện cho người chơi, ngay lập tức hoặc khi họ vào lần sau. Ghi chú chỉ dành cho quản trị viên. Cả hai ở lại trong hồ sơ của người chơi.

Máy chủ có thể tự hành động sau một số lần cảnh cáo:

```json
"warningsUntilKick": 2,
"warningsUntilBan": 3,
"warningBanMinutes": 1440
```

Ở đây, lần cảnh cáo thứ hai sẽ đuổi, và lần thứ ba cấm một ngày. `0` là tắt. Cảnh cáo bạn đã rút lại không còn được tính.

## Báo cáo {#reports}

Mọi người chơi đều có thể viết `/report <player> <reason>` trong khung chat: mỗi phút một lần, và mỗi người tối đa ba báo cáo còn mở. Quản trị viên thấy chúng trong *Quản lý người chơi* và nhận được thông báo. `allowPlayerReports` dùng để tắt tính năng này.

![Báo cáo của một người chơi](../../assets/client/moderation.png)

## Danh sách trắng {#whitelist}

Khi `useWhitelist` bật, chỉ người chơi trong danh sách mới được vào. Mỗi mục là một UserId, một địa chỉ IP hoặc một dải như `192.0.2.*`. `whitelistMessage` là những gì người khác đọc được: hãy ghi Discord của bạn vào đó.

![Danh sách trắng](../../assets/client/whitelist.png)

!!! tip "Đừng tự khóa mình ở ngoài"
    Hãy thêm chính bạn vào danh sách trước khi bật nó.

## Tên {#names}

| Cài đặt | Nó làm gì |
| --- | --- |
| `bannedNames` | Người chơi có đoạn chữ như vậy trong tên không thể vào. |
| `reservedNames` | Những tên không ai được dùng, chẳng hạn `Admin` hoặc `Moderator`. Tên trông giống như `Adm1n` cũng bị tính. `*` thay cho bất kỳ ký tự nào. Quản trị viên có vai trò được phép dùng chúng. |
| `uniquePlayerNames` | Không có hai người chơi nào trùng tên. Người thứ hai được thêm một con số. |

Không ai bị chặn vào vì một tên đã được giữ trước: họ sẽ được gọi là `Player` kèm một con số. Các tên `PalDefender` và `SYSTEM` luôn được giữ trước.

## Trò chuyện {#chat}

- **Tin nhắn riêng**: `/w <player> <message>` và `/r <message>`. Quản trị viên có thể đọc chúng trong lịch sử. `allowWhispers` dùng để tắt tính năng này.
- **Ai nhận được một dòng chat**: Palworld gửi mọi dòng đến mọi game và chỉ ẩn nó ở đó. Với `hideChatFromOthers`, chat bang hội, chat lân cận và tin nhắn riêng chỉ đến những người mà chúng dành cho.
- **Từ ngữ**: tin nhắn chứa một trong các `bannedChatWords` sẽ không được gửi.
- **Tên của PalDefender**: `chatSenderName` là tên mà nó dùng khi viết.
- **Khung chat trong cửa sổ**: `shareChatHistory` cho mọi người chơi có Client đọc trò chuyện chung trước đây.

## Bị đuổi oan? {#false}

Độ trễ mạng và các mod khác có thể trông giống gian lận. Nếu một người chơi bị phát hiện hết lần này đến lần khác dù chơi trung thực:

1. Hãy xem trong *Người chơi đáng ngờ* hoặc trong nhật ký để biết đó là kiểm tra nào.
2. Tìm công tắc của nó trong phần [cài đặt](settings.md#checks), rồi tắt đi hoặc nới lỏng giới hạn.
3. Hãy báo cho chúng tôi trên [Discord](https://discord.gg/bdTxPbwSEW), kèm các dòng nhật ký.
