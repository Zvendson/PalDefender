# Vai trò và quyền

Vai trò quy định một quản trị viên được làm gì trong cửa sổ và bằng lệnh trong khung chat. Máy chủ kiểm tra từng hành động.

![Các quản trị viên và vai trò của một máy chủ](../../assets/client/admins.png)

## Các vai trò {#roles}

| Vai trò | Dành cho |
| --- | --- |
| `Owner` | Chính là bạn. Được làm mọi thứ. Không thể thay đổi vai trò này, và máy chủ luôn giữ lại một chủ sở hữu. |
| `Admin` | Những người bạn tin tưởng. Được làm hầu hết mọi thứ, trừ mời quản trị viên, sửa vai trò và dùng gian lận. |
| `Moderator` | Người hỗ trợ. Được theo dõi, cảnh cáo, đuổi, cấm, dịch chuyển và trả lời báo cáo, nhưng không được tặng gì. |
| `Viewer` | Chỉ được xem: người chơi, bản đồ, bang hội và thống kê. |
| `Game admin` | Ai đăng nhập bằng mật khẩu quản trị của game và không có vai trò nào khác, xem [bên dưới](#game-admin). |

*Vai trò mới* trên trang *Quản trị viên* tạo một vai trò của riêng bạn: một cái tên và danh sách các hành động được đánh dấu. Thay đổi có hiệu lực ngay, kể cả với quản trị viên đang trực tuyến.

![Tạo một vai trò](../../assets/client/role-editor.png)

- Không ai có thể trao một quyền mà họ không có, hoặc thay đổi một vai trò được làm nhiều hơn họ.
- Ban đầu chỉ chủ sở hữu được sửa vai trò. `Roles.Manage` cho phép một vai trò khác cũng làm được điều đó.
- Không thể xóa vai trò đang có người giữ.

## Trao vai trò cho một người {#giving}

Có hai cách. Cả hai đều ở trang *Quản trị viên*.

**Bằng mật khẩu dùng một lần** (dùng được cho mọi người có Client): nhấn *Mời người khác*, chọn vai trò rồi chuyển mật khẩu cho họ. Người chơi kia vào máy chủ, nhấn `Insert` và nhập mật khẩu. Nó chỉ dùng được một lần, và chỉ trong thời hạn bạn đã chọn.

**Cho một tài khoản** (người chơi Steam, kể cả không có Client): nhấn *Trao vai trò cho tài khoản*, rồi chọn một người chơi hoặc gõ một UserId. Họ có vai trò ngay khi vào.

!!! warning "Vai trò theo tài khoản cần bước kiểm tra tài khoản"
    PalDefender chỉ trao vai trò như vậy sau khi game đã xác nhận tài khoản. Điều này không có đối với người chơi của ứng dụng Xbox, và trên các máy chủ chạy với `-NoSteam` hoặc `bUseAuth=False`, nơi ai cũng có thể giả làm người khác. Trong những trường hợp đó, hãy dùng mật khẩu dùng một lần hoặc mật khẩu riêng. Việc này không ngăn ai chơi cả.

## Mật khẩu riêng {#passwords}

*Yêu cầu mỗi người giữ vai trò này có mật khẩu riêng* làm cho vai trò an toàn hơn: các quản trị viên của nó đăng nhập mỗi lần vào, và cho đến lúc đó vai trò không cho phép gì cả.

- Khi có Client, cửa sổ sẽ hỏi mật khẩu.
- Khi không có Client: `/setlogin <password>` cho lần đầu, `/login <password>` từ đó trở đi.
- Sau năm lần nhập sai mật khẩu, người chơi phải vào lại máy chủ.
- Quên mật khẩu? Dùng *Đặt lại mật khẩu* trên trang *Quản trị viên*. Máy chủ chỉ giữ một mã băm Argon2id có salt và không thể cho ai xem mật khẩu.

## Quản trị viên của game {#game-admin}

Ai đăng nhập bằng `/AdminPassword` hoặc `/adminlogin` và không có vai trò riêng sẽ nhận vai trò `Game admin`. Bạn có thể thay đổi những gì nó cho phép, nhưng không thể đổi tên hoặc xóa nó. Vai trò này chỉ dành cho lệnh: mật khẩu quản trị không mở được cửa sổ.

Ai có vai trò riêng thì chỉ được những gì vai trò đó cho phép, kể cả khi dùng mật khẩu quản trị. `useAdminWhitelist` và `adminIPs` quy định mật khẩu dùng được từ những địa chỉ nào.

## Gian lận của quản trị viên {#cheats}

Quản trị viên không bao giờ bị các kiểm tra gian lận đuổi hoặc cấm. Hành vi gian lận vẫn bị chặn, và các quản trị viên khác được thông báo. Để một vai trò thực sự được dùng một loại gian lận, hãy đánh dấu nó trong *Các hành vi gian lận mà PalDefender cho phép họ sử dụng*. Khi đó, kiểm tra ấy sẽ bỏ qua họ và không ai được thông báo.

Không ai có thể tắt các kiểm tra đối với những yêu cầu làm sập máy chủ hoặc được gửi dưới tên người chơi khác.

## Không bao giờ cho phép {#denied}

*Không bao giờ cho phép* trong trình sửa vai trò được ưu tiên hơn mọi quyền mà vai trò có. Ví dụ, một vai trò có toàn bộ *Người chơi* nhưng không bao giờ được tặng vật phẩm: hãy đánh dấu *Người chơi*, và từ chối *Tặng vật phẩm*.

## Trong tệp {#file}

Các vai trò nằm trong `PalDefender/AdminClient.json`. `Players.*` nghĩa là mọi thứ bắt đầu bằng `Players.`, và `*` nghĩa là tất cả.

```json
"Roles": {
    "Event team": ["Creative.*", "Events.Manage", "Messages.*"]
},
"DeniedPermissions": {
    "Event team": ["Creative.DeleteKit"]
}
```

`"Enabled": false` trong tệp này tắt cửa sổ đối với mọi người trên máy chủ này.

## Mọi quyền {#permissions}

Các dấu cho thấy những gì mỗi vai trò có trên một máy chủ mới. Chủ sở hữu có tất cả. Một số quyền bao gồm quyền khác: ai được cấm thì cũng được gỡ lệnh cấm, và ai được thay đổi một thứ thì cũng được xem nó.

[REST API](../api/index.md#permissions) có các quyền riêng, bắt đầu bằng `REST.`

### Người chơi {#p-players}

| Quyền | Cho phép làm gì | Quản trị viên | Người điều hành | Người xem |
| --- | --- | :-: | :-: | :-: |
| `Players.View` | Xem người chơi và hồ sơ của họ | ✓ | ✓ | ✓ |
| `Players.ViewIdentity` | Xem ID và địa chỉ IP | ✓ | ✓ | |
| `Players.Kick` | Đuổi người chơi | ✓ | ✓ | |
| `Players.Ban` | Cấm người chơi | ✓ | ✓ | |
| `Players.Unban` | Bỏ cấm người chơi | ✓ | ✓ | |
| `Players.ViewBans` | Xem ai bị cấm | ✓ | ✓ | |
| `Players.Warn` | Cảnh cáo người chơi | ✓ | ✓ | |
| `Players.ViewNotes` | Đọc ghi chú và cảnh cáo về người chơi | ✓ | ✓ | |
| `Players.AddNote` | Viết ghi chú về người chơi | ✓ | ✓ | |
| `Players.DeleteNote` | Xóa ghi chú và rút lại cảnh cáo | ✓ | | |
| `Players.SaveReason` | Lưu lý do cho mọi quản trị viên | ✓ | | |
| `Players.DeleteReason` | Xóa lý do đã lưu | ✓ | | |
| `Players.ViewGifts` | Xem quà cho người chơi ngoại tuyến | ✓ | | |
| `Players.CancelGift` | Rút lại quà cho người chơi ngoại tuyến | ✓ | | |
| `Players.TeleportTo` | Dịch chuyển đến người chơi | ✓ | ✓ | |
| `Players.Watch` | Theo dõi người chơi | ✓ | ✓ | |
| `Players.Bring` | Đưa người chơi đến chỗ mình | ✓ | ✓ | |
| `Players.Hurt` | Gây sát thương cho người chơi | ✓ | | |
| `Players.Kill` | Giết người chơi | ✓ | | |
| `Players.GiveItem` | Tặng vật phẩm | ✓ | | |
| `Players.DeleteItem` | Xóa vật phẩm | ✓ | | |
| `Players.GivePal` | Tặng Pal | ✓ | | |
| `Players.GiveEgg` | Tặng Trứng Pal | ✓ | | |
| `Players.DeletePal` | Xóa Pal | ✓ | | |
| `Players.Undo` | Hoàn tác những gì quản trị viên đã tặng và xóa | ✓ | | |
| `Players.GiveExp` | Cho kinh nghiệm | ✓ | | |
| `Players.SetMoney` | Thay đổi tiền | ✓ | | |
| `Players.SetRelic` | Thay đổi Tượng Lifmunk | ✓ | | |
| `Players.ChangeStatusPoints` | Thay đổi điểm trạng thái | ✓ | | |
| `Players.ChangeTechnologyPoints` | Đổi Điểm kỹ thuật | ✓ | | |
| `Players.ChangeAncientPoints` | Đổi điểm kỹ thuật cổ đại | ✓ | | |
| `Players.LearnTechnology` | Tặng Kỹ Thuật | ✓ | | |
| `Players.ForgetTechnology` | Thu hồi Kỹ Thuật | ✓ | | |

### Nhật ký trực tiếp {#p-log}

| Quyền | Cho phép làm gì | Quản trị viên | Người điều hành | Người xem |
| --- | --- | :-: | :-: | :-: |
| `Log.Players` | Xem ai vào, ra và gian lận | ✓ | ✓ | ✓ |

### Căn cứ {#p-bases}

| Quyền | Cho phép làm gì | Quản trị viên | Người điều hành | Người xem |
| --- | --- | :-: | :-: | :-: |
| `Bases.View` | Xem căn cứ và công trình | ✓ | ✓ | ✓ |
| `Bases.DestroyBase` | Phá toàn bộ căn cứ | ✓ | | |
| `Bases.DestroyInactive` | Phá các căn cứ không còn ai dùng | ✓ | | |
| `Bases.DestroyBuilding` | Phá từng công trình | ✓ | | |
| `Bases.ViewStored` | Xem căn cứ đã lưu | ✓ | | |
| `Bases.Store` | Lưu căn cứ | ✓ | | |
| `Bases.PutBack` | Khôi phục căn cứ đã lưu | ✓ | | |
| `Bases.PlaceCopy` | Dựng bản sao của căn cứ đã lưu | ✓ | | |
| `Bases.DeleteStored` | Xóa căn cứ đã lưu | ✓ | | |

### Bản đồ {#p-map}

| Quyền | Cho phép làm gì | Quản trị viên | Người điều hành | Người xem |
| --- | --- | :-: | :-: | :-: |
| `Map.View` | Xem bản đồ | ✓ | ✓ | ✓ |
| `Map.TeleportToBase` | Dịch chuyển đến căn cứ | ✓ | ✓ | |
| `Map.TeleportToPoint` | Dịch chuyển đến bất kỳ đâu trên bản đồ | ✓ | ✓ | |
| `Map.GoBack` | Quay lại sau khi dịch chuyển | ✓ | ✓ | |

### Lịch sử {#p-history}

| Quyền | Cho phép làm gì | Quản trị viên | Người điều hành | Người xem |
| --- | --- | :-: | :-: | :-: |
| `History.View` | Đọc lịch sử và trò chuyện | ✓ | ✓ | |

### Thống kê {#p-statistics}

| Quyền | Cho phép làm gì | Quản trị viên | Người điều hành | Người xem |
| --- | --- | :-: | :-: | :-: |
| `Statistics.View` | Xem thống kê | ✓ | ✓ | ✓ |

### Sáng tạo {#p-creative}

| Quyền | Cho phép làm gì | Quản trị viên | Người điều hành | Người xem |
| --- | --- | :-: | :-: | :-: |
| `Creative.SpawnPal` | Tạo Pals | ✓ | | |
| `Creative.SpawnNpc` | Tạo NPC | ✓ | | |
| `Creative.Summon` | Chạy triệu hồi | ✓ | | |
| `Creative.GiveKit` | Tặng bộ kit | ✓ | | |
| `Creative.SaveKit` | Tạo và sửa bộ kit | ✓ | | |
| `Creative.DeleteKit` | Xóa các bộ | ✓ | | |
| `Creative.ResetOilrig` | Đặt lại giàn khoan dầu và những gì bị phá hủy trên đó | ✓ | | |
| `Creative.RestoreLaunchers` | Dựng lại các bệ phóng tên lửa bị phá hủy ở thế giới mở | ✓ | | |

### Bang hội {#p-guilds}

| Quyền | Cho phép làm gì | Quản trị viên | Người điều hành | Người xem |
| --- | --- | :-: | :-: | :-: |
| `Guilds.View` | Xem bang hội | ✓ | ✓ | ✓ |
| `Guilds.Create` | Tạo bang hội | ✓ | | |
| `Guilds.Rename` | Đổi tên bang hội | ✓ | | |
| `Guilds.SetRank` | Thay đổi cấp bậc bang hội | ✓ | | |
| `Guilds.Join` | Đưa người chơi vào bang hội | ✓ | | |
| `Guilds.Leave` | Đưa người chơi ra khỏi bang hội | ✓ | | |
| `Guilds.ViewStorage` | Xem rương bang hội và thùng chứa | ✓ | | |
| `Guilds.AddItem` | Bỏ vật phẩm vào đó | ✓ | | |
| `Guilds.DeleteItem` | Xóa vật phẩm khỏi đó | ✓ | | |

### Tin nhắn {#p-messages}

| Quyền | Cho phép làm gì | Quản trị viên | Người điều hành | Người xem |
| --- | --- | :-: | :-: | :-: |
| `Messages.SendToPlayer` | Viết cho một người chơi | ✓ | ✓ | |
| `Messages.Broadcast` | Viết cho mọi người | ✓ | ✓ | |
| `Messages.Alert` | Hiện cảnh báo cho mọi người | ✓ | ✓ | |

### Trò chuyện đội ngũ {#p-staffchat}

| Quyền | Cho phép làm gì | Quản trị viên | Người điều hành | Người xem |
| --- | --- | :-: | :-: | :-: |
| `StaffChat.Read` | Đọc trò chuyện đội ngũ | ✓ | ✓ | |
| `StaffChat.Write` | Viết trong trò chuyện đội ngũ | ✓ | ✓ | |

### Báo cáo {#p-reports}

| Quyền | Cho phép làm gì | Quản trị viên | Người điều hành | Người xem |
| --- | --- | :-: | :-: | :-: |
| `Reports.View` | Xem người chơi báo cáo gì | ✓ | ✓ | |
| `Reports.Handle` | Nhận và đóng báo cáo | ✓ | ✓ | |

### Sự kiện {#p-events}

| Quyền | Cho phép làm gì | Quản trị viên | Người điều hành | Người xem |
| --- | --- | :-: | :-: | :-: |
| `Events.View` | Xem sự kiện, tức những việc máy chủ tự làm | ✓ | | |
| `Events.Manage` | Tạo và sửa sự kiện trong phạm vi vai trò được phép | ✓ | | |

### Vùng {#p-zones}

| Quyền | Cho phép làm gì | Quản trị viên | Người điều hành | Người xem |
| --- | --- | :-: | :-: | :-: |
| `Zones.View` | Xem các vùng trên bản đồ | ✓ | ✓ | ✓ |
| `Zones.Manage` | Vẽ, sửa và xóa vùng | ✓ | | |
| `Zones.Bypass` | Tắt quy tắc của vùng cho chính mình bằng /bypass | ✓ | ✓ | |

### Quy tắc cho người chơi {#p-rules}

| Quyền | Cho phép làm gì | Quản trị viên | Người điều hành | Người xem |
| --- | --- | :-: | :-: | :-: |
| `Rules.View` | Xem các quy tắc về những gì người chơi không được làm | ✓ | ✓ | |
| `Rules.Manage` | Tạo, sửa và xóa các quy tắc đó | ✓ | | |
| `Rules.Bypass` | Tắt các quy tắc đó cho chính mình bằng /bypass | ✓ | ✓ | |

### Máy chủ {#p-server}

| Quyền | Cho phép làm gì | Quản trị viên | Người điều hành | Người xem |
| --- | --- | :-: | :-: | :-: |
| `Server.View` | Xem tình trạng máy chủ | ✓ | ✓ | ✓ |

### Cài đặt máy chủ {#p-settings}

| Quyền | Cho phép làm gì | Quản trị viên | Người điều hành | Người xem |
| --- | --- | :-: | :-: | :-: |
| `Settings.View` | Xem cài đặt của PalDefender | ✓ | | |
| `Settings.Change` | Đổi cài đặt của PalDefender | ✓ | | |
| `Settings.ChangeBannedNames` | Đổi những tên không ai được dùng để tham gia | | | |

### Danh sách trắng {#p-whitelist}

| Quyền | Cho phép làm gì | Quản trị viên | Người điều hành | Người xem |
| --- | --- | :-: | :-: | :-: |
| `Whitelist.View` | Xem danh sách trắng | ✓ | | |
| `Whitelist.Add` | Thêm người chơi vào danh sách trắng | ✓ | | |
| `Whitelist.Remove` | Gỡ người chơi khỏi danh sách trắng | ✓ | | |
| `Whitelist.Switch` | Bật và tắt danh sách trắng | | | |

### Quản trị viên {#p-admins}

| Quyền | Cho phép làm gì | Quản trị viên | Người điều hành | Người xem |
| --- | --- | :-: | :-: | :-: |
| `Admins.View` | Xem các quản trị viên | ✓ | | |
| `Admins.Invite` | Mời quản trị viên | | | |
| `Admins.CancelInvite` | Hủy lời mời | | | |
| `Admins.Revoke` | Thu hồi quyền truy cập của quản trị viên | | | |
| `Roles.Manage` | Sửa vai trò và trao cho tài khoản | | | |
| `Audit.View` | Đọc những gì quản trị viên đã làm | ✓ | | |

### Lệnh trò chuyện và gian lận {#p-commands}

| Quyền | Cho phép làm gì | Quản trị viên | Người điều hành | Người xem |
| --- | --- | :-: | :-: | :-: |
| `Commands.UseOthers` | Dùng các lệnh quản trị mà không quyền nào khác được phép dùng, chẳng hạn /setadmin | | | |
| `Cheats.GodMode` | Bật chế độ bất tử cho chính mình | | | |

### Các hành vi gian lận mà PalDefender cho phép họ sử dụng {#p-cheats-bypass}

| Quyền | Cho phép làm gì | Quản trị viên | Người điều hành | Người xem |
| --- | --- | :-: | :-: | :-: |
| `Cheats.Bypass.Give` | Gian lận vật phẩm | | | |
| `Cheats.Bypass.Spawn` | Tạo Pal và chức năng dành cho nhà phát triển | | | |
| `Cheats.Bypass.Spheres` | Quả Cầu Pal bị cấm và bị thiếu | | | |
| `Cheats.Bypass.PalStats` | Chỉ số Pal và kỹ năng tấn công bất khả thi | | | |
| `Cheats.Bypass.ImportPals` | Nhập Pal bị cấm | | | |
| `Cheats.Bypass.Damage` | Gian lận sát thương | | | |
| `Cheats.Bypass.Ammo` | Gian lận Đạn Bắn | | | |
| `Cheats.Bypass.Stamina` | Gian lận thể lực | | | |
| `Cheats.Bypass.Fly` | Bay mà không có Pal | | | |
| `Cheats.Bypass.Distance` | Nhặt và mở từ xa | | | |
| `Cheats.Bypass.Craft` | Chế tạo thứ chưa mở khóa | | | |
| `Cheats.Bypass.Technology` | Kỹ Thuật không đủ điểm | | | |
| `Cheats.Bypass.Dupe` | Nhân bản vật phẩm | | | |
| `Cheats.Bypass.Containers` | Thùng chứa và túi đồ của người chơi khác | | | |
| `Cheats.Bypass.OthersPals` | Nhấc và di chuyển Pal của người chơi khác | | | |
| `Cheats.Bypass.Dismantle` | Tháo dỡ công trình của người chơi khác | | | |
| `Cheats.Bypass.Rename` | Đổi tên người chơi khác | | | |
| `Cheats.Bypass.Surgery` | Phẫu thuật Pal không cần bác sĩ | | | |
| `Cheats.Bypass.Rewards` | Phần thưởng game không có nghĩa vụ trao | | | |
| `Cheats.Bypass.Fishing` | Gian lận câu cá | | | |
| `Cheats.Bypass.FleaMarket` | Gian lận chợ trời | | | |
