# Máy chủ

PalDefender chạy bên trong máy chủ riêng của bạn. Nó xem mọi yêu cầu mà game của người chơi gửi đến, và chặn những gì bản thân game sẽ để lọt. Người chơi không cần làm gì cả.

- Bạn mới bắt đầu? [Cài đặt PalDefender](installation.md), rồi làm theo [những bước đầu tiên](first-steps.md).
- Bạn chuyển từ phiên bản 1? Hãy đọc [những thay đổi trong 2.0](upgrade.md).

## Điều gì xảy ra với kẻ gian lận {#what-happens-to-cheaters}

PalDefender chặn hành vi gian lận và ghi nó vào nhật ký. Còn xảy ra điều gì nữa là tùy bạn: cảnh cáo, đuổi, cấm hoặc cấm IP. Các [cài đặt](settings.md#punishments) quyết định điều đó; theo mặc định, kẻ gian lận bị cảnh cáo và đuổi, không bị cấm.

- Mỗi kiểm tra có công tắc riêng. Ban đầu tất cả đều bật.
- Một số kiểm tra chỉ chặn và ghi nhật ký, vì độ trễ mạng có thể trông giống gian lận: thể lực, sát thương vượt mức có thể, câu cá, Pal của người khác, tên giả mạo, yêu cầu sai định dạng, phần thưởng và kỹ năng tấn công.
- Quản trị viên không bao giờ bị đuổi hoặc cấm vì gian lận. Hành vi đó vẫn bị chặn, và các quản trị viên khác được thông báo. Một vai trò có thể cho phép từng loại gian lận riêng, xem [gian lận của quản trị viên](roles.md#cheats).
- *Người chơi đáng ngờ* trong cửa sổ liệt kê ai đã bị phát hiện, và vì điều gì.

![Người chơi đáng ngờ trong cửa sổ quản trị](../../assets/client/suspects.png)

## PalDefender kiểm tra những gì {#what-paldefender-checks}

| Lĩnh vực | Những gì bị chặn |
| --- | --- |
| Vật phẩm | Tạo vật phẩm từ hư không, nhân bản chúng, lấy chúng từ túi đồ hoặc rương của người khác |
| Pal | Chỉ số và kỹ năng không thể có, tự tạo Pal, lấy hoặc bán Pal của người khác, Pal Sphere bị cấm |
| Sát thương | Sát thương và lượt giết giả mạo, đạn dược không thể có, đánh trúng người chơi khi không có PvP |
| Di chuyển | Bay mà không có Pal, thể lực vô hạn, nhặt đồ từ rất xa |
| Công trình | Tháo dỡ công trình của người khác, xây ở rìa căn cứ để nhân bản vật phẩm |
| Tiến trình | Kỹ thuật không tốn điểm, công thức chưa mở khóa, phẫu thuật mà không có bác sĩ |
| Chợ | Mua bằng vật phẩm của người khác, thay đổi chợ của bang hội khác |
| Danh tính | Yêu cầu dưới tên người chơi khác, đổi tên người khác, vào hai lần bằng một tài khoản |
| Độ ổn định | Yêu cầu có giá trị làm sập máy chủ |

Trang [cài đặt](settings.md#checks) liệt kê từng kiểm tra cùng công tắc của nó.

## PalDefender còn làm được gì {#what-else-it-does}

- [Lệnh](commands.md) trong khung chat và qua RCON
- [Vai trò](roles.md) quy định mỗi quản trị viên được làm gì
- [Lệnh cấm có thời hạn, cảnh cáo, báo cáo, danh sách trắng và tên](moderation.md)
- [Vùng và quy tắc cho người chơi](zones-and-rules.md)
- [Sự kiện](events.md) tự động chạy
- [Căn cứ đã lưu](bases.md) và danh sách căn cứ không hoạt động
- [Mẫu Pal](pal-templates.md) và [triệu hồi](summons.md) có phần thưởng cho những người chiến đấu giỏi nhất
- [Nhật ký, lịch sử và Discord](logs-and-discord.md)
- Lưu thế giới trước khi máy chủ dừng, kể cả khi dùng `Ctrl+C`, `docker stop` và `systemctl stop`

## PalDefender gửi đi những gì {#privacy}

Cứ 10 giây, PalDefender báo cho `pallink.net` rằng máy chủ đang chạy: id của thế giới, quốc gia của ngôn ngữ hệ thống, phiên bản của PalDefender và Palworld, nền tảng, thời gian hoạt động, cùng số người chơi đang trực tuyến, số người chơi tối đa và số người chơi đã biết. Nó không bao giờ gửi tên, id hoặc địa chỉ IP của người chơi, nội dung chat hay tệp lưu.

Webhook Discord chỉ được dùng khi bạn đã đặt chúng. Báo cáo sự cố sập ở lại trên máy chủ của bạn.
