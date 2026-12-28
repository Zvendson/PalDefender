# Todos os arquivos

Tudo o que o PalDefender guarda fica na pasta `PalDefender`: em `Pal/Binaries/Win64` no Windows, em `Pal/Binaries/Linux` no Linux.

| Arquivo ou pasta | O que contém |
| --- | --- |
| `Config.json` | As [configurações](settings.md) |
| `AdminClient.json` | [Cargos](roles.md), admins, convites e a chave do servidor. Nunca o compartilhe. |
| `AdminClientOwnerPassword.txt` | A senha de uso único para o primeiro dono, até ser usada |
| `Banlist.json` | Os [banimentos](moderation.md#bans) |
| `WhiteList.json` | A [whitelist](moderation.md#whitelist) |
| `Moderation.json` | Motivos salvos, notas e avisos |
| `Reports.json`, `StaffChat.json`, `Gifts.json` | Denúncias, o chat da equipe e presentes para jogadores que estão offline |
| `Players.json` | Todos os jogadores que já entraram, com nomes, endereços IP e tempo de jogo. Sem `savePlayerIPs`, os endereços não são salvos. |
| `Zones.json`, `PlayerRules.json` | [Zonas e regras para jogadores](zones-and-rules.md) |
| `Events.json` | [Eventos](events.md) |
| `Kits.json` | [Kits](../client/creative.md#kits) |
| `Undo.json` | O que os admins deram e excluíram nos últimos tempos |
| `History.db` | O [histórico](logs-and-discord.md#history) |
| `StoredBases/` | [Bases salvas](bases.md) |
| `DeletedBases/` | O que havia em cada base destruída, para consulta |
| `Pals/Templates/` | [Modelos de Pals](pal-templates.md) |
| `Pals/Summons/` | [Invocações](summons.md) |
| `Pals/ImportRules/` | [Regras de importação](import-rules.md) |
| `Pals/Deleted/` | Uma cópia de cada Pal que um admin excluiu |
| `RESTAPI/` | As configurações e os tokens da [REST API](../api/index.md) |
| `Logs/` | Os [arquivos de log](logs-and-discord.md#logs) |
| `Crashes/` | Um relatório para cada [travamento](logs-and-discord.md#crashes) |

## Editar à mão {#editing}

- Depois de uma mudança em `Config.json`, `WhiteList.json` ou `Banlist.json`, escreva `/reloadcfg`.
- `Zones.json`, `PlayerRules.json`, `Events.json` e `Moderation.json` são lidos de novo sozinhos.
- Se um arquivo tem um erro, o PalDefender avisa no log, mantém o que tinha antes e não sobrescreve o seu arquivo.

## Backups {#backups}

Copie a pasta inteira de vez em quando, de preferência com o servidor desligado. Ela pertence ao mundo do servidor: bases salvas, presentes e a função de desfazer não funcionam em outro mundo, exceto as [cópias de bases](bases.md#copy).
