# Comandos

Escreva os comandos no chat do jogo ou envie-os via [RCON](rcon.md), sem a barra.

- `<this>` é obrigatório, `[this]` é opcional.
- **Jogador** significa um UserId, como `steam_76561190000000000` ou `gdk_2535400000000000`, ou um PlayerUId. `/iwantplayerlist` mostra os dois na lista de jogadores do jogo, e um perfil na janela também.
- **RCON** diz se um comando também funciona por lá. O RCON não tem personagem no jogo, por isso sempre precisa de um local ou de um jogador.
- **Permissão** é o que um [cargo](roles.md) precisa ter para usar o comando.

!!! tip "Onde encontro os ids?"
    [paldeck.cc](https://paldeck.cc/) lista os ids de [itens](https://paldeck.cc/items), [Pals](https://paldeck.cc/pals), [tecnologias](https://paldeck.cc/technology), [construções](https://paldeck.cc/buildings), [passivas](https://paldeck.cc/passives) e [habilidades](https://paldeck.cc/skills). Na janela, você escolhe tudo pelo nome.

![Respostas do PalDefender no chat](../../assets/server/chat.png)

## Para todos os jogadores {#players}

| Comando | O que faz |
| --- | --- |
| `/w <player> <message>`, `/whisper` | Escreve só para um jogador. Aqui, o nome também funciona. |
| `/r <message>`, `/reply` | Responde à última pessoa que escreveu para você. |
| `/report <player> <reason>` | Denuncia um jogador aos admins. |
| `/setlogin <password>` | Para jogadores com um cargo: define a senha. |
| `/login <password>` | Para jogadores com um cargo: faz o login. |
| `/adminlogin <password>` | Faz o login com a senha de admin do servidor, como `/AdminPassword`. |

## Moderação {#moderation}

| Comando | O que faz | RCON | Permissão |
| --- | --- | :-: | --- |
| `/kick <player> [reason]` | Expulsa um jogador. | ✓ | `Players.Kick` |
| `/ban <player> [reason]` | Bane um jogador para sempre. | ✓ | `Players.Ban` |
| `/tempban <player> <length> [reason]` | Bane por um tempo, como `30m`, `12h`, `7d` ou `2w`. | ✓ | `Players.Ban` |
| `/ipban <player> [reason]` | Bane o endereço IP de um jogador que está online. | ✓ | `Players.Ban` |
| `/banip <address>` | Bane um endereço IP. | ✓ | `Players.Ban` |
| `/unban <player> [reason]` | Remove um banimento. | ✓ | `Players.Unban` |
| `/unbanip <address>` | Remove o banimento de um endereço IP. | ✓ | `Players.Unban` |
| `/getip <player>` | Mostra o endereço IP de um jogador. | ✓ | `Players.ViewIdentity` |
| `/whitelist_add <player>` | Coloca um jogador na whitelist. | ✓ | `Whitelist.Add` |
| `/whitelist_remove <player>` | Tira um jogador da whitelist. | ✓ | `Whitelist.Remove` |
| `/whitelist_get` | Mostra a whitelist. | ✓ | `Whitelist.View` |
| `/spectate` | Liga o modo espectador do jogo. | | `Commands.UseOthers` |
| `/imcheater` | Testa em você mesmo o que acontece com trapaceiros. | | `Commands.UseOthers` |

## Jogadores {#characters}

| Comando | O que faz | RCON | Permissão |
| --- | --- | :-: | --- |
| `/tp …` | Teleporta, veja [abaixo](#tp). | ✓ | `Players.TeleportTo`, `Players.Bring`, `Map.TeleportToPoint` |
| `/getpos [player]` | Mostra onde você ou um jogador está. | ✓ | `Map.View` |
| `/hurt <player> <amount> [attacker]` | Tira vida: pontos, como `50`, ou uma parte, como `25%`. | ✓ | `Players.Hurt` |
| `/kill <player> [attacker]` | Mata um jogador. | ✓ | `Players.Kill` |
| `/give_exp <player> <amount>` | Dá experiência. | ✓ | `Players.GiveExp` |
| `/givestats <player> [amount]` | Dá pontos de status não usados. Um número negativo os tira. | ✓ | `Players.ChangeStatusPoints` |
| `/givetechpoints <player> [amount]` | Dá pontos de tecnologia. | ✓ | `Players.ChangeTechnologyPoints` |
| `/givebosstechpoints <player> [amount]` | Dá pontos de tecnologia antiga. | ✓ | `Players.ChangeAncientPoints` |
| `/learntech <player> <technology>` | Ensina uma tecnologia, ou `all` para todas. | ✓ | `Players.LearnTechnology` |
| `/unlearntech <player> <technology>` | Tira uma tecnologia, ou `all` para todas. | ✓ | `Players.ForgetTechnology` |
| `/renameplayer <player> <name>` | Dá outro nome a um jogador. | ✓ | `Commands.UseOthers` |
| `/setguildleader <player>` | Torna um jogador o mestre da guilda dele. | ✓ | `Guilds.SetRank` |

Estes fazem o mesmo para você e não precisam de um jogador: `/giveme_exp`, `/givemestats`, `/givemetechpoints`, `/givemebosstechpoints`.

## Itens {#items}

| Comando | O que faz | RCON | Permissão |
| --- | --- | :-: | --- |
| `/give <player> <item> [amount]` | Dá um item. | ✓ | `Players.GiveItem` |
| `/giveitems <player> <item>[:<amount>] …` | Dá vários itens, como `Wood:50 Stone:20`. | ✓ | `Players.GiveItem` |
| `/giveme <item> [amount]` | Dá um item a você mesmo. | | `Players.GiveItem` |
| `/delitem <player> <item> [amount]` | Exclui um item. `all` exclui todos os exemplares. | ✓ | `Players.DeleteItem` |
| `/delitems <player> <item>[:<amount>] …` | Exclui vários itens. | ✓ | `Players.DeleteItem` |
| `/clearinv <player> <container> …` | Esvazia `items`, `keyitems`, `armor`, `weapons`, `food`, `dropslot` ou `all`. | ✓ | `Players.DeleteItem` |
| `/give_relic <player> <type> [amount]` | Dá efígies de um [tipo](#relics). | ✓ | `Players.SetRelic` |
| `/giveme_relic <type> [amount]` | Dá efígies a você mesmo. | | `Players.SetRelic` |

## Pals {#pals}

| Comando | O que faz | RCON | Permissão |
| --- | --- | :-: | --- |
| `/givepal <player> <Pal> [level]` | Dá um Pal. | ✓ | `Players.GivePal` |
| `/givemepal <Pal> [level]` | Dá um Pal a você mesmo. | | `Players.GivePal` |
| `/givepal_j <player> <template>` | Dá um Pal a partir de um [modelo](pal-templates.md). | ✓ | `Players.GivePal` |
| `/givemepal_j <template>` | Dá a você mesmo um Pal a partir de um modelo. | | `Players.GivePal` |
| `/giveegg <player> <egg> <Pal> [level]` | Dá um [ovo](#eggs) com esse Pal dentro. | ✓ | `Players.GiveEgg` |
| `/givemeegg <egg> <Pal> [level]` | Dá um ovo assim a você mesmo. | | `Players.GiveEgg` |
| `/giveegg_j <player> <egg> <template> [level]` | Dá um ovo com um Pal a partir de um modelo. | ✓ | `Players.GiveEgg` |
| `/givemeegg_j <egg> <template> [level]` | Dá um ovo assim a você mesmo. | | `Players.GiveEgg` |
| `/jetragon`, `/catwaifu` | Dá a você mesmo um Jetragon muito forte, ou um Pal que deixa o seu personagem mais forte. | | `Players.GivePal` |
| `/exportpals [player]` | Salva todos os Pals de um jogador como modelos. | ✓ | `Commands.UseOthers` |
| `/deletepals <player> [filter]` | Exclui Pals, veja [abaixo](#deletepals). | ✓ | `Players.DeletePal` |

## Invocar {#spawning}

| Comando | O que faz | RCON | Permissão |
| --- | --- | :-: | --- |
| `/spawnpal <Pal> [X Y Z] [level]` | Invoca um Pal perto de você ou em um local. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex <Pal> [X Y Z] [level]` | O mesmo, e conta quanto dano cada um causa. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_j <template> [X Y Z]` | Invoca um Pal a partir de um [modelo](pal-templates.md). | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex_j <template> [X Y Z]` | O mesmo, e conta o dano. | ✓ | `Creative.SpawnPal` |
| `/spawnnpc <NPC> [X Y Z] [level]` | Invoca um NPC. | ✓ | `Creative.SpawnNpc` |
| `/summon <file>` | Executa uma [invocação](summons.md) com suas recompensas. | ✓ | `Creative.Summon` |
| `/resetoilrig <rig> [part]` | Reinicia plataformas petrolíferas, veja [abaixo](#resetoilrig). | | `Creative.ResetOilrig` |

## Bases {#bases}

| Comando | O que faz | RCON | Permissão |
| --- | --- | :-: | --- |
| `/getnearestbase [X Y Z]` | Diz de quem é a base mais próxima. | ✓ | `Bases.View` |
| `/gotonearestbase [X Y Z]` | Teleporta você até ela. | | `Map.TeleportToBase` |
| `/killnearestbase [X Y Z]` | Destrói a base. O PalDefender a salva antes. | ✓ | `Bases.DestroyBase` |
| `/storebase [meters] [X Y]` | [Salva](bases.md) a base mais próxima. | ✓ | `Bases.Store` |
| `/storedbases` | Lista as 10 bases salvas mais novas. | ✓ | `Bases.ViewStored` |
| `/putbackbase <number or last> [force]` | Restaura uma base salva. | ✓ | `Bases.PutBack` |
| `/placebase <number or last> [degrees] [items] [force]` | Coloca uma cópia onde você está, para a sua guilda. | | `Bases.PlaceCopy` |
| `/findbases …` | Encontra bases que ninguém usa, veja [abaixo](#findbases). | ✓ | `Commands.UseOthers` |
| `/exportguilds` | Grava todas as guildas em `PalDefender/guildexport.json`. | ✓ | `Commands.UseOthers` |

## Servidor {#server}

| Comando | O que faz | RCON | Permissão |
| --- | --- | :-: | --- |
| `/version` | Mostra as versões do jogo e do PalDefender. | ✓ | `Server.View` |
| `/reloadcfg` | Lê de novo as configurações, a whitelist e os banimentos. | ✓ | `Commands.UseOthers` |
| `/pgbroadcast <message>` | Escreve para todos no chat. | ✓ | `Messages.Broadcast` |
| `/alert <message>` | Mostra um aviso grande a todos. | ✓ | `Messages.Alert` |
| `/send <type> <player> <message>` | Escreve para um jogador: `msg`, `log`, `ilog`, `vilog` ou `alert`. | ✓ | `Messages.SendToPlayer` |
| `/settime <hour>` | Define a hora: de `0` a `23`, `day` ou `night`. | ✓ | `Commands.UseOthers` |
| `/togglepvp` | Liga ou desliga o PvP até o servidor reiniciar. | | `Commands.UseOthers` |
| `/setting …` | Lê e altera configurações do jogo em execução, veja [abaixo](#setting). | ✓ | `Commands.UseOthers` |
| `/setadmin <player>` | Torna um jogador admin do jogo, ou desfaz isso. Acaba quando ele sai. | ✓ | `Commands.UseOthers` |
| `/addadminip <address>` | Adiciona um endereço a `adminIPs`. | ✓ | `Commands.UseOthers` |
| `/iwantplayerlist` | Mostra os ids de todos os jogadores no menu do jogo. | ✓ | `Commands.UseOthers` |
| `/gettechids`, `/getskinids` | Lista os ids de tecnologias ou de skins. | ✓ | `Commands.UseOthers` |
| `/getrconcmds` | Lista os comandos para RCON. | só | |

![Um alerta](../../assets/server/alert.webp)

## Você mesmo {#self}

| Comando | O que faz | Permissão |
| --- | --- | --- |
| `/godmode [on or off]` | Nada fere você, e você não precisa de comida. | `Cheats.GodMode` |
| `/admingun`, `/agun` | Dá uma arma que destrói tudo o que acerta. Ela some quando você morre ou sai. Agache-se ao atirar em um baú para excluir também o que há dentro dele. | `Commands.UseOthers` |
| `/bypass [on or off]` | Desliga para você as [regras das zonas e as regras para jogadores](zones-and-rules.md#bypass). | `Zones.Bypass`, `Rules.Bypass` |
| `/adminlogout` | Encerra os seus direitos de admin. | |

## Mais sobre alguns comandos {#more-about-some-commands}

### /tp {#tp}

| Comando | Quem vai para onde |
| --- | --- |
| `/tp <player>` | Você, até o jogador |
| `/tp <player> <player>` | O primeiro jogador, até o segundo |
| `/tp <X> <Y> [Z]` | Você, até esse local no mapa |
| `/tp <player> <X> <Y> [Z]` | O jogador, até esse local |
| `/tp home` | Você, até a base mais próxima da sua guilda |
| `/tp oilrig`, `/tp oilrig:Lv60` | Você, até uma plataforma petrolífera: `Lv30`, `Lv55` ou `Lv60` |

Sem `Z`, o PalDefender procura o chão.

### /deletepals {#deletepals}

!!! danger "Sem filtro, todos os Pals do jogador são excluídos"
    Um filtro que o PalDefender não entende não exclui nada.

| Filtro | Exemplo |
| --- | --- |
| `ID` | `ID Anubis, PinkLizard` |
| `Nick` | `Nick Fluffy` |
| `Gender` | `Gender male` |
| `Level`, `Rank` | `Level>10`, `Rank<=3`, `Level!=50` |
| `Lucky` | `Lucky true` |
| `Passives` | `Passives CraftSpeed_up1,Rare` |
| `Limit` | `Limit 3` exclui no máximo três |

```text
/deletepals steam_76561190000000000 ID Anubis Level<20 Limit 3
```

### /resetoilrig {#resetoilrig}

`<rig>` é `lv30`, `lv55`, `lv60` ou `all`. `[part]` é `cannons`, `gastanks`, `enemies` ou `helicopter`; sem ele, a plataforma inteira recomeça. `/resetoilrig launchers` repõe os lançadores de mísseis destruídos do mundo aberto, o que o jogo nunca faz.

Quem está na plataforma só vê um novo tanque de gás depois de se afastar e voltar.

### /findbases {#findbases}

```text
/findbases [empty|inactive|unused|all] [days=30] [builds<=5]
/findbases visit inactive days=14
/findbases next
/findbases kill next
```

`visit` leva você à primeira base encontrada, `next` leva à próxima, e `kill` destrói a que você está vendo. A janela faz o mesmo com uma lista, veja [bases inativas](bases.md#inactive).

### /setting {#setting}

```text
/setting list death
/setting PalDeathPenaltyTime get
/setting PalDeathPenaltyTime set 10
```

Altera apenas o jogo em execução, e a mudança se perde ao reiniciar. O jogo dos jogadores pode mostrar o valor antigo. Para mudanças permanentes, use `PalWorldSettings.ini`.

### Ovos {#eggs}

O nome de um ovo é `PalEgg_`, o elemento e o tamanho de `01` a `05`, como `PalEgg_Dragon_05`. Os elementos são `Normal`, `Fire`, `Water`, `Leaf`, `Electricity`, `Ice`, `Earth`, `Dark` e `Dragon`.

### Efígies {#relics}

`CapturePower`, `HungerReduction`, `SwimSpeed`, `FoodDecayReduction`, `JumpPower`, `GliderSpeed`, `ClimbSpeed`, `StatusAilmentResist`, `StaminaReduction`, `SphereHoming`, `ExpBonus`, `RainbowPassiveRate`, `MoveSpeed`
