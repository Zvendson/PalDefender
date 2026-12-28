# Configurações

Todas as configurações ficam em `PalDefender/Config.json`. O PalDefender cria o arquivo na primeira inicialização e, depois de uma atualização, adiciona as configurações novas com o valor padrão. Ele nunca altera um valor que você definiu.

- **No jogo**: *Configurações do servidor*, na janela. Uma mudança vale na hora.
- **No arquivo**: salve-o e depois escreva `/reloadcfg` no chat ou via RCON. O servidor pode continuar rodando.

![As configurações na janela](../../assets/client/server-settings.png)

!!! note "Os símbolos nas tabelas"
    :material-key: No início, só o dono pode alterar. :material-restart: É preciso reiniciar o servidor.

Se o PalDefender não consegue ler o arquivo, por exemplo porque falta uma vírgula, ele avisa no log, mantém as configurações anteriores e não mexe no arquivo. Corrija-o e escreva `/reloadcfg`. JSON não aceita comentários nem vírgula depois da última entrada.

## Punições e avisos {#punishments}

| Configuração | Padrão | O que faz |
| --- | --- | --- |
| `shouldWarnCheaters` | `true` | Diz aos jogadores no chat que foram pegos trapaceando. |
| `shouldWarnCheatersReason` | `false` | Também informa com o que foram pegos. |
| `shouldKickCheaters` | `true` | Expulsa os jogadores pegos trapaceando. |
| `shouldBanCheaters` | `false` | Bane os jogadores pegos trapaceando. |
| `shouldIPBanCheaters` | `false` | Bane o endereço IP dos jogadores pegos trapaceando. Outros que usam o mesmo endereço também são banidos. |
| `allowPlayerReports` | `true` | Permite que jogadores denunciem outros aos admins com /report no chat. |
| `warningsUntilKick` | `0` | Quando houver pelo menos esta quantidade de avisos de admins, cada novo aviso também expulsa o jogador. 0 para nunca. |
| `warningsUntilBan` | `0` | Quando houver pelo menos esta quantidade de avisos de admins, cada novo aviso também bane o jogador. 0 para nunca. |
| `warningBanMinutes` | `0` | Quanto dura um banimento por avisos demais, em minutos. 0 para sempre. |

## Verificações de trapaça {#checks}

