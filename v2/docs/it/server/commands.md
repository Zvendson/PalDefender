# Comandi

Scrivi i comandi nella chat del gioco, o inviali tramite [RCON](rcon.md) senza la barra.

- `<this>` è obbligatorio, `[this]` si può omettere.
- **Giocatore** indica uno UserId come `steam_76561190000000000` o `gdk_2535400000000000`, oppure un PlayerUId. `/iwantplayerlist` li mostra nell'elenco dei giocatori del gioco, e li trovi anche in un profilo nella finestra.
- **RCON** dice se un comando funziona anche lì. RCON non ha un personaggio nel gioco, quindi ha sempre bisogno di un luogo o di un giocatore.
- **Permesso** è ciò che serve a un [ruolo](roles.md) per il comando.

!!! tip "Dove trovo gli id?"
    [paldeck.cc](https://paldeck.cc/) elenca gli id di [oggetti](https://paldeck.cc/items), [Pal](https://paldeck.cc/pals), [tecnologie](https://paldeck.cc/technology), [edifici](https://paldeck.cc/buildings), [abilità passive](https://paldeck.cc/passives) e [abilità](https://paldeck.cc/skills). Nella finestra scegli tutto per nome.

![Le risposte di PalDefender nella chat](../../assets/server/chat.png)

## Per ogni giocatore {#players}

| Comando | Cosa fa |
| --- | --- |
| `/w <player> <message>`, `/whisper` | Scrive a un solo giocatore. Qui funziona anche il nome. |
| `/r <message>`, `/reply` | Risponde all'ultimo che ti ha scritto. |
| `/report <player> <reason>` | Segnala un giocatore agli admin. |
| `/setlogin <password>` | Per i giocatori con un ruolo: sceglie la password. |
| `/login <password>` | Per i giocatori con un ruolo: effettua l'accesso. |
| `/adminlogin <password>` | Effettua l'accesso con la password admin del server, come `/AdminPassword`. |

## Moderazione {#moderation}

| Comando | Cosa fa | RCON | Permesso |
| --- | --- | :-: | --- |
| `/kick <player> [reason]` | Espelle un giocatore. | ✓ | `Players.Kick` |
| `/ban <player> [reason]` | Banna un giocatore per sempre. | ✓ | `Players.Ban` |
| `/tempban <player> <length> [reason]` | Banna per un certo tempo, come `30m`, `12h`, `7d` o `2w`. | ✓ | `Players.Ban` |
| `/ipban <player> [reason]` | Banna l'indirizzo IP di un giocatore online. | ✓ | `Players.Ban` |
| `/banip <address>` | Banna un indirizzo IP. | ✓ | `Players.Ban` |
| `/unban <player> [reason]` | Revoca un ban. | ✓ | `Players.Unban` |
| `/unbanip <address>` | Revoca il ban di un indirizzo IP. | ✓ | `Players.Unban` |
| `/getip <player>` | Mostra l'indirizzo IP di un giocatore. | ✓ | `Players.ViewIdentity` |
| `/whitelist_add <player>` | Mette un giocatore nella whitelist. | ✓ | `Whitelist.Add` |
| `/whitelist_remove <player>` | Toglie un giocatore dalla whitelist. | ✓ | `Whitelist.Remove` |
| `/whitelist_get` | Mostra la whitelist. | ✓ | `Whitelist.View` |
| `/spectate` | Attiva la modalità spettatore del gioco. | | `Commands.UseOthers` |
| `/imcheater` | Prova su di te cosa succede a chi bara. | | `Commands.UseOthers` |

## Giocatori {#characters}

| Comando | Cosa fa | RCON | Permesso |
| --- | --- | :-: | --- |
| `/tp …` | Teletrasporta, vedi [sotto](#tp). | ✓ | `Players.TeleportTo`, `Players.Bring`, `Map.TeleportToPoint` |
| `/getpos [player]` | Mostra dove ti trovi tu o dove si trova un giocatore. | ✓ | `Map.View` |
| `/hurt <player> <amount> [attacker]` | Toglie salute: punti come `50`, o una percentuale come `25%`. | ✓ | `Players.Hurt` |
| `/kill <player> [attacker]` | Uccide un giocatore. | ✓ | `Players.Kill` |
| `/give_exp <player> <amount>` | Dà esperienza. | ✓ | `Players.GiveExp` |
| `/givestats <player> [amount]` | Dà punti statistica non usati. Un numero negativo li toglie. | ✓ | `Players.ChangeStatusPoints` |
| `/givetechpoints <player> [amount]` | Dà punti tecnologia. | ✓ | `Players.ChangeTechnologyPoints` |
| `/givebosstechpoints <player> [amount]` | Dà punti tecnologia antica. | ✓ | `Players.ChangeAncientPoints` |
| `/learntech <player> <technology>` | Insegna una tecnologia, o tutte con `all`. | ✓ | `Players.LearnTechnology` |
| `/unlearntech <player> <technology>` | Toglie una tecnologia, o tutte con `all`. | ✓ | `Players.ForgetTechnology` |
| `/renameplayer <player> <name>` | Dà un altro nome a un giocatore. | ✓ | `Commands.UseOthers` |
| `/setguildleader <player>` | Rende un giocatore capo della sua gilda. | ✓ | `Guilds.SetRank` |

Questi fanno lo stesso per te e non hanno bisogno di un giocatore: `/giveme_exp`, `/givemestats`, `/givemetechpoints`, `/givemebosstechpoints`.

## Oggetti {#items}

| Comando | Cosa fa | RCON | Permesso |
| --- | --- | :-: | --- |
| `/give <player> <item> [amount]` | Dà un oggetto. | ✓ | `Players.GiveItem` |
| `/giveitems <player> <item>[:<amount>] …` | Dà più oggetti, come `Wood:50 Stone:20`. | ✓ | `Players.GiveItem` |
| `/giveme <item> [amount]` | Dà un oggetto a te. | | `Players.GiveItem` |
| `/delitem <player> <item> [amount]` | Elimina un oggetto. `all` elimina tutti gli esemplari. | ✓ | `Players.DeleteItem` |
| `/delitems <player> <item>[:<amount>] …` | Elimina più oggetti. | ✓ | `Players.DeleteItem` |
| `/clearinv <player> <container> …` | Svuota `items`, `keyitems`, `armor`, `weapons`, `food`, `dropslot` o `all`. | ✓ | `Players.DeleteItem` |
| `/give_relic <player> <type> [amount]` | Dà effigi di un [tipo](#relics). | ✓ | `Players.SetRelic` |
| `/giveme_relic <type> [amount]` | Dà effigi a te. | | `Players.SetRelic` |

## Pal {#pals}

| Comando | Cosa fa | RCON | Permesso |
| --- | --- | :-: | --- |
| `/givepal <player> <Pal> [level]` | Dà un Pal. | ✓ | `Players.GivePal` |
| `/givemepal <Pal> [level]` | Dà un Pal a te. | | `Players.GivePal` |
| `/givepal_j <player> <template>` | Dà un Pal da un [modello](pal-templates.md). | ✓ | `Players.GivePal` |
| `/givemepal_j <template>` | Dà a te un Pal da un modello. | | `Players.GivePal` |
| `/giveegg <player> <egg> <Pal> [level]` | Dà un [uovo](#eggs) con dentro quel Pal. | ✓ | `Players.GiveEgg` |
| `/givemeegg <egg> <Pal> [level]` | Dà a te un uovo così. | | `Players.GiveEgg` |
| `/giveegg_j <player> <egg> <template> [level]` | Dà un uovo con un Pal da un modello. | ✓ | `Players.GiveEgg` |
| `/givemeegg_j <egg> <template> [level]` | Dà a te un uovo così. | | `Players.GiveEgg` |
| `/jetragon`, `/catwaifu` | Dà a te un Jetragon molto forte, o un Pal che rende più forte il tuo personaggio. | | `Players.GivePal` |
| `/exportpals [player]` | Salva tutti i Pal di un giocatore come modelli. | ✓ | `Commands.UseOthers` |
| `/deletepals <player> [filter]` | Elimina Pal, vedi [sotto](#deletepals). | ✓ | `Players.DeletePal` |

## Generare {#spawning}

| Comando | Cosa fa | RCON | Permesso |
| --- | --- | :-: | --- |
| `/spawnpal <Pal> [X Y Z] [level]` | Genera un Pal vicino a te o in un luogo. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex <Pal> [X Y Z] [level]` | Lo stesso, e conta quanti danni fa ciascuno. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_j <template> [X Y Z]` | Genera un Pal da un [modello](pal-templates.md). | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex_j <template> [X Y Z]` | Lo stesso, e conta i danni. | ✓ | `Creative.SpawnPal` |
| `/spawnnpc <NPC> [X Y Z] [level]` | Genera un NPC. | ✓ | `Creative.SpawnNpc` |
| `/summon <file>` | Esegue un'[evocazione](summons.md) con le sue ricompense. | ✓ | `Creative.Summon` |
| `/resetoilrig <rig> [part]` | Ripristina le piattaforme petrolifere, vedi [sotto](#resetoilrig). | | `Creative.ResetOilrig` |

## Basi {#bases}

| Comando | Cosa fa | RCON | Permesso |
| --- | --- | :-: | --- |
| `/getnearestbase [X Y Z]` | Dice di chi è la base più vicina. | ✓ | `Bases.View` |
| `/gotonearestbase [X Y Z]` | Ti teletrasporta lì. | | `Map.TeleportToBase` |
| `/killnearestbase [X Y Z]` | La distrugge. PalDefender prima la salva. | ✓ | `Bases.DestroyBase` |
| `/storebase [meters] [X Y]` | [Salva](bases.md) la base più vicina. | ✓ | `Bases.Store` |
| `/storedbases` | Elenca le 10 basi salvate più recenti. | ✓ | `Bases.ViewStored` |
| `/putbackbase <number or last> [force]` | Ripristina una base salvata. | ✓ | `Bases.PutBack` |
| `/placebase <number or last> [degrees] [items] [force]` | Mette una copia dove ti trovi, per la tua gilda. | | `Bases.PlaceCopy` |
| `/findbases …` | Trova le basi che nessuno usa, vedi [sotto](#findbases). | ✓ | `Commands.UseOthers` |
| `/exportguilds` | Scrive tutte le gilde in `PalDefender/guildexport.json`. | ✓ | `Commands.UseOthers` |

## Server {#server}

| Comando | Cosa fa | RCON | Permesso |
| --- | --- | :-: | --- |
| `/version` | Mostra le versioni del gioco e di PalDefender. | ✓ | `Server.View` |
| `/reloadcfg` | Rilegge le impostazioni, la whitelist e i ban. | ✓ | `Commands.UseOthers` |
| `/pgbroadcast <message>` | Scrive a tutti nella chat. | ✓ | `Messages.Broadcast` |
| `/alert <message>` | Mostra a tutti un avviso grande. | ✓ | `Messages.Alert` |
| `/send <type> <player> <message>` | Scrive a un giocatore: `msg`, `log`, `ilog`, `vilog` o `alert`. | ✓ | `Messages.SendToPlayer` |
| `/settime <hour>` | Imposta l'ora: da `0` a `23`, `day` o `night`. | ✓ | `Commands.UseOthers` |
| `/togglepvp` | Attiva o disattiva il PvP fino al riavvio del server. | | `Commands.UseOthers` |
| `/setting …` | Legge e cambia le impostazioni del gioco in corso, vedi [sotto](#setting). | ✓ | `Commands.UseOthers` |
| `/setadmin <player>` | Rende un giocatore admin del gioco, o glielo revoca. Termina quando esce. | ✓ | `Commands.UseOthers` |
| `/addadminip <address>` | Aggiunge un indirizzo ad `adminIPs`. | ✓ | `Commands.UseOthers` |
| `/iwantplayerlist` | Mostra gli id di tutti i giocatori nel menu del gioco. | ✓ | `Commands.UseOthers` |
| `/gettechids`, `/getskinids` | Elenca gli id delle tecnologie o degli aspetti. | ✓ | `Commands.UseOthers` |
| `/getrconcmds` | Elenca i comandi per RCON. | solo | |

![Un messaggio di allerta](../../assets/server/alert.webp)

## Per te {#self}

| Comando | Cosa fa | Permesso |
| --- | --- | --- |
| `/godmode [on or off]` | Nulla ti ferisce, e non hai bisogno di cibo. | `Cheats.GodMode` |
| `/admingun`, `/agun` | Dà un'arma che distrugge tutto ciò che colpisce. Sparisce quando muori o esci. Accovacciati mentre spari a un forziere per eliminare anche il suo contenuto. | `Commands.UseOthers` |
| `/bypass [on or off]` | Disattiva per te le [regole delle zone e le regole per i giocatori](zones-and-rules.md#bypass). | `Zones.Bypass`, `Rules.Bypass` |
| `/adminlogout` | Termina i tuoi diritti di admin. | |

## Altro su alcuni comandi {#more-about-some-commands}

### /tp {#tp}

| Comando | Chi va dove |
| --- | --- |
| `/tp <player>` | Tu, dal giocatore |
| `/tp <player> <player>` | Il primo giocatore, dal secondo |
| `/tp <X> <Y> [Z]` | Tu, in quel punto della mappa |
| `/tp <player> <X> <Y> [Z]` | Il giocatore, in quel punto |
| `/tp home` | Tu, alla base più vicina della tua gilda |
| `/tp oilrig`, `/tp oilrig:Lv60` | Tu, a una piattaforma petrolifera: `Lv30`, `Lv55` o `Lv60` |

Senza `Z`, PalDefender cerca il terreno.

### /deletepals {#deletepals}

!!! danger "Senza un filtro vengono eliminati tutti i Pal del giocatore"
    Un filtro che PalDefender non capisce non elimina nulla.

| Filtro | Esempio |
| --- | --- |
| `ID` | `ID Anubis, PinkLizard` |
| `Nick` | `Nick Fluffy` |
| `Gender` | `Gender male` |
| `Level`, `Rank` | `Level>10`, `Rank<=3`, `Level!=50` |
| `Lucky` | `Lucky true` |
| `Passives` | `Passives CraftSpeed_up1,Rare` |
| `Limit` | `Limit 3` ne elimina tre al massimo |

```text
/deletepals steam_76561190000000000 ID Anubis Level<20 Limit 3
```

### /resetoilrig {#resetoilrig}

`<rig>` è `lv30`, `lv55`, `lv60` o `all`. `[part]` è `cannons`, `gastanks`, `enemies` o `helicopter`; senza, l'intera piattaforma ricomincia da capo. `/resetoilrig launchers` rimette i lanciamissili distrutti del mondo aperto, cosa che il gioco non fa mai.

I giocatori che sono sulla piattaforma vedono un nuovo serbatoio di gas solo dopo essersi allontanati.

### /findbases {#findbases}

```text
/findbases [empty|inactive|unused|all] [days=30] [builds<=5]
/findbases visit inactive days=14
/findbases next
/findbases kill next
```

`visit` ti porta alla prima base trovata, `next` alla successiva, e `kill` distrugge quella che stai guardando. La finestra fa lo stesso con un elenco, vedi [basi inattive](bases.md#inactive).

### /setting {#setting}

```text
/setting list death
/setting PalDeathPenaltyTime get
/setting PalDeathPenaltyTime set 10
```

Cambia solo il gioco in corso e si perde dopo un riavvio. Il gioco dei giocatori può mostrare il vecchio valore. Per modifiche permanenti usa `PalWorldSettings.ini`.

### Uova {#eggs}

Il nome di un uovo è `PalEgg_`, il suo elemento e la sua dimensione da `01` a `05`, come `PalEgg_Dragon_05`. Gli elementi sono `Normal`, `Fire`, `Water`, `Leaf`, `Electricity`, `Ice`, `Earth`, `Dark` e `Dragon`.

### Effigi {#relics}

`CapturePower`, `HungerReduction`, `SwimSpeed`, `FoodDecayReduction`, `JumpPower`, `GliderSpeed`, `ClimbSpeed`, `StatusAilmentResist`, `StaminaReduction`, `SphereHoming`, `ExpBonus`, `RainbowPassiveRate`, `MoveSpeed`
