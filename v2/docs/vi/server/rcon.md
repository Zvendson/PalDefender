# RCON

PalDefender thêm các [lệnh](commands.md) của mình vào RCON của game. Chương trình RCON nào cũng dùng được.

## Bật API {#turn-it-on}

RCON là một phần của chính Palworld. Trong `PalWorldSettings.ini`, hãy đặt `RCONEnabled=True`, chọn một `AdminPassword` rồi khởi động lại máy chủ. Cổng là `25575`, trừ khi bạn thay đổi `RCONPort`.

!!! danger "Đừng bao giờ mở cổng RCON ra internet"
    RCON không được mã hóa, và ai biết mật khẩu cũng làm được mọi thứ. Hãy dùng nó trên chính máy đó, trong mạng gia đình hoặc qua VPN.

## Sử dụng RCON {#use-it}

- Gửi lệnh không có dấu gạch chéo: `kick steam_76561190000000000 "Spamming"`
- `getrconcmds` liệt kê mọi lệnh và số từ mà mỗi lệnh cần.
- Mỗi lệnh gửi đúng một câu trả lời. `version` và một số lệnh khác trả lời bằng JSON.
- RCON được làm mọi thứ. Vai trò chỉ có tác dụng trong khung chat, cửa sổ và REST API.

## Chữ bị lỗi khi đến nơi {#base64}

Một số chương trình RCON làm hỏng các chữ như `ä`, `я` hoặc `漢`. Hãy gửi những lệnh như vậy dưới dạng Base64. PalDefender tự nhận ra và cũng trả lời bằng Base64. Các lệnh thông thường vẫn dùng được song song.

Hiếm khi cần đến `RCONbase64`: nó dành cho những chương trình gửi các đoạn chữ rất ngắn bằng Base64 mà không phải là lệnh.

## Tốt hơn: REST API {#better-the-rest-api}

Với công cụ của riêng bạn, [REST API](../api/index.md) là lựa chọn tốt hơn. Nó có token cho từng chương trình, có quyền, và có những câu trả lời mà chương trình đọc được.
