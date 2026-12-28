# RCON

O PalDefender adiciona os seus [comandos](commands.md) ao RCON do jogo. Qualquer programa de RCON funciona.

## Como ativar {#turn-it-on}

O RCON faz parte do próprio Palworld. Em `PalWorldSettings.ini`, defina `RCONEnabled=True`, escolha um `AdminPassword` e reinicie o servidor. A porta é `25575`, a menos que você altere `RCONPort`.

!!! danger "Nunca abra a porta do RCON para a internet"
    O RCON não é criptografado, e quem sabe a senha pode fazer tudo. Use-o na própria máquina, na sua rede doméstica ou por uma VPN.

## Usar o RCON {#use-it}

- Envie os comandos sem a barra: `kick steam_76561190000000000 "Spamming"`
- `getrconcmds` lista todos os comandos e de quantas palavras cada um precisa.
- Cada comando envia exatamente uma resposta. `version` e alguns outros respondem em JSON.
- O RCON pode fazer tudo. Os cargos só contam no chat, na janela e na REST API.

## Letras que chegam corrompidas {#base64}

Alguns programas de RCON corrompem letras como `ä`, `я` ou `漢`. Envie um comando assim em Base64. O PalDefender reconhece isso sozinho e também responde em Base64. Os comandos normais continuam funcionando ao mesmo tempo.

`RCONbase64` quase nunca é necessário: serve para programas que enviam em Base64 textos muito curtos que não são comandos.

## Melhor: a REST API {#better-the-rest-api}

Para as suas próprias ferramentas, a [REST API](../api/index.md) é a melhor escolha. Ela tem um token para cada programa, permissões e respostas que um programa consegue ler.
