# Journaux, historique et Discord

## Fichiers journaux {#logs}

PalDefender écrit dans `PalDefender/Logs`. Les [paramètres](settings.md#logs) qui commencent par `log` déterminent quoi. Les coups portés aux Pals invoqués vont dans `Logs/SummonDamage`.

## L'historique {#history}

L'historique garde ce que les joueurs ont fait : connexions, tchat, commandes, captures, fabrication, construction, morts, échanges, et ce que les admins ont fait. Lisez-le sur la page *Historique* de la fenêtre. Il se trouve dans `PalDefender/History.db`, une base de données SQLite.

![L'historique d'un joueur](../../assets/client/history.png)

| Paramètre | Ce qu'il fait |
| --- | --- |
| `keepHistory` | Conserve l'historique. |
| `keepHistoryDays` | Pendant combien de jours. `0` signifie pour toujours. |
| `recordPositions` | Conserve aussi où se trouvaient les joueurs, pour les trajets et la carte de chaleur. |
| `keepPositionsDays` | Pendant combien de jours. 32 joueurs en mouvement toute la journée prennent environ 6 Mo par jour. |

Les mots de passe sont retirés des commandes avant l'écriture.

## Discord {#discord}

PalDefender peut écrire dans des salons de votre Discord.

1. Dans Discord, ouvrez les paramètres du salon, puis *Integrations* (« Intégrations » en français) et *Webhooks*, et créez-en un nouveau.
2. Copiez son adresse.
3. Mettez-la dans `PalWebhooks` dans `Config.json`, ou dans *Paramètres du serveur > Webhooks Discord* dans la fenêtre.

```json
"PalWebhooks": {
    "webhookURL_Chat": "https://discord.com/api/webhooks/...",
    "webhookURL_AntiCheats": "https://discord.com/api/webhooks/..."
}
```

| Webhook | Ce dont il a besoin |
| --- | --- |
| `webhookURL_Deaths` | `announcePlayerDeaths` ou `logPlayerDeaths` |
| `webhookURL_JoinLeave` | `announceConnections` |
| `webhookURL_Oilrig` | `announceOpenOilrigBoxes`, `announceHelicopterKills` |

Les [autres](settings.md#webhooks) n'ont besoin de rien de plus. Rien n'arrive ? Le journal indique pourquoi Discord a refusé un message.

!!! warning "Traitez l'adresse comme un mot de passe"
    Quiconque la possède peut écrire dans votre salon. La fenêtre ne la montre jamais, elle indique seulement si elle est définie.

## Quand le serveur plante {#crashes}

PalDefender crée un dossier dans `PalDefender/Crashes` avec un fichier `Report.txt` : ce qui a planté, les versions, les mods chargés et les dernières lignes du journal. Les identifiants des joueurs, les adresses IP et les mots de passe sont omis.

Pour obtenir de l'aide, envoyez `Report.txt` sur [Discord](https://discord.gg/bdTxPbwSEW) ou [GitHub](https://github.com/Ultimeit/PalDefender/issues). `Dump.dmp` est une partie de la mémoire du serveur. Ne l'envoyez qu'à des personnes de confiance.
