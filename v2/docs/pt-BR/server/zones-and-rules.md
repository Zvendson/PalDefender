# Zonas e regras para jogadores

Uma **zona** é uma parte do mapa com regras próprias. Uma **regra para jogadores** proíbe certas coisas aos jogadores, em todo lugar ou em algumas zonas. O jeito mais fácil de criar as duas é a janela. Os arquivos são para quem gosta de editar à mão.

## Zonas {#zones}

![Uma zona e suas regras](../../assets/client/zones.png)

| Regra | O que faz |
| --- | --- |
| *Ninguém pode construir* | O que já está lá continua. |
| *Proteger as construções dos outros* | Os jogadores não podem danificar as construções de outras guildas. |
| PvP | Como no resto do servidor, proibido aqui, ou permitido só aqui. Só faz diferença em um servidor com PvP ligado. |
| Quem pode entrar | Ninguém, ou só jogadores de certos níveis. Os outros são avisados e depois perdem vida ou são teleportados para fora. |
| Mensagens | O que os jogadores leem quando entram e saem. |

Como desenhar uma está na página sobre o [mapa](../client/map.md#zones). Um servidor pode ter no máximo 100 zonas. Elas não valem para jogadores em masmorras e em lutas de arena.

Algumas ideias:

- **Um ponto inicial seguro**: ninguém pode construir, PvP proibido.
- **Uma arena**: PvP só aqui.
- **Um lugar para iniciantes**: só até o nível 20.
- **Uma área de eventos fechada**: fechada até você desligar a zona.

??? note "O arquivo Zones.json"
    O PalDefender o lê de novo poucos segundos depois de uma mudança. As coordenadas são as do mapa do jogo. Uma área com cantos tem `"Corners": [[x, y], [x, y], [x, y]]` em vez de `Center` e `Radius`.

    ```json
    {
      "Zones": [
        {
          "Zone": 1,
          "Name": "Spawn",
          "Enabled": true,
          "Color": 0,
          "Center": [120, -340],
          "Radius": 60,
          "Rules": {
            "NoBuilding": true,
            "NoRaiding": false,
            "Pvp": "Forbidden",
            "Closed": false,
            "MinLevel": 0,
            "MaxLevel": 20,
            "Penalty": "Damage",
            "Percent": 5,
            "EverySeconds": 2,
            "GraceSeconds": 5,
            "EnterText": "Welcome!",
            "LeaveText": ""
          }
        }
      ]
    }
    ```

    - `Pvp` é `AsServer`, `Forbidden` ou `OnlyHere`.
    - `Penalty` é `Damage` (tira `Percent` da vida a cada `EverySeconds`), `SendOut` (teleporta o jogador para fora) ou `Warn`. Começa depois de `GraceSeconds`.

## Regras para jogadores {#player-rules}

![Uma regra sobre armas](../../assets/client/player-rules.png)

Uma regra proíbe uma destas coisas:

| O quê | Bom saber |
| --- | --- |
| Construção | O que os jogadores construíram antes permanece. |
| Aprender tecnologias | Se você quiser, os jogadores também perdem o que aprenderam antes. Eles não o recebem de volta quando a regra deixa de existir. |
| Lutar com armas | A arma ainda pode ser disparada, mas não causa dano. |
| Abater Pals | |
| Mudar o próprio nome | |
| Renomear Pals | |

Para as três primeiras, você escolhe as coisas em uma lista ou proíbe tudo. Uma regra pode valer só em algumas zonas, exceto para tecnologias e nomes. Ela também pode deixar cargos de fora: crie um cargo sem nenhuma permissão, só para permitir a alguns jogadores mais do que aos outros.

??? note "O arquivo PlayerRules.json"
    ```json
    {
      "Rules": [
        {
          "Rule": 1,
          "Name": "No rockets at the market",
          "Enabled": true,
          "Forbids": "Attack",
          "Everything": false,
          "Things": ["Launcher*", "SkyGrenadeLauncher*"],
          "Zones": [1],
          "ExceptRoles": ["Sheriff"]
        }
      ]
    }
    ```

    - `Forbids` é `Build`, `Learn`, `Attack`, `Butcher`, `Rename` ou `RenamePals`.
    - `Things` são ids, e `*` representa quaisquer letras. Uma arma tem um id para cada uma das suas qualidades.
    - `Zones` são os números das zonas. Vazio significa em todo lugar.
    - `"AlsoLearned": true` também tira as tecnologias que os jogadores aprenderam antes. Uma regra assim precisa indicar as tecnologias pelo nome.

## Regras e admins {#bypass}

As regras também valem para admins. Com `Zones.Bypass` ou `Rules.Bypass`, um admin as desliga para si mesmo com `/bypass` no chat, e as liga de novo do mesmo jeito. O desvio é desligado sempre que ele entra no servidor.
