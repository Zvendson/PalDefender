# Команды

Пишите команды в чат игры или отправляйте их через [RCON](rcon.md) без косой черты.

- `<this>` обязательно, `[this]` можно не указывать.
- **Игрок** — это UserId, например `steam_76561190000000000` или `gdk_2535400000000000`, либо PlayerUId. Их показывает `/iwantplayerlist` в списке игроков самой игры, а также профиль в окне.
- **RCON** показывает, работает ли команда и там. У RCON нет персонажа в игре, поэтому ему всегда нужно указать место или игрока.
- **Разрешение** — то, что нужно [роли](roles.md) для этой команды.

!!! tip "Где найти id?"
    На [paldeck.cc](https://paldeck.cc/) есть id [предметов](https://paldeck.cc/items), [Палов](https://paldeck.cc/pals), [технологий](https://paldeck.cc/technology), [построек](https://paldeck.cc/buildings), [пассивных навыков](https://paldeck.cc/passives) и [активных навыков](https://paldeck.cc/skills). В окне вы всё выбираете по названию.

![Ответы PalDefender в чате](../../assets/server/chat.png)

## Для всех игроков {#players}

| Команда | Что делает |
| --- | --- |
| `/w <player> <message>`, `/whisper` | Пишет только одному игроку. Здесь можно указать и имя. |
| `/r <message>`, `/reply` | Отвечает тому, кто написал вам последним. |
| `/report <player> <reason>` | Отправляет админам жалобу на игрока. |
| `/setlogin <password>` | Для игроков с ролью: задаёт пароль. |
| `/login <password>` | Для игроков с ролью: выполняет вход. |
| `/adminlogin <password>` | Выполняет вход с паролем админа сервера, как `/AdminPassword`. |

## Модерация {#moderation}

| Команда | Что делает | RCON | Разрешение |
| --- | --- | :-: | --- |
| `/kick <player> [reason]` | Кикает игрока. | ✓ | `Players.Kick` |
| `/ban <player> [reason]` | Банит игрока навсегда. | ✓ | `Players.Ban` |
| `/tempban <player> <length> [reason]` | Банит на время, например `30m`, `12h`, `7d` или `2w`. | ✓ | `Players.Ban` |
| `/ipban <player> [reason]` | Банит IP-адрес игрока, который в сети. | ✓ | `Players.Ban` |
| `/banip <address>` | Банит IP-адрес. | ✓ | `Players.Ban` |
| `/unban <player> [reason]` | Снимает бан. | ✓ | `Players.Unban` |
| `/unbanip <address>` | Снимает бан с IP-адреса. | ✓ | `Players.Unban` |
| `/getip <player>` | Показывает IP-адрес игрока. | ✓ | `Players.ViewIdentity` |
| `/whitelist_add <player>` | Добавляет игрока в белый список. | ✓ | `Whitelist.Add` |
| `/whitelist_remove <player>` | Убирает игрока из белого списка. | ✓ | `Whitelist.Remove` |
| `/whitelist_get` | Показывает белый список. | ✓ | `Whitelist.View` |
| `/spectate` | Включает режим наблюдателя самой игры. | | `Commands.UseOthers` |
| `/imcheater` | Показывает на вас самих, что бывает с читерами. | | `Commands.UseOthers` |

## Игроки {#characters}

| Команда | Что делает | RCON | Разрешение |
| --- | --- | :-: | --- |
| `/tp …` | Телепортирует, см. [ниже](#tp). | ✓ | `Players.TeleportTo`, `Players.Bring`, `Map.TeleportToPoint` |
| `/getpos [player]` | Показывает, где стоите вы или другой игрок. | ✓ | `Map.View` |
| `/hurt <player> <amount> [attacker]` | Отнимает здоровье: в единицах, например `50`, или в процентах, например `25%`. | ✓ | `Players.Hurt` |
| `/kill <player> [attacker]` | Убивает игрока. | ✓ | `Players.Kill` |
| `/give_exp <player> <amount>` | Выдаёт опыт. | ✓ | `Players.GiveExp` |
| `/givestats <player> [amount]` | Выдаёт нераспределённые очки характеристик. Отрицательное число их забирает. | ✓ | `Players.ChangeStatusPoints` |
| `/givetechpoints <player> [amount]` | Выдаёт очки технологий. | ✓ | `Players.ChangeTechnologyPoints` |
| `/givebosstechpoints <player> [amount]` | Выдаёт очки древних технологий. | ✓ | `Players.ChangeAncientPoints` |
| `/learntech <player> <technology>` | Открывает технологию или все сразу (`all`). | ✓ | `Players.LearnTechnology` |
| `/unlearntech <player> <technology>` | Забирает технологию или все сразу (`all`). | ✓ | `Players.ForgetTechnology` |
| `/renameplayer <player> <name>` | Даёт игроку другое имя. | ✓ | `Commands.UseOthers` |
| `/setguildleader <player>` | Делает игрока главой его гильдии. | ✓ | `Guilds.SetRank` |

Эти команды делают то же самое для вас, игрока указывать не нужно: `/giveme_exp`, `/givemestats`, `/givemetechpoints`, `/givemebosstechpoints`.

## Предметы {#items}

| Команда | Что делает | RCON | Разрешение |
| --- | --- | :-: | --- |
| `/give <player> <item> [amount]` | Выдаёт предмет. | ✓ | `Players.GiveItem` |
| `/giveitems <player> <item>[:<amount>] …` | Выдаёт несколько предметов, например `Wood:50 Stone:20`. | ✓ | `Players.GiveItem` |
| `/giveme <item> [amount]` | Выдаёт предмет вам. | | `Players.GiveItem` |
| `/delitem <player> <item> [amount]` | Удаляет предмет. `all` удаляет все такие предметы. | ✓ | `Players.DeleteItem` |
| `/delitems <player> <item>[:<amount>] …` | Удаляет несколько предметов. | ✓ | `Players.DeleteItem` |
| `/clearinv <player> <container> …` | Очищает `items`, `keyitems`, `armor`, `weapons`, `food`, `dropslot` или `all`. | ✓ | `Players.DeleteItem` |
| `/give_relic <player> <type> [amount]` | Выдаёт статуи Лифманка заданного [типа](#relics). | ✓ | `Players.SetRelic` |
| `/giveme_relic <type> [amount]` | Выдаёт статуи Лифманка вам. | | `Players.SetRelic` |

## Палы {#pals}

| Команда | Что делает | RCON | Разрешение |
| --- | --- | :-: | --- |
| `/givepal <player> <Pal> [level]` | Выдаёт Пала. | ✓ | `Players.GivePal` |
| `/givemepal <Pal> [level]` | Выдаёт Пала вам. | | `Players.GivePal` |
| `/givepal_j <player> <template>` | Выдаёт Пала из [шаблона](pal-templates.md). | ✓ | `Players.GivePal` |
| `/givemepal_j <template>` | Выдаёт вам Пала из шаблона. | | `Players.GivePal` |
| `/giveegg <player> <egg> <Pal> [level]` | Выдаёт [яйцо](#eggs) с этим Палом внутри. | ✓ | `Players.GiveEgg` |
| `/givemeegg <egg> <Pal> [level]` | Выдаёт такое яйцо вам. | | `Players.GiveEgg` |
| `/giveegg_j <player> <egg> <template> [level]` | Выдаёт яйцо с Палом из шаблона. | ✓ | `Players.GiveEgg` |
| `/givemeegg_j <egg> <template> [level]` | Выдаёт такое яйцо вам. | | `Players.GiveEgg` |
| `/jetragon`, `/catwaifu` | Выдаёт вам очень сильного Jetragon или Пала, который усиливает вашего персонажа. | | `Players.GivePal` |
| `/exportpals [player]` | Сохраняет всех Палов игрока как шаблоны. | ✓ | `Commands.UseOthers` |
| `/deletepals <player> [filter]` | Удаляет Палов, см. [ниже](#deletepals). | ✓ | `Players.DeletePal` |

## Создание Палов и NPC {#spawning}

| Команда | Что делает | RCON | Разрешение |
| --- | --- | :-: | --- |
| `/spawnpal <Pal> [X Y Z] [level]` | Создаёт Пала рядом с вами или в указанном месте. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex <Pal> [X Y Z] [level]` | То же самое, и считает, кто сколько урона нанёс. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_j <template> [X Y Z]` | Создаёт Пала из [шаблона](pal-templates.md). | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex_j <template> [X Y Z]` | То же самое, и считает урон. | ✓ | `Creative.SpawnPal` |
| `/spawnnpc <NPC> [X Y Z] [level]` | Создаёт NPC. | ✓ | `Creative.SpawnNpc` |
| `/summon <file>` | Запускает [призыв](summons.md) с его наградами. | ✓ | `Creative.Summon` |
| `/resetoilrig <rig> [part]` | Сбрасывает нефтяные платформы, см. [ниже](#resetoilrig). | | `Creative.ResetOilrig` |

## Базы {#bases}

| Команда | Что делает | RCON | Разрешение |
| --- | --- | :-: | --- |
| `/getnearestbase [X Y Z]` | Говорит, чья база ближе всего. | ✓ | `Bases.View` |
| `/gotonearestbase [X Y Z]` | Телепортирует вас к ней. | | `Map.TeleportToBase` |
| `/killnearestbase [X Y Z]` | Уничтожает её. PalDefender сначала её сохраняет. | ✓ | `Bases.DestroyBase` |
| `/storebase [meters] [X Y]` | [Сохраняет](bases.md) ближайшую базу. | ✓ | `Bases.Store` |
| `/storedbases` | Показывает 10 последних сохранённых баз. | ✓ | `Bases.ViewStored` |
| `/putbackbase <number or last> [force]` | Восстанавливает сохранённую базу. | ✓ | `Bases.PutBack` |
| `/placebase <number or last> [degrees] [items] [force]` | Ставит копию там, где вы стоите, для вашей гильдии. | | `Bases.PlaceCopy` |
| `/findbases …` | Находит базы, которыми никто не пользуется, см. [ниже](#findbases). | ✓ | `Commands.UseOthers` |
| `/exportguilds` | Записывает все гильдии в `PalDefender/guildexport.json`. | ✓ | `Commands.UseOthers` |

## Сервер {#server}

| Команда | Что делает | RCON | Разрешение |
| --- | --- | :-: | --- |
| `/version` | Показывает версии игры и PalDefender. | ✓ | `Server.View` |
| `/reloadcfg` | Перечитывает настройки, белый список и баны. | ✓ | `Commands.UseOthers` |
| `/pgbroadcast <message>` | Пишет всем в чат. | ✓ | `Messages.Broadcast` |
| `/alert <message>` | Показывает всем крупное оповещение. | ✓ | `Messages.Alert` |
| `/send <type> <player> <message>` | Пишет одному игроку: `msg`, `log`, `ilog`, `vilog` или `alert`. | ✓ | `Messages.SendToPlayer` |
| `/settime <hour>` | Задаёт время: от `0` до `23`, `day` или `night`. | ✓ | `Commands.UseOthers` |
| `/togglepvp` | Включает или выключает PvP до перезапуска сервера. | | `Commands.UseOthers` |
| `/setting …` | Читает и меняет настройки запущенной игры, см. [ниже](#setting). | ✓ | `Commands.UseOthers` |
| `/setadmin <player>` | Делает игрока админом игры или забирает эти права. Действует, пока игрок не выйдет. | ✓ | `Commands.UseOthers` |
| `/addadminip <address>` | Добавляет адрес в `adminIPs`. | ✓ | `Commands.UseOthers` |
| `/iwantplayerlist` | Показывает id всех игроков в меню игры. | ✓ | `Commands.UseOthers` |
| `/gettechids`, `/getskinids` | Показывает id технологий или скинов. | ✓ | `Commands.UseOthers` |
| `/getrconcmds` | Показывает команды для RCON. | только | |

![Оповещение](../../assets/server/alert.webp)

## Для себя {#self}

| Команда | Что делает | Разрешение |
| --- | --- | --- |
| `/godmode [on or off]` | Вам ничто не вредит, и еда не нужна. | `Cheats.GodMode` |
| `/admingun`, `/agun` | Выдаёт оружие, которое уничтожает всё, во что попадает. Оно исчезает, когда вы умираете или выходите. Чтобы вместе с сундуком удалить и его содержимое, стреляйте пригнувшись. | `Commands.UseOthers` |
| `/bypass [on or off]` | Отключает для вас [правила зон и правила для игроков](zones-and-rules.md#bypass). | `Zones.Bypass`, `Rules.Bypass` |
| `/adminlogout` | Снимает с вас права админа. | |

## Подробнее о некоторых командах {#more-about-some-commands}

### /tp {#tp}

| Команда | Кто куда попадает |
| --- | --- |
| `/tp <player>` | Вы — к игроку |
| `/tp <player> <player>` | Первый игрок — ко второму |
| `/tp <X> <Y> [Z]` | Вы — в это место на карте |
| `/tp <player> <X> <Y> [Z]` | Игрок — в это место |
| `/tp home` | Вы — на ближайшую базу вашей гильдии |
| `/tp oilrig`, `/tp oilrig:Lv60` | Вы — на нефтяную платформу: `Lv30`, `Lv55` или `Lv60` |

Без `Z` PalDefender сам ищет поверхность земли.

### /deletepals {#deletepals}

!!! danger "Без фильтра удаляются все Палы игрока"
    Если PalDefender не понял фильтр, он ничего не удаляет.

| Фильтр | Пример |
| --- | --- |
| `ID` | `ID Anubis, PinkLizard` |
| `Nick` | `Nick Fluffy` |
| `Gender` | `Gender male` |
| `Level`, `Rank` | `Level>10`, `Rank<=3`, `Level!=50` |
| `Lucky` | `Lucky true` |
| `Passives` | `Passives CraftSpeed_up1,Rare` |
| `Limit` | `Limit 3` удаляет не больше трёх |

```text
/deletepals steam_76561190000000000 ID Anubis Level<20 Limit 3
```

### /resetoilrig {#resetoilrig}

`<rig>` — это `lv30`, `lv55`, `lv60` или `all`. `[part]` — это `cannons`, `gastanks`, `enemies` или `helicopter`; без него вся платформа начинается заново. `/resetoilrig launchers` заново ставит уничтоженные ракетные установки открытого мира, чего сама игра никогда не делает.

Игроки, которые находятся на платформе, увидят новый газовый баллон, только когда уйдут и вернутся.

### /findbases {#findbases}

```text
/findbases [empty|inactive|unused|all] [days=30] [builds<=5]
/findbases visit inactive days=14
/findbases next
/findbases kill next
```

`visit` переносит вас к первой найденной базе, `next` — к следующей, а `kill` уничтожает ту, которую вы осматриваете. В окне то же самое делается списком, см. [неактивные базы](bases.md#inactive).

### /setting {#setting}

```text
/setting list death
/setting PalDeathPenaltyTime get
/setting PalDeathPenaltyTime set 10
```

Команда меняет только запущенную игру, после перезапуска изменения пропадают. В игре у игроков может отображаться старое значение. Для постоянных изменений используйте `PalWorldSettings.ini`.

### Яйца {#eggs}

Яйцо называется `PalEgg_`, затем его стихия и размер от `01` до `05`, например `PalEgg_Dragon_05`. Стихии: `Normal`, `Fire`, `Water`, `Leaf`, `Electricity`, `Ice`, `Earth`, `Dark` и `Dragon`.

### Статуи Лифманка {#relics}

`CapturePower`, `HungerReduction`, `SwimSpeed`, `FoodDecayReduction`, `JumpPower`, `GliderSpeed`, `ClimbSpeed`, `StatusAilmentResist`, `StaminaReduction`, `SphereHoming`, `ExpBonus`, `RainbowPassiveRate`, `MoveSpeed`
