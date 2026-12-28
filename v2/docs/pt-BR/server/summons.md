# Invocações

Uma invocação é um chefe com um local, poderes especiais e recompensas. O PalDefender conta quanto dano cada um causa e dá aos melhores combatentes o que você prometeu.

![Uma invocação a partir de um arquivo](../../assets/client/summon.mp4)

## Em três passos {#steps}

1. Crie um [modelo](pal-templates.md) para o chefe em `PalDefender/Pals/Templates`.
2. Salve a invocação em `PalDefender/Pals/Summons`, por exemplo como `ArenaBoss.json`.
3. Inicie-a com `/summon ArenaBoss`, na página *Criativo > Invocações* da janela, ou por meio de um [evento](events.md).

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

`/getpos` mostra as coordenadas do local onde você está.

## O chefe {#boss}

| Campo | Padrão | O que faz |
| --- | --- | --- |
| `PalTemplate` | obrigatório | O modelo do chefe. O `HP` dele é a vida do chefe. |
| `X`, `Y`, `Z` | obrigatório | Onde ele aparece |
| `BossBattleName` | o Pal | O nome dele nas mensagens, no log e no Discord |
| `Uncapturable` | `false` | Ninguém pode capturá-lo. |
| `CapturableAtHealthPercent` | `15` | Ele só pode ser capturado com esta parte da vida ou menos. |
| `DisableAI` | `false` | Ele fica parado. |
| `SpawnScale` | `1` | O tamanho dele |
| `DamageTakenMultiplier` | `1` | Quanto dano ele recebe. `0.5` é a metade. |
| `DamageDealtMultiplier` | `1` | Quanto dano ele causa |
| `DisableStatuses` | nenhum | Efeitos que não funcionam nele, como `Poison`, `Burn`, `Freeze`, `Electrical`, `Stun`, `Sleep` |
| `DisableDamageMeter` | `false` | Não conta o dano. `Default` então vai para todos que estão online. |
| `Rewards` | nenhum | O que os jogadores ganham |

## Recompensas {#rewards}

Quando o chefe é morto ou capturado, cada jogador que causou dano recebe uma colocação. O PalDefender procura a recompensa dessa colocação, como `"1"`, e se ela não existir usa `"Default"`. Quem já tiver saído não ganha nada.

![Uma batalha contra chefe começa](../../assets/client/boss-battle.mp4)

Uma entrada dá exatamente uma coisa:

| Entrada | Exemplo |
| --- | --- |
| Item | `{ "ItemID": "Money", "Count": 5000 }` |
| Ovo | `{ "EggID": "PalEgg_Dark_05", "PalTemplate": "RaidReward", "Level": 50 }` |
| Experiência | `{ "EXP": 15000 }` |
| Pontos de tecnologia | `{ "TechnologyPoints": 2 }` |
| Pontos de tecnologia antiga | `{ "AncientTechnologyPoints": 1 }` |

- Em vez de um número, também funciona um intervalo: `{ "Min": 100, "Max": 250 }`.
- `"Chance": 30` dá a entrada em 30 de 100 casos, com um sorteio para cada jogador.

## Prêmios por sorteio {#pools}

`Drops` sorteia cada entrada separadamente. Com `Pools`, uma recompensa também pode escolher de um grupo:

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

| `Mode` | O que dá |
| --- | --- |
| `OneOf` | Uma entrada. `Weight` diz a probabilidade de cada uma: 5 sai cinco vezes mais do que 1. |
| `Pick` | `Rolls` entradas, conforme `Weight`. Com `"Unique": false`, uma delas pode sair mais de uma vez. |
| `All` | Todas as entradas |
| `Independent` | Cada entrada conforme a sua própria `Chance` |

A `Chance` do grupo diz com que frequência ele dá alguma coisa. Sem ela, sempre. Uma entrada também pode ter o seu próprio `Unique`, por exemplo para dinheiro que pode sair duas vezes em um grupo onde nada mais se repete.

## Verificar {#check}

- Teste primeiro o modelo: `/givemepal_j ArenaAnubis`
- O log aponta os erros e também os campos que não fazem nada onde estão, como `Weight` em `Drops`.
- `HealthMultiplier` e `HPMultiplier` não existem mais. Defina `HP` no modelo.
- O chefe é derrotado rápido demais? Primeiro aumente `HP`, depois reduza `DamageTakenMultiplier`.
