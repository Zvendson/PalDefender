# アクション

ここにあるアドレスは、何かを実行するためのものです。`POST` を使い、フィールドを JSON で送ります。角かっこ付きのフィールドは省略できます。

- `Player` には、UserId、PlayerUId、またはオンラインのプレイヤーの名前を指定します。
- プレイヤーに対するアクションの多くは、`Player` の代わりに `Players` も使えます。最大 100 人のリストか、オンラインの全員を表す `"Online"` を指定します。応答の `Results` には、1 人につき 1 行の結果が入ります。
- `By` はオンラインのプレイヤーです。場所が必要なアクションは、そのプレイヤーのいる場所で実行されます。
- `"WhenTheyJoin": true` を付けると、オフラインのプレイヤーへのギフトとして配布できます。

## 配布と回収 {#give}

| アドレス | フィールド |
| --- | --- |
| `players/give-item` | `Player`, `Item`, `Amount` |
| `players/give-items` | `Player`, `Items`: `[{"Item": "Wood", "Count": 5}]` |
| `players/give-pal` | `Player`, `NewPal` |
| `players/give-egg` | `Player`、`Item`（タマゴ）、`NewPal` |
| `players/give-pal-templates` | `Player`、`PalTemplates`（ファイル名のリスト） |
| `players/give-kit` | `Player`, `Kit` |
| `players/give-exp`, `players/set-money` | `Player`, `Amount` |
| `players/set-relic` | `Player`, `Relic`, `Amount` |
| `players/change-status-points`, `players/change-technology-points`, `players/change-ancient-points` | `Player`、`Amount`（負の値で減らす） |
| `players/learn-technology`, `players/forget-technology` | `Player`, `Technology` |
| `players/delete-item` | `Player`、`Container`、`Slot`、`Item`、`Amount`（プロフィールの表示どおり） |
| `players/delete-items` | `Player`、`Slots`：同じ内容のリスト、最大 200 件 |
| `players/delete-pal` | `Player`、`Pal`（プロフィールにある ID） |
| `undo/apply` | `Undo`（その番号） |
| `gifts/cancel` | `Gift`（その番号） |

`NewPal` に必須なのは `Species` だけです。ほかに `Level`、`Rank`、`Gender`、`Souls`、`Talents`、`Lucky`、`Nickname` も指定できます。

## モデレーション {#moderation}

| アドレス | フィールド |
| --- | --- |
| `players/kick` | `Player`, `Reason` |
| `players/ban` | `Player`、`Reason`、`[Minutes]`（省略すると無期限） |
| `players/unban` | `Player`, `Reason` |
| `bans/add`, `bans/remove` | `UserId`、追加するときは `[Minutes]` も可 |
| `bans/add-ip`, `bans/remove-ip` | `Address`、追加するときは `[Minutes]` も可 |
| `bans/lift` | `UserId` または `Address`、`[Reason]` |
| `bans/save-reason`, `bans/delete-reason` | `Reason` |
| `players/warn`, `players/add-note` | `Player`, `Text` |
| `players/delete-note` | `Player`、`Note`（その番号） |
| `players/hurt` | `Player`, `Amount`, `[Percent]`, `[IgnoreShield]`, `[LeaveAlive]`, `[Cause]`, `[Attacker]` |
| `players/kill` | `Player`, `[KeepItems]`, `[Cause]`, `[Attacker]` |
| `reports/take`, `reports/reopen` | `Report`（その番号） |
| `reports/close` | `Report`, `[Text]` |
| `whitelist/add`, `whitelist/remove` | `Entry`：UserId、IP アドレス、またはパターン |
| `whitelist/switch` | `On` |

`Cause` は `Attack`、`Fall`、`Poison`、`Burn`、`Drown`、`Temperature` のいずれかです。

## メッセージ {#messages}

| アドレス | フィールド |
| --- | --- |
| `messages/broadcast` | `Text`：全員のチャットに表示する 1 行 |
| `messages/alert` | `Text`：全員に表示する大きなお知らせ |
| `messages/send` | `Player`、`Text`、`[AsNotice]` または `[AsAlert]` |
| `messages/send-as` | `UserIDs`, `Message`, `SendType` |
| `staff-chat/write` | `Text` |

