# Commandes

Écrivez les commandes dans le tchat du jeu, ou envoyez-les par [RCON](rcon.md) sans la barre oblique.

- `<this>` est obligatoire, `[this]` est facultatif.
- **Joueur** désigne un UserId comme `steam_76561190000000000` ou `gdk_2535400000000000`, ou un PlayerUId. `/iwantplayerlist` les montre dans la liste des joueurs du jeu, tout comme un profil dans la fenêtre.
- **RCON** indique si une commande y fonctionne aussi. RCON n'a pas de personnage dans le jeu : il lui faut donc toujours un lieu ou un joueur.
- **Permission** est ce dont un [rôle](roles.md) a besoin pour la commande.

!!! tip "Où trouver les identifiants ?"
    [paldeck.cc](https://paldeck.cc/) liste les identifiants des [objets](https://paldeck.cc/items), des [Pals](https://paldeck.cc/pals), des [technologies](https://paldeck.cc/technology), des [constructions](https://paldeck.cc/buildings), des [compétences passives](https://paldeck.cc/passives) et des [compétences](https://paldeck.cc/skills). Dans la fenêtre, vous choisissez tout par son nom.

![Réponses de PalDefender dans le tchat](../../assets/server/chat.png)

## Pour tous les joueurs {#players}

| Commande | Ce qu'il fait |
| --- | --- |
| `/w <player> <message>`, `/whisper` | Écrit à un seul joueur. Le nom fonctionne ici aussi. |
| `/r <message>`, `/reply` | Répond à la dernière personne qui vous a écrit. |
| `/report <player> <reason>` | Signale un joueur aux admins. |
| `/setlogin <password>` | Pour les joueurs avec un rôle : choisit le mot de passe. |
| `/login <password>` | Pour les joueurs avec un rôle : identifie le joueur. |
| `/adminlogin <password>` | Connecte avec le mot de passe admin du serveur, comme `/AdminPassword`. |

## Modération {#moderation}

| Commande | Ce qu'il fait | RCON | Permission |
| --- | --- | :-: | --- |
| `/kick <player> [reason]` | Expulse un joueur. | ✓ | `Players.Kick` |
| `/ban <player> [reason]` | Bannit un joueur définitivement. | ✓ | `Players.Ban` |
| `/tempban <player> <length> [reason]` | Bannit pour une durée, comme `30m`, `12h`, `7d` ou `2w`. | ✓ | `Players.Ban` |
| `/ipban <player> [reason]` | Bannit l'adresse IP d'un joueur en ligne. | ✓ | `Players.Ban` |
| `/banip <address>` | Bannit une adresse IP. | ✓ | `Players.Ban` |
| `/unban <player> [reason]` | Lève un bannissement. | ✓ | `Players.Unban` |
| `/unbanip <address>` | Lève le bannissement d'une adresse IP. | ✓ | `Players.Unban` |
| `/getip <player>` | Montre l'adresse IP d'un joueur. | ✓ | `Players.ViewIdentity` |
| `/whitelist_add <player>` | Met un joueur sur la liste blanche. | ✓ | `Whitelist.Add` |
| `/whitelist_remove <player>` | Retire un joueur de la liste blanche. | ✓ | `Whitelist.Remove` |
| `/whitelist_get` | Montre la liste blanche. | ✓ | `Whitelist.View` |
| `/spectate` | Active le mode spectateur du jeu. | | `Commands.UseOthers` |
| `/imcheater` | Essaie sur vous-même ce qui arrive aux tricheurs. | | `Commands.UseOthers` |

## Joueurs {#characters}

| Commande | Ce qu'il fait | RCON | Permission |
| --- | --- | :-: | --- |
| `/tp …` | Téléporte, voir [ci-dessous](#tp). | ✓ | `Players.TeleportTo`, `Players.Bring`, `Map.TeleportToPoint` |
| `/getpos [player]` | Montre où vous vous trouvez, ou bien où se trouve un joueur. | ✓ | `Map.View` |
| `/hurt <player> <amount> [attacker]` | Retire de la santé : des points comme `50`, ou une part comme `25%`. | ✓ | `Players.Hurt` |
| `/kill <player> [attacker]` | Tue un joueur. | ✓ | `Players.Kill` |
| `/give_exp <player> <amount>` | Donne de l'expérience. | ✓ | `Players.GiveExp` |
| `/givestats <player> [amount]` | Donne des points de statut non utilisés. Un nombre négatif en retire. | ✓ | `Players.ChangeStatusPoints` |
| `/givetechpoints <player> [amount]` | Donne des Points Technologiques. | ✓ | `Players.ChangeTechnologyPoints` |
| `/givebosstechpoints <player> [amount]` | Donne des Points Technologiques Antiques. | ✓ | `Players.ChangeAncientPoints` |
| `/learntech <player> <technology>` | Apprend une technologie, ou toutes avec `all`. | ✓ | `Players.LearnTechnology` |
| `/unlearntech <player> <technology>` | Retire une technologie, ou toutes avec `all`. | ✓ | `Players.ForgetTechnology` |
| `/renameplayer <player> <name>` | Donne un autre nom à un joueur. | ✓ | `Commands.UseOthers` |
| `/setguildleader <player>` | Fait d'un joueur le maître de sa guilde. | ✓ | `Guilds.SetRank` |

Celles-ci font la même chose pour vous-même et n'ont pas besoin de joueur : `/giveme_exp`, `/givemestats`, `/givemetechpoints`, `/givemebosstechpoints`.

## Objets {#items}

| Commande | Ce qu'il fait | RCON | Permission |
| --- | --- | :-: | --- |
| `/give <player> <item> [amount]` | Donne un objet. | ✓ | `Players.GiveItem` |
| `/giveitems <player> <item>[:<amount>] …` | Donne plusieurs objets, comme `Wood:50 Stone:20`. | ✓ | `Players.GiveItem` |
| `/giveme <item> [amount]` | Vous donne un objet. | | `Players.GiveItem` |
| `/delitem <player> <item> [amount]` | Supprime un objet. `all` supprime tous les exemplaires. | ✓ | `Players.DeleteItem` |
| `/delitems <player> <item>[:<amount>] …` | Supprime plusieurs objets. | ✓ | `Players.DeleteItem` |
| `/clearinv <player> <container> …` | Vide `items`, `keyitems`, `armor`, `weapons`, `food`, `dropslot` ou `all`. | ✓ | `Players.DeleteItem` |
| `/give_relic <player> <type> [amount]` | Donne des statues d'un [type](#relics). | ✓ | `Players.SetRelic` |
| `/giveme_relic <type> [amount]` | Vous donne des statues. | | `Players.SetRelic` |

## Pals {#pals}

| Commande | Ce qu'il fait | RCON | Permission |
| --- | --- | :-: | --- |
| `/givepal <player> <Pal> [level]` | Donne un Pal. | ✓ | `Players.GivePal` |
| `/givemepal <Pal> [level]` | Vous donne un Pal. | | `Players.GivePal` |
| `/givepal_j <player> <template>` | Donne un Pal à partir d'un [modèle](pal-templates.md). | ✓ | `Players.GivePal` |
| `/givemepal_j <template>` | Vous donne un Pal à partir d'un modèle. | | `Players.GivePal` |
| `/giveegg <player> <egg> <Pal> [level]` | Donne un [œuf](#eggs) contenant ce Pal. | ✓ | `Players.GiveEgg` |
| `/givemeegg <egg> <Pal> [level]` | Vous donne un tel œuf. | | `Players.GiveEgg` |
| `/giveegg_j <player> <egg> <template> [level]` | Donne un œuf contenant un Pal créé à partir d'un modèle. | ✓ | `Players.GiveEgg` |
| `/givemeegg_j <egg> <template> [level]` | Vous donne un tel œuf. | | `Players.GiveEgg` |
| `/jetragon`, `/catwaifu` | Vous donne un Jetragon très puissant, ou un Pal qui renforce votre personnage. | | `Players.GivePal` |
| `/exportpals [player]` | Enregistre tous les Pals d'un joueur comme modèles. | ✓ | `Commands.UseOthers` |
| `/deletepals <player> [filter]` | Supprime des Pals, voir [ci-dessous](#deletepals). | ✓ | `Players.DeletePal` |

## Faire apparaître {#spawning}

| Commande | Ce qu'il fait | RCON | Permission |
| --- | --- | :-: | --- |
| `/spawnpal <Pal> [X Y Z] [level]` | Fait apparaître un Pal près de vous ou à un endroit donné. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex <Pal> [X Y Z] [level]` | Fait la même chose, et compte les dégâts de chacun. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_j <template> [X Y Z]` | Fait apparaître un Pal à partir d'un [modèle](pal-templates.md). | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex_j <template> [X Y Z]` | Fait la même chose, et compte les dégâts. | ✓ | `Creative.SpawnPal` |
| `/spawnnpc <NPC> [X Y Z] [level]` | Fait apparaître un PNJ. | ✓ | `Creative.SpawnNpc` |
| `/summon <file>` | Lance une [invocation](summons.md) avec ses récompenses. | ✓ | `Creative.Summon` |
| `/resetoilrig <rig> [part]` | Réinitialise des plates-formes pétrolières, voir [ci-dessous](#resetoilrig). | | `Creative.ResetOilrig` |

## Bases {#bases}

| Commande | Ce qu'il fait | RCON | Permission |
| --- | --- | :-: | --- |
| `/getnearestbase [X Y Z]` | Dit à qui est la base la plus proche. | ✓ | `Bases.View` |
| `/gotonearestbase [X Y Z]` | Vous y téléporte. | | `Map.TeleportToBase` |
| `/killnearestbase [X Y Z]` | La détruit. PalDefender la sauvegarde d'abord. | ✓ | `Bases.DestroyBase` |
| `/storebase [meters] [X Y]` | [Sauvegarde](bases.md) la base la plus proche. | ✓ | `Bases.Store` |
| `/storedbases` | Liste les 10 dernières bases sauvegardées. | ✓ | `Bases.ViewStored` |
| `/putbackbase <number or last> [force]` | Remet en place une base sauvegardée. | ✓ | `Bases.PutBack` |
| `/placebase <number or last> [degrees] [items] [force]` | Place une copie là où vous êtes, pour votre guilde. | | `Bases.PlaceCopy` |
| `/findbases …` | Trouve les bases que personne n'utilise, voir [ci-dessous](#findbases). | ✓ | `Commands.UseOthers` |
| `/exportguilds` | Écrit toutes les guildes dans `PalDefender/guildexport.json`. | ✓ | `Commands.UseOthers` |

## Serveur {#server}

| Commande | Ce qu'il fait | RCON | Permission |
| --- | --- | :-: | --- |
| `/version` | Montre les versions du jeu et de PalDefender. | ✓ | `Server.View` |
| `/reloadcfg` | Relit les paramètres, la liste blanche et les bannissements. | ✓ | `Commands.UseOthers` |
| `/pgbroadcast <message>` | Écrit à tout le monde dans le tchat. | ✓ | `Messages.Broadcast` |
| `/alert <message>` | Montre une grande annonce à tout le monde. | ✓ | `Messages.Alert` |
| `/send <type> <player> <message>` | Écrit à un joueur : `msg`, `log`, `ilog`, `vilog` ou `alert`. | ✓ | `Messages.SendToPlayer` |
| `/settime <hour>` | Règle l'heure : de `0` à `23`, `day` ou `night`. | ✓ | `Commands.UseOthers` |
| `/togglepvp` | Active ou désactive le PvP jusqu'au redémarrage du serveur. | | `Commands.UseOthers` |
| `/setting …` | Lit et modifie des paramètres du jeu en cours, voir [ci-dessous](#setting). | ✓ | `Commands.UseOthers` |
| `/setadmin <player>` | Fait d'un joueur un admin du jeu, ou annule cela. Ce droit prend fin quand il quitte le serveur. | ✓ | `Commands.UseOthers` |
| `/addadminip <address>` | Ajoute une adresse à `adminIPs`. | ✓ | `Commands.UseOthers` |
| `/iwantplayerlist` | Montre les identifiants de tous les joueurs dans le menu du jeu. | ✓ | `Commands.UseOthers` |
| `/gettechids`, `/getskinids` | Liste les identifiants des technologies ou des apparences. | ✓ | `Commands.UseOthers` |
| `/getrconcmds` | Liste les commandes pour RCON. | seulement | |

![Une alerte](../../assets/server/alert.webp)

## Vous-même {#self}

| Commande | Ce qu'il fait | Permission |
| --- | --- | --- |
| `/godmode [on or off]` | Rien ne vous blesse, et vous n'avez pas besoin de manger. | `Cheats.GodMode` |
| `/admingun`, `/agun` | Donne une arme qui détruit tout ce qu'elle touche. Elle disparaît quand vous mourez ou quittez le serveur. Accroupissez-vous en tirant sur un coffre pour supprimer aussi son contenu. | `Commands.UseOthers` |
| `/bypass [on or off]` | Désactive pour vous les [règles des zones et les règles pour les joueurs](zones-and-rules.md#bypass). | `Zones.Bypass`, `Rules.Bypass` |
| `/adminlogout` | Met fin à vos droits d'admin. | |

## Plus de détails sur certaines commandes {#more-about-some-commands}

### /tp {#tp}

| Commande | Qui va où |
| --- | --- |
| `/tp <player>` | Vous, vers le joueur |
| `/tp <player> <player>` | Le premier joueur, vers le second |
| `/tp <X> <Y> [Z]` | Vous, vers cet endroit de la carte |
| `/tp <player> <X> <Y> [Z]` | Le joueur, vers cet endroit |
| `/tp home` | Vous, vers la base la plus proche de votre guilde |
| `/tp oilrig`, `/tp oilrig:Lv60` | Vous, vers une plate-forme pétrolière : `Lv30`, `Lv55` ou `Lv60` |

Sans `Z`, PalDefender cherche le sol.

### /deletepals {#deletepals}

!!! danger "Sans filtre, tous les Pals du joueur sont supprimés"
    Un filtre que PalDefender ne comprend pas ne supprime rien.

| Filtre | Exemple |
| --- | --- |
| `ID` | `ID Anubis, PinkLizard` |
| `Nick` | `Nick Fluffy` |
| `Gender` | `Gender male` |
| `Level`, `Rank` | `Level>10`, `Rank<=3`, `Level!=50` |
| `Lucky` | `Lucky true` |
| `Passives` | `Passives CraftSpeed_up1,Rare` |
| `Limit` | `Limit 3` en supprime trois au plus |

```text
/deletepals steam_76561190000000000 ID Anubis Level<20 Limit 3
```

### /resetoilrig {#resetoilrig}

`<rig>` vaut `lv30`, `lv55`, `lv60` ou `all`. `[part]` vaut `cannons`, `gastanks`, `enemies` ou `helicopter` ; sans cela, toute la plate-forme est réinitialisée. `/resetoilrig launchers` remet en place les lance-missiles détruits du monde ouvert, ce que le jeu ne fait jamais.

Les joueurs présents sur la plate-forme ne voient un nouveau réservoir de gaz qu'après s'être éloignés.

### /findbases {#findbases}

```text
/findbases [empty|inactive|unused|all] [days=30] [builds<=5]
/findbases visit inactive days=14
/findbases next
/findbases kill next
```

`visit` vous emmène à la première base trouvée, `next` à la suivante, et `kill` détruit celle que vous regardez. La fenêtre fait la même chose avec une liste, voir les [bases inactives](bases.md#inactive).

### /setting {#setting}

```text
/setting list death
/setting PalDeathPenaltyTime get
/setting PalDeathPenaltyTime set 10
```

Cette commande ne modifie que le jeu en cours, et son effet disparaît après un redémarrage. Le jeu des joueurs peut afficher l'ancienne valeur. Pour des changements durables, utilisez `PalWorldSettings.ini`.

### Œufs {#eggs}

Un œuf s'appelle `PalEgg_`, suivi de son élément et de sa taille de `01` à `05`, comme `PalEgg_Dragon_05`. Les éléments sont `Normal`, `Fire`, `Water`, `Leaf`, `Electricity`, `Ice`, `Earth`, `Dark` et `Dragon`.

### Statues {#relics}

`CapturePower`, `HungerReduction`, `SwimSpeed`, `FoodDecayReduction`, `JumpPower`, `GliderSpeed`, `ClimbSpeed`, `StatusAilmentResist`, `StaminaReduction`, `SphereHoming`, `ExpBonus`, `RainbowPassiveRate`, `MoveSpeed`
