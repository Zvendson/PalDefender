# バージョン 1 からの移行

バージョン 1 のアドレスはなくなりました。プレイヤーの ID など、以前はアドレスに入れていたものは、リクエストのフィールドになりました。

| バージョン 1 | バージョン 2 |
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

## 変更すること {#change}

1. **アドレス**：上の表に従って変えます。
2. **プレイヤー**：`Player` をフィールドとして送ります。
3. **配布するもの**：`ItemID` の代わりに `Item`、`PalID` の代わりに `Species` を使います。[アクション](actions.md)をご覧ください。
4. **トークンの権限**：ほとんどのアドレスで新しくなりました。[権限](index.md#permissions)をご覧ください。

これまでは、アイテムを渡すときに次のように書いていました：

```text
POST /v1/pdapi/give/items/steam_76561190000000000
{ "Items": [ { "ItemID": "Wood", "Count": 5 } ] }
```

これからは次のように書きます：

```text
POST /v1/pdapi/players/give-items
{ "Player": "steam_76561190000000000", "Items": [ { "Item": "Wood", "Count": 5 } ] }
```

!!! warning "REST.* を持つトークンを確認してください"
    ロール、設定、保存した拠点などの新しいアドレスも、すべて使えてしまいます。
