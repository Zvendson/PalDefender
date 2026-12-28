# REST API

Với REST API, chương trình của riêng bạn làm được mọi điều mà cửa sổ làm được: trang web hiện ai đang trực tuyến, bot Discord biết cấm người chơi, cửa hàng phát vật phẩm.

## Bật API {#start}

1. Mở `PalDefender/RESTAPI/RESTConfig.json` và đặt `"Enabled"` thành `true`.
2. Tạo một token, xem bên dưới.
3. Khởi động lại máy chủ. Nhật ký sẽ ghi `Running PalDefender RESTAPI on port 17993`.

| Trường | Mặc định | Nó làm gì |
| --- | --- | --- |
| `Enabled` | `false` | Bật API. |
| `Address` | `0.0.0.0` | Có thể truy cập API từ đâu. `127.0.0.1` là chỉ từ chính máy đó. |
| `Port` | `17993` | Cổng |
| `LogConsole` | `false` | Hiện các yêu cầu trong bảng điều khiển. |
| `DefaultPermissions` | không có | Những gì một yêu cầu không có token được phép làm. Tốt nhất hãy để trống. |
| `Cors` | tất cả | Những trang web nào được dùng API từ trình duyệt |

!!! danger "Đừng mở cổng này ra internet"
    API không được mã hóa. Hãy đặt `Address` thành `127.0.0.1` nếu chương trình của bạn chạy trên cùng máy. Nếu cần truy cập từ bên ngoài, hãy đặt một reverse proxy có HTTPS ở phía trước, chẳng hạn Caddy hoặc nginx.

## Token {#tokens}

Mỗi tệp trong `PalDefender/RESTAPI/Tokens` là một token, trừ `TokenExample.json`. Hãy sao chép tệp đó, đặt tên khác cho bản sao rồi sửa nó:

```json
{
    "Name": "Website",
    "Token": "a long random text that nobody can guess",
    "Permissions": ["REST.Players.List", "REST.Server.Status"]
}
```

Hãy tạo một token cho mỗi chương trình. Tên của token được ghi trong lịch sử, nhờ đó bạn biết chương trình nào đã làm gì. `/reloadcfg` đọc lại các token.

## Quyền {#permissions}

Quyền của một địa chỉ là `REST.` cộng với hai phần của địa chỉ: `players/give-item` cần `REST.Players.GiveItem`, còn `guilds/set-rank` cần `REST.Guilds.SetRank`. `REST.Players.*` cho phép cả một nhóm, và `REST.*` cho phép tất cả.

Những địa chỉ sau có tên quyền khác:

| Địa chỉ | Quyền |
| --- | --- |
| `players/inventory` | `REST.Items.Read` |
| `players/pals` | `REST.Pals.Read` |
| `players/technologies` | `REST.Techs.Read` |
| `players/progression` | `REST.Progression.Read` |
| `players/learn-technology`, `players/forget-technology` | `REST.Techs.Learn`, `REST.Techs.Forget` |
| `players/give-pal-templates` | `REST.PalTemplates.Give` |
| `guilds/details` | `REST.Guild.Read` |
| `bans/list` | `REST.Banlist.Read` |
| `bans/add`, `bans/remove` | `REST.Punishments.Ban`, `REST.Punishments.Unban` |
| `bans/add-ip`, `bans/remove-ip` | `REST.Punishments.BanIP`, `REST.Punishments.UnbanIP` |
| `messages/send-as` | `REST.Messages.Send.` và loại tin nhắn, chẳng hạn `REST.Messages.Send.Alert` |
| `server/version` | `REST.Version.Read` |
| `server/reload-config` | `REST.Reload.Config` |

Với những cài đặt chỉ chủ sở hữu được thay đổi, token còn cần `REST.OwnerSettings`. Với một sự kiện, token cần quyền của từng bước.

## Một yêu cầu {#request}

Mọi địa chỉ đều nằm dưới `/v1/pdapi/`. Hãy gửi token kèm theo mỗi yêu cầu:

```sh
curl -H "Authorization: Bearer YOUR_TOKEN" \
     "http://127.0.0.1:17993/v1/pdapi/server/status"
```

- **Đọc** là `GET`, với các trường nằm trong địa chỉ: `?Player=steam_76561190000000000&Part=Items`. [Mọi địa chỉ để đọc](reading.md)
- **Thực hiện một việc** là `POST`, với các trường dưới dạng JSON. [Mọi địa chỉ cho hành động](actions.md)

## Câu trả lời {#answer}

Khi thành công:

```json
{ "Success": true, "Action": "Broadcast", "Done": "Wrote to everyone: Hello." }
```

Khi không thành công:

```json
{ "Error": { "Code": "REQUEST_FAILED", "Message": "There is no player nobody, or more than one: use their UserId or PlayerUId." } }
```

Hãy để chương trình của bạn xem `Code`. `Message` dành cho con người và viết bằng ngôn ngữ của máy chủ.

| Trạng thái | Ý nghĩa |
| --- | --- |
| `400` | Có gì đó sai trong yêu cầu, hoặc không thể thực hiện được. `Message` cho biết lý do. |
| `401` | Token không được nhận ra. |
| `403` | Token không có quyền cần thiết. `Message` nêu tên quyền đó. |
| `404` | Không có địa chỉ như vậy. |

`SERVER_STARTING` nghĩa là thế giới chưa sẵn sàng. `REQUEST_TIMEOUT` cho biết yêu cầu đã bị hủy bỏ hay vẫn có thể được thực hiện.