| Configuração | Padrão | O que faz |
| --- | --- | --- |
| `itemSpawnDetectionEnabled` | `true` | Pega jogadores que criam itens do nada. |
| `itemDupeDetectionEnabled` | `true` | Bloqueia mover ou comprar uma quantidade negativa de itens, o que os duplica. |
| `inventoryProtectionEnabled` | `true` | Impede que jogadores peguem ou destruam itens de outros jogadores. |
| `containerAccessDetectionEnabled` | `true` | Pega jogadores que mexem em contêineres que não são deles. |
| `fleaMarketDetectionEnabled` | `true` | Pega trapaças no mercado de pulgas. |
| `fishingDetectionEnabled` | `true` | Bloqueia pegar peixes sem pescá-los e gastar a isca de outros. |
| `palAccessDetectionEnabled` | `true` | Bloqueia pegar, mover, soltar ou vender os Pals de outros jogadores. |
| `impersonationDetectionEnabled` | `true` | Bloqueia solicitações em nome de outro jogador e nomear um mestre de guilda sem ser um. |
| `malformedRequestDetectionEnabled` | `true` | Bloqueia solicitações com valores que podem derrubar o servidor. |
| `rewardDetectionEnabled` | `true` | Bloqueia pegar recompensas por emotes que nenhum NPC dá e pedir peixes sem pagar. |
| `attackSkillDetectionEnabled` | `true` | Bloqueia dar aos Pals habilidades de ataque que não aprenderam, ou mais do que cabem. |
| `baseCampDupeDetectionEnabled` | `true` | Bloqueia construir bem na borda de uma base, o que duplica itens. |
| `flyDetectionEnabled` | `true` | Pega jogadores que voam sem um pal para voar. |
| `interactionDistanceDetectionEnabled` | `true` | Pega jogadores que pegam ou usam coisas longe demais. |
| `lockedRecipeDetectionEnabled` | `true` | Bloqueia fabricar o que o jogador ainda não desbloqueou. |
| `workbenchRecipeDetectionEnabled` | `true` | Bloqueia receitas em uma bancada que não as tem. |
| `techPointDetectionEnabled` | `true` | Bloqueia o desbloqueio de tecnologias sem pontos suficientes. |
| `palSphereDetectionEnabled` | `true` | Pega jogadores que lançam Pal Spheres que não têm. |
| `illegalSphereDetectionEnabled` | `true` | Pega jogadores que usam Esferas Pal que ninguém consegue obter no jogo. |
| `palStatsDetectionEnabled` | `true` | Pega jogadores que aumentam os atributos de um pal de formas que o jogo não permite. |
| `punishIllegalPalStats` | `true` | Também pune o jogador. Desligado apenas registra no log. |
| `surgeryDetectionEnabled` | `true` | Bloqueia cirurgia em pals sem falar com o médico. |
| `punishSurgeryExploit` | `true` | Também pune quem tenta cirurgia sem o médico. Desligado apenas registra no log. |
| `debugFunctionDetectionEnabled` | `true` | Pega jogadores que usam as funções de desenvolvedor do jogo. |
| `forgedDamageDetectionEnabled` | `true` | Pega dano e mortes que um jogador apenas alega ter causado. |
| `pvpDetectionEnabled` | `true` | Pega dano em outros jogadores e seus pals quando o servidor não permite. |
| `liftDetectionEnabled` | `true` | Impede que jogadores levantem outros jogadores e seus Pals. |
| `dismantleDetectionEnabled` | `true` | Impede que jogadores desmontem as construções dos outros. |
| `renameDetectionEnabled` | `true` | Impede que jogadores renomeiem outros jogadores. |
| `doubleLoginDetectionEnabled` | `true` | Recusa a entrada de uma conta que já está no servidor. |

## Fôlego, dano e munição {#stamina}

| Configuração | Padrão | O que faz |
| --- | --- | --- |
| `staminaCheatDetectionEnabled` | `true` | Pega jogadores cujo vigor nunca diminui. |
| `staminaCheatDetectionThresholdSeconds` | `5` | Por quantos segundos isso precisa durar para contar como trapaça. |
| `damageCheatDetectionEnabled` | `true` | Pega jogadores que causam mais dano do que podem. |
| `damageCheatDetectionTolerancePercent` | `25` | Quanto acima do possível ainda é permitido, em porcentagem. |
| `damageCheatDetectionWeaponBasePowerMultiplier` | `3` | Quantas vezes o poder da arma pode ser aplicado em um golpe. |
| `ammoCheatDetectionEnabled` | `true` | Pega armas com munição impossível. |

## Coleta à distância {#picking-up}

| Configuração | Padrão | O que faz |
| --- | --- | --- |
| `antiVacuumEnabled` | `true` | Impede que jogadores peguem coisas de muito longe. |
| `antiVacuumMaxPickupDistance` | `800` | A que distância algo pode estar para ser pego. 100 é um metro. |
| `antiVacuumBlockAutoPickup` | `true` | Verifica os itens no chão. |
| `antiVacuumBlockRelicObtain` | `true` | Verifica as efígies no mundo. |
| `antiVacuumBlockNoteObtain` | `true` | Verifica as notas no mundo. |
| `antiVacuumBlockEggPickup` | `true` | Bloqueia a coleta automática de ovos. |
| `antiVacuumShowBlockMessage` | `true` | Diz ao jogador que ele estava longe demais. |
| `antiVacuumBlockMessage` | um texto | O que leem quando estão longe demais. |

## Quem pode entrar {#joining}

