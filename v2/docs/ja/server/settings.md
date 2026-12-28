# 設定

設定はすべて `PalDefender/Config.json` にあります。PalDefender は初回の起動時にこのファイルを作り、アップデート後は新しい設定を初期値で追加します。自分で設定した値を変えることはありません。

- **ゲーム内で**：ウィンドウの*サーバー設定*を使います。変更はすぐに反映されます。
- **ファイルで**：保存してから、チャットか RCON で `/reloadcfg` を実行します。サーバーは動かしたままで構いません。

![ウィンドウの設定画面](../../assets/client/server-settings.png)

!!! note "表の記号"
    :material-key: 最初はオーナーだけが変更できます。 :material-restart: サーバーの再起動が必要です。

コンマの抜けなどで PalDefender がファイルを読み込めないときは、ログで知らせ、それまでの設定を使い続けます。ファイルには手を加えません。間違いを直して、`/reloadcfg` を実行してください。JSON では、コメントや、最後の項目の後のコンマは使えません。

## 処罰と警告 {#punishments}

| 設定項目 | 初期値 | 実行内容 |
| --- | --- | --- |
| `shouldWarnCheaters` | `true` | 不正が検出されたことをチャットで本人に伝えます。 |
| `shouldWarnCheatersReason` | `false` | 何で検出されたかも本人に伝えます。 |
| `shouldKickCheaters` | `true` | 不正が検出されたプレイヤーをキックします。 |
| `shouldBanCheaters` | `false` | 不正が検出されたプレイヤーをBANします。 |
| `shouldIPBanCheaters` | `false` | 不正が検出されたプレイヤーのIPアドレスをBANします。同じアドレスを使うほかの人もBANされます。 |
| `allowPlayerReports` | `true` | プレイヤーがチャットで /report を使って他の人を管理者に通報できるようにします。 |
| `warningsUntilKick` | `0` | 管理者による警告がこの回数以上になると、新しい警告のたびにプレイヤーをキックします。0で無効。 |
| `warningsUntilBan` | `0` | 管理者による警告がこの回数以上になると、新しい警告のたびにプレイヤーをBANします。0で無効。 |
| `warningBanMinutes` | `0` | 警告が多すぎた場合のBANの期間 (分)。0で無期限。 |

## 不正チェック {#checks}

