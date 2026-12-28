# Tous les fichiers

Tout ce que PalDefender conserve se trouve dans le dossier `PalDefender` : dans `Pal/Binaries/Win64` sous Windows, dans `Pal/Binaries/Linux` sous Linux.

| Fichier ou dossier | Ce qu'il contient |
| --- | --- |
| `Config.json` | Les [paramètres](settings.md) |
| `AdminClient.json` | Les [rôles](roles.md), les admins, les invitations et la clé du serveur. Ne le partagez jamais. |
| `AdminClientOwnerPassword.txt` | Le mot de passe à usage unique du premier propriétaire, jusqu'à son utilisation |
| `Banlist.json` | Les [bannissements](moderation.md#bans) |
| `WhiteList.json` | La [liste blanche](moderation.md#whitelist) |
| `Moderation.json` | Motifs enregistrés, notes et avertissements |
| `Reports.json`, `StaffChat.json`, `Gifts.json` | Les signalements, le tchat du staff et les cadeaux pour les joueurs hors ligne |
| `Players.json` | Chaque joueur qui est déjà venu, avec ses noms, ses adresses IP et son temps de jeu. Sans `savePlayerIPs`, les adresses ne sont pas enregistrées. |
| `Zones.json`, `PlayerRules.json` | [Zones et règles pour les joueurs](zones-and-rules.md) |
| `Events.json` | [Événements](events.md) |
| `Kits.json` | [Kits](../client/creative.md#kits) |
| `Undo.json` | Ce que les admins ont donné et supprimé récemment |
| `History.db` | L'[historique](logs-and-discord.md#history) |
| `StoredBases/` | [Bases sauvegardées](bases.md) |
| `DeletedBases/` | Le contenu de chaque base détruite, pour lecture |
| `Pals/Templates/` | [Modèles de Pals](pal-templates.md) |
| `Pals/Summons/` | [Invocations](summons.md) |
| `Pals/ImportRules/` | [Règles d'importation](import-rules.md) |
| `Pals/Deleted/` | Une copie de chaque Pal supprimé par un admin |
| `RESTAPI/` | Les paramètres et les jetons de la [REST API](../api/index.md) |
| `Logs/` | Les [fichiers journaux](logs-and-discord.md#logs) |
| `Crashes/` | Un rapport pour chaque [plantage](logs-and-discord.md#crashes) |

## Modifier à la main {#editing}

- Après un changement dans `Config.json`, `WhiteList.json` ou `Banlist.json`, écrivez `/reloadcfg`.
- `Zones.json`, `PlayerRules.json`, `Events.json` et `Moderation.json` sont relus automatiquement.
- Si un fichier contient une erreur, PalDefender le signale dans le journal, garde ce qu'il avait et n'écrase pas votre fichier.

## Sauvegardes {#backups}

Copiez de temps en temps le dossier entier, de préférence quand le serveur est arrêté. Il correspond au monde du serveur : les bases sauvegardées, les cadeaux et l'annulation ne fonctionnent pas dans un autre monde, sauf les [copies de bases](bases.md#copy).
