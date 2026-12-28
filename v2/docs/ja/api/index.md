# REST API

REST API を使うと、ウィンドウでできることはすべて自作のプログラムからもできます。オンラインの人を表示するウェブサイト、BAN をする Discord ボット、アイテムを渡すショップなどです。

## 有効にする {#start}

1. `PalDefender/RESTAPI/RESTConfig.json` を開き、`"Enabled"` を `true` にします。
2. トークンを作ります。作り方は下で説明します。
3. サーバーを再起動します。ログに `Running PalDefender RESTAPI on port 17993` と表示されます。

| フィールド | 初期値 | 実行内容 |
| --- | --- | --- |
| `Enabled` | `false` | API を有効にします。 |
| `Address` | `0.0.0.0` | どこから接続できるかを決めます。`127.0.0.1` は、そのマシン自身だけです。 |
| `Port` | `17993` | ポート |
| `LogConsole` | `false` | リクエストをコンソールに表示します。 |
| `DefaultPermissions` | なし | トークンのないリクエストに許可することです。空のままにしておくのが最善です。 |
| `Cors` | すべて | ブラウザーから API を使えるウェブサイト |

!!! danger "ポートをインターネットに公開しないでください"
    API の通信は暗号化されません。プログラムが同じマシンで動くなら、`Address` を `127.0.0.1` にしてください。外部から使う必要があるなら、Caddy や nginx など、HTTPS 対応のリバースプロキシを前に置いてください。

## トークン {#tokens}

`PalDefender/RESTAPI/Tokens` にあるファイルは、`TokenExample.json` を除いて、それぞれが 1 つのトークンです。このファイルをコピーして別の名前を付け、内容を変更します：

```json
{
    "Name": "Website",
    "Token": "a long random text that nobody can guess",
    "Permissions": ["REST.Players.List", "REST.Server.Status"]
}
```

トークンはプログラムごとに作ってください。履歴にトークンの名前が残るので、どのプログラムが何をしたのか分かります。`/reloadcfg` でトークンを読み込み直せます。

## 権限 {#permissions}

アドレスの権限は、`REST.` にアドレスの 2 つの部分をつなげたものです。`players/give-item` には `REST.Players.GiveItem`、`guilds/set-rank` には `REST.Guilds.SetRank` が必要です。`REST.Players.*` はグループ全体を、`REST.*` はすべてを許可します。

次のものは名前が異なります：

| アドレス | 権限 |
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
| `messages/send-as` | `REST.Messages.Send.` に種類を付けたもの（`REST.Messages.Send.Alert` など） |
| `server/version` | `REST.Version.Read` |
| `server/reload-config` | `REST.Reload.Config` |

オーナーだけが変更できる設定には、さらに `REST.OwnerSettings` が必要です。イベントには、各ステップの権限が必要です。

## リクエスト {#request}

アドレスはすべて `/v1/pdapi/` の下にあります。リクエストのたびにトークンを送ります：

```sh
curl -H "Authorization: Bearer YOUR_TOKEN" \
     "http://127.0.0.1:17993/v1/pdapi/server/status"
```

- **読み取り**は `GET` です。フィールドはアドレスに入れます：`?Player=steam_76561190000000000&Part=Items`。[読み取り用の全アドレス](reading.md)
- **操作の実行**は `POST` です。フィールドは JSON で送ります。[アクション用の全アドレス](actions.md)

## 応答 {#answer}

成功したとき：

```json
{ "Success": true, "Action": "Broadcast", "Done": "Wrote to everyone: Hello." }
```

失敗したとき：

```json
{ "Error": { "Code": "REQUEST_FAILED", "Message": "There is no player nobody, or more than one: use their UserId or PlayerUId." } }
```

プログラムでは `Code` を見て判断してください。`Message` は人が読むためのもので、サーバーの言語で書かれます。

| ステータス | 意味 |
| --- | --- |
| `400` | リクエストに誤りがあるか、実行できませんでした。`Message` に理由が書かれています。 |
| `401` | トークンが登録されていません。 |
| `403` | トークンに権限がありません。`Message` に必要な権限の名前が書かれています。 |
| `404` | そのアドレスはありません。 |

`SERVER_STARTING` は、ワールドの準備がまだできていないという意味です。`REQUEST_TIMEOUT` のときは、リクエストが取り消されたのか、これから実行される可能性があるのかが示されます。
