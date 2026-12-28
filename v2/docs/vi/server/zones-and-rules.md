# Vùng và quy tắc cho người chơi

**Vùng** là một phần của bản đồ có quy tắc riêng. **Quy tắc cho người chơi** cấm người chơi một số điều, ở mọi nơi hoặc trong một số vùng. Cách dễ nhất để tạo cả hai là dùng cửa sổ. Các tệp dành cho những ai thích chỉnh sửa bằng tay.

## Vùng {#zones}

![Một vùng và các quy tắc của nó](../../assets/client/zones.png)

| Quy tắc | Nó làm gì |
| --- | --- |
| *Không ai được xây* | Những gì đã có ở đó vẫn còn. |
| *Bảo vệ công trình của người khác* | Người chơi không thể làm hỏng công trình của bang hội khác. |
| PvP | Như ở phần còn lại của máy chủ, bị cấm ở đây, hoặc chỉ được phép ở đây. Quy tắc này chỉ có ý nghĩa trên máy chủ bật PvP. |
| Ai được vào | Không ai, hoặc chỉ người chơi ở những cấp độ nhất định. Những người khác được cảnh báo, sau đó mất máu hoặc bị dịch chuyển ra ngoài. |
| Tin nhắn | Những gì người chơi đọc được khi vào và rời khỏi vùng. |

Cách vẽ vùng nằm ở trang về [bản đồ](../client/map.md#zones). Một máy chủ có tối đa 100 vùng. Người chơi trong hầm ngục và trong các trận đấu trường không bị ảnh hưởng.

Một vài ý tưởng:

- **Điểm xuất phát an toàn**: không ai được xây, cấm PvP.
- **Đấu trường**: chỉ có PvP ở đây.
- **Nơi cho người mới**: chỉ đến cấp 20.
- **Khu vực sự kiện đóng kín**: đóng cho đến khi bạn tắt vùng.

??? note "Tệp Zones.json"
    PalDefender đọc lại tệp này trong vòng vài giây sau khi có thay đổi. Tọa độ là tọa độ trên bản đồ của game. Khu vực theo các góc có `"Corners": [[x, y], [x, y], [x, y]]` thay cho `Center` và `Radius`.

    ```json
    {
      "Zones": [
        {
          "Zone": 1,
          "Name": "Spawn",
          "Enabled": true,
          "Color": 0,
          "Center": [120, -340],
          "Radius": 60,
          "Rules": {
            "NoBuilding": true,
            "NoRaiding": false,
            "Pvp": "Forbidden",
            "Closed": false,
            "MinLevel": 0,
            "MaxLevel": 20,
            "Penalty": "Damage",
            "Percent": 5,
            "EverySeconds": 2,
            "GraceSeconds": 5,
            "EnterText": "Welcome!",
            "LeaveText": ""
          }
        }
      ]
    }
    ```

    - `Pvp` là `AsServer`, `Forbidden` hoặc `OnlyHere`.
    - `Penalty` là `Damage` (lấy đi `Percent` lượng máu sau mỗi `EverySeconds`), `SendOut` (dịch chuyển họ ra ngoài) hoặc `Warn`. Nó bắt đầu sau `GraceSeconds`.

## Quy tắc cho người chơi {#player-rules}

![Một quy tắc về vũ khí](../../assets/client/player-rules.png)

Một quy tắc cấm một trong những điều sau:

| Nội dung | Nên biết |
| --- | --- |
| Công trình | Những gì người chơi đã xây trước đó vẫn ở lại. |
| Đang học các Kỹ Thuật | Nếu bạn muốn, người chơi cũng mất những gì họ đã học trước đó. Họ không nhận lại được khi quy tắc bị gỡ bỏ. |
| Chiến đấu bằng vũ khí | Vũ khí vẫn bắn được, nhưng không gây sát thương. |
| Giết thịt Pal | |
| Đổi tên của chính mình | |
| Đổi tên Pal | |

Với ba điều đầu tiên, bạn chọn từng thứ từ danh sách, hoặc cấm tất cả. Một quy tắc có thể chỉ áp dụng trong một số vùng, trừ quy tắc về kỹ thuật và tên. Nó cũng có thể bỏ qua một số vai trò: hãy tạo một vai trò không có quyền nào, chỉ để cho một số người chơi được làm nhiều hơn người khác.

??? note "Tệp PlayerRules.json"
    ```json
    {
      "Rules": [
        {
          "Rule": 1,
          "Name": "No rockets at the market",
          "Enabled": true,
          "Forbids": "Attack",
          "Everything": false,
          "Things": ["Launcher*", "SkyGrenadeLauncher*"],
          "Zones": [1],
          "ExceptRoles": ["Sheriff"]
        }
      ]
    }
    ```

    - `Forbids` là `Build`, `Learn`, `Attack`, `Butcher`, `Rename` hoặc `RenamePals`.
    - `Things` là các id, và `*` thay cho bất kỳ chữ cái nào. Vũ khí có một id cho mỗi mức chất lượng.
    - `Zones` là số của các vùng. Để trống nghĩa là mọi nơi.
    - `"AlsoLearned": true` cũng lấy đi những kỹ thuật người chơi đã học trước đó. Quy tắc như vậy phải nêu rõ các kỹ thuật của nó.

## Quy tắc và quản trị viên {#bypass}

Các quy tắc cũng áp dụng cho quản trị viên. Với `Zones.Bypass` hoặc `Rules.Bypass`, quản trị viên tắt chúng cho riêng mình bằng `/bypass` trong khung chat, và bật lại cũng bằng cách đó. Mỗi khi họ vào lại, các quy tắc lại có hiệu lực.
