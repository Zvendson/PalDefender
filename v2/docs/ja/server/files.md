# すべてのファイル

PalDefender が保存するものは、すべて `PalDefender` フォルダーにあります。場所は Windows では `Pal/Binaries/Win64`、Linux では `Pal/Binaries/Linux` です。

| ファイルまたはフォルダー | 内容 |
| --- | --- |
| `Config.json` | [設定](settings.md) |
| `AdminClient.json` | [ロール](roles.md)、管理者、招待、サーバーの鍵。絶対に人に渡さないでください。 |
| `AdminClientOwnerPassword.txt` | 最初のオーナー用のワンタイムパスワード（使われるまで） |
| `Banlist.json` | [BAN](moderation.md#bans) |
| `WhiteList.json` | [ホワイトリスト](moderation.md#whitelist) |
| `Moderation.json` | 保存した理由、メモ、警告 |
| `Reports.json`, `StaffChat.json`, `Gifts.json` | 通報、スタッフチャット、オフラインのプレイヤーへのギフト |
| `Players.json` | これまでに参加したすべてのプレイヤーの名前、IP アドレス、プレイ時間。`savePlayerIPs` をオフにすると、アドレスは保存されません。 |
| `Zones.json`, `PlayerRules.json` | [ゾーンとプレイヤールール](zones-and-rules.md) |
| `Events.json` | [イベント](events.md) |
| `Kits.json` | [キット](../client/creative.md#kits) |
| `Undo.json` | 管理者が最近配布、削除したもの |
| `History.db` | [履歴](logs-and-discord.md#history) |
| `StoredBases/` | [保存した拠点](bases.md) |
| `DeletedBases/` | 破壊された各拠点にあったものの記録（閲覧用） |
| `Pals/Templates/` | [パルテンプレート](pal-templates.md) |
| `Pals/Summons/` | [召喚](summons.md) |
| `Pals/ImportRules/` | [インポートルール](import-rules.md) |
| `Pals/Deleted/` | 管理者が削除したすべてのパルのコピー |
| `RESTAPI/` | [REST API](../api/index.md) の設定とトークン |
| `Logs/` | [ログファイル](logs-and-discord.md#logs) |
| `Crashes/` | [クラッシュ](logs-and-discord.md#crashes)ごとのレポート |

## ファイルを直接編集する {#editing}

- `Config.json`、`WhiteList.json`、`Banlist.json` を変更したら、`/reloadcfg` を実行してください。
- `Zones.json`、`PlayerRules.json`、`Events.json`、`Moderation.json` は自動で読み込み直されます。
- ファイルに間違いがあると、PalDefender はログで知らせ、それまでの内容を使い続けます。ファイルを上書きすることはありません。

## バックアップ {#backups}

ときどきフォルダーを丸ごとコピーしてください。サーバーを停止しているときが最適です。中身はそのサーバーのワールドに対応しています。[拠点のコピー](bases.md#copy)を除き、保存した拠点、ギフト、操作の取り消しは、別のワールドでは使えません。
