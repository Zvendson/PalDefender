# 플레이어와 제재 관리

차단, 경고, 신고, 화이트리스트, 이름, 채팅을 다룹니다. 모두 [창](../client/moderation.md), [명령어](commands.md), [REST API](../api/index.md)로 할 수 있습니다.

## 차단 목록 {#bans}

![차단된 사람과 차단이 끝나는 때](../../assets/client/bans.png)

- 차단은 영구이거나 정한 시간이 지나면 끝납니다: `/tempban <player> 7d Griefing`
- 플레이어는 접속하려고 할 때 사유와 종료 시점을 읽게 됩니다.
- IP 차단은 가족처럼 같은 주소를 쓰는 다른 사람도 모두 막습니다. 되도록 계정을 차단하세요.
- 차단은 `PalDefender/Banlist.json`에 있습니다. 기간이 끝난 차단은 비활성 상태로 남습니다.

## 경고와 메모 {#warnings}

경고는 플레이어에게 바로, 또는 다음에 접속할 때 표시됩니다. 메모는 관리자만 봅니다. 둘 다 플레이어의 프로필에 남습니다.

경고가 일정 횟수 쌓이면 서버가 스스로 조치할 수 있습니다:

```json
"warningsUntilKick": 2,
"warningsUntilBan": 3,
"warningBanMinutes": 1440
```

이 예시에서는 두 번째 경고에 추방하고, 세 번째 경고에 하루 동안 차단합니다. `0`이면 꺼집니다. 취소한 경고는 더 이상 세지 않습니다.

## 신고 {#reports}

모든 플레이어가 채팅에 `/report <player> <reason>`을 입력할 수 있습니다. 1분에 한 번, 처리 중인 신고는 한 사람당 세 건까지입니다. 관리자는 *제재 관리*에서 신고를 보고 알림도 받습니다. `allowPlayerReports`로 끌 수 있습니다.

![플레이어의 신고](../../assets/client/moderation.png)

## 화이트리스트 {#whitelist}

`useWhitelist`를 켜면 목록에 있는 플레이어만 접속할 수 있습니다. 항목은 UserId, IP 주소 또는 `192.0.2.*` 같은 범위입니다. `whitelistMessage`는 그 밖의 사람이 읽는 글입니다. Discord 주소를 넣어 두세요.

![화이트리스트](../../assets/client/whitelist.png)

!!! tip "자신을 막지 않도록 주의하세요"
    켜기 전에 자신을 먼저 목록에 추가하세요.

## 이름 {#names}

| 설정 | 하는 일 |
| --- | --- |
| `bannedNames` | 이름에 이런 글자가 들어 있는 플레이어는 접속할 수 없습니다. |
| `reservedNames` | `Admin`이나 `Moderator`처럼 아무도 쓸 수 없는 이름입니다. `Adm1n`처럼 비슷해 보이는 이름도 포함됩니다. `*`는 어떤 글자든 뜻합니다. 역할이 있는 관리자는 쓸 수 있습니다. |
| `uniquePlayerNames` | 두 플레이어가 같은 이름을 쓰지 못합니다. 두 번째 플레이어의 이름에는 숫자가 붙습니다. |

예약된 이름 때문에 접속이 막히는 사람은 없습니다. 대신 `Player`에 숫자를 붙인 이름을 받습니다. `PalDefender`와 `SYSTEM`은 항상 예약되어 있습니다.

## 채팅 {#chat}

- **개인 메시지**: `/w <player> <message>`와 `/r <message>`. 관리자는 기록에서 읽을 수 있습니다. `allowWhispers`로 끌 수 있습니다.
- **채팅을 받는 사람**: Palworld는 모든 채팅을 모든 게임에 보내고 화면에서만 숨깁니다. `hideChatFromOthers`를 켜면 길드 채팅, 근처 채팅, 개인 메시지는 받을 사람에게만 전송됩니다.
- **단어**: `bannedChatWords` 중 하나가 들어 있는 메시지는 전송되지 않습니다.
- **PalDefender의 이름**: `chatSenderName`은 PalDefender가 글을 쓸 때 쓰는 이름입니다.
- **창의 채팅**: `shareChatHistory`를 켜면 클라이언트가 있는 모든 플레이어가 지난 전체 채팅을 읽을 수 있습니다.

## 이유 없이 추방되었나요? {#false}

랙이나 다른 모드도 부정행위처럼 보일 수 있습니다. 정정당당하게 플레이하는데도 계속 적발된다면:

1. *의심스러운 플레이어*나 로그에서 어떤 검사였는지 확인하세요.
2. [설정](settings.md#checks)에서 해당 스위치를 찾아 끄거나 제한을 느슨하게 하세요.
3. 로그의 해당 줄과 함께 [Discord](https://discord.gg/bdTxPbwSEW)에서 알려 주세요.
