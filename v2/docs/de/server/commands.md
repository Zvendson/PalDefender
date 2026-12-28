# Befehle

Schreib Befehle in den Chat des Spiels, oder sende sie ohne den Schrägstrich über [RCON](rcon.md).

- `<this>` ist nötig, `[this]` kannst du weglassen.
- **Player** steht für eine UserId wie `steam_76561190000000000` oder `gdk_2535400000000000`, oder für eine PlayerUId. `/iwantplayerlist` zeigt sie in der Spielerliste des Spiels, und auch im Profil im Fenster stehen sie.
- **RCON** sagt, ob ein Befehl auch dort funktioniert. RCON hat keine Figur im Spiel und braucht deshalb immer einen Ort oder einen Spieler.
- **Berechtigung** ist das, was eine [Rolle](roles.md) für den Befehl braucht.

!!! tip "Wo finde ich die IDs?"
    [paldeck.cc](https://paldeck.cc/) listet die IDs von [Gegenständen](https://paldeck.cc/items), [Pals](https://paldeck.cc/pals), [Technologien](https://paldeck.cc/technology), [Gebäuden](https://paldeck.cc/buildings), [Passivfähigkeiten](https://paldeck.cc/passives) und [Fähigkeiten](https://paldeck.cc/skills) auf. Im Fenster wählst du alles über seinen Namen.

![Antworten von PalDefender im Chat](../../assets/server/chat.png)

## Für alle Spieler {#players}

| Befehl | Was es tut |
| --- | --- |
| `/w <player> <message>`, `/whisper` | Schreibt nur einem Spieler. Hier geht auch der Name. |
| `/r <message>`, `/reply` | Antwortet dem, der dir zuletzt geschrieben hat. |
| `/report <player> <reason>` | Meldet einen Spieler den Admins. |
| `/setlogin <password>` | Für Spieler mit einer Rolle: legt das Passwort fest. |
| `/login <password>` | Für Spieler mit einer Rolle: meldet dich an. |
| `/adminlogin <password>` | Meldet dich mit dem Admin-Passwort des Servers an, wie `/AdminPassword`. |

## Moderation {#moderation}

| Befehl | Was es tut | RCON | Berechtigung |
| --- | --- | :-: | --- |
| `/kick <player> [reason]` | Kickt einen Spieler. | ✓ | `Players.Kick` |
| `/ban <player> [reason]` | Bannt einen Spieler dauerhaft. | ✓ | `Players.Ban` |
| `/tempban <player> <length> [reason]` | Bannt auf Zeit, zum Beispiel für `30m`, `12h`, `7d` oder `2w`. | ✓ | `Players.Ban` |
| `/ipban <player> [reason]` | Bannt die IP-Adresse eines Spielers, der online ist. | ✓ | `Players.Ban` |
| `/banip <address>` | Bannt eine IP-Adresse. | ✓ | `Players.Ban` |
| `/unban <player> [reason]` | Hebt einen Bann auf. | ✓ | `Players.Unban` |
| `/unbanip <address>` | Hebt den Bann einer IP-Adresse auf. | ✓ | `Players.Unban` |
| `/getip <player>` | Zeigt die IP-Adresse eines Spielers. | ✓ | `Players.ViewIdentity` |
| `/whitelist_add <player>` | Setzt einen Spieler auf die Whitelist. | ✓ | `Whitelist.Add` |
| `/whitelist_remove <player>` | Nimmt einen Spieler von der Whitelist. | ✓ | `Whitelist.Remove` |
| `/whitelist_get` | Zeigt die Whitelist. | ✓ | `Whitelist.View` |
| `/spectate` | Schaltet den Zuschauermodus des Spiels ein. | | `Commands.UseOthers` |
| `/imcheater` | Probiert an dir selbst aus, was mit Cheatern passiert. | | `Commands.UseOthers` |

## Spieler {#characters}

| Befehl | Was es tut | RCON | Berechtigung |
| --- | --- | :-: | --- |
| `/tp …` | Teleportiert, siehe [unten](#tp). | ✓ | `Players.TeleportTo`, `Players.Bring`, `Map.TeleportToPoint` |
| `/getpos [player]` | Zeigt, wo du oder ein Spieler steht. | ✓ | `Map.View` |
| `/hurt <player> <amount> [attacker]` | Nimmt Lebenspunkte: Punkte wie `50` oder einen Anteil wie `25%`. | ✓ | `Players.Hurt` |
| `/kill <player> [attacker]` | Tötet einen Spieler. | ✓ | `Players.Kill` |
| `/give_exp <player> <amount>` | Gibt Erfahrung. | ✓ | `Players.GiveExp` |
| `/givestats <player> [amount]` | Gibt freie Statuspunkte. Eine negative Zahl nimmt sie weg. | ✓ | `Players.ChangeStatusPoints` |
| `/givetechpoints <player> [amount]` | Gibt Technologiepunkte. | ✓ | `Players.ChangeTechnologyPoints` |
| `/givebosstechpoints <player> [amount]` | Gibt antike Technologiepunkte. | ✓ | `Players.ChangeAncientPoints` |
| `/learntech <player> <technology>` | Bringt eine Technologie bei, oder mit `all` alle. | ✓ | `Players.LearnTechnology` |
| `/unlearntech <player> <technology>` | Nimmt eine Technologie weg, oder mit `all` alle. | ✓ | `Players.ForgetTechnology` |
| `/renameplayer <player> <name>` | Gibt einem Spieler einen anderen Namen. | ✓ | `Commands.UseOthers` |
| `/setguildleader <player>` | Macht einen Spieler zum Gildenmeister seiner Gilde. | ✓ | `Guilds.SetRank` |

Diese tun dasselbe für dich selbst und brauchen keinen Spieler: `/giveme_exp`, `/givemestats`, `/givemetechpoints`, `/givemebosstechpoints`.

## Gegenstände {#items}

| Befehl | Was es tut | RCON | Berechtigung |
| --- | --- | :-: | --- |
| `/give <player> <item> [amount]` | Gibt einen Gegenstand. | ✓ | `Players.GiveItem` |
| `/giveitems <player> <item>[:<amount>] …` | Gibt mehrere Gegenstände, zum Beispiel `Wood:50 Stone:20`. | ✓ | `Players.GiveItem` |
| `/giveme <item> [amount]` | Gibt dir selbst einen Gegenstand. | | `Players.GiveItem` |
| `/delitem <player> <item> [amount]` | Löscht einen Gegenstand. `all` löscht alle davon. | ✓ | `Players.DeleteItem` |
| `/delitems <player> <item>[:<amount>] …` | Löscht mehrere Gegenstände. | ✓ | `Players.DeleteItem` |
| `/clearinv <player> <container> …` | Leert `items`, `keyitems`, `armor`, `weapons`, `food`, `dropslot` oder `all`. | ✓ | `Players.DeleteItem` |
| `/give_relic <player> <type> [amount]` | Gibt Lifmunk-Statuetten einer [Art](#relics). | ✓ | `Players.SetRelic` |
| `/giveme_relic <type> [amount]` | Gibt dir selbst Lifmunk-Statuetten. | | `Players.SetRelic` |

## Pals {#pals}

| Befehl | Was es tut | RCON | Berechtigung |
| --- | --- | :-: | --- |
| `/givepal <player> <Pal> [level]` | Gibt einen Pal. | ✓ | `Players.GivePal` |
| `/givemepal <Pal> [level]` | Gibt dir selbst einen Pal. | | `Players.GivePal` |
| `/givepal_j <player> <template>` | Gibt einen Pal aus einer [Vorlage](pal-templates.md). | ✓ | `Players.GivePal` |
| `/givemepal_j <template>` | Gibt dir selbst einen Pal aus einer Vorlage. | | `Players.GivePal` |
| `/giveegg <player> <egg> <Pal> [level]` | Gibt ein [Ei](#eggs) mit diesem Pal darin. | ✓ | `Players.GiveEgg` |
| `/givemeegg <egg> <Pal> [level]` | Gibt dir selbst ein solches Ei. | | `Players.GiveEgg` |
| `/giveegg_j <player> <egg> <template> [level]` | Gibt ein Ei mit einem Pal aus einer Vorlage. | ✓ | `Players.GiveEgg` |
| `/givemeegg_j <egg> <template> [level]` | Gibt dir selbst ein solches Ei. | | `Players.GiveEgg` |
| `/jetragon`, `/catwaifu` | Gibt dir selbst einen sehr starken Jetragon oder einen Pal, der deine Figur stärker macht. | | `Players.GivePal` |
| `/exportpals [player]` | Speichert alle Pals eines Spielers als Vorlagen. | ✓ | `Commands.UseOthers` |
| `/deletepals <player> [filter]` | Löscht Pals, siehe [unten](#deletepals). | ✓ | `Players.DeletePal` |

## Erscheinen lassen {#spawning}

| Befehl | Was es tut | RCON | Berechtigung |
| --- | --- | :-: | --- |
| `/spawnpal <Pal> [X Y Z] [level]` | Lässt einen Pal in deiner Nähe oder an einem Ort erscheinen. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex <Pal> [X Y Z] [level]` | Dasselbe, und zählt, wer wie viel Schaden macht. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_j <template> [X Y Z]` | Lässt einen Pal aus einer [Vorlage](pal-templates.md) erscheinen. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex_j <template> [X Y Z]` | Dasselbe, und zählt den Schaden. | ✓ | `Creative.SpawnPal` |
| `/spawnnpc <NPC> [X Y Z] [level]` | Lässt einen NPC erscheinen. | ✓ | `Creative.SpawnNpc` |
| `/summon <file>` | Führt eine [Beschwörung](summons.md) mit ihren Belohnungen aus. | ✓ | `Creative.Summon` |
| `/resetoilrig <rig> [part]` | Setzt Bohrinseln zurück, siehe [unten](#resetoilrig). | | `Creative.ResetOilrig` |

## Lager {#bases}

| Befehl | Was es tut | RCON | Berechtigung |
| --- | --- | :-: | --- |
| `/getnearestbase [X Y Z]` | Sagt, wem das nächste Lager gehört. | ✓ | `Bases.View` |
| `/gotonearestbase [X Y Z]` | Teleportiert dich dorthin. | | `Map.TeleportToBase` |
| `/killnearestbase [X Y Z]` | Zerstört es. PalDefender sichert es vorher. | ✓ | `Bases.DestroyBase` |
| `/storebase [meters] [X Y]` | [Sichert](bases.md) das nächste Lager. | ✓ | `Bases.Store` |
| `/storedbases` | Listet die 10 neuesten gesicherten Lager auf. | ✓ | `Bases.ViewStored` |
| `/putbackbase <number or last> [force]` | Setzt ein gesichertes Lager zurück. | ✓ | `Bases.PutBack` |
| `/placebase <number or last> [degrees] [items] [force]` | Stellt dort, wo du stehst, eine Kopie für deine Gilde auf. | | `Bases.PlaceCopy` |
| `/findbases …` | Findet Lager, die niemand benutzt, siehe [unten](#findbases). | ✓ | `Commands.UseOthers` |
| `/exportguilds` | Schreibt alle Gilden in `PalDefender/guildexport.json`. | ✓ | `Commands.UseOthers` |

## Server {#server}

| Befehl | Was es tut | RCON | Berechtigung |
| --- | --- | :-: | --- |
| `/version` | Zeigt die Versionen des Spiels und von PalDefender. | ✓ | `Server.View` |
| `/reloadcfg` | Liest die Einstellungen, die Whitelist und die Banns neu ein. | ✓ | `Commands.UseOthers` |
| `/pgbroadcast <message>` | Schreibt allen im Chat. | ✓ | `Messages.Broadcast` |
| `/alert <message>` | Zeigt allen einen großen Hinweis. | ✓ | `Messages.Alert` |
| `/send <type> <player> <message>` | Schreibt einem Spieler: `msg`, `log`, `ilog`, `vilog` oder `alert`. | ✓ | `Messages.SendToPlayer` |
| `/settime <hour>` | Stellt die Uhrzeit ein: `0` bis `23`, `day` oder `night`. | ✓ | `Commands.UseOthers` |
| `/togglepvp` | Schaltet PvP ein oder aus, bis der Server neu startet. | | `Commands.UseOthers` |
| `/setting …` | Liest und ändert Einstellungen des laufenden Spiels, siehe [unten](#setting). | ✓ | `Commands.UseOthers` |
| `/setadmin <player>` | Macht einen Spieler zum Admin des Spiels oder nimmt es zurück. Es endet, wenn er den Server verlässt. | ✓ | `Commands.UseOthers` |
| `/addadminip <address>` | Fügt `adminIPs` eine Adresse hinzu. | ✓ | `Commands.UseOthers` |
| `/iwantplayerlist` | Zeigt die IDs aller Spieler im Menü des Spiels. | ✓ | `Commands.UseOthers` |
| `/gettechids`, `/getskinids` | Listet die IDs von Technologien oder Skins auf. | ✓ | `Commands.UseOthers` |
| `/getrconcmds` | Listet die Befehle für RCON auf. | nur | |

![Eine Warnmeldung](../../assets/server/alert.webp)

## Du selbst {#self}

| Befehl | Was es tut | Berechtigung |
| --- | --- | --- |
| `/godmode [on or off]` | Nichts verletzt dich, und du brauchst keine Nahrung. | `Cheats.GodMode` |
| `/admingun`, `/agun` | Gibt dir eine Waffe, die alles zerstört, was sie trifft. Sie verschwindet, wenn du stirbst oder den Server verlässt. Duck dich, während du auf eine Truhe schießt, um auch ihren Inhalt zu löschen. | `Commands.UseOthers` |
| `/bypass [on or off]` | Schaltet die [Regeln von Zonen und die Spielerregeln](zones-and-rules.md#bypass) für dich aus. | `Zones.Bypass`, `Rules.Bypass` |
| `/adminlogout` | Beendet deine Admin-Rechte. | |

## Mehr zu einigen Befehlen {#more-about-some-commands}

### /tp {#tp}

| Befehl | Wer wohin kommt |
| --- | --- |
| `/tp <player>` | Du, zum Spieler |
| `/tp <player> <player>` | Der erste Spieler, zum zweiten |
| `/tp <X> <Y> [Z]` | Du, an diesen Ort auf der Karte |
| `/tp <player> <X> <Y> [Z]` | Der Spieler, an diesen Ort |
| `/tp home` | Du, zum nächsten Lager deiner Gilde |
| `/tp oilrig`, `/tp oilrig:Lv60` | Du, zu einer Bohrinsel: `Lv30`, `Lv55` oder `Lv60` |

Ohne `Z` sucht PalDefender den Boden.

### /deletepals {#deletepals}

!!! danger "Ohne Filter werden alle Pals des Spielers gelöscht"
    Ein Filter, den PalDefender nicht versteht, löscht nichts.

| Filter | Beispiel |
| --- | --- |
| `ID` | `ID Anubis, PinkLizard` |
| `Nick` | `Nick Fluffy` |
| `Gender` | `Gender male` |
| `Level`, `Rank` | `Level>10`, `Rank<=3`, `Level!=50` |
| `Lucky` | `Lucky true` |
| `Passives` | `Passives CraftSpeed_up1,Rare` |
| `Limit` | `Limit 3` löscht höchstens drei |

```text
/deletepals steam_76561190000000000 ID Anubis Level<20 Limit 3
```

### /resetoilrig {#resetoilrig}

`<rig>` ist `lv30`, `lv55`, `lv60` oder `all`. `[part]` ist `cannons`, `gastanks`, `enemies` oder `helicopter`; ohne diese Angabe beginnt die ganze Bohrinsel von vorn. `/resetoilrig launchers` stellt die zerstörten Raketenwerfer der offenen Welt wieder auf, was das Spiel nie tut.

Spieler, die gerade an der Bohrinsel sind, sehen einen neuen Gastank erst, nachdem sie weg waren.

### /findbases {#findbases}

```text
/findbases [empty|inactive|unused|all] [days=30] [builds<=5]
/findbases visit inactive days=14
/findbases next
/findbases kill next
```

`visit` bringt dich zum ersten gefundenen Lager, `next` zum nächsten, und `kill` zerstört das, das du dir gerade ansiehst. Das Fenster macht dasselbe mit einer Liste, siehe [inaktive Lager](bases.md#inactive).

### /setting {#setting}

```text
/setting list death
/setting PalDeathPenaltyTime get
/setting PalDeathPenaltyTime set 10
```

Das ändert nur das laufende Spiel und ist nach einem Neustart weg. Bei den Spielern zeigt das Spiel vielleicht noch den alten Wert. Für dauerhafte Änderungen nimm `PalWorldSettings.ini`.

### Eier {#eggs}

Ein Ei heißt `PalEgg_`, dann folgen sein Element und seine Größe von `01` bis `05`, zum Beispiel `PalEgg_Dragon_05`. Die Elemente sind `Normal`, `Fire`, `Water`, `Leaf`, `Electricity`, `Ice`, `Earth`, `Dark` und `Dragon`.

### Lifmunk-Statuetten {#relics}

`CapturePower`, `HungerReduction`, `SwimSpeed`, `FoodDecayReduction`, `JumpPower`, `GliderSpeed`, `ClimbSpeed`, `StatusAilmentResist`, `StaminaReduction`, `SphereHoming`, `ExpBonus`, `RainbowPassiveRate`, `MoveSpeed`
