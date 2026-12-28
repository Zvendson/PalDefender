# Komendy

Wpisuj komendy na czacie gry albo wysyłaj je przez [RCON](rcon.md) bez ukośnika.

- `<this>` jest wymagane, `[this]` można pominąć.
- **Gracz** to UserId, na przykład `steam_76561190000000000` lub `gdk_2535400000000000`, albo PlayerUId. `/iwantplayerlist` pokazuje je na liście graczy w grze, a w oknie zobaczysz je w profilu.
- **RCON** mówi, czy komenda działa także tam. RCON nie ma postaci w grze, więc zawsze potrzebuje miejsca lub gracza.
- **Uprawnienie** to coś, czego [rola](roles.md) potrzebuje do danej komendy.

!!! tip "Gdzie znajdę id?"
    [paldeck.cc](https://paldeck.cc/) zawiera listy id: [przedmioty](https://paldeck.cc/items), [Pale](https://paldeck.cc/pals), [technologie](https://paldeck.cc/technology), [budowle](https://paldeck.cc/buildings), [umiejętności pasywne](https://paldeck.cc/passives) i [umiejętności](https://paldeck.cc/skills). W oknie wybierasz wszystko po nazwie.

![Odpowiedzi PalDefender na czacie](../../assets/server/chat.png)

## Dla każdego gracza {#players}

| Komenda | Co robi |
| --- | --- |
| `/w <player> <message>`, `/whisper` | Pisze tylko do jednego gracza. Tutaj działa też nazwa. |
| `/r <message>`, `/reply` | Odpowiada ostatniej osobie, która do ciebie napisała. |
| `/report <player> <reason>` | Zgłasza gracza adminom. |
| `/setlogin <password>` | Dla graczy z rolą: ustawia hasło. |
| `/login <password>` | Dla graczy z rolą: loguje. |
| `/adminlogin <password>` | Loguje hasłem admina serwera, tak jak `/AdminPassword`. |

## Moderacja {#moderation}

| Komenda | Co robi | RCON | Uprawnienie |
| --- | --- | :-: | --- |
| `/kick <player> [reason]` | Wyrzuca gracza. | ✓ | `Players.Kick` |
| `/ban <player> [reason]` | Banuje gracza na stałe. | ✓ | `Players.Ban` |
| `/tempban <player> <length> [reason]` | Banuje na pewien czas, na przykład `30m`, `12h`, `7d` lub `2w`. | ✓ | `Players.Ban` |
| `/ipban <player> [reason]` | Banuje adres IP gracza, który jest online. | ✓ | `Players.Ban` |
| `/banip <address>` | Banuje adres IP. | ✓ | `Players.Ban` |
| `/unban <player> [reason]` | Zdejmuje bana. | ✓ | `Players.Unban` |
| `/unbanip <address>` | Zdejmuje bana z adresu IP. | ✓ | `Players.Unban` |
| `/getip <player>` | Pokazuje adres IP gracza. | ✓ | `Players.ViewIdentity` |
| `/whitelist_add <player>` | Dodaje gracza do białej listy. | ✓ | `Whitelist.Add` |
| `/whitelist_remove <player>` | Usuwa gracza z białej listy. | ✓ | `Whitelist.Remove` |
| `/whitelist_get` | Pokazuje białą listę. | ✓ | `Whitelist.View` |
| `/spectate` | Włącza tryb widza wbudowany w grę. | | `Commands.UseOthers` |
| `/imcheater` | Sprawdza na tobie, co spotyka oszustów. | | `Commands.UseOthers` |

## Gracze {#characters}

| Komenda | Co robi | RCON | Uprawnienie |
| --- | --- | :-: | --- |
| `/tp …` | Teleportuje, zobacz [niżej](#tp). | ✓ | `Players.TeleportTo`, `Players.Bring`, `Map.TeleportToPoint` |
| `/getpos [player]` | Pokazuje, gdzie stoisz ty lub inny gracz. | ✓ | `Map.View` |
| `/hurt <player> <amount> [attacker]` | Odbiera zdrowie: punkty, na przykład `50`, albo część, na przykład `25%`. | ✓ | `Players.Hurt` |
| `/kill <player> [attacker]` | Zabija gracza. | ✓ | `Players.Kill` |
| `/give_exp <player> <amount>` | Daje doświadczenie. | ✓ | `Players.GiveExp` |
| `/givestats <player> [amount]` | Daje niewykorzystane punkty statystyk. Liczba ujemna je zabiera. | ✓ | `Players.ChangeStatusPoints` |
| `/givetechpoints <player> [amount]` | Daje Punkty Technologii. | ✓ | `Players.ChangeTechnologyPoints` |
| `/givebosstechpoints <player> [amount]` | Daje punkty starożytnej technologii. | ✓ | `Players.ChangeAncientPoints` |
| `/learntech <player> <technology>` | Uczy technologii albo wszystkich (`all`). | ✓ | `Players.LearnTechnology` |
| `/unlearntech <player> <technology>` | Zabiera technologię albo wszystkie (`all`). | ✓ | `Players.ForgetTechnology` |
| `/renameplayer <player> <name>` | Nadaje graczowi inną nazwę. | ✓ | `Commands.UseOthers` |
| `/setguildleader <player>` | Czyni gracza mistrzem jego gildii. | ✓ | `Guilds.SetRank` |

Te robią to samo dla ciebie i nie wymagają podania gracza: `/giveme_exp`, `/givemestats`, `/givemetechpoints`, `/givemebosstechpoints`.

## Przedmioty {#items}

| Komenda | Co robi | RCON | Uprawnienie |
| --- | --- | :-: | --- |
| `/give <player> <item> [amount]` | Daje przedmiot. | ✓ | `Players.GiveItem` |
| `/giveitems <player> <item>[:<amount>] …` | Daje kilka przedmiotów, na przykład `Wood:50 Stone:20`. | ✓ | `Players.GiveItem` |
| `/giveme <item> [amount]` | Daje przedmiot tobie. | | `Players.GiveItem` |
| `/delitem <player> <item> [amount]` | Usuwa przedmiot. `all` usuwa wszystkie sztuki. | ✓ | `Players.DeleteItem` |
| `/delitems <player> <item>[:<amount>] …` | Usuwa kilka przedmiotów. | ✓ | `Players.DeleteItem` |
| `/clearinv <player> <container> …` | Opróżnia `items`, `keyitems`, `armor`, `weapons`, `food`, `dropslot` lub `all`. | ✓ | `Players.DeleteItem` |
| `/give_relic <player> <type> [amount]` | Daje posążki danego [rodzaju](#relics). | ✓ | `Players.SetRelic` |
| `/giveme_relic <type> [amount]` | Daje posążki tobie. | | `Players.SetRelic` |

## Pale {#pals}

| Komenda | Co robi | RCON | Uprawnienie |
| --- | --- | :-: | --- |
| `/givepal <player> <Pal> [level]` | Daje Pala. | ✓ | `Players.GivePal` |
| `/givemepal <Pal> [level]` | Daje Pala tobie. | | `Players.GivePal` |
| `/givepal_j <player> <template>` | Daje Pala z [szablonu](pal-templates.md). | ✓ | `Players.GivePal` |
| `/givemepal_j <template>` | Daje tobie Pala z szablonu. | | `Players.GivePal` |
| `/giveegg <player> <egg> <Pal> [level]` | Daje [jajo](#eggs) z tym Palem w środku. | ✓ | `Players.GiveEgg` |
| `/givemeegg <egg> <Pal> [level]` | Daje takie jajo tobie. | | `Players.GiveEgg` |
| `/giveegg_j <player> <egg> <template> [level]` | Daje jajo z Palem z szablonu. | ✓ | `Players.GiveEgg` |
| `/givemeegg_j <egg> <template> [level]` | Daje takie jajo tobie. | | `Players.GiveEgg` |
| `/jetragon`, `/catwaifu` | Daje tobie bardzo silnego Jetragon albo Pala, który wzmacnia twoją postać. | | `Players.GivePal` |
| `/exportpals [player]` | Zapisuje wszystkie Pale gracza jako szablony. | ✓ | `Commands.UseOthers` |
| `/deletepals <player> [filter]` | Usuwa Pale, zobacz [niżej](#deletepals). | ✓ | `Players.DeletePal` |

## Przywoływanie na mapę {#spawning}

| Komenda | Co robi | RCON | Uprawnienie |
| --- | --- | :-: | --- |
| `/spawnpal <Pal> [X Y Z] [level]` | Przywołuje Pala w pobliżu ciebie lub w danym miejscu. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex <Pal> [X Y Z] [level]` | To samo, a do tego liczy, kto zadaje ile obrażeń. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_j <template> [X Y Z]` | Przywołuje Pala z [szablonu](pal-templates.md). | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex_j <template> [X Y Z]` | To samo, a do tego liczy obrażenia. | ✓ | `Creative.SpawnPal` |
| `/spawnnpc <NPC> [X Y Z] [level]` | Przywołuje NPC. | ✓ | `Creative.SpawnNpc` |
| `/summon <file>` | Uruchamia [przywołanie](summons.md) wraz z nagrodami. | ✓ | `Creative.Summon` |
| `/resetoilrig <rig> [part]` | Resetuje platformy wiertnicze, zobacz [niżej](#resetoilrig). | | `Creative.ResetOilrig` |

## Bazy {#bases}

| Komenda | Co robi | RCON | Uprawnienie |
| --- | --- | :-: | --- |
| `/getnearestbase [X Y Z]` | Mówi, czyja baza jest najbliżej. | ✓ | `Bases.View` |
| `/gotonearestbase [X Y Z]` | Teleportuje cię do niej. | | `Map.TeleportToBase` |
| `/killnearestbase [X Y Z]` | Niszczy ją. PalDefender najpierw ją zachowuje. | ✓ | `Bases.DestroyBase` |
| `/storebase [meters] [X Y]` | [Zachowuje](bases.md) najbliższą bazę. | ✓ | `Bases.Store` |
| `/storedbases` | Wyświetla 10 najnowszych zachowanych baz. | ✓ | `Bases.ViewStored` |
| `/putbackbase <number or last> [force]` | Przywraca zachowaną bazę. | ✓ | `Bases.PutBack` |
| `/placebase <number or last> [degrees] [items] [force]` | Stawia kopię tam, gdzie stoisz, dla twojej gildii. | | `Bases.PlaceCopy` |
| `/findbases …` | Znajduje bazy, z których nikt nie korzysta, zobacz [niżej](#findbases). | ✓ | `Commands.UseOthers` |
| `/exportguilds` | Zapisuje wszystkie gildie do `PalDefender/guildexport.json`. | ✓ | `Commands.UseOthers` |

## Serwer {#server}

| Komenda | Co robi | RCON | Uprawnienie |
| --- | --- | :-: | --- |
| `/version` | Pokazuje wersje gry i PalDefender. | ✓ | `Server.View` |
| `/reloadcfg` | Wczytuje ponownie ustawienia, białą listę i bany. | ✓ | `Commands.UseOthers` |
| `/pgbroadcast <message>` | Pisze do wszystkich na czacie. | ✓ | `Messages.Broadcast` |
| `/alert <message>` | Pokazuje wszystkim duże ogłoszenie. | ✓ | `Messages.Alert` |
| `/send <type> <player> <message>` | Pisze do jednego gracza: `msg`, `log`, `ilog`, `vilog` lub `alert`. | ✓ | `Messages.SendToPlayer` |
| `/settime <hour>` | Ustawia godzinę: od `0` do `23`, `day` lub `night`. | ✓ | `Commands.UseOthers` |
| `/togglepvp` | Włącza lub wyłącza PvP do czasu ponownego uruchomienia serwera. | | `Commands.UseOthers` |
| `/setting …` | Odczytuje i zmienia ustawienia działającej gry, zobacz [niżej](#setting). | ✓ | `Commands.UseOthers` |
| `/setadmin <player>` | Nadaje graczowi uprawnienia admina gry albo je odbiera. Kończą się, gdy gracz wychodzi. | ✓ | `Commands.UseOthers` |
| `/addadminip <address>` | Dodaje adres do `adminIPs`. | ✓ | `Commands.UseOthers` |
| `/iwantplayerlist` | Pokazuje id wszystkich graczy w menu gry. | ✓ | `Commands.UseOthers` |
| `/gettechids`, `/getskinids` | Wyświetla id technologii lub skórek. | ✓ | `Commands.UseOthers` |
| `/getrconcmds` | Wyświetla komendy dla RCON. | tylko | |

![Alert](../../assets/server/alert.webp)

## Ty {#self}

| Komenda | Co robi | Uprawnienie |
| --- | --- | --- |
| `/godmode [on or off]` | Nic cię nie rani i nie potrzebujesz jedzenia. | `Cheats.GodMode` |
| `/admingun`, `/agun` | Daje broń, która niszczy wszystko, w co trafi. Znika, gdy zginiesz lub wyjdziesz. Kucnij, strzelając do skrzyni, aby usunąć także jej zawartość. | `Commands.UseOthers` |
| `/bypass [on or off]` | Wyłącza dla ciebie [zasady stref i zasady dla graczy](zones-and-rules.md#bypass). | `Zones.Bypass`, `Rules.Bypass` |
| `/adminlogout` | Kończy twoje uprawnienia admina. | |

## Więcej o niektórych komendach {#more-about-some-commands}

### /tp {#tp}

| Komenda | Kto i dokąd się przenosi |
| --- | --- |
| `/tp <player>` | Ty, do gracza |
| `/tp <player> <player>` | Pierwszy gracz, do drugiego |
| `/tp <X> <Y> [Z]` | Ty, do tego miejsca na mapie |
| `/tp <player> <X> <Y> [Z]` | Gracz, do tego miejsca |
| `/tp home` | Ty, do najbliższej bazy twojej gildii |
| `/tp oilrig`, `/tp oilrig:Lv60` | Ty, na platformę wiertniczą: `Lv30`, `Lv55` lub `Lv60` |

Bez `Z` PalDefender sam szuka podłoża.

### /deletepals {#deletepals}

!!! danger "Bez filtra usuwane są wszystkie Pale gracza"
    Filtr, którego PalDefender nie rozumie, nie usuwa niczego.

| Filtr | Przykład |
| --- | --- |
| `ID` | `ID Anubis, PinkLizard` |
| `Nick` | `Nick Fluffy` |
| `Gender` | `Gender male` |
| `Level`, `Rank` | `Level>10`, `Rank<=3`, `Level!=50` |
| `Lucky` | `Lucky true` |
| `Passives` | `Passives CraftSpeed_up1,Rare` |
| `Limit` | `Limit 3` usuwa najwyżej trzy |

```text
/deletepals steam_76561190000000000 ID Anubis Level<20 Limit 3
```

### /resetoilrig {#resetoilrig}

`<rig>` to `lv30`, `lv55`, `lv60` lub `all`. `[part]` to `cannons`, `gastanks`, `enemies` lub `helicopter`; bez tego cała platforma zaczyna od nowa. `/resetoilrig launchers` stawia ponownie zniszczone wyrzutnie rakiet w otwartym świecie, czego gra nigdy nie robi.

Gracze, którzy są na platformie, zobaczą nowy zbiornik gazu dopiero po oddaleniu się.

### /findbases {#findbases}

```text
/findbases [empty|inactive|unused|all] [days=30] [builds<=5]
/findbases visit inactive days=14
/findbases next
/findbases kill next
```

`visit` przenosi cię do pierwszej znalezionej bazy, `next` do następnej, a `kill` niszczy tę, którą oglądasz. Okno robi to samo za pomocą listy, zobacz [nieaktywne bazy](bases.md#inactive).

### /setting {#setting}

```text
/setting list death
/setting PalDeathPenaltyTime get
/setting PalDeathPenaltyTime set 10
```

Zmienia tylko działającą grę i znika po ponownym uruchomieniu. Gry graczy mogą pokazywać starą wartość. Do trwałych zmian użyj `PalWorldSettings.ini`.

### Jaja {#eggs}

Nazwa jaja to `PalEgg_`, żywioł i rozmiar od `01` do `05`, na przykład `PalEgg_Dragon_05`. Żywioły to `Normal`, `Fire`, `Water`, `Leaf`, `Electricity`, `Ice`, `Earth`, `Dark` i `Dragon`.

### Posążki {#relics}

`CapturePower`, `HungerReduction`, `SwimSpeed`, `FoodDecayReduction`, `JumpPower`, `GliderSpeed`, `ClimbSpeed`, `StatusAilmentResist`, `StaminaReduction`, `SphereHoming`, `ExpBonus`, `RainbowPassiveRate`, `MoveSpeed`
