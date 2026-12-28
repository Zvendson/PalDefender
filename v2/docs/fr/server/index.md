# Serveur

PalDefender fonctionne à l'intérieur de votre serveur dédié. Il examine chaque requête envoyée par le jeu d'un joueur et bloque ce que le jeu lui-même laisserait passer. Les joueurs n'ont besoin de rien.

- Vous débutez ? [Installez PalDefender](installation.md), puis suivez les [premiers pas](first-steps.md).
- Vous venez de la version 1 ? Lisez [ce qui change avec la 2.0](upgrade.md).

## Ce qui arrive aux tricheurs {#what-happens-to-cheaters}

PalDefender bloque la triche et l'écrit dans le journal. Le reste dépend de vous : un avertissement, une expulsion, un bannissement ou un bannissement d'IP. Les [paramètres](settings.md#punishments) en décident, et par défaut, un tricheur est averti et expulsé, pas banni.

- Chaque contrôle a son propre interrupteur. Au départ, tous sont activés.
- Certains contrôles ne font que bloquer et noter, car le lag peut ressembler à de la triche : endurance, dégâts au-delà du possible, pêche, Pals des autres, noms falsifiés, requêtes mal formées, récompenses et compétences d'attaque.
- Les admins ne sont jamais expulsés ni bannis pour une triche. Elle est tout de même bloquée, et les autres admins sont prévenus. Un rôle peut autoriser certaines triches, voir les [triches des admins](roles.md#cheats).
- *Joueurs suspects*, dans la fenêtre, liste ceux qui se sont fait prendre, et avec quoi.

![Les joueurs suspects dans la fenêtre d'administration](../../assets/client/suspects.png)

## Ce que PalDefender vérifie {#what-paldefender-checks}

| Domaine | Ce qu'il bloque |
| --- | --- |
| Objets | Créer des objets à partir de rien, les dupliquer, les prendre dans l'inventaire ou les coffres des autres |
| Pals | Statistiques et compétences impossibles, apparitions, prise ou vente des Pals des autres, Sphères de Pal interdites |
| Dégâts | Dégâts et morts falsifiés, munitions impossibles, coups portés aux joueurs sans PvP |
| Déplacements | Voler sans Pal, endurance infinie, ramasser des choses de très loin |
| Construction | Démonter les constructions des autres, construire au bord d'une base pour dupliquer des objets |
| Progression | Technologies sans points, recettes non débloquées, chirurgie sans le docteur |
| Marché | Acheter avec les objets des autres, modifier le marché d'une autre guilde |
| Identité | Requêtes au nom d'un autre joueur, renommer les autres, se connecter deux fois avec un même compte |
| Stabilité | Requêtes avec des valeurs qui font planter le serveur |

Les [paramètres](settings.md#checks) listent chaque contrôle avec son interrupteur.

## Ce qu'il fait d'autre {#what-else-it-does}

- [Commandes](commands.md) dans le tchat et par RCON
- [Rôles](roles.md) qui disent ce que chaque admin peut faire
- [Bannissements limités dans le temps, avertissements, signalements, liste blanche et noms](moderation.md)
- [Zones et règles pour les joueurs](zones-and-rules.md)
- [Événements](events.md) qui se lancent tout seuls
- [Bases sauvegardées](bases.md) et liste des bases inactives
- [Modèles de Pals](pal-templates.md) et [invocations](summons.md) avec des récompenses pour les meilleurs combattants
- [Journaux, historique et Discord](logs-and-discord.md)
- Sauvegarde du monde avant l'arrêt du serveur, aussi avec `Ctrl+C`, `docker stop` et `systemctl stop`

## Ce que PalDefender envoie {#privacy}

Toutes les 10 secondes, PalDefender signale à `pallink.net` que le serveur fonctionne : l'identifiant du monde, le pays de la langue du système, les versions de PalDefender et de Palworld, la plateforme, la durée de fonctionnement, le nombre de joueurs en ligne, le nombre maximal de joueurs et le nombre de joueurs connus. Il n'envoie jamais les noms, les identifiants ou les adresses IP des joueurs, ni le tchat, ni les sauvegardes.

Les webhooks Discord ne sont utilisés que si vous les définissez. Les rapports de plantage restent sur votre serveur.
