# ログ、履歴、Discord

## ログファイル {#logs}

PalDefender は `PalDefender/Logs` にログを書き込みます。何を書き込むかは、`log` で始まる[設定](settings.md#logs)で決めます。召喚されたパルへのダメージは `Logs/SummonDamage` に入ります。

## 履歴 {#history}

履歴には、プレイヤーの行動が残ります。参加、チャット、コマンド、捕獲、クラフト、建築、死亡、取引、管理者の操作などです。ウィンドウの*履歴*のページで読めます。保存先は `PalDefender/History.db` で、SQLite データベースです。

![1 人のプレイヤーの履歴](../../assets/client/history.png)

| 設定項目 | 実行内容 |
| --- | --- |
| `keepHistory` | 履歴を残します。 |
| `keepHistoryDays` | 保存する日数。`0` なら無期限です。 |
| `recordPositions` | 移動経路とヒートマップのために、プレイヤーのいた場所も残します。 |
| `keepPositionsDays` | その記録を保存する日数。32 人のプレイヤーが 1 日中動き回ると、1 日あたり約 6 MB になります。 |

コマンドに含まれるパスワードは、書き込む前に取り除かれます。

## Discord {#discord}

PalDefender は、自分の Discord のチャンネルにメッセージを送れます。

1. Discord でチャンネルの設定を開き、*Integrations*（連携サービス）、*Webhooks*（ウェブフック）の順に進んで、新しいウェブフックを作ります。
2. そのアドレスをコピーします。
3. `Config.json` の `PalWebhooks` か、ウィンドウの*サーバー設定 > Discordウェブフック*に入れます。

```json
"PalWebhooks": {
    "webhookURL_Chat": "https://discord.com/api/webhooks/...",
    "webhookURL_AntiCheats": "https://discord.com/api/webhooks/..."
}
```

| ウェブフック | 必要な設定 |
| --- | --- |
| `webhookURL_Deaths` | `announcePlayerDeaths` または `logPlayerDeaths` |
| `webhookURL_JoinLeave` | `announceConnections` |
| `webhookURL_Oilrig` | `announceOpenOilrigBoxes`, `announceHelicopterKills` |

[ほかのウェブフック](settings.md#webhooks)には、追加の設定は必要ありません。何も届かないときは、Discord がメッセージを拒否した理由がログに書かれています。

!!! warning "アドレスはパスワードと同じように扱ってください"
    アドレスを知っている人は、誰でもチャンネルに書き込めます。ウィンドウにはアドレスそのものは表示されず、設定済みかどうかだけが分かります。

## サーバーがクラッシュしたとき {#crashes}

PalDefender は `PalDefender/Crashes` にフォルダーを作り、`Report.txt` を保存します。内容は、クラッシュした箇所、バージョン、読み込まれた MOD、ログの最後の数行です。プレイヤーの ID、IP アドレス、パスワードは含まれません。

助けが必要なときは、[Discord](https://discord.gg/bdTxPbwSEW) か [GitHub](https://github.com/Ultimeit/PalDefender/issues) に `Report.txt` を送ってください。`Dump.dmp` はサーバーのメモリーの一部です。信頼できる相手にだけ送ってください。
