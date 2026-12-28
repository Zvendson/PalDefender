# REST API

REST API를 쓰면 직접 만든 프로그램으로 창에서 하는 모든 일을 할 수 있습니다. 접속자를 보여 주는 웹사이트, 차단하는 Discord 봇, 아이템을 지급하는 상점도 만들 수 있습니다.

## 켜기 {#start}

1. `PalDefender/RESTAPI/RESTConfig.json`을 열고 `"Enabled"`를 `true`로 바꾸세요.
2. 토큰을 만드세요. 방법은 아래에 있습니다.
3. 서버를 다시 시작하세요. 로그에 `Running PalDefender RESTAPI on port 17993`이 나옵니다.

| 필드 | 기본값 | 하는 일 |
| --- | --- | --- |
| `Enabled` | `false` | API를 켭니다. |
| `Address` | `0.0.0.0` | 어디에서 접속할 수 있는지 정합니다. `127.0.0.1`은 그 컴퓨터 자신만 뜻합니다. |
| `Port` | `17993` | 포트 |
| `LogConsole` | `false` | 콘솔에 요청을 표시합니다. |
| `DefaultPermissions` | 없음 | 토큰 없는 요청에 허용할 작업입니다. 비워 두는 것이 가장 좋습니다. |
| `Cors` | 모두 | 브라우저에서 API를 사용할 수 있는 웹사이트 |

!!! danger "포트를 인터넷에 열지 마세요"
    API는 암호화되지 않습니다. 프로그램이 같은 컴퓨터에서 실행된다면 `Address`를 `127.0.0.1`로 설정하세요. 외부에서 써야 한다면 Caddy나 nginx 같은 HTTPS 리버스 프록시를 앞에 두세요.

## 토큰 {#tokens}

`PalDefender/RESTAPI/Tokens`에 있는 파일은 `TokenExample.json`을 빼고 모두 토큰입니다. 이 예시 파일을 복사해 다른 이름을 붙인 뒤 내용을 바꾸세요:

```json
{
    "Name": "Website",
    "Token": "a long random text that nobody can guess",
    "Permissions": ["REST.Players.List", "REST.Server.Status"]
}
```

프로그램마다 토큰을 하나씩 만드세요. 토큰 이름이 기록에 남으므로 어떤 프로그램이 무엇을 했는지 알 수 있습니다. `/reloadcfg`를 쓰면 토큰을 다시 읽습니다.

## 권한 {#permissions}

주소에 필요한 권한은 `REST.` 뒤에 주소의 두 부분을 붙인 것입니다. `players/give-item`에는 `REST.Players.GiveItem`이, `guilds/set-rank`에는 `REST.Guilds.SetRank`가 필요합니다. `REST.Players.*`는 그룹 전체를, `REST.*`는 모든 것을 허용합니다.

다음은 이름이 다릅니다:

| 주소 | 권한 |
| --- | --- |
| `players/inventory` | `REST.Items.Read` |
| `players/pals` | `REST.Pals.Read` |
| `players/technologies` | `REST.Techs.Read` |
| `players/progression` | `REST.Progression.Read` |
| `players/learn-technology`, `players/forget-technology` | `REST.Techs.Learn`, `REST.Techs.Forget` |
| `players/give-pal-templates` | `REST.PalTemplates.Give` |
| `guilds/details` | `REST.Guild.Read` |
| `bans/list` | `REST.Banlist.Read` |
| `bans/add`, `bans/remove` | `REST.Punishments.Ban`, `REST.Punishments.Unban` |
| `bans/add-ip`, `bans/remove-ip` | `REST.Punishments.BanIP`, `REST.Punishments.UnbanIP` |
| `messages/send-as` | `REST.Messages.Send.` 뒤에 종류를 붙입니다. 예: `REST.Messages.Send.Alert` |
| `server/version` | `REST.Version.Read` |
| `server/reload-config` | `REST.Reload.Config` |

소유자만 바꿀 수 있는 설정에는 토큰에 `REST.OwnerSettings`도 필요합니다. 이벤트에는 각 단계의 권한이 필요합니다.

## 요청 {#request}

모든 주소는 `/v1/pdapi/` 아래에 있습니다. 요청마다 토큰을 함께 보내세요:

```sh
curl -H "Authorization: Bearer YOUR_TOKEN" \
     "http://127.0.0.1:17993/v1/pdapi/server/status"
```

- **읽기**는 `GET`을 쓰고 필드를 주소에 넣습니다: `?Player=steam_76561190000000000&Part=Items`. [읽기 주소 전체](reading.md)
- **실행**은 `POST`를 쓰고 필드를 JSON으로 보냅니다. [작업 주소 전체](actions.md)

## 응답 {#answer}

성공했을 때:

```json
{ "Success": true, "Action": "Broadcast", "Done": "Wrote to everyone: Hello." }
```

실패했을 때:

```json
{ "Error": { "Code": "REQUEST_FAILED", "Message": "There is no player nobody, or more than one: use their UserId or PlayerUId." } }
```

프로그램에서는 `Code`를 확인하세요. `Message`는 사람이 읽는 글이며 서버 언어로 표시됩니다.

| 상태 | 의미 |
| --- | --- |
| `400` | 요청에 잘못된 부분이 있거나 실행할 수 없었습니다. 이유는 `Message`에 나옵니다. |
| `401` | 알 수 없는 토큰입니다. |
| `403` | 토큰에 권한이 없습니다. 어떤 권한인지는 `Message`에 나옵니다. |
| `404` | 그런 주소가 없습니다. |

`SERVER_STARTING`은 월드가 아직 준비되지 않았다는 뜻입니다. `REQUEST_TIMEOUT`은 요청이 취소되었는지, 아니면 아직 실행될 수 있는지 알려 줍니다.
