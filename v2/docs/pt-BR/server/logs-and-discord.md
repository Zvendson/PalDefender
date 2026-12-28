# Logs, histórico e Discord

## Arquivos de log {#logs}

O PalDefender grava em `PalDefender/Logs`. As [configurações](settings.md#logs) que começam com `log` definem o quê. Os acertos em Pals invocados vão para `Logs/SummonDamage`.

## O histórico {#history}

O histórico guarda o que os jogadores fizeram: entradas, chat, comandos, capturas, fabricação, construção, mortes, negociações e o que os admins fizeram. Leia-o na página *Histórico* da janela. Ele fica em `PalDefender/History.db`, um banco de dados SQLite.

![O histórico de um jogador](../../assets/client/history.png)

| Configuração | O que faz |
| --- | --- |
| `keepHistory` | Guarda o histórico. |
| `keepHistoryDays` | Por quantos dias. `0` é para sempre. |
| `recordPositions` | Guarda também onde os jogadores estiveram, para os trajetos e o mapa de calor. |
| `keepPositionsDays` | Por quantos dias isso é guardado. 32 jogadores em movimento o dia todo ocupam cerca de 6 MB por dia. |

As senhas são retiradas dos comandos antes de eles serem gravados.

## Discord {#discord}

O PalDefender pode escrever em canais do seu Discord.

1. No Discord, abra as configurações do canal, depois *Integrations* (Integrações) e *Webhooks*, e crie um novo.
2. Copie o endereço dele.
3. Coloque-o em `PalWebhooks`, no `Config.json`, ou em *Configurações do servidor > Webhooks do Discord*, na janela.

```json
"PalWebhooks": {
    "webhookURL_Chat": "https://discord.com/api/webhooks/...",
    "webhookURL_AntiCheats": "https://discord.com/api/webhooks/..."
}
```

| Webhook | Do que precisa |
| --- | --- |
| `webhookURL_Deaths` | `announcePlayerDeaths` ou `logPlayerDeaths` |
| `webhookURL_JoinLeave` | `announceConnections` |
| `webhookURL_Oilrig` | `announceOpenOilrigBoxes`, `announceHelicopterKills` |

Os [outros](settings.md#webhooks) não precisam de mais nada. Não chega nada? O log diz por que o Discord recusou uma mensagem.

!!! warning "Trate o endereço como uma senha"
    Quem o tem pode escrever no seu canal. A janela nunca o mostra, só se ele está definido.

## Quando o servidor trava {#crashes}

O PalDefender grava uma pasta em `PalDefender/Crashes` com um `Report.txt`: o que travou, as versões, os mods carregados e as últimas linhas do log. Ids de jogadores, endereços IP e senhas são omitidos.

Para obter ajuda, envie o `Report.txt` no [Discord](https://discord.gg/bdTxPbwSEW) ou no [GitHub](https://github.com/Ultimeit/PalDefender/issues). O `Dump.dmp` é um pedaço da memória do servidor. Envie-o só a pessoas em quem você confia.
