# Modèles de Pals

Un modèle décrit un Pal dans un fichier : son espèce, son niveau, ses compétences, ses compétences passives et plus encore. Utilisez-le pour le donner, le faire apparaître, le mettre dans un œuf, ou comme boss d'une [invocation](summons.md).

!!! tip "Plus simple qu'à la main"
    [paldeck.cc/creator](https://paldeck.cc/creator) crée ces fichiers pour vous. Dans la fenêtre, la boîte de dialogue *Donner un Pal* fait la même chose sans aucun fichier.

## Comment l'utiliser {#use}

1. Enregistrez le fichier dans `PalDefender/Pals/Templates`, par exemple sous le nom `ArenaAnubis.json`. Les sous-dossiers fonctionnent aussi.
2. Essayez-le : `/givemepal_j ArenaAnubis`
3. Utilisez-le : `/givepal_j`, `/spawnpal_j`, `/giveegg_j`, une invocation ou la [REST API](../api/index.md).

`/exportpals <player>` enregistre les Pals d'un joueur comme modèles : un bon point de départ pour les vôtres.

## Un petit exemple {#example}

```json
{
    "PalID": "Anubis",
    "Nickname": "Arena Anubis",
    "Level": 50,
    "PartnerSkillLevel": 1,
    "HP": 3500,
    "SAN": 100,
    "PalSouls": { "Health": 10, "Attack": 10, "Defense": 10, "CraftSpeed": 0 },
    "IVs": { "Health": 80, "AttackMelee": 80, "AttackShot": 80, "Defense": 80 },
    "ActiveSkills": ["SandTornado", "Unique_Anubis_GroundPunch", "RockLance"],
    "Passives": ["Legend", "CraftSpeed_up3"],
    "ExtraWorkSuitabilities": { "Mining": 2 }
}
```

Seul `PalID` est obligatoire. Tout ce que vous omettez reçoit la valeur par défaut du jeu.

## Tous les champs {#fields}

| Champ | Ce que c'est |
| --- | --- |
| `PalID` | L'[identifiant du Pal](https://paldeck.cc/pals). Il diffère souvent de son nom. |
| `UniqueNPCID` | L'identifiant d'un PNJ, pour en faire apparaître un |
| `Nickname` | Un nom à lui |
| `SkinId` | Une apparence. `/getskinids` les liste. |
| `Gender` | `Male`, `Female` ou `None` |
| `Level`, `Exp` | Niveau et expérience |
| `Shiny` | `true` le rend chanceux |
| `PartnerSkillLevel` | Niveau de la compétence de partenaire, au moins 1 |
| `CondensedPals` | Combien de Pals ont été condensés en lui |
| `FriendshipPoints` | Sa confiance |
| `HP`, `SP`, `MP`, `Shield` | Santé, endurance, mana et bouclier. `HP` est aussi la santé maximale d'un Pal que vous faites apparaître. |
| `Hunger`, `MaxHunger`, `SAN` | Nourriture et santé mentale |
| `CraftSpeed`, `Support` | Vitesse de travail et soutien |
| `PalSouls` | Âmes : `Health`, `Attack`, `Defense`, `CraftSpeed` |
| `IVs` | Talents : `Health`, `AttackMelee`, `AttackShot`, `Defense` |
| `ActiveSkills` | Les [compétences](https://paldeck.cc/skills) qu'il utilise |
| `LearntSkills` | D'autres compétences qu'il connaît |
| `Passives` | Ses [compétences passives](https://paldeck.cc/passives), quatre dans le jeu normal |
| `ExtraWorkSuitabilities` | Des niveaux de travail supplémentaires, comme `"Mining": 2` |
| `DisableWorkPreferences` | Une liste des travaux qu'il ne fait pas |
| `PhysicalHealth` | `Healthful`, `MinorInjury`, `Severe`, `Dying` |
| `WorkerSick` | `None`, `Cold`, `Sprain`, `Bulimia`, `GastricUlcer`, `Fracture`, `Weakness`, `DepressionSprain`, `DisturbingElement` |

Les types de travail sont `EmitFlame`, `Watering`, `Seeding`, `GenerateElectricity`, `Handcraft`, `Collection`, `Deforest`, `Mining`, `OilExtraction`, `ProductMedicine`, `Cool`, `Transport`, `MonsterFarm`.

## Ça ne fonctionne pas ? {#help}

- Le fichier doit être du JSON valide : pas de commentaires, pas de virgule après la dernière entrée.
- Vérifiez les identifiants lettre par lettre.
- Le journal indique ce qui ne va pas dans le fichier.