`SendType` は `PlayerChat`、`PlayerGuildChat`、`PlayerGlobalChat`、`PlayerLogNormal`、`PlayerLogImportant`、`PlayerLogVeryImportant`、`PlayerAlert` のいずれかです。

![ゲーム内のアラート](../../assets/server/alert.webp)

## テレポート {#teleport}

| アドレス | フィールド |
| --- | --- |
| `players/teleport-to`, `players/bring` | `Player`, `By` |
| `map/teleport-to-base` | `Base`, `By` |
| `map/teleport-to-point` | `Where`：`[x, y]` または `[x, y, height]`、`By` |
| `map/go-back` | `By` |
| `players/watch`, `players/stop-watching` | `Player`（観戦のときだけ）、`By` |

## 出現 {#spawn}

| アドレス | フィールド |
| --- | --- |
| `creative/spawn-pal` | `NewPal`、`Amount`、`Spawn`、`By`（`Spawn` に `Where` があれば不要） |
| `creative/spawn-npc` | `Npc`、`Level`、`Amount`、`Spawn`、`By`（`Spawn` に `Where` があれば不要） |
| `creative/summon` | `Summon`（ファイル） |
| `creative/save-kit` | `Kit`: `{"Name", "Items", "Pals"}` |
| `creative/delete-kit` | `Kit` |
| `oilrigs/reset` | `Rig` (`Lv30`, `Lv55`, `Lv60`, `All`), `[Part]` (`Everything`, `Cannons`, `GasTanks`, `Enemies`, `Helicopter`), `[Object]` |
| `oilrigs/restore-launchers` | |

`Spawn` には `Where`、`Scale`、`Uncapturable`、`NoDrops`、`StandsStill`、`BossBattle`、`BossName` を指定できます。

## ギルドと拠点 {#guilds}

| アドレス | フィールド |
| --- | --- |
| `guilds/create` | `Player`（ギルドマスター）、`Name` |
| `guilds/rename` | `Guild`, `Name` |
| `guilds/set-rank` | `Player`, `Guild`, `Rank` (`Master`, `SubMaster`, `Member`, `Guest`) |
| `guilds/join`, `guilds/leave` | `Player`, `Guild` |
| `guilds/add-item` | `Guild`, `Container`, `Item`, `Amount`, `By` |
| `guilds/delete-item` | `Guild`, `Container`, `Slot`, `Item`, `Amount` |
| `map/destroy-base` | `Base` |
| `map/destroy-building` | `Building` |
| `bases/store` | `Base`、`[Distance]`（拠点の周囲、メートル単位、最大 500） |
| `bases/put-back` | `Stored`（その `Id`）、`[Force]` |
| `bases/place-copy` | `Stored`、`Guild`、`Where` または `By`、`[Turn]`（度）、`[WithItems]`、`[Force]` |
| `bases/delete-stored` | `Stored` |
| `bases/destroy-inactive` | `Bases`（ID を最大 200 件）、`Days` |
| `bases/stop-cleanup` | |

## サーバー {#server}

| アドレス | フィールド |
| --- | --- |
| `zones/save`, `rules/save` | [ゾーンまたはルール](../server/zones-and-rules.md)です。番号を付けないと、新しく作られます。 |
| `zones/delete`, `zones/switch` | `Zone`、切り替えるときは `On` |
| `rules/delete`, `rules/switch` | `Rule`、切り替えるときは `On` |
| `events/save` | `Name`、`Enabled`、`Schedule`、`MinPlayers`、`Steps`、既存のものを変更するときは `[Event]` |
| `events/delete`, `events/run` | `Event` |
| `events/switch` | `Event`, `On` |
| `settings/change` | `Changes`：`Key`、`Now`、`[Was]` のリスト |
| `server/reload-config` | |
| `admins/invite` | `Role`, `UserId`, `Lifetime` |
| `admins/cancel-invite` | `InviteId` |
| `admins/revoke` | `Key` |
| `roles/assign` | `UserId`, `Role`, `[Name]` |
| `roles/remove-account`, `roles/reset-password` | `UserId` |
| `roles/create` | `Role`, `Grants`, `[Denies]`, `[AsksPassword]` |
| `roles/change` | `Role`, `Grants`, `[NewName]`, `[Denies]`, `[AsksPassword]` |
| `roles/delete` | `Role` |
