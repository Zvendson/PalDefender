# Pal-Vorlagen

Eine Vorlage beschreibt einen Pal in einer Datei: Art, Level, Fähigkeiten, Passivfähigkeiten und mehr. Damit kannst du ihn geben, erscheinen lassen, in ein Ei stecken oder zum Boss einer [Beschwörung](summons.md) machen.

!!! tip "Einfacher als von Hand"
    [paldeck.cc/creator](https://paldeck.cc/creator) erstellt diese Dateien für dich. Im Fenster macht der Dialog *Pal geben* dasselbe ganz ohne Datei.

## So benutzt du sie {#use}

1. Speichere die Datei in `PalDefender/Pals/Templates`, zum Beispiel als `ArenaAnubis.json`. Unterordner funktionieren auch.
2. Probier sie aus: `/givemepal_j ArenaAnubis`
3. Benutze sie: mit `/givepal_j`, `/spawnpal_j`, `/giveegg_j`, einer Beschwörung oder der [REST API](../api/index.md).

`/exportpals <player>` speichert die Pals eines Spielers als Vorlagen, ein guter Anfang für deine eigenen.

## Ein kleines Beispiel {#example}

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

Nur `PalID` ist nötig. Was du weglässt, bekommt den Standardwert des Spiels.

## Alle Felder {#fields}

| Feld | Was es ist |
| --- | --- |
| `PalID` | Die [ID des Pals](https://paldeck.cc/pals). Sie weicht oft von seinem Namen ab. |
| `UniqueNPCID` | Die ID eines NPCs, um einen erscheinen zu lassen |
| `Nickname` | Ein eigener Name |
| `SkinId` | Ein Skin. `/getskinids` listet sie auf. |
| `Gender` | `Male`, `Female` oder `None` |
| `Level`, `Exp` | Level und Erfahrung |
| `Shiny` | `true` macht ihn zu einem außergewöhnlichen Pal |
| `PartnerSkillLevel` | Level der Partnerfähigkeit, mindestens 1 |
| `CondensedPals` | Wie viele Pals in ihm verdichtet wurden |
| `FriendshipPoints` | Sein Vertrauen |
| `HP`, `SP`, `MP`, `Shield` | Lebenspunkte, Ausdauer, Mana und Schild. `HP` ist auch die Obergrenze der Lebenspunkte eines Pals, den du erscheinen lässt. |
| `Hunger`, `MaxHunger`, `SAN` | Sättigung und geistige Verfassung |
| `CraftSpeed`, `Support` | Arbeitstempo und Unterstützung |
| `PalSouls` | Seelen: `Health`, `Attack`, `Defense`, `CraftSpeed` |
| `IVs` | Talente: `Health`, `AttackMelee`, `AttackShot`, `Defense` |
| `ActiveSkills` | Die [Fähigkeiten](https://paldeck.cc/skills), die er einsetzt |
| `LearntSkills` | Weitere Fähigkeiten, die er kennt |
| `Passives` | Seine [Passivfähigkeiten](https://paldeck.cc/passives), im normalen Spiel vier |
| `ExtraWorkSuitabilities` | Zusätzliche Arbeitslevel, zum Beispiel `"Mining": 2` |
| `DisableWorkPreferences` | Eine Liste der Arbeiten, die er nicht macht |
| `PhysicalHealth` | `Healthful`, `MinorInjury`, `Severe`, `Dying` |
| `WorkerSick` | `None`, `Cold`, `Sprain`, `Bulimia`, `GastricUlcer`, `Fracture`, `Weakness`, `DepressionSprain`, `DisturbingElement` |

Die Arten von Arbeit sind `EmitFlame`, `Watering`, `Seeding`, `GenerateElectricity`, `Handcraft`, `Collection`, `Deforest`, `Mining`, `OilExtraction`, `ProductMedicine`, `Cool`, `Transport`, `MonsterFarm`.

## Es funktioniert nicht? {#help}

- Die Datei muss gültiges JSON sein: keine Kommentare, kein Komma nach dem letzten Eintrag.
- Prüfe die IDs Buchstabe für Buchstabe.
- Im Log steht, was an der Datei falsch ist.