| 設定項目 | 初期値 | 実行内容 |
| --- | --- | --- |
| `itemSpawnDetectionEnabled` | `true` | 何もないところからアイテムを作り出すプレイヤーを検出します。 |
| `itemDupeDetectionEnabled` | `true` | 負の数のアイテムの移動や購入をブロックします (アイテムが複製されるため)。 |
| `inventoryProtectionEnabled` | `true` | 他のプレイヤーのアイテムを取ったり破壊したりできないようにします。 |
| `containerAccessDetectionEnabled` | `true` | 自分のものではない収納箱に手を出すプレイヤーを検出します。 |
| `fleaMarketDetectionEnabled` | `true` | フリーマーケットでの不正を検出します。 |
| `fishingDetectionEnabled` | `true` | 釣りをせずに魚を捕まえることと、他人のエサを使うことをブロックします。 |
| `palAccessDetectionEnabled` | `true` | 他のプレイヤーのパルを取る、移動する、逃がす、売ることをブロックします。 |
| `impersonationDetectionEnabled` | `true` | 他のプレイヤーの名義でのリクエストと、ギルドマスターでない者によるギルドマスターの任命をブロックします。 |
| `malformedRequestDetectionEnabled` | `true` | サーバーをクラッシュさせる可能性のある値を含むリクエストをブロックします。 |
| `rewardDetectionEnabled` | `true` | どのNPCも渡さないエモートの報酬を受け取ることと、支払わずに魚を注文することをブロックします。 |
| `attackSkillDetectionEnabled` | `true` | 覚えていない攻撃スキルや上限を超える数の攻撃スキルをパルに付けることをブロックします。 |
| `baseCampDupeDetectionEnabled` | `true` | 拠点のぎりぎりの端での建築をブロックします (アイテムが複製されるため)。 |
| `flyDetectionEnabled` | `true` | 飛行用のパルなしで飛ぶプレイヤーを検出します。 |
| `interactionDistanceDetectionEnabled` | `true` | 遠すぎる場所の物を拾ったり使ったりするプレイヤーを検出します。 |
| `lockedRecipeDetectionEnabled` | `true` | まだ解放していないものの製作をブロックします。 |
| `workbenchRecipeDetectionEnabled` | `true` | その作業台にないレシピの製作をブロックします。 |
| `techPointDetectionEnabled` | `true` | ポイントが足りないテクノロジーの解放をブロックします。 |
| `palSphereDetectionEnabled` | `true` | 持っていないパルスフィアを投げるプレイヤーを検出します。 |
| `illegalSphereDetectionEnabled` | `true` | ゲーム内で入手できないパルスフィアを使うプレイヤーを検出します。 |
| `palStatsDetectionEnabled` | `true` | ゲームで許されない方法でパルのステータスを上げるプレイヤーを検出します。 |
| `punishIllegalPalStats` | `true` | 処罰もします。オフの場合はログに記録するだけです。 |
| `surgeryDetectionEnabled` | `true` | 医者と話さずに行うパルの手術をブロックします。 |
| `punishSurgeryExploit` | `true` | 医者を通さずに手術を試みたプレイヤーも処罰します。オフの場合はログに記録するだけです。 |
| `debugFunctionDetectionEnabled` | `true` | ゲームの開発者用機能を使うプレイヤーを検出します。 |
| `forgedDamageDetectionEnabled` | `true` | プレイヤーが申告しただけのダメージやキルを検出します。 |
| `pvpDetectionEnabled` | `true` | サーバーで許可されていない、他のプレイヤーやそのパルへのダメージを検出します。 |
| `liftDetectionEnabled` | `true` | プレイヤーが他のプレイヤーやそのパルを持ち上げられないようにします。 |
| `dismantleDetectionEnabled` | `true` | 他人の建築物を解体できないようにします。 |
| `renameDetectionEnabled` | `true` | 他のプレイヤーの名前を変更できないようにします。 |
| `doubleLoginDetectionEnabled` | `true` | すでにサーバーにいるアカウントの参加を拒否します。 |

## スタミナ、ダメージ、弾薬 {#stamina}

| 設定項目 | 初期値 | 実行内容 |
| --- | --- | --- |
| `staminaCheatDetectionEnabled` | `true` | スタミナが減らないプレイヤーを検出します。 |
| `staminaCheatDetectionThresholdSeconds` | `5` | それが何秒続いたら不正とみなすか。 |
| `damageCheatDetectionEnabled` | `true` | 本来より大きなダメージを与えるプレイヤーを検出します。 |
| `damageCheatDetectionTolerancePercent` | `25` | 可能な値を超えても許容する割合 (%)。 |
| `damageCheatDetectionWeaponBasePowerMultiplier` | `3` | 1回の攻撃で許される、武器の威力の何倍までか。 |
| `ammoCheatDetectionEnabled` | `true` | ありえない弾薬が装填された武器を検出します。 |

## 遠くからの拾得 {#picking-up}

| 設定項目 | 初期値 | 実行内容 |
| --- | --- | --- |
| `antiVacuumEnabled` | `true` | 遠くから物を拾えないようにします。 |
| `antiVacuumMaxPickupDistance` | `800` | 物を拾える距離です。100で1メートル。 |
| `antiVacuumBlockAutoPickup` | `true` | 地面に落ちているアイテムをチェックします。 |
| `antiVacuumBlockRelicObtain` | `true` | ワールド内のクルリス像をチェックします。 |
| `antiVacuumBlockNoteObtain` | `true` | ワールド内のメモをチェックします。 |
| `antiVacuumBlockEggPickup` | `true` | タマゴの自動回収をブロックします。 |
| `antiVacuumShowBlockMessage` | `true` | 遠すぎたことを本人に伝えます。 |
| `antiVacuumBlockMessage` | 文字列 | 遠すぎるときに表示される文章です。 |

