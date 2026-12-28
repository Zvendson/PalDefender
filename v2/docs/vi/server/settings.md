# Cài đặt

Mọi cài đặt nằm trong `PalDefender/Config.json`. PalDefender tạo tệp này trong lần khởi động đầu tiên, và sau khi cập nhật sẽ thêm các cài đặt mới với giá trị mặc định. Nó không bao giờ thay đổi giá trị bạn đã đặt.

- **Trong game**: *Cài đặt máy chủ* trong cửa sổ. Thay đổi có hiệu lực ngay.
- **Trong tệp**: lưu tệp, rồi viết `/reloadcfg` trong khung chat hoặc qua RCON. Máy chủ có thể tiếp tục chạy.

![Các cài đặt trong cửa sổ](../../assets/client/server-settings.png)

!!! note "Các ký hiệu trong bảng"
    :material-key: Ban đầu chỉ chủ sở hữu được thay đổi. :material-restart: Cần khởi động lại máy chủ.

Nếu PalDefender không đọc được tệp, ví dụ vì thiếu một dấu phẩy, nó sẽ báo trong nhật ký, giữ các cài đặt trước đó và không động đến tệp. Hãy sửa tệp rồi viết `/reloadcfg`. JSON không có chú thích và không có dấu phẩy sau mục cuối cùng.

## Hình phạt và cảnh cáo {#punishments}

| Cài đặt | Mặc định | Nó làm gì |
| --- | --- | --- |
| `shouldWarnCheaters` | `true` | Cho người chơi biết trong khung trò chuyện rằng họ bị phát hiện gian lận. |
| `shouldWarnCheatersReason` | `false` | Cũng cho họ biết bị bắt vì điều gì. |
| `shouldKickCheaters` | `true` | Đuổi người chơi bị bắt gian lận. |
| `shouldBanCheaters` | `false` | Cấm người chơi bị bắt gian lận. |
| `shouldIPBanCheaters` | `false` | Cấm địa chỉ IP của người chơi bị bắt gian lận. Người khác dùng chung địa chỉ cũng bị cấm theo. |
| `allowPlayerReports` | `true` | Cho phép người chơi báo cáo người khác cho quản trị viên bằng /report trong khung trò chuyện. |
| `warningsUntilKick` | `0` | Từ số cảnh cáo này của quản trị viên trở đi, mỗi cảnh cáo mới cũng đuổi người chơi. 0 là không bao giờ. |
| `warningsUntilBan` | `0` | Từ số cảnh cáo này của quản trị viên trở đi, mỗi cảnh cáo mới cũng cấm người chơi. 0 là không bao giờ. |
| `warningBanMinutes` | `0` | Lệnh cấm vì quá nhiều cảnh cáo kéo dài bao nhiêu phút. 0 là vĩnh viễn. |

## Kiểm tra gian lận {#checks}

