# Evocazioni

Un'evocazione è un boss con un luogo, poteri speciali e ricompense. PalDefender conta quanti danni fa ciascuno, e dà ai migliori combattenti ciò che prometti loro.

![Un'evocazione da un file](../../assets/client/summon.mp4)

## In tre passi {#steps}

1. Crea un [modello](pal-templates.md) per il boss in `PalDefender/Pals/Templates`.
2. Salva l'evocazione in `PalDefender/Pals/Summons`, per esempio come `ArenaBoss.json`.
3. Avviala con `/summon ArenaBoss`, nella pagina *Creativa > Evocazioni* della finestra, o tramite un [evento](events.md).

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

`/getpos` mostra le coordinate del punto in cui ti trovi.

## Il boss {#boss}

| Campo | Predefinito | Cosa fa |
| --- | --- | --- |
| `PalTemplate` | obbligatorio | Il modello del boss. Il suo `HP` è la salute del boss. |
| `X`, `Y`, `Z` | obbligatorio | Dove appare |
| `BossBattleName` | il Pal | Il suo nome nei messaggi, nel log e su Discord |
| `Uncapturable` | `false` | Nessuno può catturarlo. |
| `CapturableAtHealthPercent` | `15` | Si può catturare solo quando la sua salute è a questa percentuale o meno. |
| `DisableAI` | `false` | Sta fermo. |
| `SpawnScale` | `1` | La sua dimensione |
| `DamageTakenMultiplier` | `1` | Quanti danni subisce. `0.5` è la metà. |
| `DamageDealtMultiplier` | `1` | Quanti danni fa |
| `DisableStatuses` | nessuno | Effetti che non funzionano su di lui, come `Poison`, `Burn`, `Freeze`, `Electrical`, `Stun`, `Sleep` |
| `DisableDamageMeter` | `false` | Non conta i danni. `Default` va allora a tutti quelli online. |
| `Rewards` | nessuno | Cosa ricevono i giocatori |

## Ricompense {#rewards}

Quando il boss è morto o catturato, ogni giocatore che ha fatto danni riceve un posto in classifica. PalDefender cerca la ricompensa per quel posto, come `"1"`, altrimenti usa `"Default"`. Chi nel frattempo è uscito non riceve nulla.

![Una battaglia con un boss inizia](../../assets/client/boss-battle.mp4)

Una voce dà esattamente una cosa:

| Voce | Esempio |
| --- | --- |
| Oggetto | `{ "ItemID": "Money", "Count": 5000 }` |
| Uovo | `{ "EggID": "PalEgg_Dark_05", "PalTemplate": "RaidReward", "Level": 50 }` |
| Esperienza | `{ "EXP": 15000 }` |
| Punti tecnologia | `{ "TechnologyPoints": 2 }` |
| Punti tecnologia antica | `{ "AncientTechnologyPoints": 1 }` |

- Al posto di un numero funziona anche un intervallo: `{ "Min": 100, "Max": 250 }`.
- `"Chance": 30` dà la voce in 30 casi su 100, con un sorteggio per ogni giocatore.

## Bottino a sorte {#pools}

`Drops` sorteggia ogni voce per conto suo. Con `Pools`, una ricompensa può anche scegliere da un gruppo:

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

| `Mode` | Cosa dà |
| --- | --- |
| `OneOf` | Una voce. `Weight` dice quanto è probabile ciascuna: 5 esce cinque volte più spesso di 1. |
| `Pick` | Tante voci quante ne indica `Rolls`, secondo `Weight`. Con `"Unique": false` una può uscire più di una volta. |
| `All` | Ogni voce |
| `Independent` | Ogni voce secondo la propria `Chance` |

`Chance` del gruppo dice quanto spesso dà qualcosa. Senza, sempre. Anche una voce può avere un proprio `Unique`, per esempio per denaro che può uscire due volte in un gruppo dove nient'altro lo fa.

## Controllala {#check}

- Prova prima il modello: `/givemepal_j ArenaAnubis`
- Il log indica gli errori, e anche i campi che non hanno effetto dove si trovano, come `Weight` in `Drops`.
- `HealthMultiplier` e `HPMultiplier` non esistono più. Imposta `HP` nel modello.
- Il boss viene sconfitto troppo in fretta? Aumenta prima `HP`, poi abbassa `DamageTakenMultiplier`.
