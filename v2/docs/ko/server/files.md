# 모든 파일

PalDefender가 보관하는 것은 모두 `PalDefender` 폴더에 있습니다. Windows에서는 `Pal/Binaries/Win64`, Linux에서는 `Pal/Binaries/Linux` 안에 있습니다.

| 파일 또는 폴더 | 내용 |
| --- | --- |
| `Config.json` | [설정](settings.md) |
| `AdminClient.json` | [역할](roles.md), 관리자, 초대, 서버의 키. 절대 공유하지 마세요. |
| `AdminClientOwnerPassword.txt` | 첫 소유자를 위한 일회용 비밀번호(사용할 때까지) |
| `Banlist.json` | [차단 목록](moderation.md#bans) |
| `WhiteList.json` | [화이트리스트](moderation.md#whitelist) |
| `Moderation.json` | 저장된 사유, 메모, 경고 |
| `Reports.json`, `StaffChat.json`, `Gifts.json` | 신고, 운영진 채팅, 오프라인 플레이어를 위한 선물 |
| `Players.json` | 지금까지 접속한 모든 플레이어의 이름, IP 주소, 플레이 시간. `savePlayerIPs`를 끄면 IP 주소는 저장되지 않습니다. |
| `Zones.json`, `PlayerRules.json` | [구역과 플레이어 규칙](zones-and-rules.md) |
| `Events.json` | [이벤트](events.md) |
| `Kits.json` | [키트](../client/creative.md#kits) |
| `Undo.json` | 관리자가 최근에 지급하거나 삭제한 것 |
| `History.db` | [기록](logs-and-discord.md#history) |
| `StoredBases/` | [저장한 거점](bases.md) |
| `DeletedBases/` | 파괴된 거점마다 무엇이 있었는지 읽어 볼 수 있는 파일 |
| `Pals/Templates/` | [팰 템플릿](pal-templates.md) |
| `Pals/Summons/` | [소환](summons.md) |
| `Pals/ImportRules/` | [가져오기 규칙](import-rules.md) |
| `Pals/Deleted/` | 관리자가 삭제한 모든 팰의 사본 |
| `RESTAPI/` | [REST API](../api/index.md)의 설정과 토큰 |
| `Logs/` | [로그 파일](logs-and-discord.md#logs) |
| `Crashes/` | [크래시](logs-and-discord.md#crashes)마다 보고서 하나 |

## 직접 편집하기 {#editing}

- `Config.json`, `WhiteList.json`, `Banlist.json`을 바꾼 뒤에는 `/reloadcfg`를 입력하세요.
- `Zones.json`, `PlayerRules.json`, `Events.json`, `Moderation.json`은 자동으로 다시 읽습니다.
- 파일에 오류가 있으면 PalDefender는 로그에 알리고, 이전 내용을 유지하며, 파일을 덮어쓰지 않습니다.

## 백업 {#backups}

가끔 폴더 전체를 복사해 두세요. 서버가 꺼져 있을 때 하는 것이 가장 좋습니다. 이 폴더는 그 서버의 월드에 맞춰져 있습니다. 저장한 거점, 선물, 되돌리기는 다른 월드에서 작동하지 않습니다. [거점 복사본](bases.md#copy)만 예외입니다.
