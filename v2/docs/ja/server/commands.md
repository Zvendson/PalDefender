# コマンド

コマンドは、ゲームのチャットに入力します。[RCON](rcon.md) で送るときは、スラッシュを付けません。

- `<this>` は必須、`[this]` は省略できます。
- **プレイヤー**には、`steam_76561190000000000` や `gdk_2535400000000000` のような UserId、または PlayerUId を指定します。`/iwantplayerlist` を使うとゲームのプレイヤーリストに表示されます。ウィンドウのプロフィールでも確認できます。
- **RCON** の列は、コマンドを RCON でも使えるかどうかを示します。RCON にはゲーム内のキャラクターがいないので、必ず場所かプレイヤーを指定します。
- **権限**の列は、コマンドを使うために[ロール](roles.md)に必要な権限です。

!!! tip "ID はどこで調べられますか？"
    [paldeck.cc](https://paldeck.cc/) に、[アイテム](https://paldeck.cc/items)、[パル](https://paldeck.cc/pals)、[テクノロジー](https://paldeck.cc/technology)、[建築物](https://paldeck.cc/buildings)、[パッシブスキル](https://paldeck.cc/passives)、[スキル](https://paldeck.cc/skills)の ID の一覧があります。ウィンドウでは、どれも名前で選べます。

![チャットに表示される PalDefender の応答](../../assets/server/chat.png)

## すべてのプレイヤー用 {#players}

| コマンド | 実行内容 |
| --- | --- |
| `/w <player> <message>`, `/whisper` | 1 人のプレイヤーだけにメッセージを送ります。ここでは名前も使えます。 |
| `/r <message>`, `/reply` | 最後に自分へメッセージを送った人に返信します。 |
| `/report <player> <reason>` | プレイヤーを管理者に通報します。 |
| `/setlogin <password>` | ロールを持つプレイヤー用：パスワードを決めます。 |
| `/login <password>` | ロールを持つプレイヤー用：ログインします。 |
| `/adminlogin <password>` | `/AdminPassword` と同じように、サーバーの管理者パスワードでログインします。 |

## モデレーション {#moderation}

| コマンド | 実行内容 | RCON | 権限 |
| --- | --- | :-: | --- |
| `/kick <player> [reason]` | プレイヤーをキックします。 | ✓ | `Players.Kick` |
| `/ban <player> [reason]` | プレイヤーを無期限に BAN します。 | ✓ | `Players.Ban` |
| `/tempban <player> <length> [reason]` | `30m`、`12h`、`7d`、`2w` のように、期限付きで BAN します。 | ✓ | `Players.Ban` |
| `/ipban <player> [reason]` | オンラインのプレイヤーの IP アドレスを BAN します。 | ✓ | `Players.Ban` |
| `/banip <address>` | IP アドレスを BAN します。 | ✓ | `Players.Ban` |
| `/unban <player> [reason]` | BAN を解除します。 | ✓ | `Players.Unban` |
| `/unbanip <address>` | IP アドレスの BAN を解除します。 | ✓ | `Players.Unban` |
| `/getip <player>` | プレイヤーの IP アドレスを表示します。 | ✓ | `Players.ViewIdentity` |
| `/whitelist_add <player>` | プレイヤーをホワイトリストに追加します。 | ✓ | `Whitelist.Add` |
| `/whitelist_remove <player>` | プレイヤーをホワイトリストから外します。 | ✓ | `Whitelist.Remove` |
| `/whitelist_get` | ホワイトリストを表示します。 | ✓ | `Whitelist.View` |
| `/spectate` | ゲームの観戦モードをオンにします。 | | `Commands.UseOthers` |
| `/imcheater` | チート使用者に何が起きるかを、自分で試します。 | | `Commands.UseOthers` |

## プレイヤー {#characters}

| コマンド | 実行内容 | RCON | 権限 |
| --- | --- | :-: | --- |
| `/tp …` | テレポートします。[下の説明](#tp)をご覧ください。 | ✓ | `Players.TeleportTo`, `Players.Bring`, `Map.TeleportToPoint` |
| `/getpos [player]` | 自分またはプレイヤーのいる場所を表示します。 | ✓ | `Map.View` |
| `/hurt <player> <amount> [attacker]` | HP を減らします。`50` のような数値か、`25%` のような割合で指定します。 | ✓ | `Players.Hurt` |
| `/kill <player> [attacker]` | プレイヤーをキルします。 | ✓ | `Players.Kill` |
| `/give_exp <player> <amount>` | 経験値を付与します。 | ✓ | `Players.GiveExp` |
| `/givestats <player> [amount]` | 未使用のステータスポイントを付与します。負の数を指定すると減らします。 | ✓ | `Players.ChangeStatusPoints` |
| `/givetechpoints <player> [amount]` | テクノロジーポイントを付与します。 | ✓ | `Players.ChangeTechnologyPoints` |
| `/givebosstechpoints <player> [amount]` | 古代テクノロジーポイントを付与します。 | ✓ | `Players.ChangeAncientPoints` |
| `/learntech <player> <technology>` | テクノロジーを習得させます。`all` を指定するとすべて習得させます。 | ✓ | `Players.LearnTechnology` |
| `/unlearntech <player> <technology>` | テクノロジーを取り上げます。`all` を指定するとすべて取り上げます。 | ✓ | `Players.ForgetTechnology` |
| `/renameplayer <player> <name>` | プレイヤーの名前を変更します。 | ✓ | `Commands.UseOthers` |
| `/setguildleader <player>` | プレイヤーを所属ギルドのギルドマスターにします。 | ✓ | `Guilds.SetRank` |

次のコマンドは、同じことを自分に対して行います。プレイヤーの指定は不要です：`/giveme_exp`、`/givemestats`、`/givemetechpoints`、`/givemebosstechpoints`。

## アイテム {#items}

| コマンド | 実行内容 | RCON | 権限 |
| --- | --- | :-: | --- |
| `/give <player> <item> [amount]` | アイテムを配布します。 | ✓ | `Players.GiveItem` |
| `/giveitems <player> <item>[:<amount>] …` | `Wood:50 Stone:20` のように、複数のアイテムを配布します。 | ✓ | `Players.GiveItem` |
| `/giveme <item> [amount]` | 自分にアイテムを配布します。 | | `Players.GiveItem` |
| `/delitem <player> <item> [amount]` | アイテムを削除します。`all` を指定すると、持っている分をすべて削除します。 | ✓ | `Players.DeleteItem` |
| `/delitems <player> <item>[:<amount>] …` | 複数のアイテムを削除します。 | ✓ | `Players.DeleteItem` |
| `/clearinv <player> <container> …` | `items`、`keyitems`、`armor`、`weapons`、`food`、`dropslot`、または `all` を空にします。 | ✓ | `Players.DeleteItem` |
| `/give_relic <player> <type> [amount]` | 指定した[種類](#relics)のパルの像を配布します。 | ✓ | `Players.SetRelic` |
| `/giveme_relic <type> [amount]` | 自分にパルの像を配布します。 | | `Players.SetRelic` |

## パル {#pals}

| コマンド | 実行内容 | RCON | 権限 |
| --- | --- | :-: | --- |
| `/givepal <player> <Pal> [level]` | パルを配布します。 | ✓ | `Players.GivePal` |
| `/givemepal <Pal> [level]` | 自分にパルを配布します。 | | `Players.GivePal` |
| `/givepal_j <player> <template>` | [テンプレート](pal-templates.md)からパルを配布します。 | ✓ | `Players.GivePal` |
| `/givemepal_j <template>` | 自分にテンプレートからパルを配布します。 | | `Players.GivePal` |
| `/giveegg <player> <egg> <Pal> [level]` | 指定したパルが入った[タマゴ](#eggs)を配布します。 | ✓ | `Players.GiveEgg` |
| `/givemeegg <egg> <Pal> [level]` | 自分に同じようなタマゴを配布します。 | | `Players.GiveEgg` |
| `/giveegg_j <player> <egg> <template> [level]` | テンプレートのパルが入ったタマゴを配布します。 | ✓ | `Players.GiveEgg` |
| `/givemeegg_j <egg> <template> [level]` | 自分に同じようなタマゴを配布します。 | | `Players.GiveEgg` |
| `/jetragon`, `/catwaifu` | 自分に、とても強い Jetragon か、キャラクターを強化するパルを配布します。 | | `Players.GivePal` |
| `/exportpals [player]` | プレイヤーのすべてのパルをテンプレートとして保存します。 | ✓ | `Commands.UseOthers` |
| `/deletepals <player> [filter]` | パルを削除します。[下の説明](#deletepals)をご覧ください。 | ✓ | `Players.DeletePal` |

## 出現 {#spawning}

| コマンド | 実行内容 | RCON | 権限 |
| --- | --- | :-: | --- |
| `/spawnpal <Pal> [X Y Z] [level]` | 自分の近く、または指定した場所にパルを出現させます。 | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex <Pal> [X Y Z] [level]` | 上と同じですが、誰がどれだけダメージを与えたかを集計します。 | ✓ | `Creative.SpawnPal` |
| `/spawnpal_j <template> [X Y Z]` | [テンプレート](pal-templates.md)からパルを出現させます。 | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex_j <template> [X Y Z]` | 上と同じですが、ダメージを集計します。 | ✓ | `Creative.SpawnPal` |
| `/spawnnpc <NPC> [X Y Z] [level]` | NPC を出現させます。 | ✓ | `Creative.SpawnNpc` |
| `/summon <file>` | 報酬付きの[召喚](summons.md)を実行します。 | ✓ | `Creative.Summon` |
| `/resetoilrig <rig> [part]` | オイルリグをリセットします。[下の説明](#resetoilrig)をご覧ください。 | | `Creative.ResetOilrig` |

## 拠点 {#bases}

| コマンド | 実行内容 | RCON | 権限 |
| --- | --- | :-: | --- |
| `/getnearestbase [X Y Z]` | 一番近い拠点が誰のものかを表示します。 | ✓ | `Bases.View` |
| `/gotonearestbase [X Y Z]` | その拠点へテレポートします。 | | `Map.TeleportToBase` |
| `/killnearestbase [X Y Z]` | その拠点を破壊します。先に PalDefender が保存します。 | ✓ | `Bases.DestroyBase` |
| `/storebase [meters] [X Y]` | 一番近い拠点を[保存](bases.md)します。 | ✓ | `Bases.Store` |
| `/storedbases` | 保存した拠点を、新しいものから 10 件表示します。 | ✓ | `Bases.ViewStored` |
| `/putbackbase <number or last> [force]` | 保存した拠点を復元します。 | ✓ | `Bases.PutBack` |
| `/placebase <number or last> [degrees] [items] [force]` | 今いる場所に、自分のギルドの拠点としてコピーを設置します。 | | `Bases.PlaceCopy` |
| `/findbases …` | 誰も使っていない拠点を探します。[下の説明](#findbases)をご覧ください。 | ✓ | `Commands.UseOthers` |
| `/exportguilds` | すべてのギルドを `PalDefender/guildexport.json` に書き出します。 | ✓ | `Commands.UseOthers` |

## サーバー {#server}

| コマンド | 実行内容 | RCON | 権限 |
| --- | --- | :-: | --- |
| `/version` | ゲームと PalDefender のバージョンを表示します。 | ✓ | `Server.View` |
| `/reloadcfg` | 設定、ホワイトリスト、BAN を読み込み直します。 | ✓ | `Commands.UseOthers` |
| `/pgbroadcast <message>` | チャットで全員にメッセージを送ります。 | ✓ | `Messages.Broadcast` |
| `/alert <message>` | 全員に大きなお知らせを表示します。 | ✓ | `Messages.Alert` |
| `/send <type> <player> <message>` | 1 人のプレイヤーにメッセージを送ります。種類は `msg`、`log`、`ilog`、`vilog`、`alert` です。 | ✓ | `Messages.SendToPlayer` |
| `/settime <hour>` | 時刻を設定します。`0` から `23`、`day`、`night` を指定できます。 | ✓ | `Commands.UseOthers` |
| `/togglepvp` | サーバーが再起動するまで、PvP のオンとオフを切り替えます。 | | `Commands.UseOthers` |
| `/setting …` | 動作中のゲームの設定を読み取り、変更します。[下の説明](#setting)をご覧ください。 | ✓ | `Commands.UseOthers` |
| `/setadmin <player>` | プレイヤーをゲームの管理者にします。取り消しもできます。本人が退出すると無効になります。 | ✓ | `Commands.UseOthers` |
| `/addadminip <address>` | `adminIPs` にアドレスを追加します。 | ✓ | `Commands.UseOthers` |
| `/iwantplayerlist` | ゲームのメニューに、すべてのプレイヤーの ID を表示します。 | ✓ | `Commands.UseOthers` |
| `/gettechids`, `/getskinids` | テクノロジーまたはスキンの ID を一覧表示します。 | ✓ | `Commands.UseOthers` |
| `/getrconcmds` | RCON 用のコマンドを一覧表示します。 | のみ | |

![アラート](../../assets/server/alert.webp)

## 自分自身 {#self}

| コマンド | 実行内容 | 権限 |
| --- | --- | --- |
| `/godmode [on or off]` | ダメージを受けなくなり、食料も不要になります。 | `Cheats.GodMode` |
| `/admingun`, `/agun` | 当たったものを何でも破壊する銃を受け取ります。死亡するか退出すると消えます。しゃがみながらチェストを撃つと、中身も削除されます。 | `Commands.UseOthers` |
| `/bypass [on or off]` | [ゾーンのルールとプレイヤールール](zones-and-rules.md#bypass)を、自分に対して無効にします。 | `Zones.Bypass`, `Rules.Bypass` |
| `/adminlogout` | 自分の管理者権限を終了します。 | |

## コマンドの詳しい説明 {#more-about-some-commands}

### /tp {#tp}

| コマンド | 誰がどこへ移動するか |
| --- | --- |
| `/tp <player>` | 自分がプレイヤーのところへ |
| `/tp <player> <player>` | 1 人目のプレイヤーが 2 人目のところへ |
| `/tp <X> <Y> [Z]` | 自分がマップ上のその場所へ |
| `/tp <player> <X> <Y> [Z]` | プレイヤーがその場所へ |
| `/tp home` | 自分がギルドの一番近い拠点へ |
| `/tp oilrig`, `/tp oilrig:Lv60` | 自分がオイルリグへ（`Lv30`、`Lv55`、`Lv60`） |

`Z` を省略すると、PalDefender が地面の高さを調べます。

### /deletepals {#deletepals}

!!! danger "フィルターがないと、プレイヤーのパルがすべて削除されます"
    PalDefender が理解できないフィルターの場合は、何も削除されません。

| フィルター | 例 |
| --- | --- |
| `ID` | `ID Anubis, PinkLizard` |
| `Nick` | `Nick Fluffy` |
| `Gender` | `Gender male` |
| `Level`, `Rank` | `Level>10`, `Rank<=3`, `Level!=50` |
| `Lucky` | `Lucky true` |
| `Passives` | `Passives CraftSpeed_up1,Rare` |
| `Limit` | `Limit 3` は、最大 3 体まで削除します |

```text
/deletepals steam_76561190000000000 ID Anubis Level<20 Limit 3
```

### /resetoilrig {#resetoilrig}

`<rig>` は `lv30`、`lv55`、`lv60`、`all` のいずれかです。`[part]` は `cannons`、`gastanks`、`enemies`、`helicopter` のいずれかで、省略するとリグ全体が最初の状態に戻ります。`/resetoilrig launchers` は、オープンワールドの破壊されたミサイル発射台を復活させます。ゲーム自体では復活しないものです。

リグにいるプレイヤーには、一度その場を離れるまで新しいガスタンクが見えません。

### /findbases {#findbases}

```text
/findbases [empty|inactive|unused|all] [days=30] [builds<=5]
/findbases visit inactive days=14
/findbases next
/findbases kill next
```

`visit` は見つかった最初の拠点へ、`next` は次の拠点へ移動します。`kill` は見ている拠点を破壊します。ウィンドウでは、同じことを一覧から行えます。[非アクティブな拠点](bases.md#inactive)をご覧ください。

### /setting {#setting}

```text
/setting list death
/setting PalDeathPenaltyTime get
/setting PalDeathPenaltyTime set 10
```

動作中のゲームだけを変更するもので、再起動すると元に戻ります。プレイヤーのゲームには古い値が表示されることがあります。変更をずっと残すには、`PalWorldSettings.ini` を使ってください。

### タマゴ {#eggs}

タマゴの ID は `PalEgg_` に、属性と `01` から `05` までの大きさを付けたものです。例：`PalEgg_Dragon_05`。属性は `Normal`、`Fire`、`Water`、`Leaf`、`Electricity`、`Ice`、`Earth`、`Dark`、`Dragon` です。

### パルの像 {#relics}

`CapturePower`, `HungerReduction`, `SwimSpeed`, `FoodDecayReduction`, `JumpPower`, `GliderSpeed`, `ClimbSpeed`, `StatusAilmentResist`, `StaminaReduction`, `SphereHoming`, `ExpBonus`, `RainbowPassiveRate`, `MoveSpeed`
