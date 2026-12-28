# Từ phiên bản 1 lên 2.0

PalDefender 2.0 tiếp nhận các cài đặt, lệnh cấm, danh sách trắng, mẫu và quy tắc nhập của bạn từ phiên bản 1.10. Có hai việc có thể cần bạn ra tay: công cụ dùng REST API, và quản trị viên từng dùng gian lận.

## Trước khi cập nhật {#before-you-update}

1. Nếu phiên bản của bạn cũ hơn 1.10, hãy khởi động 1.10.2 một lần. Chỉ phiên bản đó tiếp nhận được những cài đặt cũ nhất.
2. Tạo một bản sao của thư mục `PalDefender`. Bạn sẽ cần nó nếu muốn quay lại.
3. Cập nhật các công cụ dùng REST API của bạn, xem bên dưới.

## Những gì được tự động chuyển {#what-moves-by-itself}

Lần khởi động đầu tiên đọc các tên cũ và lưu các tên mới:

| Trước đây | Bây giờ |
| --- | --- |
| `disableIllegalItemProtection` | `illegalSphereDetectionEnabled` (ngược lại) |
| `dontAnnounceAdminConnections` | `announceAdminConnections` (ngược lại) |
| `preventUnsupportedWorkbenchRecipes` | `workbenchRecipeDetectionEnabled` |
| `preventDoctorSurgiExploit` | `surgeryDetectionEnabled` |
| `doActionUponDoctorSurgiExploit` | `punishSurgeryExploit` |
| `doActionUponIllegalPalStats` | `punishIllegalPalStats` |
| `steamidProtection` | `doubleLoginDetectionEnabled` |
| `BannedCampWorker` | `bannedBaseWorkers` |
| `OilrigGoalBoxLocktime` | `oilrigChestLockSeconds` |
| `treeLimiter` | `treeHitPauseSeconds` |
| `bannedTechnologies`, `disableButchering`, `disableRenaming`, `disablePalRenaming` | [Quy tắc cho người chơi](zones-and-rules.md#player-rules) |
| `allowAdminCheats`, `adminCheats` | Vai trò [Game admin](roles.md#game-admin) |

Các cài đặt bắt đầu bằng `antiDupe`, cùng `pvpMaxToPalDamage` và `pveMaxToPalBanThreshold`, đã không còn tác dụng và bị bỏ đi.

## Quản trị viên {#admins}

Người chơi đăng nhập bằng `/AdminPassword` giờ có vai trò `Game admin`. PalDefender thiết lập vai trò này từ các cài đặt cũ của bạn, để họ vẫn làm được những gì trước đây họ làm được. Ai có vai trò riêng thì chỉ được làm những gì vai trò đó cho phép.

## REST API {#rest-api}

Các địa chỉ cũ không còn nữa. Mỗi địa chỉ có một địa chỉ mới, xem [chuyển từ phiên bản 1](../api/moving.md). Token có `REST.*` giờ có thể làm được nhiều hơn trước rất nhiều, vì vậy hãy kiểm tra các token của bạn.

## Quay lại phiên bản cũ {#going-back}

Dừng máy chủ, đặt lại các tệp cũ và bản sao thư mục `PalDefender` của bạn, rồi khởi động. [Wiki của phiên bản 1](https://ultimeit.github.io/PalDefender/) vẫn trực tuyến.
