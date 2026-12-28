# Modelli di Pal

Un modello descrive un Pal in un file: specie, livello, abilità, abilità passive e altro. Usalo per dare il Pal, per generarlo, per metterlo in un uovo, o come boss di un'[evocazione](summons.md).

!!! tip "Più facile che a mano"
    [paldeck.cc/creator](https://paldeck.cc/creator) crea questi file per te. Nella finestra, il dialogo *Dai un Pal* fa lo stesso senza alcun file.

## Come usarlo {#use}

1. Salva il file in `PalDefender/Pals/Templates`, per esempio come `ArenaAnubis.json`. Funzionano anche le sottocartelle.
2. Provalo: `/givemepal_j ArenaAnubis`
3. Usalo: `/givepal_j`, `/spawnpal_j`, `/giveegg_j`, un'evocazione o la [REST API](../api/index.md).

`/exportpals <player>` salva i Pal di un giocatore come modelli, un buon punto di partenza per i tuoi.

## Un piccolo esempio {#example}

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

Serve solo `PalID`. Tutto ciò che ometti prende il valore predefinito del gioco.

## Tutti i campi {#fields}

| Campo | Che cos'è |
| --- | --- |
| `PalID` | L'[id del Pal](https://paldeck.cc/pals). Spesso è diverso dal suo nome. |
| `UniqueNPCID` | L'id di un NPC, per generarne uno |
| `Nickname` | Un nome tutto suo |
| `SkinId` | Un aspetto. `/getskinids` li elenca. |
| `Gender` | `Male`, `Female` o `None` |
| `Level`, `Exp` | Livello ed esperienza |
| `Shiny` | `true` lo rende fortunato |
| `PartnerSkillLevel` | Livello dell'abilità compagno, almeno 1 |
| `CondensedPals` | Quanti Pal sono stati condensati in lui |
| `FriendshipPoints` | La sua fiducia |
| `HP`, `SP`, `MP`, `Shield` | Salute, resistenza, mana e scudo. `HP` è anche la salute massima di un Pal generato. |
| `Hunger`, `MaxHunger`, `SAN` | Cibo e sanità mentale |
| `CraftSpeed`, `Support` | Velocità di lavoro e supporto |
| `PalSouls` | Anime: `Health`, `Attack`, `Defense`, `CraftSpeed` |
| `IVs` | Talenti: `Health`, `AttackMelee`, `AttackShot`, `Defense` |
| `ActiveSkills` | Le [abilità](https://paldeck.cc/skills) che usa |
| `LearntSkills` | Altre abilità che conosce |
| `Passives` | Le sue [abilità passive](https://paldeck.cc/passives), quattro nel gioco normale |
| `ExtraWorkSuitabilities` | Livelli di lavoro in più, come `"Mining": 2` |
| `DisableWorkPreferences` | Un elenco di lavori che non fa |
| `PhysicalHealth` | `Healthful`, `MinorInjury`, `Severe`, `Dying` |
| `WorkerSick` | `None`, `Cold`, `Sprain`, `Bulimia`, `GastricUlcer`, `Fracture`, `Weakness`, `DepressionSprain`, `DisturbingElement` |

I tipi di lavoro sono `EmitFlame`, `Watering`, `Seeding`, `GenerateElectricity`, `Handcraft`, `Collection`, `Deforest`, `Mining`, `OilExtraction`, `ProductMedicine`, `Cool`, `Transport`, `MonsterFarm`.

## Non funziona? {#help}

- Il file deve essere JSON valido: niente commenti, niente virgola dopo l'ultima voce.
- Controlla gli id lettera per lettera.
- Il log dice cosa c'è di sbagliato nel file.
