# Beschwörungen

Eine Beschwörung ist ein Boss mit einem Ort, besonderen Kräften und Belohnungen. PalDefender zählt, wer wie viel Schaden macht, und gibt den besten Kämpfern, was du ihnen versprichst.

![Eine Beschwörung aus einer Datei](../../assets/client/summon.mp4)

## In drei Schritten {#steps}

1. Erstelle in `PalDefender/Pals/Templates` eine [Vorlage](pal-templates.md) für den Boss.
2. Speichere die Beschwörung in `PalDefender/Pals/Summons`, zum Beispiel als `ArenaBoss.json`.
3. Starte sie mit `/summon ArenaBoss`, auf der Seite *Kreativ > Beschwörungen* des Fensters oder über ein [Event](events.md).

```json
{
    "PalTemplate": "ArenaAnubis",
    "BossBattleName": "Arena Anubis",
    "X": 230,
    "Y": -486,
    "Z": 4097,
    "SpawnScale": 1.5,
    "DamageTakenMultiplier": 0.75,
    "DisableStatuses": ["Poison", "Burn", "Freeze"],
    "Rewards": {
        "1": { "Drops": [ { "ItemID": "Money", "Count": 50000 }, { "AncientTechnologyPoints": 3 } ] },
        "2": { "Drops": [ { "EXP": { "Min": 10000, "Max": 20000 } } ] },
        "Default": { "Drops": [ { "ItemID": "Money", "Count": 1000, "Chance": 75 } ] }
    }
}
```

`/getpos` zeigt die Koordinaten des Ortes, an dem du stehst.

## Der Boss {#boss}

| Feld | Standard | Was es tut |
| --- | --- | --- |
| `PalTemplate` | nötig | Die Vorlage des Bosses. Ihr Wert `HP` bestimmt die Lebenspunkte des Bosses. |
| `X`, `Y`, `Z` | nötig | Wo er erscheint |
| `BossBattleName` | der Pal | Sein Name in Nachrichten, im Log und in Discord |
| `Uncapturable` | `false` | Niemand kann ihn fangen. |
| `CapturableAtHealthPercent` | `15` | Er lässt sich erst fangen, wenn er höchstens diesen Anteil seiner Lebenspunkte hat. |
| `DisableAI` | `false` | Er steht still. |
| `SpawnScale` | `1` | Seine Größe |
| `DamageTakenMultiplier` | `1` | Wie viel Schaden er nimmt. `0.5` ist die Hälfte. |
| `DamageDealtMultiplier` | `1` | Wie viel Schaden er macht |
| `DisableStatuses` | keine | Effekte, die bei ihm nicht wirken, zum Beispiel `Poison`, `Burn`, `Freeze`, `Electrical`, `Stun`, `Sleep` |
| `DisableDamageMeter` | `false` | Zählt keinen Schaden. `Default` geht dann an alle, die online sind. |
| `Rewards` | keine | Was die Spieler bekommen |

## Belohnungen {#rewards}

Ist der Boss tot oder gefangen, bekommt jeder Spieler, der Schaden gemacht hat, einen Platz. PalDefender sucht die Belohnung für diesen Platz, zum Beispiel `"1"`, sonst nimmt es `"Default"`. Wer den Server bis dahin verlassen hat, bekommt nichts.

![Ein Bosskampf beginnt](../../assets/client/boss-battle.mp4)

Ein Eintrag gibt genau eine Sache:

| Eintrag | Beispiel |
| --- | --- |
| Gegenstand | `{ "ItemID": "Money", "Count": 5000 }` |
| Ei | `{ "EggID": "PalEgg_Dark_05", "PalTemplate": "RaidReward", "Level": 50 }` |
| Erfahrung | `{ "EXP": 15000 }` |
| Technologiepunkte | `{ "TechnologyPoints": 2 }` |
| Antiktechnologiepunkte | `{ "AncientTechnologyPoints": 1 }` |

- Statt einer Zahl geht auch ein Bereich: `{ "Min": 100, "Max": 250 }`.
- `"Chance": 30` gibt den Eintrag in 30 von 100 Fällen, für jeden Spieler einzeln ausgewürfelt.

## Beute nach Zufall {#pools}

`Drops` würfelt jeden Eintrag für sich aus. Mit `Pools` kann eine Belohnung auch aus einer Gruppe auswählen:

```json
"1": {
    "Drops": [ { "ItemID": "Money", "Count": 10000 } ],
    "Pools": [
        {
            "Mode": "OneOf",
            "Chance": 35,
            "Entries": [
                { "ItemID": "AncientArmor", "Weight": 5 },
                { "ItemID": "AncientHelmet", "Weight": 5 },
                { "EggID": "PalEgg_Dark_05", "PalTemplate": "RaidReward", "Weight": 1 }
            ]
        },
        {
            "Mode": "Pick",
            "Rolls": 2,
            "Unique": false,
            "Entries": [
                { "ItemID": "Money", "Count": 5000, "Weight": 3 },
                { "ItemID": "AssaultRifleBullet", "Count": 100, "Weight": 1 }
            ]
        }
    ]
}
```

| `Mode` | Was es gibt |
| --- | --- |
| `OneOf` | Einen Eintrag. `Weight` sagt, wie wahrscheinlich jeder ist: 5 kommt fünfmal so oft wie 1. |
| `Pick` | `Rolls` Einträge, nach `Weight`. Mit `"Unique": false` kann einer mehrmals kommen. |
| `All` | Jeden Eintrag |
| `Independent` | Jeden Eintrag nach seiner eigenen `Chance` |

`Chance` der Gruppe sagt, wie oft sie überhaupt etwas gibt. Ohne diese Angabe immer. Ein Eintrag kann auch ein eigenes `Unique` haben, zum Beispiel für Geld, das zweimal kommen darf, in einer Gruppe, in der sich sonst nichts wiederholt.

## Prüfen {#check}

- Probier zuerst die Vorlage aus: `/givemepal_j ArenaAnubis`
- Das Log nennt Fehler und auch Felder, die an ihrer Stelle nichts bewirken, zum Beispiel `Weight` in `Drops`.
- `HealthMultiplier` und `HPMultiplier` gibt es nicht mehr. Setze `HP` in der Vorlage.
- Ist der Boss zu schnell besiegt? Erhöhe zuerst `HP`, dann senke `DamageTakenMultiplier`.
