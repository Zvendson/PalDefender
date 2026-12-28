# Zones et règles pour les joueurs

Une **zone** est une partie de la carte avec ses propres règles. Une **règle pour les joueurs** leur interdit certaines choses, partout ou dans certaines zones. Le plus simple est de créer les deux dans la fenêtre. Les fichiers sont là pour ceux qui aiment modifier à la main.

## Zones {#zones}

![Une zone et ses règles](../../assets/client/zones.png)

| Règle | Ce qu'il fait |
| --- | --- |
| *Personne ne peut construire* | Ce qui s'y trouve déjà reste. |
| *Protéger les constructions des autres* | Les joueurs ne peuvent pas endommager les constructions des autres guildes. |
| PvP | Comme sur le reste du serveur, interdit ici, ou autorisé seulement ici. Cela ne compte que sur un serveur où le PvP est activé. |
| Qui peut entrer | Personne, ou seulement les joueurs de certains niveaux. Les autres sont avertis, puis perdent de la santé ou sont téléportés dehors. |
| Messages | Ce que les joueurs lisent en entrant et en sortant. |

La page sur la [carte](../client/map.md#zones) explique comment en dessiner une. Un serveur a 100 zones au plus. Les joueurs dans des donjons ou en combat d'arène ne sont pas concernés.

Quelques idées :

- **Un point d'apparition sûr** : personne ne peut construire, PvP interdit.
- **Une arène** : PvP seulement ici.
- **Un lieu pour débutants** : seulement jusqu'au niveau 20.
- **Une zone d'événement fermée** : fermée jusqu'à ce que vous désactiviez la zone.

??? note "Le fichier Zones.json"
    PalDefender le relit quelques secondes après un changement. Les coordonnées sont celles de la carte du jeu. Une zone avec des angles contient `"Corners": [[x, y], [x, y], [x, y]]` au lieu de `Center` et `Radius`.

    ```json
    {
      "Zones": [
        {
          "Zone": 1,
          "Name": "Spawn",
          "Enabled": true,
          "Color": 0,
          "Center": [120, -340],
          "Radius": 60,
          "Rules": {
            "NoBuilding": true,
            "NoRaiding": false,
            "Pvp": "Forbidden",
            "Closed": false,
            "MinLevel": 0,
            "MaxLevel": 20,
            "Penalty": "Damage",
            "Percent": 5,
            "EverySeconds": 2,
            "GraceSeconds": 5,
            "EnterText": "Welcome!",
            "LeaveText": ""
          }
        }
      ]
    }
    ```

    - `Pvp` vaut `AsServer`, `Forbidden` ou `OnlyHere`.
    - `Penalty` vaut `Damage` (retire `Percent` de la santé toutes les `EverySeconds`), `SendOut` (téléporte dehors) ou `Warn`. La sanction commence après `GraceSeconds`.

## Règles pour les joueurs {#player-rules}

![Une règle sur les armes](../../assets/client/player-rules.png)

Une règle interdit l'une de ces choses :

| Quoi | Bon à savoir |
| --- | --- |
| Construction | Ce que les joueurs ont construit avant reste. |
| Apprendre des technologies | Si vous le voulez, les joueurs perdent aussi ce qu'ils ont appris avant. Ils ne le récupèrent pas quand la règle disparaît. |
| Combattre avec des armes | L'arme peut toujours tirer, mais n'inflige aucun dégât. |
| Dépecer des Pals | |
| Changer leur propre nom | |
| Renommer les Pals | |

Pour les trois premières, vous choisissez les éléments dans une liste, ou vous interdisez tout. Une règle peut ne s'appliquer que dans certaines zones, sauf pour les technologies et les noms. Elle peut aussi épargner des rôles : créez un rôle sans aucune permission, juste pour permettre à certains joueurs d'en faire plus que les autres.

??? note "Le fichier PlayerRules.json"
    ```json
    {
      "Rules": [
        {
          "Rule": 1,
          "Name": "No rockets at the market",
          "Enabled": true,
          "Forbids": "Attack",
          "Everything": false,
          "Things": ["Launcher*", "SkyGrenadeLauncher*"],
          "Zones": [1],
          "ExceptRoles": ["Sheriff"]
        }
      ]
    }
    ```

    - `Forbids` vaut `Build`, `Learn`, `Attack`, `Butcher`, `Rename` ou `RenamePals`.
    - `Things` contient des identifiants, et `*` remplace n'importe quelles lettres. Une arme a un identifiant pour chacune de ses qualités.
    - `Zones` contient les numéros des zones. Vide signifie partout.
    - `"AlsoLearned": true` retire aussi les technologies que les joueurs ont apprises avant. Une telle règle doit nommer ses technologies.

## Les règles et les admins {#bypass}

Les règles valent aussi pour les admins. Avec `Zones.Bypass` ou `Rules.Bypass`, un admin les désactive pour lui-même avec `/bypass` dans le tchat, et les réactive de la même façon. Elles s'appliquent de nouveau à chaque connexion.
