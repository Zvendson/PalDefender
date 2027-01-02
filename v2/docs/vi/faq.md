# Hỏi đáp

## Chung {#general}

??? question "Người chơi của tôi có phải cài đặt gì không?"
    Không. PalDefender chạy trên máy chủ. Người chơi vẫn vào như mọi khi, trên Steam, Xbox, PlayStation và Mac. Chỉ quản trị viên muốn dùng cửa sổ mới cài đặt Client.

??? question "Phiên bản 1.10.2 hay phiên bản 2?"
    Dùng 1.10.2 nếu máy chủ của bạn cần chạy ổn định. Dùng phiên bản 2 nếu bạn muốn có cửa sổ quản trị, vai trò hoặc sự kiện và chấp nhận được lỗi.

??? question "Chi phí là bao nhiêu?"
    Miễn phí. Nếu thích, bạn có thể ủng hộ chúng tôi trên [Ko-fi](https://ko-fi.com/T6T014OZZB).

??? question "Có dùng được khi chơi chéo nền tảng không?"
    Có. PalDefender đối xử với người chơi của mọi nền tảng như nhau. Khác biệt duy nhất: chỉ có thể trao vai trò theo tài khoản cho người chơi Steam. Những người khác dùng mật khẩu dùng một lần hoặc mật khẩu riêng.

??? question "Có dùng được khi chơi đơn, hoặc khi tôi mở phòng từ trong game không?"
    Không. Cần có máy chủ riêng (dedicated server).

??? question "Nó có làm máy chủ chậm đi không?"
    Bạn sẽ không nhận thấy gì. Lịch sử và các tệp được ghi song song với game, nên máy chủ không phải chờ ổ đĩa. Chỉ những nhật ký chi tiết, chẳng hạn `logAllDamage`, mới ghi nhiều.

??? question "Có dùng được cùng UE4SS và các mod khác không?"
    Có, PalDefender chạy được cùng UE4SS trên Windows. Nếu có gì đó bị lỗi, trước tiên hãy chạy máy chủ chỉ với PalDefender, rồi thêm lại từng mod một.

??? question "PalDefender có thu thập dữ liệu không?"
    Nó báo cho chúng tôi biết một máy chủ đang chạy, kèm các phiên bản và số người chơi. Nó không bao giờ gửi tên, id, địa chỉ IP hoặc nội dung chat. Xem [những gì được gửi](server/index.md#privacy).

## Cài đặt PalDefender {#installing}

??? question "Làm sao biết PalDefender đang chạy?"
    Bảng điều khiển hiện `PalDefender Anti Cheat v2.0.0 loaded!`, và có một thư mục `PalDefender` cạnh chương trình của máy chủ.

??? question "Không thấy thư mục PalDefender."
    Trên Windows, hãy kiểm tra xem cả hai tệp `PalDefender.dll` và `d3d9.dll` có nằm trong `Pal/Binaries/Win64` không, và có bị phần mềm diệt virus chuyển đi không. Trên Linux, hãy kiểm tra đường dẫn đầy đủ trong `LD_PRELOAD` và xem máy chủ có quyền ghi vào `Pal/Binaries/Linux` không.

??? question "Máy chủ bị sập khi khởi động."
    1. Gỡ mọi mod khác ra rồi thử lại.
    2. Kiểm tra xem PalDefender có phải phiên bản mới nhất và có hợp với phiên bản của game không.
    3. Trên Windows, hãy cài [Visual C++ Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist).
    4. Đổi tên thư mục `PalDefender` rồi khởi động lại. Nếu giờ chạy được, nguyên nhân là một trong các tệp của bạn.
    5. Hỏi trên [Discord](https://discord.gg/bdTxPbwSEW), kèm theo `Report.txt` từ `PalDefender/Crashes`.

??? question "Palworld vừa cập nhật. Giờ phải làm gì?"
    Hãy tìm phiên bản mới của PalDefender trước khi cập nhật máy chủ. Phiên bản cũ có thể không khởi động được với game mới, và theo mặc định, khi đó máy chủ sẽ dừng thay vì chạy mà không được bảo vệ. Client cũng cần phiên bản mới.

??? question "Nhà cung cấp máy chủ không cho tôi tải tệp DLL lên."
    Hãy hỏi bộ phận hỗ trợ của họ xem có cho phép mod không. Với [đối tác](partnerships.md) của chúng tôi, bạn có thể truy cập mọi tệp của máy chủ.

## Quản trị viên và vai trò {#admins}

??? question "Tôi làm mất mật khẩu đầu tiên của chủ sở hữu."
    Chừng nào máy chủ chưa có chủ sở hữu, mỗi lần khởi động sẽ tạo một mật khẩu mới. Hãy xem trong bảng điều khiển, nhật ký hoặc `PalDefender/AdminClientOwnerPassword.txt`.

??? question "Người khác đã trở thành chủ sở hữu, hoặc tôi làm mất khóa."
    Dừng máy chủ, xóa mục của chủ sở hữu sai hoặc cũ dưới `Admins` trong `PalDefender/AdminClient.json`, rồi khởi động lại. Khi không có chủ sở hữu, máy chủ tạo một mật khẩu dùng một lần mới.

??? question "Lệnh quản trị của tôi bị từ chối vì một danh sách trắng."
    Mật khẩu quản trị của game chỉ dùng được từ các địa chỉ trong `adminIPs`. Hãy thêm địa chỉ của bạn vào `Config.json` rồi viết `/reloadcfg` qua RCON, hoặc khởi động lại. Bạn cũng có thể tắt `useAdminWhitelist`, nhưng khi đó ai biết mật khẩu cũng là quản trị viên. Tốt hơn hãy trao cho mình một [vai trò](server/roles.md).

??? question "Quản trị viên không có Client có dùng lệnh được không?"
    Có. Khi có vai trò, họ viết lệnh trong khung chat. Nếu vai trò yêu cầu mật khẩu, họ đăng nhập bằng `/login`.

??? question "Vì sao một lệnh báo rằng vai trò của tôi không cho phép?"
    Mỗi lệnh cần một quyền. [Danh sách lệnh](server/commands.md) cho biết quyền nào, và chủ sở hữu có thể đánh dấu quyền đó trong vai trò của bạn.

??? question "Tôi dùng id nào cho một người chơi?"
    UserId, chẳng hạn `steam_76561190000000000`. `/iwantplayerlist` hiện id trong danh sách người chơi của game. Trong cửa sổ, bạn chỉ cần nhấp vào tên.

## Gian lận và lệnh cấm {#cheats}

??? question "Tôi cấm nhầm một người."
    Gỡ lệnh cấm trên trang *Lệnh cấm*, hoặc viết `/unban <player>`. Với lệnh cấm IP, hãy viết `/unbanip <address>`.

??? question "Tôi tự cấm chính mình."
    Gỡ lệnh cấm qua RCON, hoặc dừng máy chủ và xóa mục của bạn trong `PalDefender/Banlist.json`.

??? question "Một người chơi trung thực bị đuổi."
    Độ trễ mạng và mod có thể trông giống gian lận. Hãy xem điều gì đã được ghi nhận, rồi tắt hoặc nới lỏng kiểm tra đó, xem [bị đuổi oan](server/moderation.md#false). Hãy báo cho chúng tôi biết về việc này.

??? question "Làm sao để chỉ quan sát mà không phạt ai?"
    Tắt `shouldWarnCheaters`, `shouldKickCheaters`, `shouldBanCheaters` và `shouldIPBanCheaters`. PalDefender vẫn chặn các hành vi gian lận và ghi chúng vào nhật ký.

??? question "Làm sao để thử nghiệm?"
    Viết `/imcheater`. Lệnh này cho thấy máy chủ của bạn làm gì với kẻ gian lận. Nếu là quản trị viên, bạn chỉ nhận được thông báo.

??? question "Quản trị viên có bị phát hiện không?"
    Hành vi gian lận bị chặn, nhưng quản trị viên không bao giờ bị các kiểm tra đuổi hoặc cấm. Các quản trị viên khác được thông báo. Có thể cho phép một vai trò dùng từng loại gian lận riêng, xem [gian lận của quản trị viên](server/roles.md#cheats).

## Thế giới {#world}

??? question "Một căn cứ đã bị phá hủy. Tôi có lấy lại được không?"
    Nếu quản trị viên phá hủy nó: có, chỉ với [một cú nhấp](server/bases.md#put-back). Nếu do một cuộc đột kích hoặc chính người chơi: chỉ khi đã có người lưu nó từ trước. Nếu không, bạn cần một bản sao lưu của thế giới.

??? question "Tôi có thể di dời một căn cứ không?"
    Có. Hãy lưu căn cứ, dựng một [bản sao](server/bases.md#copy) ở nơi mới, rồi phá hủy căn cứ cũ. Pal không đi theo bản sao.

??? question "Làm sao để cấm một kỹ thuật hoặc vũ khí?"
    Bằng một [quy tắc cho người chơi](server/zones-and-rules.md#player-rules).

??? question "Vì sao sự kiện của tôi không chạy?"
    Hãy xem danh sách trên trang *Sự kiện*: nó cho biết lần chạy tiếp theo và kết quả của lần chạy trước. Thường là do có quá ít người chơi trực tuyến, hoặc sự kiện đã kết thúc. *Chạy ngay* cho bạn chạy thử.

??? question "Giờ của sự kiện bị sai."
    Trong cửa sổ, bạn gõ giờ của chính PC mình. Trong tệp `Events.json`, giờ hằng ngày tính theo đồng hồ của máy chủ, thường là UTC.

??? question "Mẫu Pal hoặc triệu hồi của tôi không hoạt động."
    Tệp phải là JSON hợp lệ, nằm đúng thư mục, và các id phải chính xác. Nhật ký cho biết sai ở đâu. Xem [mẫu Pal](server/pal-templates.md#help) và [triệu hồi](server/summons.md#check).

## Cửa sổ {#client}

??? question "Phím tắt không có tác dụng. Vì sao?"
    Cửa sổ mở trên các máy chủ chạy PalDefender có bật phần dành cho Client quản trị, và chỉ khi bạn là quản trị viên ở đó hoặc máy chủ nhận mật khẩu. Ở mọi nơi khác, phím đó vẫn thuộc về game. Xem [đăng nhập](client/sign-in.md#no-window).

??? question "Lần nào cũng phải nhập mật khẩu sao?"
    Không. Client tự tạo khóa trên máy này và máy chủ ghi nhớ. Sau đó bạn được đăng nhập ngay khi vào.

??? question "Tôi dùng cả bản Steam và bản của ứng dụng Xbox."
    Client chạy được trên cả hai. Với máy chủ, đó là hai tài khoản, nên mỗi tài khoản có khóa riêng và cần lời mời riêng.

??? question "Người chơi có thấy tôi đang dùng không?"
    Cửa sổ chỉ được vẽ trên máy của bạn. Những gì bạn làm với nó do máy chủ thực hiện, và PalDefender ghi vào lịch sử để quản trị viên khác đọc được.

??? question "Game đã cập nhật và cửa sổ biến mất."
    Client chỉ khởi động với các phiên bản game nó biết. Hãy tải bản mới nhất; PalDefenderClient.log cạnh game cho biết nó biết những phiên bản nào.

??? question "Dùng tay cầm được không?"
    Có, xem [tay cầm](client/settings.md#controller).

??? question "Có cửa sổ cho máy chơi game PlayStation hoặc Xbox không?"
    Không, máy chơi game không chạy được mod. Quản trị viên ở đó dùng các lệnh trong khung chat.

??? question "Cài đặt của tôi ở đâu?"
    Trong PalDefenderClient.json, cạnh PalDefenderClient.dll. Xóa tệp đó để bắt đầu lại từ đầu.

## Chương trình {#programs}

??? question "REST API trả lời 401 hoặc 403."
    `401`: token không được nhận ra. Hãy kiểm tra dòng `Authorization: Bearer <token>`, và chắc chắn tệp không tên là `TokenExample.json`. `403`: token không có quyền cần thiết, và câu trả lời nêu tên quyền đó.

??? question "Chương trình của tôi ngừng hoạt động với phiên bản 2.0."
    Các địa chỉ đã thay đổi. Xem [chuyển từ phiên bản 1](api/moving.md).

??? question "Chữ bị lỗi khi gửi qua RCON."
    Hãy gửi lệnh dưới dạng Base64, xem [RCON](server/rcon.md#base64), hoặc dùng [REST API](api/index.md).

??? question "Không có gì đến Discord."
    Hãy kiểm tra địa chỉ của webhook, và xem thông báo tương ứng đã được bật chưa. Xem [Discord](server/logs-and-discord.md#discord). Nhật ký cho biết vì sao Discord từ chối một tin nhắn.

## Trợ giúp {#help}

??? question "Tôi có thể được giúp đỡ ở đâu?"
    Trên [Discord](https://discord.gg/bdTxPbwSEW) của chúng tôi. Hãy cho biết phiên bản của PalDefender và của game, bạn đã làm gì và điều gì đã xảy ra, rồi đính kèm tệp mới nhất từ `PalDefender/Logs`.

??? question "Tôi báo lỗi hoặc một kiểu gian lận mới ở đâu?"
    Trên [GitHub](https://github.com/Zvendson/PalDefender/issues). Nếu người khác có thể lợi dụng nó, hãy nhắn riêng cho một người điều hành trên Discord.
