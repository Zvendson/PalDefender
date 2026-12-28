# Sự kiện

Một sự kiện tự làm điều gì đó vào thời điểm bạn chọn, kể cả khi không có quản trị viên nào trực tuyến: một con boss mỗi tối, một tin nhắn mỗi giờ, quà vào ngày lễ.

![Các sự kiện của một máy chủ](../../assets/client/events.png)

## Tạo sự kiện {#make}

Mở *Sự kiện* trong cửa sổ và nhấn *Sự kiện mới*. Bạn cần cho biết ba điều:

1. **Một cái tên.**
2. **Khi nào chạy**: một lần, lặp đi lặp lại, hoặc vào một giờ của những ngày nhất định trong tuần. Mọi thời điểm chính xác đến từng giây. Sự kiện lặp lại có thể có lần chạy đầu tiên và thời điểm kết thúc.
3. **Làm gì**: tối đa 10 bước, chẳng hạn viết trong khung chat, hiện thông báo, chạy một lần [triệu hồi](summons.md), tạo một Pal, hoặc tặng vật phẩm, Pal hay bộ kit cho mọi người đang trực tuyến.

![Một con boss cho các ngày cuối tuần của tháng Một](../../assets/client/event-form.png)

*Chạy ngay* cho bạn chạy thử sự kiện ngay lập tức.

!!! tip "Theo đồng hồ của ai?"
    Bạn gõ giờ của PC mình. Nếu máy chủ ở múi giờ khác, cửa sổ sẽ chuyển đổi và cho thấy khi đó đồng hồ của máy chủ chỉ mấy giờ.

## Nên biết {#rules}

- Sự kiện có thể yêu cầu đủ số người chơi trực tuyến. Nếu có quá ít người, lần chạy đó bị bỏ qua.
- Sự kiện tạo ra Pal hoặc NPC chạy nhiều nhất 10 phút một lần và cần ít nhất một người chơi trực tuyến, để Pal không dồn lại quá nhiều.
- Nếu máy chủ đã tắt, lần chạy bị lỡ sẽ được bù khi trễ chưa đến 10 phút.
- Bạn chỉ có thể tạo những sự kiện làm điều mà vai trò của chính bạn cho phép. Cần `Events.Manage` để tạo và `Events.View` để xem.
- Một máy chủ có tối đa 50 sự kiện.

## Ý tưởng {#ideas}

| Sự kiện | Thời điểm | Các bước |
| --- | --- | --- |
| Boss buổi tối | Mỗi ngày lúc 20:00 | Một thông báo, rồi một lần triệu hồi |
| Báo trước khi khởi động lại | Mỗi ngày, 10 phút trước khi bạn khởi động lại | Một thông báo |
| Quy tắc | Mỗi 2 giờ | Một dòng trong khung chat |
| Quà mùa đông | Một lần, vào ngày 24 tháng 12 | Một bộ kit cho mọi người đang trực tuyến |
| Cuối tuần nhân đôi | Mỗi 30 phút, từ thứ Sáu đến Chủ nhật | Kinh nghiệm cho mọi người đang trực tuyến |

??? note "Tệp Events.json"
    PalDefender đọc lại tệp này trong vòng vài giây. `Schedule` có một `Rhythm`:

    | `Rhythm` | Các trường khác |
    | --- | --- |
    | `Once` | `At`: số giây kể từ năm 1970 |
    | `Every` | `Minutes` và `Seconds` giữa hai lần chạy, tổng cộng ít nhất 10 giây |
    | `Daily` | `MinuteOfDay` và `Seconds` theo đồng hồ của máy chủ (`1200` là 20:00), và `Days`: 1 là Chủ nhật, 2 là thứ Hai, 4 là thứ Ba, cứ thế tiếp tục, rồi cộng lại. 127 là mọi ngày. |

    `Every` và `Daily` có thể có `From` và `Until`, cả hai tính bằng giây kể từ năm 1970. Với `Every`, `From` là lần chạy đầu tiên.
