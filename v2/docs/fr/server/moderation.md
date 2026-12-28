# Joueurs et modération

Bannissements, avertissements, signalements, liste blanche, noms et tchat. Tout fonctionne dans la [fenêtre](../client/moderation.md), avec des [commandes](commands.md) et par la [REST API](../api/index.md).

## Bannissements {#bans}

![Qui est banni, et jusqu'à quand](../../assets/client/bans.png)

- Un bannissement est définitif, ou prend fin après la durée de votre choix : `/tempban <player> 7d Griefing`
- Le joueur lit le motif et la date de fin quand il essaie de se connecter.
- Un bannissement d'IP exclut aussi toutes les autres personnes derrière la même adresse, par exemple une famille. Préférez le bannissement du compte.
- Les bannissements se trouvent dans `PalDefender/Banlist.json`. Un bannissement expiré y reste comme inactif.

## Avertissements et notes {#warnings}

Un avertissement est montré au joueur, aussitôt ou à sa prochaine connexion. Une note est réservée aux admins. Les deux restent dans le profil du joueur.

Un serveur peut agir de lui-même après un certain nombre d'avertissements :

```json
"warningsUntilKick": 2,
"warningsUntilBan": 3,
"warningBanMinutes": 1440
```

Ici, le deuxième avertissement expulse, et le troisième bannit pour une journée. `0` désactive cela. Un avertissement que vous retirez ne compte plus.

## Signalements {#reports}

Chaque joueur peut écrire `/report <player> <reason>` dans le tchat : une fois par minute, avec trois signalements ouverts au plus par joueur. Les admins les voient sous *Modération* et sont prévenus. `allowPlayerReports` permet de désactiver cela.

![Le signalement d'un joueur](../../assets/client/moderation.png)

## Liste blanche {#whitelist}

Quand `useWhitelist` est activé, seuls les joueurs de la liste peuvent se connecter. Une entrée est un UserId, une adresse IP ou une plage comme `192.0.2.*`. `whitelistMessage` est ce que lisent les autres : mettez-y votre Discord.

![La liste blanche](../../assets/client/whitelist.png)

!!! tip "Ne vous enfermez pas dehors"
    Ajoutez-vous à la liste avant de l'activer.

## Noms {#names}

| Paramètre | Ce qu'il fait |
| --- | --- |
| `bannedNames` | Les joueurs dont le nom contient un de ces textes ne peuvent pas se connecter. |
| `reservedNames` | Les noms que personne ne peut porter, comme `Admin` ou `Moderator`. Les noms ressemblants comme `Adm1n` comptent aussi. `*` remplace n'importe quoi. Les admins avec un rôle peuvent les utiliser. |
| `uniquePlayerNames` | Deux joueurs n'ont jamais le même nom. Le second reçoit un numéro. |

Un nom réservé n'empêche personne de se connecter : le joueur s'appelle alors `Player` suivi d'un numéro. Les noms `PalDefender` et `SYSTEM` sont toujours pris.

## Tchat {#chat}

- **Messages privés** : `/w <player> <message>` et `/r <message>`. Les admins peuvent les lire dans l'historique. `allowWhispers` permet de les désactiver.
- **Qui reçoit une ligne** : Palworld envoie chaque ligne au jeu de chaque joueur et ne la masque que là. Avec `hideChatFromOthers`, le tchat de guilde, le tchat de proximité et les messages privés ne vont qu'à ceux à qui ils sont destinés.
- **Mots** : un message contenant l'un des `bannedChatWords` n'est pas envoyé.
- **Le nom de PalDefender** : `chatSenderName` est le nom sous lequel il écrit.
- **Le tchat dans la fenêtre** : `shareChatHistory` permet à chaque joueur qui a le client de lire les anciens messages du tchat global.

## Expulsé pour rien ? {#false}

Le lag et d'autres mods peuvent ressembler à de la triche. Si un joueur se fait prendre sans cesse alors qu'il joue honnêtement :

1. Regardez sous *Joueurs suspects* ou dans le journal de quel contrôle il s'agit.
2. Trouvez son interrupteur dans les [paramètres](settings.md#checks), désactivez-le ou assouplissez sa limite.
3. Signalez-le-nous sur [Discord](https://discord.gg/bdTxPbwSEW), avec les lignes du journal.
