# Da versão 1 para a 2.0

O PalDefender 2.0 aproveita as suas configurações, banimentos, whitelist, modelos e regras de importação da versão 1.10. Duas coisas podem precisar da sua ajuda: ferramentas que usam a REST API e admins que usavam trapaças.

## Antes de atualizar {#before-you-update}

1. Se a sua versão é mais antiga que a 1.10, inicie a 1.10.2 uma vez. Só ela aproveita as configurações mais antigas.
2. Faça uma cópia da pasta `PalDefender`. Você precisa dela se quiser voltar.
3. Atualize as suas ferramentas que usam a REST API, veja abaixo.

## O que é migrado sozinho {#what-moves-by-itself}

A primeira inicialização lê os nomes antigos e salva os novos:

| Antes | Agora |
| --- | --- |
| `disableIllegalItemProtection` | `illegalSphereDetectionEnabled` (com o valor invertido) |
| `dontAnnounceAdminConnections` | `announceAdminConnections` (com o valor invertido) |
| `preventUnsupportedWorkbenchRecipes` | `workbenchRecipeDetectionEnabled` |
| `preventDoctorSurgiExploit` | `surgeryDetectionEnabled` |
| `doActionUponDoctorSurgiExploit` | `punishSurgeryExploit` |
| `doActionUponIllegalPalStats` | `punishIllegalPalStats` |
| `steamidProtection` | `doubleLoginDetectionEnabled` |
| `BannedCampWorker` | `bannedBaseWorkers` |
| `OilrigGoalBoxLocktime` | `oilrigChestLockSeconds` |
| `treeLimiter` | `treeHitPauseSeconds` |
| `bannedTechnologies`, `disableButchering`, `disableRenaming`, `disablePalRenaming` | [Regras para jogadores](zones-and-rules.md#player-rules) |
| `allowAdminCheats`, `adminCheats` | O cargo [Game admin](roles.md#game-admin) |

As configurações que começam com `antiDupe`, além de `pvpMaxToPalDamage` e `pveMaxToPalBanThreshold`, já não faziam nada e foram removidas.

## Admins {#admins}

Os jogadores que entram com `/AdminPassword` agora têm o cargo `Game admin`. O PalDefender o preenche a partir das suas configurações antigas, para que eles possam fazer o que podiam antes. Quem tem um cargo próprio só pode fazer o que esse cargo permite.

## REST API {#rest-api}

Os endereços antigos não existem mais. Cada um tem um novo, veja [migrar da versão 1](../api/moving.md). Um token com `REST.*` agora pode fazer muito mais do que antes, por isso confira os seus tokens.

## Voltar à versão anterior {#going-back}

Pare o servidor, coloque de volta os arquivos antigos e a sua cópia da pasta `PalDefender`, e inicie-o. A [wiki da versão 1](https://zvendson.github.io/PalDefender/) continua no ar.