| Cài đặt | Mặc định | Nó làm gì |
| --- | --- | --- |
| `itemSpawnDetectionEnabled` | `true` | Bắt người chơi tạo vật phẩm từ hư không. |
| `itemDupeDetectionEnabled` | `true` | Chặn việc di chuyển hoặc mua số lượng vật phẩm âm, việc này sao chép vật phẩm. |
| `inventoryProtectionEnabled` | `true` | Ngăn người chơi lấy hoặc phá hủy vật phẩm của người khác. |
| `containerAccessDetectionEnabled` | `true` | Bắt người chơi thò tay vào thùng chứa không phải của mình. |
| `fleaMarketDetectionEnabled` | `true` | Bắt gian lận ở chợ trời. |
| `fishingDetectionEnabled` | `true` | Chặn lấy cá mà không câu và dùng mồi của người khác. |
| `palAccessDetectionEnabled` | `true` | Chặn lấy, di chuyển, thả hoặc bán Pal của người chơi khác. |
| `impersonationDetectionEnabled` | `true` | Chặn yêu cầu dưới tên người chơi khác và chỉ định Trưởng bang hội khi không phải là Trưởng bang hội. |
| `malformedRequestDetectionEnabled` | `true` | Chặn yêu cầu có giá trị có thể làm sập máy chủ. |
| `rewardDetectionEnabled` | `true` | Chặn nhận thưởng biểu cảm mà không NPC nào trao và đặt cá mà không trả phí. |
| `attackSkillDetectionEnabled` | `true` | Chặn trao cho Pal kỹ năng tấn công mà chúng chưa học, hoặc nhiều hơn số có thể mang. |
| `baseCampDupeDetectionEnabled` | `true` | Chặn xây ở sát mép căn cứ, việc này sao chép vật phẩm. |
| `flyDetectionEnabled` | `true` | Bắt người chơi bay mà không có Pal để cưỡi. |
| `interactionDistanceDetectionEnabled` | `true` | Bắt người chơi nhặt hoặc dùng đồ ở quá xa. |
| `lockedRecipeDetectionEnabled` | `true` | Chặn chế tạo thứ người chơi chưa mở khóa. |
| `workbenchRecipeDetectionEnabled` | `true` | Chặn công thức ở bàn chế tạo không có công thức đó. |
| `techPointDetectionEnabled` | `true` | Chặn mở khóa Kỹ thuật khi không đủ Điểm kỹ thuật. |
| `palSphereDetectionEnabled` | `true` | Bắt người chơi ném Quả Cầu Pal mà họ không có. |
| `illegalSphereDetectionEnabled` | `true` | Bắt người chơi dùng Quả Cầu Pal mà không ai có thể có được trong trò chơi. |
| `palStatsDetectionEnabled` | `true` | Bắt người chơi tăng chỉ số của Pal theo cách game không cho phép. |
| `punishIllegalPalStats` | `true` | Cũng phạt họ. Tắt thì chỉ ghi vào nhật ký. |
| `surgeryDetectionEnabled` | `true` | Chặn phẫu thuật Pal mà không nói chuyện với bác sĩ. |
| `punishSurgeryExploit` | `true` | Cũng phạt người chơi thử phẫu thuật mà không có bác sĩ. Tắt thì chỉ ghi vào nhật ký. |
| `debugFunctionDetectionEnabled` | `true` | Bắt người chơi dùng các chức năng dành cho nhà phát triển của game. |
| `forgedDamageDetectionEnabled` | `true` | Bắt sát thương và hạ gục mà người chơi chỉ tự khai. |
| `pvpDetectionEnabled` | `true` | Bắt sát thương lên người chơi khác và Pal của họ khi máy chủ không cho phép. |
| `liftDetectionEnabled` | `true` | Ngăn người chơi nhấc người chơi khác và Pal của họ. |
| `dismantleDetectionEnabled` | `true` | Ngăn người chơi tháo dỡ công trình của người khác. |
| `renameDetectionEnabled` | `true` | Ngăn người chơi đổi tên người chơi khác. |
| `doubleLoginDetectionEnabled` | `true` | Không cho một tài khoản đang ở trên máy chủ vào lần nữa. |

## Thể lực, sát thương và đạn {#stamina}

| Cài đặt | Mặc định | Nó làm gì |
| --- | --- | --- |
| `staminaCheatDetectionEnabled` | `true` | Bắt người chơi có thể lực không bao giờ giảm. |
| `staminaCheatDetectionThresholdSeconds` | `5` | Việc đó phải diễn ra bao nhiêu giây thì mới tính là gian lận. |
| `damageCheatDetectionEnabled` | `true` | Bắt người chơi gây sát thương nhiều hơn khả năng. |
| `damageCheatDetectionTolerancePercent` | `25` | Có thể cho qua mức vượt quá giới hạn bao nhiêu phần trăm. |
| `damageCheatDetectionWeaponBasePowerMultiplier` | `3` | Một đòn có thể mạnh gấp bao nhiêu lần sức mạnh của vũ khí. |
| `ammoCheatDetectionEnabled` | `true` | Bắt vũ khí có lượng đạn không thể có. |

## Nhặt từ xa {#picking-up}

| Cài đặt | Mặc định | Nó làm gì |
| --- | --- | --- |
| `antiVacuumEnabled` | `true` | Ngăn người chơi nhặt đồ từ xa. |
| `antiVacuumMaxPickupDistance` | `800` | Đồ ở xa bao nhiêu vẫn nhặt được. 100 là một mét. |
| `antiVacuumBlockAutoPickup` | `true` | Kiểm tra vật phẩm trên mặt đất. |
| `antiVacuumBlockRelicObtain` | `true` | Kiểm tra Tượng Lifmunk trong thế giới. |
| `antiVacuumBlockNoteObtain` | `true` | Kiểm tra ghi chép trong thế giới. |
| `antiVacuumBlockEggPickup` | `true` | Chặn tự động nhặt trứng. |
| `antiVacuumShowBlockMessage` | `true` | Cho người chơi biết họ ở quá xa. |
| `antiVacuumBlockMessage` | một đoạn chữ | Họ đọc gì khi ở quá xa. |

## Ai được vào {#joining}

