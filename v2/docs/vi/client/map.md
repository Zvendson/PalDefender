# Bản đồ

Toàn bộ thế giới với mọi người chơi và mọi căn cứ, trực tiếp. Nhấp vào một mục để xem chi tiết. Nhấp chuột phải vào một vị trí để dịch chuyển đến đó, tạo ra thứ gì đó, liệt kê các công trình xung quanh hoặc sao chép tọa độ.

![Toàn bộ bản đồ](../../assets/client/map-whole.png)

![Menu của một vị trí](../../assets/client/map-menu.png)

![Dịch chuyển từ bản đồ](../../assets/client/map-teleport.mp4)

!!! tip "Hãy dịch chuyển lên đất liền"
    Nếu chọn vùng nước, bạn sẽ rơi xuống đáy biển.

## Căn cứ và công trình {#bases}

Nhấp vào một căn cứ để liệt kê các công trình cùng tuổi, độ bền và người xây. Bạn có thể phá hủy một công trình hoặc cả căn cứ. PalDefender lưu căn cứ trước khi phá, nên có thể [khôi phục](../server/bases.md) nó.

![Một căn cứ và các công trình](../../assets/client/map-base.png)

Tuổi được tính theo thời gian trong game, không phải theo đồng hồ treo tường: ngủ qua một đêm được tính là nhiều giờ.

## Vùng {#zones}

*Vùng mới* phía trên bản đồ dùng để vẽ một vùng:

1. *Vẽ hình tròn*: nhấn giữ nút chuột ở tâm rồi kéo ra. *Vẽ khu vực theo các góc*: nhấp lần lượt từng góc, rồi nhấp đúp để khép lại.
2. Kéo đường viền hoặc các góc cho đến khi vừa ý, hoặc kéo phần bên trong để di chuyển vùng.
3. Đặt tên, chọn màu và [quy tắc](../server/zones-and-rules.md) cho vùng, rồi nhấn *Lưu*. Trước đó không có gì thay đổi trên máy chủ.

![Một vùng và các quy tắc của nó](../../assets/client/zones.png)

## Đường đi {#trails}

*Hiện đường đi của họ* trong menu của người chơi vẽ ra những nơi họ đã đi trong một giờ, một ngày hoặc một tuần qua, kể cả khi họ ngoại tuyến. Đưa chuột lên đường vẽ để xem thời gian, hoặc dùng thanh trượt để đi theo họ.

## Bản đồ nhiệt {#heatmap}

*Bản đồ nhiệt* cho thấy người chơi thường ở đâu, hoặc một việc đã xảy ra ở đâu: cái chết, lần bắt Pal, công trình và nhiều hơn nữa. Nhờ đó bạn dễ tìm được nơi phù hợp để mở chợ hoặc đấu trường.

![Nơi người chơi dành thời gian của mình](../../assets/client/map-heat.png)

Đường đi và bản đồ nhiệt cần `recordPositions` trong phần [cài đặt](../server/settings.md#history).
