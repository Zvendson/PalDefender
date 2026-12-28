# 첫걸음

PalDefender는 처음 시작할 때부터 서버를 보호합니다. 다음 단계는 10분쯤 걸리며, 마치면 직접 관리할 수 있게 됩니다.

## 1. 소유자 되기 {#1-become-the-owner}

서버에 소유자가 없는 동안에는 시작할 때마다 콘솔에 일회용 비밀번호가 표시됩니다:

```text
[AdminClient] This server has no owner yet. To become the owner, join it with the PalDefender Client, press Insert
[AdminClient] and enter this one-time password: XXXX-XXXX-XXXX-XXXX
```

비밀번호는 `PalDefender/AdminClientOwnerPassword.txt` 파일에도 있습니다.

1. 내 게임에 [PalDefender Client를 설치](../client/installation.md)하세요.
2. 서버에 접속해 `Insert`를 누르세요.
3. 비밀번호를 입력하세요. 이제 소유자가 되었으며, 다음부터는 접속하면 자동으로 로그인됩니다.

!!! warning "혼자만 알고 계세요"
    이 비밀번호를 가장 먼저 입력하는 사람이 소유자가 됩니다. 한 번 사용하면 더는 작동하지 않으며, 그때까지는 시작할 때마다 새로 만들어집니다.

창을 쓰고 싶지 않으신가요? 게임의 `/AdminPassword`로 로그인해 채팅에서 [명령어](commands.md)를 사용하세요. 먼저 `adminIPs`에 내 IP 주소를 추가해야 합니다. 다음 단계를 참고하세요.

## 2. 설정 살펴보기 {#2-look-at-the-settings}

창에서 *서버 설정*을 열거나 편집기로 `PalDefender/Config.json`을 여세요. 먼저 다음을 확인하세요:

| 설정 | 사유 |
| --- | --- |
| `language` | PalDefender가 플레이어에게 쓰는 언어 |
| `MOTD` | 플레이어가 접속할 때 읽는 글 |
| `shouldKickCheaters`, `shouldBanCheaters` | 부정행위자에 대한 처리 |
| `useWhitelist` | 목록에 있는 플레이어만 접속할 수 있는지 |
| `adminIPs`, `useAdminWhitelist` | 게임의 관리자 비밀번호가 작동하는 IP 주소 |
| `PalWebhooks` | 소식을 받아 볼 Discord 채널 |

창은 변경 내용을 바로 저장합니다. 파일을 바꾼 뒤에는 `/reloadcfg`를 입력하세요.

![창에서 본 서버 설정](../../assets/client/server-settings.png)

## 3. 운영진 초대하기 {#3-bring-in-your-staff}

*관리자* 페이지의 *누군가 초대하기*로 역할에 쓸 일회용 비밀번호를 만듭니다. Moderator와 Viewer 역할이 준비되어 있으며, 이를 바꾸거나 새 역할을 만들 수 있습니다. [역할](roles.md)을 참고하세요.

## 4. 월드 꾸미기 {#4-shape-your-world}

- [구역](zones-and-rules.md)으로 스폰 지점이나 시장을 보호하세요.
- [플레이어 규칙](zones-and-rules.md#player-rules)으로 무기, 건축물, 기술을 금지하세요.
- [이벤트](events.md)로 주말 보스를 계획하세요.
- [웹훅](logs-and-discord.md#discord)으로 일어나는 일을 Discord에 알리세요.

## 5. 되돌리는 방법 알아 두기 {#5-know-how-to-go-back}

- 관리자가 지급하거나 삭제한 것은 [되돌릴](../client/moderation.md#undo) 수 있습니다.
- 관리자가 파괴한 거점은 [복원](bases.md)할 수 있습니다.
- PalDefender는 월드 백업을 대신하지 않습니다. 게임이나 호스팅 업체의 백업을 계속 보관하세요.