| Configuração | Padrão | O que faz |
| --- | --- | --- |
| `useWhitelist` :material-key: | `false` | Só permite a entrada de jogadores que estão na lista de permissões. |
| `whitelistMessage` | um texto | O que leem os jogadores que não estão na whitelist. |
| `bannedNames` :material-key: | `anquan666`, `Goldberg` | Recusa a entrada de jogadores cujo nome contenha um destes textos. As letras maiúsculas fazem diferença. |
| `uniquePlayerNames` | `true` | Impede que dois jogadores tenham o mesmo nome, em maiúsculas ou minúsculas. Quem entra com um nome em uso ganha um número no final. |
| `reservedNames` | [uma lista](moderation.md#names) | Nomes que nenhum jogador pode ter, independentemente de maiúsculas ou minúsculas; * vale por qualquer coisa. Quem entrar com um deles passa a se chamar Player e um número. Ninguém pode ter o nome do PalDefender, mesmo sem esta lista. |

## Chat e textos {#texts}

| Configuração | Padrão | O que faz |
| --- | --- | --- |
| `language` | `en` | O idioma que o PalDefender fala no chat e com os jogadores. Os arquivos de log continuam em inglês. |
| `chatSenderName` | `PalDefender` | O nome com que o PalDefender escreve no chat. O jogo mostra SYSTEM em azul e qualquer outro nome em branco, e mensagens longas chegam em várias partes com outro nome. |
| `MOTD` | três linhas | O que os jogadores leem no chat ao entrar, linha por linha. {PlayerName} e {ServerName} são preenchidos. |
| `bannedChatWords` | `mmoexp`, `mm0exp` | Retém mensagens do chat que contêm uma destas palavras. Admins do jogo podem escrevê-las. |
| `allowWhispers` | `true` | Permite que os jogadores troquem mensagens em particular com /w e respondam com /r. Os admins podem ler no histórico. |
| `hideChatFromOthers` | `true` | Envia o chat da guilda, o chat para jogadores próximos e as mensagens particulares somente aos jogadores que podem vê-los. Sem isso, o jogo de cada jogador recebe tudo e apenas oculta o que não deve mostrar. |
| `chatBypassWait` | `true` | Permite que os jogadores escrevam tão rápido quanto quiserem. Desligado mantém a pausa que o jogo faz. |
| `chatMessageMaxLen` | `128` | Qual o tamanho máximo de uma linha no chat. O PalDefender divide as próprias linhas maiores em várias e não aceita comandos maiores. |

## Anúncios no chat {#announcements}

| Configuração | Padrão | O que faz |
| --- | --- | --- |
| `announceConnections` | `false` | Diz no chat quem entra e sai. |
| `announceAdminConnections` | `false` | Diz isso também dos admins. |
| `announcePunishments` | `false` | Diz no chat quem foi expulso ou banido por trapacear. |
| `announcePlayerDeaths` | `false` | Diz no chat quem morreu, e como. |
| `announceOpenOilrigBoxes` | `false` | Diz no chat quem abriu o último baú de uma plataforma petrolífera. |
| `announceHelicopterKills` | `false` | Diz no chat quem derrubou o helicóptero de uma plataforma petrolífera. |
| `announcePlayerSummons` | `false` | Diz no chat quais chefes de invasão os jogadores invocam. |
| `announceAdminSummons` | `false` | Diz no chat quais Pals os admins geram e onde. |
| `announceAdminSummonsKill` | `true` | Diz no chat quem matou um Pal gerado por um admin. |

## Regras do jogo {#rules}

| Configuração | Padrão | O que faz |
| --- | --- | --- |
| `blockEmergencyRespawn` | `true` | Desativa o renascimento de emergência no menu do jogo. |
| `palStatsMaxRank` | `-1` | Até onde os jogadores podem aumentar os atributos de um Pal. 0 para nada, -1 até onde o jogo permitir. |
| `bannedBaseWorkers` | `KingWhale`, `BOSS_KingWhale`, `BOSS_KingWhale_otomo` | Os IDs dos Pals que não podem trabalhar em uma base. Variantes, como os Pals Alfa, precisam de uma entrada própria. |
| `oilrigChestLockSeconds` | `300` | Por quantos segundos somente a guilda que derrubou o helicóptero pode abrir o último baú de uma grande plataforma petrolífera. 0 para não haver bloqueio. |
| `droppedPalPickupRange` | `99999` | A que distância um Pal largado pode estar para ser recolhido. 100 é um metro. |
| `treeHitPauseSeconds` | `0.1` | Quantos segundos precisam passar entre dois golpes em árvores. |
| `pvpMaxToBuildingDamage` | `100` | O dano máximo que um golpe causa nas construções dos outros. 0 para nenhum. |

## Histórico do jogador {#history}

| Configuração | Padrão | O que faz |
| --- | --- | --- |
| `keepHistory` :material-key: :material-restart: | `true` | Guarda o que jogadores e admins fazem. |
| `keepHistoryDays` :material-key: :material-restart: | `90` | Por quantos dias isso é guardado; o que for mais antigo é excluído. 0 para sempre. |
| `recordPositions` :material-key: | `true` | Guarda onde os jogadores estão, para os trajetos e o mapa de calor no mapa. Precisa que o histórico esteja ligado. |
| `keepPositionsDays` :material-key: :material-restart: | `7` | Por quantos dias os locais dos jogadores são guardados, mas não por mais tempo que o resto do histórico. 32 jogadores que nunca descansam ocupam 6 MB por dia. |
| `shareChatHistory` | `true` | Permite que todo jogador com o PalDefender Client leia o chat global, não só os admins. |
| `shareChatSinceFirstJoin` | `true` | Eles só leem o que foi escrito desde que entraram pela primeira vez. |

## Arquivos de log {#logs}

| Configuração | Padrão | O que faz |
| --- | --- | --- |
| `logChat` | `true` | Registra o chat no log. |
| `logPlayerLogins` | `true` | Registra no log quem entra e sai. |
| `logPlayerDeaths` | `true` | Registra no log quem morreu, e como. |
| `logPlayerBuildings` | `true` | Registra no log o que os jogadores constroem e desmontam. |
| `logPlayerSummons` | `true` | Registra no log quais chefes de invasão os jogadores invocam. |
| `logPlayerCaptures` | `true` | Registra no log quais Pals os jogadores capturam. |
| `logCraftings` | `true` | Registra no log o que os jogadores fabricam. |
| `logTechUnlocks` | `true` | Registra no log quais tecnologias os jogadores desbloqueiam. |
| `logFleaMarket` | `true` | Registra no log o que é vendido e comprado no mercado de pulgas. |
| `logOpenOilrigBoxes` | `true` | Registra no log quem abre os baús das plataformas petrolíferas. |
| `logHelicopterKills` | `true` | Registra no log quem derruba os helicópteros das plataformas petrolíferas. |
| `logPlayerDamage` | `false` | Registra no log o dano que os jogadores causam. É muita coisa. |
| `logSummonDamage` | `true` | Grava em um arquivo separado todo golpe sofrido e causado por um Pal gerado. |
| `logAllDamage` | `false` | Grava em um arquivo separado todo golpe contra qualquer pessoa. É muita coisa em um servidor movimentado. |
| `logPlayerIP` | `true` | Escreve o endereço IP dos jogadores ao lado do nome. |
| `logPlayerUID` | `false` | Escreve o PlayerUId dos jogadores ao lado do nome. |
| `savePlayerIPs` | `true` | Guarda os endereços IP dos jogadores no Players.json. |
| `logRCON` | `false` | Registra no log os comandos que chegam pelo RCON. |
| `logNetworking` | `false` | Grava em um arquivo separado o que os jogos dos jogadores pedem ao servidor. É muita coisa. |
| `logNetworkingToConsole` | `true` | Também mostra no console do servidor. |

## Webhooks do Discord {#webhooks}

| Configuração | Padrão | O que faz |
| --- | --- | --- |
| `PalWebhooks.webhookURL_Chat` :material-key: | vazio | Onde o PalDefender publica o chat. |
| `PalWebhooks.webhookURL_GuildChat` :material-key: | vazio | Onde o PalDefender publica o chat das guildas. |
| `PalWebhooks.webhookURL_Commands` :material-key: | vazio | Onde o PalDefender publica os comandos usados. |
| `PalWebhooks.webhookURL_Deaths` :material-key: | vazio | Onde o PalDefender publica quem morreu. |
| `PalWebhooks.webhookURL_JoinLeave` :material-key: | vazio | Onde o PalDefender publica quem entra e sai. |
| `PalWebhooks.webhookURL_Summons` :material-key: | vazio | Onde o PalDefender publica o que é invocado. |
| `PalWebhooks.webhookURL_Oilrig` :material-key: | vazio | Onde o PalDefender publica o que acontece nas plataformas petrolíferas. |
| `PalWebhooks.webhookURL_AntiCheats` :material-key: | vazio | Onde o PalDefender publica quem é pego trapaceando. |

## Comandos de admin {#commands}

| Configuração | Padrão | O que faz |
| --- | --- | --- |
| `useAdminWhitelist` :material-key: | `true` | Só aceita comandos de admin no chat vindos dos endereços IP de admin. |
| `adminIPs` :material-key: | `127.0.0.1` | Os endereços IP de admin. |
| `adminAutoLogin` :material-key: | `false` | Torna admin do jogo, sem senha, quem entrar de um endereço IP de admin. |
| `allowGodmodeOnehit` :material-key: | `false` | Admins no modo deus matam com um só golpe. |
| `preventAdminPasswordInChat` :material-key: | `true` | Retém mensagens do chat que contêm a senha de admin do servidor. |

## Servidor e RCON {#server}

| Configuração | Padrão | O que faz |
| --- | --- | --- |
| `exitServerOnStartupFailure` :material-restart: | `true` | Para o servidor quando o PalDefender não consegue iniciar, para que ele nunca rode sem proteção. |
| `RCONTimeout` | `31` | Depois de quantos segundos sem comando uma conexão RCON é fechada. |
| `RCONbase64` | `false` | Lê como Base64 tudo o que chega por RCON e pode ser lido assim. O PalDefender reconhece Base64 mesmo sem isso, então quase nunca é preciso. |

## A mensagem do dia {#motd}

`MOTD` é uma lista de linhas. O PalDefender substitui estas palavras:

`{ServerName}`, `{PlayerName}`, `{Difficulty}`, `{DeathPenalty}`, `{IsPvP}`, `{IsHardcore}`, `{FriendlyFire}`, `{ExpRate}`, `{PalCaptureRate}`, `{PalSpawnNumRate}`, `{EnemyDropItemRate}`, `{PalEggDefaultHatchingTime}`, `{DayTimeSpeedRate}`, `{NightTimeSpeedRate}`, `{PalStomachDecreaceRate}`, `{PalStaminaDecreaceRate}`, `{SupplyDropSpan}`, `{BaseCampMaxNumInGuild}`, `{MaxBuildingLimitNum}`, `{AllowGlobalPalboxExport}`, `{AllowGlobalPalboxImport}`

```json
"MOTD": [
    "Welcome {PlayerName} to {ServerName}!",
    "Experience: x{ExpRate}. Have fun!"
]
```

## Idiomas {#languages}

`language` aceita um destes: `de`, `en`, `es`, `es-MX`, `fr`, `id`, `it`, `ja`, `ko`, `pl`, `pt-BR`, `ru`, `th`, `tr`, `vi`, `zh-Hans`, `zh-Hant`.

Vale para mensagens no chat, respostas a comandos, os motivos de expulsões e banimentos, e a REST API. Os arquivos de log e o console continuam em inglês, assim como os nomes de itens e Pals. O PalDefender traduz os seus próprios textos padrão, como `MOTD`, enquanto você não os alterar.