| Cài đặt | Mặc định | Nó làm gì |
| --- | --- | --- |
| `useWhitelist` :material-key: | `false` | Chỉ cho người chơi trong danh sách trắng vào. |
| `whitelistMessage` | một đoạn chữ | Người chơi không có trong danh sách trắng đọc gì. |
| `bannedNames` :material-key: | `anquan666`, `Goldberg` | Không cho người chơi có tên chứa một trong các chữ này vào. Phân biệt chữ hoa. |
| `uniquePlayerNames` | `true` | Không để hai người chơi có cùng tên, không phân biệt chữ hoa chữ thường. Ai tham gia bằng tên đã có người dùng sẽ có thêm số phía sau. |
| `reservedNames` | [một danh sách](moderation.md#names) | Các tên mà người chơi không được phép sử dụng, bất kể chữ hoa hay chữ thường; * đại diện cho bất kỳ ký tự nào. Ai tham gia với một tên như vậy sẽ được gọi là Player kèm theo một số. Không ai được dùng tên riêng của PalDefender, ngay cả khi tên đó không có trong danh sách này. |

## Trò chuyện và nội dung chữ {#texts}

| Cài đặt | Mặc định | Nó làm gì |
| --- | --- | --- |
| `language` | `en` | Ngôn ngữ PalDefender dùng trong khung trò chuyện và với người chơi. Tệp nhật ký vẫn bằng tiếng Anh. |
| `chatSenderName` | `PalDefender` | Tên mà PalDefender dùng để viết trong khung trò chuyện. Game hiển thị SYSTEM màu xanh lam và mọi tên khác màu trắng; tin nhắn dài sẽ được chia thành nhiều phần dưới một tên khác. |
| `MOTD` | ba dòng | Người chơi đọc gì trong khung trò chuyện khi vào, từng dòng. {PlayerName} và {ServerName} được điền vào. |
| `bannedChatWords` | `mmoexp`, `mm0exp` | Chặn các tin nhắn trò chuyện chứa một trong những từ này. Quản trị viên trong game có thể viết các từ đó. |
| `allowWhispers` | `true` | Cho người chơi nhắn riêng cho nhau bằng /w và trả lời bằng /r. Admin có thể đọc trong lịch sử. |
| `hideChatFromOthers` | `true` | Chỉ gửi trò chuyện bang hội, trò chuyện cho người chơi ở gần và tin nhắn riêng cho những người chơi được phép đọc. Nếu tắt, trò chơi của mọi người chơi đều nhận tất cả và chỉ ẩn chúng đi. |
| `chatBypassWait` | `true` | Cho phép người chơi gửi tin nhắn nhanh tùy thích. Tắt sẽ giữ khoảng dừng mà game tạo ra. |
| `chatMessageMaxLen` | `128` | Một dòng trò chuyện có thể dài bao nhiêu. PalDefender tự cắt các dòng dài hơn thành nhiều dòng và không nhận các lệnh dài hơn. |

## Thông báo trong khung trò chuyện {#announcements}

| Cài đặt | Mặc định | Nó làm gì |
| --- | --- | --- |
| `announceConnections` | `false` | Thông báo trong khung trò chuyện ai vào và ai rời đi. |
| `announceAdminConnections` | `false` | Cũng thông báo về quản trị viên. |
| `announcePunishments` | `false` | Thông báo trong khung trò chuyện ai bị đuổi hoặc bị cấm vì gian lận. |
| `announcePlayerDeaths` | `false` | Thông báo trong khung trò chuyện ai đã chết, và chết thế nào. |
| `announceOpenOilrigBoxes` | `false` | Thông báo trong khung trò chuyện ai mở rương cuối của giàn khoan. |
| `announceHelicopterKills` | `false` | Thông báo trong khung trò chuyện ai bắn hạ trực thăng của giàn khoan. |
| `announcePlayerSummons` | `false` | Thông báo trong khung trò chuyện người chơi triệu hồi trùm đột kích nào. |
| `announceAdminSummons` | `false` | Thông báo trong khung trò chuyện quản trị viên triệu hồi Pal nào và ở đâu. |
| `announceAdminSummonsKill` | `true` | Thông báo trong khung trò chuyện ai giết Pal do quản trị viên triệu hồi. |

## Luật chơi {#rules}

| Cài đặt | Mặc định | Nó làm gì |
| --- | --- | --- |
| `blockEmergencyRespawn` | `true` | Tắt hồi sinh khẩn cấp trong menu của game. |
| `palStatsMaxRank` | `-1` | Người chơi được tăng chỉ số của Pal đến mức nào. 0 là không được, -1 là tối đa game cho phép. |
| `bannedBaseWorkers` | `KingWhale`, `BOSS_KingWhale`, `BOSS_KingWhale_otomo` | ID của các Pals không thể làm việc tại Căn cứ. Các biến thể, chẳng hạn như Pal Alpha, cần có mục riêng. |
| `oilrigChestLockSeconds` | `300` | Trong bao nhiêu giây chỉ bang đã bắn hạ trực thăng mới được mở rương cuối của giàn khoan lớn. 0 là không khóa. |
| `droppedPalPickupRange` | `99999` | Pal bị thả ở xa bao nhiêu vẫn nhặt được. 100 là một mét. |
| `treeHitPauseSeconds` | `0.1` | Phải cách nhau bao nhiêu giây giữa hai lần đánh cây. |
| `pvpMaxToBuildingDamage` | `100` | Sát thương tối đa một đòn gây lên công trình của người khác. 0 là không gây. |

## Lịch sử người chơi {#history}

| Cài đặt | Mặc định | Nó làm gì |
| --- | --- | --- |
| `keepHistory` :material-key: :material-restart: | `true` | Lưu lại những gì người chơi và quản trị viên làm. |
| `keepHistoryDays` :material-key: :material-restart: | `90` | Giữ lại bao nhiêu ngày; cũ hơn thì bị xóa. 0 là vĩnh viễn. |
| `recordPositions` :material-key: | `true` | Lưu vị trí của người chơi, dùng cho đường đi và bản đồ nhiệt trên bản đồ. Cần bật lịch sử. |
| `keepPositionsDays` :material-key: :material-restart: | `7` | Giữ lại vị trí của người chơi bao nhiêu ngày, nhưng không lâu hơn phần lịch sử còn lại. 32 người chơi không bao giờ nghỉ tốn 6 MB mỗi ngày. |
| `shareChatHistory` | `true` | Cho mọi người chơi dùng PalDefender Client đọc trò chuyện chung, không chỉ quản trị viên. |
| `shareChatSinceFirstJoin` | `true` | Họ chỉ đọc được những gì viết từ khi họ vào lần đầu. |

## Tệp nhật ký {#logs}

| Cài đặt | Mặc định | Nó làm gì |
| --- | --- | --- |
| `logChat` | `true` | Ghi trò chuyện vào nhật ký. |
| `logPlayerLogins` | `true` | Ghi vào nhật ký ai vào và ai rời đi. |
| `logPlayerDeaths` | `true` | Ghi vào nhật ký ai đã chết, và chết thế nào. |
| `logPlayerBuildings` | `true` | Ghi vào nhật ký những gì người chơi xây và tháo dỡ. |
| `logPlayerSummons` | `true` | Ghi vào nhật ký người chơi triệu hồi trùm đột kích nào. |
| `logPlayerCaptures` | `true` | Ghi vào nhật ký người chơi bắt Pal nào. |
| `logCraftings` | `true` | Ghi vào nhật ký những gì người chơi chế tạo. |
| `logTechUnlocks` | `true` | Ghi vào nhật ký những Kỹ Thuật người chơi mở khóa. |
| `logFleaMarket` | `true` | Ghi vào nhật ký những gì được mua bán ở chợ trời. |
| `logOpenOilrigBoxes` | `true` | Ghi vào nhật ký ai mở rương của giàn khoan. |
| `logHelicopterKills` | `true` | Ghi vào nhật ký ai bắn hạ trực thăng của giàn khoan. |
| `logPlayerDamage` | `false` | Ghi sát thương người chơi gây ra vào nhật ký. Rất nhiều. |
| `logSummonDamage` | `true` | Ghi mọi đòn đánh trúng Pal được tạo ra và mọi đòn đánh do Pal đó gây ra vào tệp riêng. |
| `logAllDamage` | `false` | Ghi mọi đòn đánh vào bất kỳ ai vào tệp riêng. Máy chủ đông người thì rất nhiều. |
| `logPlayerIP` | `true` | Ghi địa chỉ IP của người chơi cạnh tên họ. |
| `logPlayerUID` | `false` | Ghi PlayerUId của người chơi cạnh tên họ. |
| `savePlayerIPs` | `true` | Lưu địa chỉ IP của người chơi trong Players.json. |
| `logRCON` | `false` | Ghi các lệnh đến qua RCON vào nhật ký. |
| `logNetworking` | `false` | Ghi những gì game của người chơi yêu cầu máy chủ vào tệp riêng. Rất nhiều. |
| `logNetworkingToConsole` | `true` | Cũng hiển thị trong bảng điều khiển của máy chủ. |

## Webhook Discord {#webhooks}

| Cài đặt | Mặc định | Nó làm gì |
| --- | --- | --- |
| `PalWebhooks.webhookURL_Chat` :material-key: | trống | Nơi PalDefender đăng trò chuyện. |
| `PalWebhooks.webhookURL_GuildChat` :material-key: | trống | Nơi PalDefender đăng trò chuyện của các bang hội. |
| `PalWebhooks.webhookURL_Commands` :material-key: | trống | Nơi PalDefender đăng các lệnh được dùng. |
| `PalWebhooks.webhookURL_Deaths` :material-key: | trống | Nơi PalDefender đăng ai đã chết. |
| `PalWebhooks.webhookURL_JoinLeave` :material-key: | trống | Nơi PalDefender đăng ai vào và ai rời đi. |
| `PalWebhooks.webhookURL_Summons` :material-key: | trống | Nơi PalDefender đăng những gì được triệu hồi. |
| `PalWebhooks.webhookURL_Oilrig` :material-key: | trống | Nơi PalDefender đăng những gì xảy ra ở giàn khoan. |
| `PalWebhooks.webhookURL_AntiCheats` :material-key: | trống | Nơi PalDefender đăng ai bị bắt gian lận. |

## Lệnh quản trị {#commands}

| Cài đặt | Mặc định | Nó làm gì |
| --- | --- | --- |
| `useAdminWhitelist` :material-key: | `true` | Chỉ nhận lệnh quản trị trong khung trò chuyện từ địa chỉ IP quản trị. |
| `adminIPs` :material-key: | `127.0.0.1` | Địa chỉ IP của quản trị viên. |
| `adminAutoLogin` :material-key: | `false` | Ai vào từ địa chỉ IP quản trị sẽ thành quản trị viên của game, không cần mật khẩu. |
| `allowGodmodeOnehit` :material-key: | `false` | Quản trị viên ở chế độ bất tử giết chỉ bằng một đòn. |
| `preventAdminPasswordInChat` :material-key: | `true` | Chặn tin nhắn trò chuyện có mật khẩu quản trị của máy chủ. |

## Máy chủ và RCON {#server}

| Cài đặt | Mặc định | Nó làm gì |
| --- | --- | --- |
| `exitServerOnStartupFailure` :material-restart: | `true` | Dừng máy chủ khi PalDefender không khởi động được, để máy chủ không bao giờ chạy mà không được bảo vệ. |
| `RCONTimeout` | `31` | Sau bao nhiêu giây không có lệnh thì đóng kết nối RCON. |
| `RCONbase64` | `false` | Coi mọi thứ gửi qua RCON là Base64 nếu đọc được như vậy. PalDefender tự nhận ra Base64 cả khi không bật mục này, nên hầu như không bao giờ cần. |

## Thông điệp trong ngày {#motd}

`MOTD` là một danh sách các dòng. PalDefender điền vào những từ sau:

`{ServerName}`, `{PlayerName}`, `{Difficulty}`, `{DeathPenalty}`, `{IsPvP}`, `{IsHardcore}`, `{FriendlyFire}`, `{ExpRate}`, `{PalCaptureRate}`, `{PalSpawnNumRate}`, `{EnemyDropItemRate}`, `{PalEggDefaultHatchingTime}`, `{DayTimeSpeedRate}`, `{NightTimeSpeedRate}`, `{PalStomachDecreaceRate}`, `{PalStaminaDecreaceRate}`, `{SupplyDropSpan}`, `{BaseCampMaxNumInGuild}`, `{MaxBuildingLimitNum}`, `{AllowGlobalPalboxExport}`, `{AllowGlobalPalboxImport}`

```json
"MOTD": [
    "Welcome {PlayerName} to {ServerName}!",
    "Experience: x{ExpRate}. Have fun!"
]
```

## Ngôn ngữ {#languages}

`language` nhận một trong các giá trị: `de`, `en`, `es`, `es-MX`, `fr`, `id`, `it`, `ja`, `ko`, `pl`, `pt-BR`, `ru`, `th`, `tr`, `vi`, `zh-Hans`, `zh-Hant`.

Nó áp dụng cho tin nhắn chat, câu trả lời cho lệnh, lý do đuổi và cấm, và REST API. Tệp nhật ký và bảng điều khiển vẫn dùng tiếng Anh, tên vật phẩm và Pal cũng vậy. PalDefender dịch các đoạn chữ mặc định của mình, chẳng hạn `MOTD`, chừng nào bạn chưa thay đổi chúng.
