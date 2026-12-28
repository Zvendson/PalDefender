# 버전 1에서 옮겨 오기

버전 1의 주소는 없어졌습니다. 플레이어 ID처럼 주소에 들어 있던 값은 이제 요청의 필드입니다.

| 버전 1 | 버전 2 |
| --- | --- |
| `players` | `players/list` |
| `player/<id>` | `players/profile` |
| `pals/<id>` | `players/pals` |
| `items/<id>` | `players/inventory` |
| `techs/<id>` | `players/technologies` |
| `progression/<id>` | `players/progression` |
| `version` | `server/version` |
| `guilds` | `guilds/list` |
| `guild/<id>` | `guilds/details` |
| `banlist` | `bans/list` |
| `give/items/<id>` | `players/give-items` |
| `give/pals/<id>` | `players/give-pal` |
| `give/paltemplate/<id>` | `players/give-pal-templates` |
| `give/paleggs/<id>` | `players/give-egg` |
| `give/progression/<id>` | `players/give-exp` |
| `summon/pal` | `creative/spawn-pal` |
| `summon/npc` | `creative/spawn-npc` |
| `learntech/<id>` | `players/learn-technology` |
| `forgettech/<id>` | `players/forget-technology` |
| `deletebase/<id>` | `map/destroy-base` |
| `ban/<id>` | `bans/add` |
| `unban/<id>` | `bans/remove` |
| `banip/<id>` | `bans/add-ip` |
| `unbanip/<id>` | `bans/remove-ip` |
| `kick/<id>` | `players/kick` |
| `SendPlayerMessage` | `messages/send-as` |
| `Broadcast` | `messages/broadcast` |
| `Alert` | `messages/alert` |
| `ReloadConfig` | `server/reload-config` |

## 바꿔야 할 것 {#change}

1. **주소**: 위의 표를 따르세요.
2. **플레이어**: `Player`를 필드로 보내세요.
3. **지급하는 것**: `ItemID` 대신 `Item`을, `PalID` 대신 `Species`를 쓰세요. [작업](actions.md)을 참고하세요.
4. **토큰의 권한**: 대부분의 주소에 새 권한이 필요합니다. [권한](index.md#permissions)을 참고하세요.

이전에는 아이템을 이렇게 지급했습니다:

```text
POST /v1/pdapi/give/items/steam_76561190000000000
{ "Items": [ { "ItemID": "Wood", "Count": 5 } ] }
```

이제는 이렇게 합니다:

```text
POST /v1/pdapi/players/give-items
{ "Player": "steam_76561190000000000", "Items": [ { "Item": "Wood", "Count": 5 } ] }
```

!!! warning "REST.*가 있는 토큰을 확인하세요"
    역할, 설정, 저장한 거점 등 새 주소도 모두 사용할 수 있게 됩니다.
