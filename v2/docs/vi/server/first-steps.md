# Những bước đầu tiên

PalDefender bảo vệ máy chủ của bạn ngay từ lần khởi động đầu tiên. Các bước sau mất khoảng mười phút và giúp bạn làm chủ nó.

## 1. Trở thành chủ sở hữu {#1-become-the-owner}

Chừng nào máy chủ chưa có chủ sở hữu, mỗi lần khởi động sẽ hiện một mật khẩu dùng một lần trong bảng điều khiển:

```text
[AdminClient] This server has no owner yet. To become the owner, join it with the PalDefender Client, press Insert
[AdminClient] and enter this one-time password: XXXX-XXXX-XXXX-XXXX
```

Mật khẩu cũng nằm trong tệp `PalDefender/AdminClientOwnerPassword.txt`.

1. [Cài đặt PalDefender Client](../client/installation.md) vào game của bạn.
2. Vào máy chủ của bạn và nhấn `Insert`.
3. Nhập mật khẩu. Giờ bạn là chủ sở hữu, và từ đó trở đi bạn được đăng nhập khi vào.

!!! warning "Hãy giữ kín mật khẩu"
    Ai nhập mật khẩu này trước sẽ trở thành chủ sở hữu. Nó hết hiệu lực sau khi được dùng, và cho đến lúc đó, mỗi lần khởi động sẽ tạo một mật khẩu mới.

Bạn không muốn dùng cửa sổ? Hãy đăng nhập bằng `/AdminPassword` của chính game và dùng các [lệnh](commands.md) trong khung chat. Trước đó hãy thêm địa chỉ IP của bạn vào `adminIPs`, xem bước tiếp theo.

## 2. Xem qua các cài đặt {#2-look-at-the-settings}

Mở *Cài đặt máy chủ* trong cửa sổ, hoặc `PalDefender/Config.json` trong một trình soạn thảo. Trước tiên hãy xem những mục sau:

| Cài đặt | Lý do |
| --- | --- |
| `language` | Ngôn ngữ mà PalDefender dùng với người chơi của bạn |
| `MOTD` | Những gì người chơi đọc được khi vào |
| `shouldKickCheaters`, `shouldBanCheaters` | Điều gì xảy ra với kẻ gian lận |
| `useWhitelist` | Có phải chỉ người chơi trong một danh sách mới được vào không |
| `adminIPs`, `useAdminWhitelist` | Mật khẩu quản trị của game dùng được từ những địa chỉ IP nào |
| `PalWebhooks` | Nơi Discord của bạn nhận tin |

Cửa sổ lưu thay đổi ngay lập tức. Sau khi thay đổi trong tệp, hãy viết `/reloadcfg`.

![Các cài đặt của máy chủ trong cửa sổ](../../assets/client/server-settings.png)

## 3. Đưa đội ngũ của bạn vào {#3-bring-in-your-staff}

Trên trang *Quản trị viên*, *Mời người khác* tạo một mật khẩu dùng một lần cho một vai trò. Người điều hành và người chỉ xem có vai trò riêng, bạn có thể sửa chúng hoặc tạo vai trò mới. Xem [vai trò](roles.md).

## 4. Định hình thế giới của bạn {#4-shape-your-world}

- Bảo vệ điểm xuất phát hoặc một khu chợ bằng một [vùng](zones-and-rules.md).
- Cấm vũ khí, công trình hoặc kỹ thuật bằng một [quy tắc cho người chơi](zones-and-rules.md#player-rules).
- Lên kế hoạch một con boss cho cuối tuần bằng một [sự kiện](events.md).
- Cho Discord biết điều gì đang xảy ra bằng [webhook](logs-and-discord.md#discord).

## 5. Biết cách quay lại {#5-know-how-to-go-back}

- Những gì quản trị viên tặng và xóa đều có thể [hoàn tác](../client/moderation.md#undo).
- Căn cứ do quản trị viên phá hủy có thể được [khôi phục](bases.md).
- PalDefender không thay thế các bản sao lưu thế giới của bạn. Hãy giữ các bản sao lưu của game hoặc của nhà cung cấp máy chủ.
