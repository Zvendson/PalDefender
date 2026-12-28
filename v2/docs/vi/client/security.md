# An toàn đến mức nào?

Cửa sổ chỉ để hiển thị. Mọi việc nó làm đều là một yêu cầu, và máy chủ chỉ đáp ứng những gì vai trò của bạn cho phép.

- **Máy chủ kiểm tra mọi yêu cầu.** Một Client bị chỉnh sửa không nhận được gì nhiều hơn một Client nguyên bản.
- **Id ở lại trên máy chủ.** Nếu không có `Players.ViewIdentity`, PalDefender lược bỏ UserId, PlayerUId và địa chỉ IP. Chúng không bao giờ đến được Client.
- **Bạn được nhận ra nhờ khóa, không phải nhờ tên.** Client tạo một cặp khóa trong lần khởi động đầu tiên. Máy chủ chỉ biết khóa công khai.
- **Khóa gắn liền với bạn.** Nó nằm trong `%LOCALAPPDATA%\PalDefenderClient`, được Windows mã hóa cho tài khoản của bạn. Bản sao trên PC khác là vô dụng. Máy chủ cũng kiểm tra xem khóa có thuộc về tài khoản Steam hoặc Xbox của bạn không.
- **Máy chủ cũng được nhận ra.** Nếu khóa của máy chủ thay đổi, cửa sổ sẽ cảnh báo bạn.
- **Đường truyền được mã hóa**: X25519, XChaCha20-Poly1305 và Ed25519. Mật khẩu dùng một lần không bao giờ được gửi đi, Client chỉ chứng minh rằng nó biết mật khẩu đó.
- **Mọi thứ đều được ghi lại.** Những gì quản trị viên làm nằm trong lịch sử, nơi các quản trị viên khác có thể đọc.

## Bạn có thể làm gì {#you}

- Chỉ trao cho mỗi người vai trò mà họ cần. [Vai trò](../server/roles.md)
- Đừng bao giờ đăng mật khẩu dùng một lần lên kênh công khai.
- Hãy thu hồi vai trò trên trang *Quản trị viên* ngay khi ai đó rời đội ngũ của bạn.
- Đừng bao giờ chia sẻ `AdminClient.json` của máy chủ hoặc `Identity.key` trên PC của bạn.

## PC mới? {#new-pc}

Không thể chuyển khóa sang máy khác. Hãy xin một quản trị viên lời mời mới. Nếu bạn là chủ sở hữu duy nhất, hãy xóa mục của mình dưới `Admins` trong `AdminClient.json` khi máy chủ đang tắt: ở lần khởi động tiếp theo, máy chủ không có chủ sở hữu và sẽ hiện một mật khẩu dùng một lần mới.
