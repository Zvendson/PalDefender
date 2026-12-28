# Căn cứ

PalDefender có thể lưu cả một căn cứ và khôi phục nó sau này. Điều đó cứu bạn khi một căn cứ bị phá hủy do nhầm lẫn.

![Một căn cứ bị phá hủy rồi được khôi phục](../../assets/client/undo-base.mp4)

## Căn cứ đã lưu {#stored}

Trước khi quản trị viên phá hủy một căn cứ, dù bằng cách nào, PalDefender đều lưu nó lại. Bạn cũng có thể tự lưu một căn cứ bất cứ lúc nào. Căn cứ đã lưu gồm các công trình, những gì có trong rương và máy móc, và các Pal làm việc ở đó. Rương bang hội không thuộc về căn cứ.

![Các căn cứ đã lưu](../../assets/client/stored-bases.png)

Căn cứ do người chơi tháo dỡ hoặc bị phá hủy trong các cuộc đột kích thì **không** được lưu.

### Khôi phục {#put-back}

Dùng *Khôi phục* trong *Bang hội > Căn cứ đã lưu*, hoặc `/putbackbase last`. Máy chủ vẫn chạy tiếp, và không ai trong bang hội cần trực tuyến.

- Không có gì bị nhân đôi: Pal, vũ khí và giáp hiện đã ở nơi khác thì vẫn ở đó.
- Vật phẩm thông thường mà ai đó đã lấy ra trước khi căn cứ bị phá hủy thì vẫn trở lại.
- Việc khôi phục bị từ chối khi căn cứ vẫn còn đó, khi bang hội không còn hoặc đã đủ số căn cứ được phép, và khi có căn cứ khác ở quá gần.

### Dựng một bản sao {#copy}

*Sao chép* dựng những công trình giống hệt ở một nơi khác, cho bất kỳ bang hội nào. Cách này hợp cho căn cứ khởi đầu và địa điểm sự kiện. Nó cũng dùng được ở thế giới khác: hãy chép tệp từ `PalDefender/StoredBases` sang đó.

![Sao chép một căn cứ cho bang hội khác](../../assets/client/copy-base.png)

- Bạn chọn vị trí và hướng. Mặt đất không được kiểm tra: căn cứ từ một sườn dốc chỉ hợp với sườn dốc tương tự.
- Pal không bao giờ được sao chép. Đồ trong rương chỉ đi theo khi bạn đánh dấu, và khi đó sẽ tồn tại hai lần.
- Giới hạn căn cứ của bang hội và của thế giới cũng áp dụng cho bản sao.

### Căn cứ được giữ bao lâu {#kept}

Những gì PalDefender tự lưu sẽ bị xóa sau 90 ngày, hoặc khi đã có 200 căn cứ mới hơn. Những gì bạn tự lưu sẽ ở lại cho đến khi bạn xóa.

## Căn cứ không hoạt động {#inactive}

*Bang hội > Căn cứ không hoạt động* liệt kê căn cứ của những bang hội mà không ai trực tuyến trong một số ngày nhất định. Hãy đánh dấu những căn cứ bạn muốn gỡ bỏ. PalDefender không bao giờ tự phá hủy căn cứ.

- Trước mỗi căn cứ, PalDefender kiểm tra lại xem trong lúc đó có ai của bang hội đã trực tuyến không.
- Mỗi căn cứ đều được lưu trước, nên có thể khôi phục.
- Nếu PalDefender không biết lần trực tuyến cuối của mọi thành viên, bạn không thể đánh dấu căn cứ đó.
