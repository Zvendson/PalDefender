# Cài đặt PalDefender

Bạn cần một máy chủ Palworld riêng trên Windows hoặc Linux 64-bit. Nếu bạn còn đang tìm máy chủ, hãy xem [đối tác](../partnerships.md) của chúng tôi.

!!! warning "Phiên bản 2 đang ở bản beta"
    Nó vẫn có thể có lỗi. Hãy thử trên một bản sao máy chủ của bạn trước, và cho chúng tôi biết điều gì không hoạt động. Phiên bản ổn định là 1.10.2 và có [wiki riêng](https://zvendson.github.io/PalDefender/).

Tải bản beta mới nhất của phiên bản 2 từ [GitHub Releases](https://github.com/Zvendson/PalDefender/releases).

## Windows {#windows}

1. Dừng máy chủ.
2. Giải nén `PalDefender_Windows.zip`. Trong đó có `PalDefender.dll` và `d3d9.dll`.
3. Đặt cả hai tệp vào `Pal/Binaries/Win64`, cạnh `PalServer-Win64-Shipping.exe`.
4. Khởi động máy chủ như mọi khi.

```text
Palworld_Server/
├── PalServer.exe
└── Pal/
    ├── Binaries/
    │   └── Win64/
    │       ├── PalServer-Win64-Shipping.exe
    │       ├── PalDefender.dll      <- put here
    │       ├── d3d9.dll             <- put here
    │       └── PalDefender/         <- made at the first start
    │           ├── Config.json
    │           ├── AdminClient.json
    │           ├── Logs/
    │           ├── Pals/
    │           └── RESTAPI/
    └── Saved/
```

## Linux {#linux}

Bạn cần `libcurl4` cho Discord và tín hiệu báo máy chủ đang chạy (`sudo apt install libcurl4` trên Debian và Ubuntu). Nếu không có, mọi thứ khác vẫn hoạt động. Máy chủ ARM không được hỗ trợ.

1. Dừng máy chủ.
2. Giải nén `PalDefender_Linux.zip` và đặt `PalDefender.so` vào `Pal/Binaries/Linux`.
3. Hãy chắc chắn rằng người dùng chạy máy chủ có quyền ghi vào thư mục đó.
4. Khởi động máy chủ với PalDefender được nạp trước tiên. Phải dùng đường dẫn đầy đủ:

```sh
LD_PRELOAD="/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so" ./PalServer.sh
```

Với systemd, hãy thêm dòng này vào phần `[Service]` của unit:

```ini
Environment="LD_PRELOAD=/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so"
```

!!! tip "Docker"
    Hãy khởi động máy chủ bằng `exec` nếu bạn dùng shell script. Chỉ khi đó `docker stop` mới đến được máy chủ, và PalDefender lưu thế giới trước khi kết thúc.

## Máy chủ Windows trên Linux {#windows-server-on-linux}

Bản Windows cũng chạy được qua Wine hoặc Proton. Hãy làm theo các bước dành cho Windows. Bạn cần tự thiết lập Wine hoặc Proton.

## PalDefender đã chạy chưa? {#is-it-running}

Bảng điều khiển sẽ báo khi máy chủ khởi động:

```text
PalDefender Anti Cheat v2.0.0 loaded!
```

`PalDefender failed to run on this server.` thường có nghĩa là nó không tạo được thư mục của mình. Hãy kiểm tra xem máy chủ có quyền ghi vào chỗ cạnh tệp đó không. Theo mặc định, khi đó máy chủ sẽ dừng để không bao giờ chạy mà không được bảo vệ.

## Cập nhật {#update}

1. Đọc ghi chú của phiên bản mới. Nếu chuyển từ phiên bản 1, hãy đọc [trang này](upgrade.md).
2. Dừng máy chủ và tạo một bản sao của thư mục `PalDefender`.
3. Thay các tệp bằng tệp mới rồi khởi động máy chủ.

Bản cập nhật không bao giờ thay đổi các cài đặt bạn đã đặt. Cài đặt mới được thêm vào với giá trị mặc định.

## Gỡ {#remove}

Dừng máy chủ và xóa `PalDefender.dll` cùng `d3d9.dll`, hoặc bỏ `LD_PRELOAD` đi. Thư mục `PalDefender` chứa cài đặt, lệnh cấm và lịch sử của bạn. Chỉ xóa nó khi bạn không còn cần đến.
