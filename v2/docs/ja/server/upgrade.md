# バージョン 1 から 2.0 へ

PalDefender 2.0 は、バージョン 1.10 の設定、BAN、ホワイトリスト、テンプレート、インポートルールを引き継ぎます。自分で対応が必要になりそうなのは、REST API を使うツールと、チートを使っていた管理者の 2 つです。

## アップデートの前に {#before-you-update}

1. 1.10 より古いバージョンを使っている場合は、一度 1.10.2 を起動してください。最も古い設定を引き継げるのは、このバージョンだけです。
2. `PalDefender` フォルダーのコピーを作ります。元のバージョンに戻したいときに必要です。
3. REST API を使うツールを更新します。下の説明をご覧ください。

## 自動で移行されるもの {#what-moves-by-itself}

最初の起動時に古い名前が読み込まれ、新しい名前で保存されます：

| 以前 | 現在 |
| --- | --- |
| `disableIllegalItemProtection` | `illegalSphereDetectionEnabled`（オンとオフが逆） |
| `dontAnnounceAdminConnections` | `announceAdminConnections`（オンとオフが逆） |
| `preventUnsupportedWorkbenchRecipes` | `workbenchRecipeDetectionEnabled` |
| `preventDoctorSurgiExploit` | `surgeryDetectionEnabled` |
| `doActionUponDoctorSurgiExploit` | `punishSurgeryExploit` |
| `doActionUponIllegalPalStats` | `punishIllegalPalStats` |
| `steamidProtection` | `doubleLoginDetectionEnabled` |
| `BannedCampWorker` | `bannedBaseWorkers` |
| `OilrigGoalBoxLocktime` | `oilrigChestLockSeconds` |
| `treeLimiter` | `treeHitPauseSeconds` |
| `bannedTechnologies`, `disableButchering`, `disableRenaming`, `disablePalRenaming` | [プレイヤールール](zones-and-rules.md#player-rules) |
| `allowAdminCheats`, `adminCheats` | [Game admin](roles.md#game-admin) ロール |

`antiDupe` で始まる設定と、`pvpMaxToPalDamage`、`pveMaxToPalBanThreshold` は、すでに効果がなかったため、なくなりました。

## 管理者 {#admins}

`/AdminPassword` でログインするプレイヤーは、`Game admin` ロールになりました。PalDefender が古い設定をもとに権限を設定するので、これまでと同じことができます。自分のロールを持つ人は、そのロールで許可されたことしかできません。

## REST API {#rest-api}

古いアドレスはなくなり、それぞれ新しいものに変わりました。[バージョン 1 からの移行](../api/moving.md)をご覧ください。`REST.*` を持つトークンは、以前よりずっと多くのことができる可能性があります。トークンを確認してください。

## 元のバージョンに戻す {#going-back}

サーバーを停止し、古いファイルと、コピーしておいた `PalDefender` フォルダーを戻して、起動します。[バージョン 1 の Wiki](https://ultimeit.github.io/PalDefender/) は、これからも公開されています。
