# Invocaciones

Una invocación es un jefe con un lugar, poderes especiales y recompensas. PalDefender cuenta quién hace cuánto daño, y les da a los mejores luchadores lo que les prometas.

![Una invocación desde un archivo](../../assets/client/summon.mp4)

## En tres pasos {#steps}

1. Crea una [plantilla](pal-templates.md) para el jefe en `PalDefender/Pals/Templates`.
2. Guarda la invocación en `PalDefender/Pals/Summons`, por ejemplo como `ArenaBoss.json`.
3. Iníciala con `/summon ArenaBoss`, en la página *Creativo > Invocaciones* de la ventana, o mediante un [evento](events.md).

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

`/getpos` muestra las coordenadas del lugar donde estás.

## El jefe {#boss}

| Campo | Valor predeterminado | Qué hace |
| --- | --- | --- |
| `PalTemplate` | obligatorio | La plantilla del jefe. Su `HP` es la salud del jefe. |
| `X`, `Y`, `Z` | obligatorio | Dónde aparece |
| `BossBattleName` | el Pal | Su nombre en los mensajes, el registro y Discord |
| `Uncapturable` | `false` | Nadie puede capturarlo. |
| `CapturableAtHealthPercent` | `15` | Solo se puede capturar cuando le queda esta parte de su salud o menos. |
| `DisableAI` | `false` | Se queda quieto. |
| `SpawnScale` | `1` | Su tamaño |
| `DamageTakenMultiplier` | `1` | Cuánto daño recibe. `0.5` es la mitad. |
| `DamageDealtMultiplier` | `1` | Cuánto daño hace |
| `DisableStatuses` | ninguno | Efectos que no funcionan en él, como `Poison`, `Burn`, `Freeze`, `Electrical`, `Stun`, `Sleep` |
| `DisableDamageMeter` | `false` | No cuenta el daño. `Default` va entonces a todos los que están en línea. |
| `Rewards` | ninguno | Lo que reciben los jugadores |

## Recompensas {#rewards}

Cuando el jefe muere o se captura, cada jugador que hizo daño obtiene un puesto. PalDefender busca la recompensa de ese puesto, como `"1"`; si no la hay, usa `"Default"`. Quien ya se haya ido para entonces no recibe nada.

![Empieza una batalla contra un jefe](../../assets/client/boss-battle.mp4)

Una entrada da exactamente una cosa:

| Entrada | Ejemplo |
| --- | --- |
| Objeto | `{ "ItemID": "Money", "Count": 5000 }` |
| Huevo | `{ "EggID": "PalEgg_Dark_05", "PalTemplate": "RaidReward", "Level": 50 }` |
| Experiencia | `{ "EXP": 15000 }` |
| Puntos de tecnología | `{ "TechnologyPoints": 2 }` |
| Puntos de tecnología antigua | `{ "AncientTechnologyPoints": 1 }` |

- En lugar de un número también funciona un rango: `{ "Min": 100, "Max": 250 }`.
- `"Chance": 30` da la entrada en 30 de cada 100 casos, con un sorteo para cada jugador.

## Botín al azar {#pools}

`Drops` sortea cada entrada por separado. Con `Pools`, una recompensa también puede elegir de un grupo:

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

| `Mode` | Qué da |
| --- | --- |
| `OneOf` | Una entrada. `Weight` dice qué tan probable es cada una: 5 sale cinco veces más seguido que 1. |
| `Pick` | Tantas entradas como diga `Rolls`, según `Weight`. Con `"Unique": false`, una puede salir más de una vez. |
| `All` | Todas las entradas |
| `Independent` | Cada entrada según su propio `Chance` |

El `Chance` del grupo dice con qué frecuencia da algo. Sin él, siempre. Una entrada también puede tener su propio `Unique`, por ejemplo para dinero que puede salir dos veces en un grupo donde nada más se repite.

## Compruébala {#check}

- Prueba primero la plantilla: `/givemepal_j ArenaAnubis`
- El registro indica los errores, y también los campos que no hacen nada donde están, como `Weight` en `Drops`.
- `HealthMultiplier` y `HPMultiplier` ya no existen. Pon `HP` en la plantilla.
- ¿El jefe cae demasiado rápido? Sube primero `HP` y luego baja `DamageTakenMultiplier`.
