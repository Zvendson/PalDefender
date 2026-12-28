# Cài đặt Client

Client gồm hai tệp dành cho game của chính bạn. Máy chủ cần có PalDefender 2.0.

1. Tải `PalDefenderClient.zip` từ [GitHub Releases](https://github.com/Ultimeit/PalDefender/releases).
2. Đóng game.
3. Đặt `d3d9.dll` và `PalDefenderClient.dll` vào thư mục của game:

| Game | Thư mục |
| --- | --- |
| Steam | `Pal/Binaries/Win64`, cạnh `Palworld-Win64-Shipping.exe` |
| Ứng dụng Xbox | `Pal/Binaries/WinGDK`, cạnh `Palworld-WinGDK-Shipping.exe` |

4. Khởi động game. Một cửa sổ chào mừng sẽ hiện ra.

![Cửa sổ chào mừng](../../assets/client/welcome.png)

!!! tip "Tìm thư mục"
    **Steam**: nhấp chuột phải vào Palworld, chọn Quản lý rồi chọn duyệt tệp trên máy. **Ứng dụng Xbox**: nhấp vào dấu ba chấm cạnh game, rồi chọn Quản lý, Tệp và Duyệt.

!!! warning "Hai tệp khác nhau có cùng tên"
    Máy chủ cũng có một tệp `d3d9.dll`, nhưng là tệp khác. Hãy lấy tệp trong `PalDefenderClient.zip` cho game của bạn, và tệp trong `PalDefender_Windows.zip` cho máy chủ.

## Thiết lập của bạn {#setup}

Cửa sổ chào mừng hỏi bạn về phím tắt, tay cầm, ngôn ngữ và giao diện. Bạn có thể thay đổi tất cả sau này trong *Cài đặt*.

![Chọn phím tắt, tay cầm và giao diện](../../assets/client/welcome-setup.png)

## Trong bản game của ứng dụng Xbox {#xbox}

Hai tệp đó cũng dùng được ở đây. Đối với máy chủ, game Steam và game Xbox của bạn là hai tài khoản, nên mỗi tài khoản cần lời mời riêng.

![Cửa sổ trong bản game của ứng dụng Xbox](../../assets/client/xbox.png)

## Sau khi game cập nhật {#update}

Client chỉ nhận ra một số phiên bản nhất định của game. Trong phiên bản mới, nó sẽ tắt cho đến khi có Client mới, và `PalDefenderClient.log` cạnh game sẽ ghi điều đó. Bản thân game vẫn chạy như thường. Hãy tải phiên bản mới và thay cả hai tệp.

## Gỡ {#remove}

Xóa `d3d9.dll` và `PalDefenderClient.dll`. Các cài đặt của bạn nằm trong `PalDefenderClient.json` ở cùng thư mục.
