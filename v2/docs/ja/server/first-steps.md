# 最初のステップ

PalDefender は、最初の起動からサーバーを守ります。ここで紹介する作業は 10 分ほどで終わり、サーバーをしっかり管理できるようになります。

## 1. オーナーになる {#1-become-the-owner}

オーナーがいない間は、起動するたびにコンソールにワンタイムパスワードが表示されます：

```text
[AdminClient] This server has no owner yet. To become the owner, join it with the PalDefender Client, press Insert
[AdminClient] and enter this one-time password: XXXX-XXXX-XXXX-XXXX
```

パスワードは `PalDefender/AdminClientOwnerPassword.txt` ファイルにもあります。

1. 自分のゲームに [PalDefender Client をインストール](../client/installation.md)します。
2. サーバーに参加して `Insert` を押します。
3. パスワードを入力します。これでオーナーになりました。次からは、参加すると自動でサインインします。

!!! warning "人に教えないでください"
    このパスワードを最初に入力した人がオーナーになります。一度使うと無効になります。それまでは、起動するたびに新しいものが作られます。

ウィンドウを使わない場合は、ゲームの `/AdminPassword` でログインし、チャットで[コマンド](commands.md)を使ってください。先に自分の IP アドレスを `adminIPs` に追加します。次のステップをご覧ください。

## 2. 設定を確認する {#2-look-at-the-settings}

ウィンドウで*サーバー設定*を開くか、`PalDefender/Config.json` をエディターで開きます。まず次の項目を確認してください：

| 設定項目 | 理由 |
| --- | --- |
| `language` | PalDefender がプレイヤーに話しかけるときの言語 |
| `MOTD` | プレイヤーが参加したときに表示する文章 |
| `shouldKickCheaters`, `shouldBanCheaters` | チート使用者への対処 |
| `useWhitelist` | リストにあるプレイヤーだけを参加させるかどうか |
| `adminIPs`, `useAdminWhitelist` | ゲームの管理者パスワードを使える IP アドレス |
| `PalWebhooks` | 通知を送る Discord のチャンネル |

ウィンドウでの変更はすぐに保存されます。ファイルを変更したときは、`/reloadcfg` を実行してください。

![ウィンドウで見るサーバーの設定](../../assets/client/server-settings.png)

## 3. スタッフを招待する {#3-bring-in-your-staff}

*管理者*のページで*招待する*を選ぶと、ロール用のワンタイムパスワードが作られます。モデレーター用と閲覧者用のロールは最初からあります。変更することも、新しく作ることもできます。[ロール](roles.md)をご覧ください。

## 4. ワールドを整える {#4-shape-your-world}

- [ゾーン](zones-and-rules.md)で、スポーン地点や市場を保護します。
- [プレイヤールール](zones-and-rules.md#player-rules)で、武器、建築物、テクノロジーを禁止します。
- [イベント](events.md)で、週末のボスを予定に入れます。
- [ウェブフック](logs-and-discord.md#discord)で、起きたことを Discord に知らせます。

## 5. 元に戻す方法を知っておく {#5-know-how-to-go-back}

- 管理者による配布と削除は、[元に戻せます](../client/moderation.md#undo)。
- 管理者が破壊した拠点は、[復元](bases.md)できます。
- PalDefender はワールドのバックアップの代わりにはなりません。ゲームやレンタルサーバーのバックアップも残しておいてください。
