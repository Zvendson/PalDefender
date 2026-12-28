# REST API

Com a REST API, os seus próprios programas podem fazer tudo o que a janela faz: um site que mostra quem está online, um bot do Discord que bane, uma loja que entrega itens.

## Como ativar {#start}

1. Abra `PalDefender/RESTAPI/RESTConfig.json` e mude `"Enabled"` para `true`.
2. Crie um token, veja abaixo.
3. Reinicie o servidor. O log mostra `Running PalDefender RESTAPI on port 17993`.

| Campo | Padrão | O que faz |
| --- | --- | --- |
| `Enabled` | `false` | Ativa a API. |
| `Address` | `0.0.0.0` | De onde ela pode ser acessada. `127.0.0.1` é só a própria máquina. |
| `Port` | `17993` | A porta |
| `LogConsole` | `false` | Mostra as requisições no console. |
| `DefaultPermissions` | nenhum | O que uma requisição sem token pode fazer. É melhor deixar vazio. |
| `Cors` | todos | Quais sites podem usar a API a partir de um navegador |

!!! danger "Não abra a porta para a internet"
    A API não é criptografada. Defina `Address` como `127.0.0.1` se o seu programa roda na mesma máquina. Se você precisa de acesso externo, coloque na frente dela um proxy reverso com HTTPS, como Caddy ou nginx.

## Tokens {#tokens}

Cada arquivo em `PalDefender/RESTAPI/Tokens` é um token, exceto `TokenExample.json`. Copie esse arquivo, dê outro nome à cópia e altere o conteúdo:

```json
{
    "Name": "Website",
    "Token": "a long random text that nobody can guess",
    "Permissions": ["REST.Players.List", "REST.Server.Status"]
}
```

Crie um token para cada programa. O nome dele aparece no histórico, e assim você vê qual programa fez o quê. `/reloadcfg` lê os tokens de novo.

## Permissões {#permissions}

A permissão de um endereço é `REST.` mais as duas partes dele: `players/give-item` precisa de `REST.Players.GiveItem`, e `guilds/set-rank` precisa de `REST.Guilds.SetRank`. `REST.Players.*` libera um grupo inteiro, e `REST.*` libera tudo.

Estas têm outro nome:

| Endereço | Permissão |
| --- | --- |
| `players/inventory` | `REST.Items.Read` |
| `players/pals` | `REST.Pals.Read` |
| `players/technologies` | `REST.Techs.Read` |
| `players/progression` | `REST.Progression.Read` |
| `players/learn-technology`, `players/forget-technology` | `REST.Techs.Learn`, `REST.Techs.Forget` |
| `players/give-pal-templates` | `REST.PalTemplates.Give` |
| `guilds/details` | `REST.Guild.Read` |
| `bans/list` | `REST.Banlist.Read` |
| `bans/add`, `bans/remove` | `REST.Punishments.Ban`, `REST.Punishments.Unban` |
| `bans/add-ip`, `bans/remove-ip` | `REST.Punishments.BanIP`, `REST.Punishments.UnbanIP` |
| `messages/send-as` | `REST.Messages.Send.` e o tipo, como `REST.Messages.Send.Alert` |
| `server/version` | `REST.Version.Read` |
| `server/reload-config` | `REST.Reload.Config` |

Para as configurações que só o dono pode mudar, o token também precisa de `REST.OwnerSettings`. Para um evento, ele precisa da permissão de cada etapa.

## Uma requisição {#request}

Todos os endereços ficam em `/v1/pdapi/`. Envie o token em cada requisição:

```sh
curl -H "Authorization: Bearer YOUR_TOKEN" \
     "http://127.0.0.1:17993/v1/pdapi/server/status"
```

- **Ler** é `GET`, com os campos no endereço: `?Player=steam_76561190000000000&Part=Items`. [Todos os endereços de leitura](reading.md)
- **Fazer algo** é `POST`, com os campos em JSON. [Todos os endereços de ações](actions.md)

## A resposta {#answer}

Quando deu certo:

```json
{ "Success": true, "Action": "Broadcast", "Done": "Wrote to everyone: Hello." }
```

Quando não deu:

```json
{ "Error": { "Code": "REQUEST_FAILED", "Message": "There is no player nobody, or more than one: use their UserId or PlayerUId." } }
```

Faça o seu programa verificar `Code`. `Message` é para pessoas e vem no idioma do servidor.

| Status | O que significa |
| --- | --- |
| `400` | Algo na requisição está errado, ou não foi possível executá-la. `Message` diz o quê. |
| `401` | O token é desconhecido. |
| `403` | O token não tem a permissão. `Message` diz qual é. |
| `404` | Esse endereço não existe. |

`SERVER_STARTING` significa que o mundo ainda não está pronto. `REQUEST_TIMEOUT` diz se a requisição foi abandonada ou se ainda pode ser concluída.
