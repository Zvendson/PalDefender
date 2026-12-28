# 読み取り

ここにあるアドレスは読み取り専用です。`GET` を使い、フィールドをアドレスに入れます：`players/profile?Player=steam_76561190000000000&Part=Items`

`Player` には、UserId、PlayerUId、またはオンラインのプレイヤーの名前を指定します。

## プレイヤー {#players}

| アドレス | フィールド | 応答の内容 |
| --- | --- | --- |
| `players/list` | | これまでに参加したすべてのプレイヤー |
| `players/find` | `Text`, `Key`, `Limit` | 履歴に出てくるプレイヤー |
| `players/profile` | `Player`, `Part`, `Offset`, `Limit` | プロフィール（オフラインでも可）。`Part` は `Overview`、`Items`、`Pals`、`Bases`、`Statistics` のいずれかです。 |
| `players/inventory` | `Player` | オンラインのプレイヤーのアイテム |
| `players/pals` | `Player` | そのプレイヤーのパル |
| `players/technologies` | `Player` | そのプレイヤーのテクノロジー |
| `players/progression` | `Player` | レベル、ポイント、パルの像 |
| `players/notes` | `Player` | メモと警告 |
| `bans/overview`, `bans/list` | | BAN と保存した理由、または BAN だけ |
| `gifts/list` | | 受け取り待ちのギフト |
| `reports/list` | | 通報 |

## ワールド {#world}

| アドレス | フィールド | 応答の内容 |
| --- | --- | --- |
| `map/overview` | `Offline` | プレイヤーと拠点、その位置 |
| `map/buildings` | `Base`、または `Near`（`x,y`）と `Radius` | 建築物 |
| `map/trail` | `Player`, `Since`, `Until`, `Limit` | プレイヤーの移動経路 |
| `map/heat` | `Player`, `Kinds`, `Since`, `Until`, `Limit` | プレイヤーがいた場所、または何かが起きた場所 |
| `zones/list`, `rules/list` | | ゾーンとプレイヤールール |
| `oilrigs/list` | | オイルリグで破壊されたもの |
| `guilds/list` | | ギルドとそのメンバー、拠点 |
| `guilds/details` | `Guild` | 1 つのギルドのすべての情報 |
| `guilds/storage` | `Guild`, `Container` | ギルドのコンテナの一覧、または 1 つの中身。`GuildChest` はギルドチェストです。 |
| `items/owners` | `Item` | アイテムを持っているオンラインのプレイヤーとコンテナ |
| `items/offline-owners` | `Item` | 同じ内容をオフラインのプレイヤーについて |
| `bases/inactive` | `Days` | 指定した期間、誰も使っていない拠点 |
| `bases/cleanup` | | 非アクティブな拠点の削除の進み具合 |
| `bases/stored` | | 保存した拠点 |

## 履歴とチャット {#history}

| アドレス | フィールド | 応答の内容 |
| --- | --- | --- |
| `history/events` | `Player`, `Text`, `Kinds`, `Since`, `Until`, `Before`, `Limit` | 起きたこと（新しい順） |
| `history/suspects` | | チートを検出されたプレイヤー |
| `messages/chat` | `Before`, `Limit` | グローバルチャット |
| `staff-chat/read` | | スタッフチャット |
| `undo/list` | | 元に戻せること |

`Kinds` には、次の中から 1 つ以上をコンマで区切って指定します：`Joined`、`Left`、`Chat`、`Command`、`Capture`、`Craft`、`Build`、`Dismantle`、`TechUnlock`、`Death`、`MarketListed`、`MarketBought`、`MarketCancelled`、`LevelUp`、`Summon`、`OilrigBox`、`HelicopterKill`、`AdminAction`。

時刻は 1970 年からの秒数です。

## サーバー {#server}

| アドレス | フィールド | 応答の内容 |
| --- | --- | --- |
| `server/status` | | プレイヤー、フレームレート、日付と時刻、稼働時間、バージョン |
| `server/version` | | PalDefender のバージョン |
| `server/catalog` | | すべてのアイテム、パル、NPC、パルの像の ID と名前 |
| `creative/list` | | キットと召喚 |
| `events/list` | | イベントと、それぞれの次回の実行時刻 |
| `admins/list` | | 管理者、ロール、未使用の招待 |
| `settings/list` | | 設定。ウェブフックは、設定済みかどうかだけが分かります。 |
| `whitelist/list` | | ホワイトリスト |
