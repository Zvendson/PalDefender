# Regras de importação

Estas regras dizem quais Pals os jogadores podem trazer da Caixa de Pals global para o seu servidor, e quão fortes eles podem ser.

| Arquivo em `PalDefender/Pals/ImportRules` | Para que serve |
| --- | --- |
| `Default.json` | As regras para todos os Pals |
| `Anubis.json` | Regras para um Pal. O nome do arquivo é o [id do Pal](https://paldeck.cc/pals). |
| `ExampleDefault.json`, `ExampleOverride.json` | Exemplos. O PalDefender não os lê. |

## Um exemplo {#example}

```json
{
    "PalSelectionMode": "AllowAllExceptBanned",
    "BannedPalIDs": ["JetDragon"],
    "MaxValueLimitAction": "ClampToMaxValues",
    "DisallowedPassivesAction": "RemoveFromPal",
    "DisallowedPassives": ["Legend", "Vampire"],
    "MaxLevel": 50,
    "MaxRank": 5,
    "PalSouls": { "Health": 20, "Attack": 20, "Defense": 20, "CraftSpeed": 20 },
    "IVs": { "Health": 100, "AttackMelee": 100, "AttackShot": 100, "Defense": 100 }
}
```

Aqui, tudo pode entrar, menos o Jetragon. O que é forte demais é reduzido, e duas passivas são removidas.

## Todos os campos {#fields}

| Campo | O que faz |
| --- | --- |
| `PalSelectionMode` | `AllowAllExceptBanned` permite todos, menos `BannedPalIDs`. `AllowOnlyListed` permite só `AllowedPalIDs`. Só em `Default.json`. |
| `AllowedPalIDs`, `BannedPalIDs` | As listas para isso. Só em `Default.json`. |
| `MaxValueLimitAction` | O que acontece com um Pal acima dos limites: `BlockImport` o recusa, `ClampToMaxValues` o reduz. |
| `MaxLevel`, `MaxRank`, `PalSouls`, `IVs` | Os limites, no máximo 255 |
| `DisallowedPassives` | Passivas que você não quer |
| `DisallowedPassivesAction` | `BlockImport` recusa o Pal, `RemoveFromPal` remove as passivas. |
| `ConditionMode` | `RequirePalCaptureCount` só deixa um jogador trazer um Pal depois de ter capturado o suficiente da espécie. `None` não exige nada. |
| `RequiredCaptureCount` | Quantos são necessários |
| `AllowGenderNone` | Se Pals sem gênero podem entrar |
| `BanIfPalIsImpossible` | Trata como trapaça um Pal que não pode existir |
| `Disabled` | `true` desliga estas regras |

Um servidor novo não proíbe nenhum Pal. Um arquivo de uma versão mais antiga mantém o que proíbe.