## 参加できる人 {#joining}

| 設定項目 | 初期値 | 実行内容 |
| --- | --- | --- |
| `useWhitelist` :material-key: | `false` | ホワイトリストに登録されたプレイヤーだけを参加させます。 |
| `whitelistMessage` | 文字列 | ホワイトリストにないプレイヤーが読む文章です。 |
| `bannedNames` :material-key: | `anquan666`, `Goldberg` | 名前にこれらの文字列を含むプレイヤーの参加を拒否します。大文字と小文字は区別されます。 |
| `uniquePlayerNames` | `true` | 大文字小文字を問わず、2人のプレイヤーが同じ名前になるのを防ぎます。使われている名前で参加した人には、後ろに番号が付きます。 |
| `reservedNames` | [リスト](moderation.md#names) | プレイヤーが使えない名前です。大文字と小文字は区別しません。* は任意の文字を表します。該当する名前で参加すると「Player」と番号の名前になります。PalDefender 自身の名前は、このリストがなくても誰も使えません。 |

## チャットと文章 {#texts}

| 設定項目 | 初期値 | 実行内容 |
| --- | --- | --- |
| `language` | `en` | PalDefenderがチャットやプレイヤー向けに使う言語です。ログファイルは英語のままです。 |
| `chatSenderName` | `PalDefender` | PalDefender がチャットで使う名前です。ゲームは SYSTEM を青、それ以外の名前を白で表示し、別の名前では長いメッセージが複数に分かれます。 |
| `MOTD` | 3 行 | 参加時にプレイヤーがチャットで読む文章 (1行ずつ)。{PlayerName}と{ServerName}は置き換えられます。 |
| `bannedChatWords` | `mmoexp`, `mm0exp` | これらの単語を含むチャットメッセージを保留します。ゲームの管理者は使えます。 |
| `allowWhispers` | `true` | プレイヤーが /w で個別にメッセージを送り、/r で返信できるようにします。管理者は履歴で読めます。 |
| `hideChatFromOthers` | `true` | ギルドチャット、近くのプレイヤー向けチャット、個別メッセージを、読んでよいプレイヤーだけに送ります。オフにすると、全プレイヤーのゲームにすべて届き、表示されないだけになります。 |
| `chatBypassWait` | `true` | プレイヤーが好きな速さで入力できるようにします。オフの場合はゲームによる待ち時間が維持されます。 |
| `chatMessageMaxLen` | `128` | チャット1行の最大の長さ。PalDefender自身の長いメッセージは分割され、これより長いコマンドは受け付けません。 |

## チャットのお知らせ {#announcements}

| 設定項目 | 初期値 | 実行内容 |
| --- | --- | --- |
| `announceConnections` | `false` | 誰が参加・退出したかをチャットで知らせます。 |
| `announceAdminConnections` | `false` | 管理者についても知らせます。 |
| `announcePunishments` | `false` | 不正でキックまたはBANされた人をチャットで知らせます。 |
| `announcePlayerDeaths` | `false` | 誰がどのように死亡したかをチャットで知らせます。 |
| `announceOpenOilrigBoxes` | `false` | 油田の最後の宝箱を誰が開けたかをチャットで知らせます。 |
| `announceHelicopterKills` | `false` | 油田のヘリコプターを誰が撃墜したかをチャットで知らせます。 |
| `announcePlayerSummons` | `false` | プレイヤーがどの襲撃ボスを召喚したかをチャットで知らせます。 |
| `announceAdminSummons` | `false` | 管理者がどのパルをどこに出現させたかをチャットで知らせます。 |
| `announceAdminSummonsKill` | `true` | 管理者が出現させたパルを誰が倒したかをチャットで知らせます。 |

## ゲームのルール {#rules}

| 設定項目 | 初期値 | 実行内容 |
| --- | --- | --- |
| `blockEmergencyRespawn` | `true` | ゲームのメニューの緊急リスポーンをオフにします。 |
| `palStatsMaxRank` | `-1` | プレイヤーがパルのステータスをどこまで上げられるか。0で不可、-1でゲームの上限まで。 |
| `bannedBaseWorkers` | `KingWhale`, `BOSS_KingWhale`, `BOSS_KingWhale_otomo` | 拠点で働けないパルのIDです。アルファパルなどの亜種は別に登録が必要です。 |
| `oilrigChestLockSeconds` | `300` | 大型油田のヘリコプターを撃墜したギルドだけが最後の宝箱を開けられる秒数です。0でロックなし。 |
| `droppedPalPickupRange` | `99999` | 落としたパルを拾える距離です。100で1メートル。 |
| `treeHitPauseSeconds` | `0.1` | 木を2回叩く間に必要な秒数。 |
| `pvpMaxToBuildingDamage` | `100` | 他人の建築物への1回の攻撃の最大ダメージです。0でダメージなし。 |

## プレイヤーの履歴 {#history}

| 設定項目 | 初期値 | 実行内容 |
| --- | --- | --- |
| `keepHistory` :material-key: :material-restart: | `true` | プレイヤーと管理者の行動を記録します。 |
| `keepHistoryDays` :material-key: :material-restart: | `90` | 保存する日数です。それより古いものは削除されます。0で無期限。 |
| `recordPositions` :material-key: | `true` | マップの移動経路とヒートマップのために、プレイヤーの位置を保存します。履歴を有効にしておく必要があります。 |
| `keepPositionsDays` :material-key: :material-restart: | `7` | プレイヤーの位置を保存する日数です。ただし、ほかの履歴より長くは保存されません。32人が休みなくプレイすると1日に6 MBになります。 |
| `shareChatHistory` | `true` | 管理者だけでなく、PalDefender Clientを持つすべてのプレイヤーがグローバルチャットを読めるようにします。 |
| `shareChatSinceFirstJoin` | `true` | 最初に参加した後に書かれた内容だけが読めます。 |

## ログファイル {#logs}

| 設定項目 | 初期値 | 実行内容 |
| --- | --- | --- |
| `logChat` | `true` | チャットをログに記録します。 |
| `logPlayerLogins` | `true` | 参加と退出をログに記録します。 |
| `logPlayerDeaths` | `true` | 誰がどのように死亡したかをログに記録します。 |
| `logPlayerBuildings` | `true` | 建築と解体をログに記録します。 |
| `logPlayerSummons` | `true` | プレイヤーがどの襲撃ボスを召喚したかをログに記録します。 |
| `logPlayerCaptures` | `true` | どのパルを捕獲したかをログに記録します。 |
| `logCraftings` | `true` | 製作をログに記録します。 |
| `logTechUnlocks` | `true` | 解放されたテクノロジーをログに記録します。 |
| `logFleaMarket` | `true` | フリーマーケットでの売買をログに記録します。 |
| `logOpenOilrigBoxes` | `true` | 油田の宝箱を開けた人をログに記録します。 |
| `logHelicopterKills` | `true` | 油田のヘリコプターを撃墜した人をログに記録します。 |
| `logPlayerDamage` | `false` | プレイヤーが与えたダメージをログに記録します。大量になります。 |
| `logSummonDamage` | `true` | 出現させたパルによる、またはそのパルへの攻撃をすべて専用のファイルに記録します。 |
| `logAllDamage` | `false` | 誰への攻撃もすべて専用のファイルに記録します。混雑したサーバーでは大量になります。 |
| `logPlayerIP` | `true` | プレイヤー名の横にIPアドレスを記録します。 |
| `logPlayerUID` | `false` | プレイヤー名の横にPlayerUIdを記録します。 |
| `savePlayerIPs` | `true` | プレイヤーのIPアドレスをPlayers.jsonに保存します。 |
| `logRCON` | `false` | RCON経由のコマンドをログに記録します。 |
| `logNetworking` | `false` | プレイヤーのゲームがサーバーに要求した内容を専用のファイルに記録します。大量になります。 |
| `logNetworkingToConsole` | `true` | サーバーのコンソールにも表示します。 |

## Discordウェブフック {#webhooks}

| 設定項目 | 初期値 | 実行内容 |
| --- | --- | --- |
| `PalWebhooks.webhookURL_Chat` :material-key: | 空 | PalDefenderがチャットを投稿する先です。 |
| `PalWebhooks.webhookURL_GuildChat` :material-key: | 空 | PalDefenderがギルドのチャットを投稿する先です。 |
| `PalWebhooks.webhookURL_Commands` :material-key: | 空 | PalDefenderが使用されたコマンドを投稿する先です。 |
| `PalWebhooks.webhookURL_Deaths` :material-key: | 空 | PalDefenderが死亡を投稿する先です。 |
| `PalWebhooks.webhookURL_JoinLeave` :material-key: | 空 | PalDefenderが参加と退出を投稿する先です。 |
| `PalWebhooks.webhookURL_Summons` :material-key: | 空 | PalDefenderが召喚されたものを投稿する先です。 |
| `PalWebhooks.webhookURL_Oilrig` :material-key: | 空 | PalDefenderがオイルリグでの出来事を投稿する先です。 |
| `PalWebhooks.webhookURL_AntiCheats` :material-key: | 空 | PalDefenderが不正検出を投稿する先です。 |

## 管理者コマンド {#commands}

| 設定項目 | 初期値 | 実行内容 |
| --- | --- | --- |
| `useAdminWhitelist` :material-key: | `true` | チャットの管理者コマンドは管理者IPアドレスからのみ受け付けます。 |
| `adminIPs` :material-key: | `127.0.0.1` | 管理者のIPアドレスです。 |
| `adminAutoLogin` :material-key: | `false` | 管理者IPアドレスから参加した人を、パスワードなしでゲームの管理者にします。 |
| `allowGodmodeOnehit` :material-key: | `false` | 無敵モードの管理者は一撃で倒します。 |
| `preventAdminPasswordInChat` :material-key: | `true` | サーバーの管理者パスワードを含むチャットメッセージを保留します。 |

## サーバーとRCON {#server}

| 設定項目 | 初期値 | 実行内容 |
| --- | --- | --- |
| `exitServerOnStartupFailure` :material-restart: | `true` | PalDefenderを起動できないときはサーバーを停止し、無防備なまま動かないようにします。 |
| `RCONTimeout` | `31` | 何秒間コマンドがなければRCON接続を切るか。 |
| `RCONbase64` | `false` | RCONで届いたもののうち、Base64として読めるものをすべてBase64として扱います。これがなくてもPalDefenderはBase64を見分けるので、ほとんど必要ありません。 |

## 参加時のメッセージ {#motd}

`MOTD` は行のリストです。PalDefender は、次の語を実際の内容に置き換えます：

`{ServerName}`, `{PlayerName}`, `{Difficulty}`, `{DeathPenalty}`, `{IsPvP}`, `{IsHardcore}`, `{FriendlyFire}`, `{ExpRate}`, `{PalCaptureRate}`, `{PalSpawnNumRate}`, `{EnemyDropItemRate}`, `{PalEggDefaultHatchingTime}`, `{DayTimeSpeedRate}`, `{NightTimeSpeedRate}`, `{PalStomachDecreaceRate}`, `{PalStaminaDecreaceRate}`, `{SupplyDropSpan}`, `{BaseCampMaxNumInGuild}`, `{MaxBuildingLimitNum}`, `{AllowGlobalPalboxExport}`, `{AllowGlobalPalboxImport}`

```json
"MOTD": [
    "Welcome {PlayerName} to {ServerName}!",
    "Experience: x{ExpRate}. Have fun!"
]
```

## 言語 {#languages}

`language` には、次のいずれかを指定します：`de`、`en`、`es`、`es-MX`、`fr`、`id`、`it`、`ja`、`ko`、`pl`、`pt-BR`、`ru`、`th`、`tr`、`vi`、`zh-Hans`、`zh-Hant`。

この言語は、チャットのメッセージ、コマンドの応答、キックや BAN の理由、REST API に使われます。ログファイルとコンソールは英語のままで、アイテムやパルの名前も英語です。`MOTD` など PalDefender が最初から用意している文章は、自分で変更しない限り翻訳されます。
