# Modelos de Pals

Um modelo descreve um Pal em um arquivo: espécie, nível, habilidades, passivas e mais. Use-o para dar o Pal, invocá-lo, colocá-lo em um ovo ou como chefe de uma [invocação](summons.md).

!!! tip "Mais fácil do que à mão"
    [paldeck.cc/creator](https://paldeck.cc/creator) cria esses arquivos para você. Na janela, *Dar um Pal* faz o mesmo sem nenhum arquivo.

## Como usar {#use}

1. Salve o arquivo em `PalDefender/Pals/Templates`, por exemplo como `ArenaAnubis.json`. Subpastas também funcionam.
2. Teste: `/givemepal_j ArenaAnubis`
3. Use: `/givepal_j`, `/spawnpal_j`, `/giveegg_j`, uma invocação ou a [REST API](../api/index.md).

`/exportpals <player>` salva os Pals de um jogador como modelos, um bom começo para os seus.

## Um pequeno exemplo {#example}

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

Só `PalID` é obrigatório. O que você deixar de fora recebe o valor padrão do jogo.

## Todos os campos {#fields}

| Campo | O que é |
| --- | --- |
| `PalID` | O [id do Pal](https://paldeck.cc/pals). Muitas vezes ele é diferente do nome. |
| `UniqueNPCID` | O id de um NPC, para invocar um |
| `Nickname` | Um nome próprio |
| `SkinId` | Uma skin. `/getskinids` lista todas. |
| `Gender` | `Male`, `Female` ou `None` |
| `Level`, `Exp` | Nível e experiência |
| `Shiny` | `true` faz dele um Pal sortudo |
| `PartnerSkillLevel` | Nível da habilidade de parceiro, no mínimo 1 |
| `CondensedPals` | Quantos Pals foram condensados nele |
| `FriendshipPoints` | A confiança dele |
| `HP`, `SP`, `MP`, `Shield` | Vida, vigor, mana e escudo. `HP` também é a vida máxima de um Pal invocado. |
| `Hunger`, `MaxHunger`, `SAN` | Comida e sanidade |
| `CraftSpeed`, `Support` | Velocidade de trabalho e suporte |
| `PalSouls` | Almas de Pal: `Health`, `Attack`, `Defense`, `CraftSpeed` |
| `IVs` | Talentos: `Health`, `AttackMelee`, `AttackShot`, `Defense` |
| `ActiveSkills` | As [habilidades](https://paldeck.cc/skills) que ele usa |
| `LearntSkills` | Mais habilidades que ele conhece |
| `Passives` | As [passivas](https://paldeck.cc/passives) dele, quatro no jogo normal |
| `ExtraWorkSuitabilities` | Níveis de trabalho extras, como `"Mining": 2` |
| `DisableWorkPreferences` | Uma lista de trabalhos que ele não faz |
| `PhysicalHealth` | `Healthful`, `MinorInjury`, `Severe`, `Dying` |
| `WorkerSick` | `None`, `Cold`, `Sprain`, `Bulimia`, `GastricUlcer`, `Fracture`, `Weakness`, `DepressionSprain`, `DisturbingElement` |

Os tipos de trabalho são `EmitFlame`, `Watering`, `Seeding`, `GenerateElectricity`, `Handcraft`, `Collection`, `Deforest`, `Mining`, `OilExtraction`, `ProductMedicine`, `Cool`, `Transport`, `MonsterFarm`.

## Não funciona? {#help}

- O arquivo precisa ser um JSON válido: sem comentários e sem vírgula depois da última entrada.
- Confira os ids letra por letra.
- O log diz o que está errado no arquivo.
