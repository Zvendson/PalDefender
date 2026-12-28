# 로그, 기록, Discord

## 로그 파일 {#logs}

PalDefender는 `PalDefender/Logs`에 로그를 씁니다. 무엇을 쓸지는 `log`로 시작하는 [설정](settings.md#logs)에서 정합니다. 소환한 팰이 받은 공격은 `Logs/SummonDamage`에 기록됩니다.

## 기록 {#history}

기록에는 플레이어가 한 일이 남습니다: 접속, 채팅, 명령어, 포획, 제작, 건축, 사망, 거래, 그리고 관리자가 한 일. 창의 *기록* 페이지에서 볼 수 있습니다. SQLite 데이터베이스인 `PalDefender/History.db`에 저장됩니다.

![한 플레이어의 기록](../../assets/client/history.png)

| 설정 | 하는 일 |
| --- | --- |
| `keepHistory` | 기록을 보관합니다. |
| `keepHistoryDays` | 보관할 일수입니다. `0`이면 영구 보관합니다. |
| `recordPositions` | 이동 경로와 히트맵을 위해 플레이어가 있던 위치도 보관합니다. |
| `keepPositionsDays` | 위치를 보관할 일수입니다. 플레이어 32명이 하루 종일 움직이면 하루에 약 6 MB를 차지합니다. |

비밀번호는 명령어를 기록하기 전에 잘라 냅니다.

## Discord {#discord}

PalDefender는 내 Discord의 채널에 글을 쓸 수 있습니다.

1. Discord에서 채널 설정을 열고 *Integrations*(연동), *Webhooks*(웹후크)로 들어가 새로 만드세요.
2. 웹훅의 주소를 복사하세요.
3. 그 주소를 `Config.json`의 `PalWebhooks`나 창의 *서버 설정 > Discord 웹훅*에 넣으세요.

```json
"PalWebhooks": {
    "webhookURL_Chat": "https://discord.com/api/webhooks/...",
    "webhookURL_AntiCheats": "https://discord.com/api/webhooks/..."
}
```

| 웹훅 | 필요한 것 |
| --- | --- |
| `webhookURL_Deaths` | `announcePlayerDeaths` 또는 `logPlayerDeaths` |
| `webhookURL_JoinLeave` | `announceConnections` |
| `webhookURL_Oilrig` | `announceOpenOilrigBoxes`, `announceHelicopterKills` |

[다른 웹훅](settings.md#webhooks)에는 더 필요한 것이 없습니다. 아무것도 오지 않나요? Discord가 메시지를 거부한 이유는 로그에 나옵니다.

!!! warning "주소를 비밀번호처럼 다루세요"
    주소를 가진 사람은 누구나 채널에 글을 쓸 수 있습니다. 창은 주소를 절대 보여 주지 않고, 설정되어 있는지만 알려 줍니다.

## 서버가 크래시되면 {#crashes}

PalDefender가 `PalDefender/Crashes`에 폴더를 만들고 `Report.txt`를 넣습니다. 무엇이 크래시되었는지, 버전, 불러온 모드, 로그의 마지막 줄이 들어 있습니다. 플레이어의 ID, IP 주소, 비밀번호는 제외합니다.

도움이 필요하면 [Discord](https://discord.gg/bdTxPbwSEW)나 [GitHub](https://github.com/Ultimeit/PalDefender/issues)로 `Report.txt`를 보내 주세요. `Dump.dmp`는 서버 메모리의 일부입니다. 믿을 수 있는 사람에게만 보내세요.
