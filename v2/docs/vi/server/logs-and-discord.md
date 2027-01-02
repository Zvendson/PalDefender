# Nhật ký, lịch sử và Discord

## Tệp nhật ký {#logs}

PalDefender ghi vào `PalDefender/Logs`. Các [cài đặt](settings.md#logs) bắt đầu bằng `log` quy định ghi những gì. Các đòn đánh vào Pal được triệu hồi nằm trong `Logs/SummonDamage`.

## Lịch sử {#history}

Lịch sử lưu những gì người chơi đã làm: vào máy chủ, chat, lệnh, bắt Pal, chế tạo, xây dựng, cái chết, giao dịch, và cả những gì quản trị viên đã làm. Hãy đọc nó trên trang *Lịch sử* của cửa sổ. Nó nằm trong `PalDefender/History.db`, một cơ sở dữ liệu SQLite.

![Lịch sử của một người chơi](../../assets/client/history.png)

| Cài đặt | Nó làm gì |
| --- | --- |
| `keepHistory` | Lưu lịch sử. |
| `keepHistoryDays` | Lưu bao nhiêu ngày. `0` là vĩnh viễn. |
| `recordPositions` | Lưu cả vị trí của người chơi, dùng cho đường đi và bản đồ nhiệt. |
| `keepPositionsDays` | Lưu vị trí trong bao nhiêu ngày. 32 người chơi di chuyển cả ngày chiếm khoảng 6 MB mỗi ngày. |

Mật khẩu được cắt khỏi các lệnh trước khi ghi.

## Discord {#discord}

PalDefender có thể viết vào các kênh Discord của bạn.

1. Trong Discord, mở phần cài đặt của kênh, rồi *Integrations* và *Webhooks*, và tạo một webhook mới.
2. Sao chép địa chỉ của nó.
3. Đặt địa chỉ vào `PalWebhooks` trong `Config.json`, hoặc vào *Cài đặt máy chủ > Webhook Discord* trong cửa sổ.

```json
"PalWebhooks": {
    "webhookURL_Chat": "https://discord.com/api/webhooks/...",
    "webhookURL_AntiCheats": "https://discord.com/api/webhooks/..."
}
```

| Webhook | Cần những gì |
| --- | --- |
| `webhookURL_Deaths` | `announcePlayerDeaths` hoặc `logPlayerDeaths` |
| `webhookURL_JoinLeave` | `announceConnections` |
| `webhookURL_Oilrig` | `announceOpenOilrigBoxes`, `announceHelicopterKills` |

Các [webhook khác](settings.md#webhooks) không cần gì thêm. Không có gì đến? Nhật ký cho biết vì sao Discord từ chối một tin nhắn.

!!! warning "Hãy coi địa chỉ này như mật khẩu"
    Ai có nó đều viết được vào kênh của bạn. Cửa sổ không bao giờ hiện địa chỉ, chỉ cho biết đã được đặt hay chưa.

## Khi máy chủ bị sập {#crashes}

PalDefender ghi một thư mục vào `PalDefender/Crashes`, trong đó có `Report.txt`: phần nào bị sập, các phiên bản, các mod đã nạp và những dòng cuối của nhật ký. Id người chơi, địa chỉ IP và mật khẩu được lược bỏ.

Để được giúp đỡ, hãy gửi `Report.txt` trên [Discord](https://discord.gg/bdTxPbwSEW) hoặc [GitHub](https://github.com/Zvendson/PalDefender/issues). `Dump.dmp` là một phần bộ nhớ của máy chủ. Chỉ gửi nó cho người bạn tin tưởng.
