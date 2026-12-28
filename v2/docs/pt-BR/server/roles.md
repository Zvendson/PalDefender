# Cargos e permissões

Um cargo diz o que um admin pode fazer, na janela e com comandos no chat, e nada além disso. O servidor verifica cada ação.

![Os admins e os cargos de um servidor](../../assets/client/admins.png)

## Os cargos {#roles}

| Cargo | Para |
| --- | --- |
| `Owner` | Você. Pode fazer tudo. Não pode ser alterado, e o servidor sempre mantém um dono. |
| `Admin` | Pessoas em quem você confia. Quase tudo, menos convidar admins, editar cargos e usar trapaças. |
| `Moderator` | Ajudantes. Observam, avisam, expulsam, banem, teleportam e respondem a denúncias, mas não dão nada. |
| `Viewer` | Só vê: jogadores, mapa, guildas e estatísticas. |
| `Game admin` | Quem entra com a senha de admin do jogo e não tem outro cargo, veja [abaixo](#game-admin). |

*Novo cargo*, na página *Admins*, cria um cargo seu: um nome e uma lista de ações marcadas. Uma mudança vale na hora, também para admins que estão online.

![Criar um cargo](../../assets/client/role-editor.png)

- Ninguém pode dar uma permissão que não tem, nem alterar um cargo que pode fazer mais do que o seu.
- No início, só o dono pode editar cargos. `Roles.Manage` permite isso também a outro cargo.
- Um cargo que alguém tem não pode ser excluído.

## Dar um cargo a alguém {#giving}

Há duas maneiras. Ambas estão na página *Admins*.

**Com uma senha de uso único** (funciona para todos que têm o cliente): *Convidar alguém*, escolha o cargo e passe a senha adiante. O outro jogador entra, aperta `Insert` e a digita. Ela funciona uma vez, e só pelo tempo que você escolheu.

**A uma conta** (jogadores da Steam, também sem o cliente): *Dar um cargo a uma conta*, e escolha um jogador ou digite um UserId. A pessoa tem o cargo assim que entra.

!!! warning "Cargos para contas precisam da verificação de conta"
    O PalDefender só dá um cargo assim depois que o jogo confirmou a conta. Isso não acontece com jogadores do app Xbox, nem em servidores que rodam com `-NoSteam` ou `bUseAuth=False`, onde qualquer um poderia se passar por outra pessoa. Nesses casos, use uma senha de uso único ou uma senha própria. Ninguém é impedido de jogar por isso.

## Uma senha própria {#passwords}

*Pede a todos que o têm uma senha própria* torna um cargo mais seguro: os admins dele fazem login toda vez que entram, e até lá o cargo não permite nada.

- Com o cliente, a janela pede a senha.
- Sem o cliente: `/setlogin <password>` na primeira vez, `/login <password>` a partir daí.
- Depois de cinco senhas erradas, o jogador precisa entrar de novo no servidor.
- Esqueceu? *Redefinir senha*, na página *Admins*. O servidor guarda só um hash Argon2id com salt e não pode mostrar a senha a ninguém.

## Admins do jogo {#game-admin}

Quem entra com `/AdminPassword` ou `/adminlogin` e não tem um cargo próprio recebe o cargo `Game admin`. Você pode mudar o que ele permite, mas não pode renomeá-lo nem excluí-lo. Ele vale só para comandos: a senha de admin não abre a janela.

Quem tem um cargo próprio recebe só o que esse cargo permite, mesmo com a senha de admin. `useAdminWhitelist` e `adminIPs` dizem a partir de quais endereços a senha funciona.

## Trapaças de admins {#cheats}

Um admin nunca é expulso nem banido pelas verificações de trapaça. A trapaça é impedida mesmo assim, e os outros admins são avisados. Para deixar um cargo realmente usar uma trapaça, marque-a em *Trapaças que o PalDefender permite a eles*. A verificação então os deixa em paz, e ninguém é avisado.

Ninguém pode desligar as verificações contra pedidos que derrubam o servidor ou que vêm em nome de outro jogador.

## Nunca permitido {#denied}

*Nunca permitido*, no editor de cargos, vale mais do que tudo o que o cargo concede. Um cargo que tem tudo de *Jogadores*, mas nunca deve dar itens: marque *Jogadores* e negue *Dar itens*.

## No arquivo {#file}

Os cargos ficam em `PalDefender/AdminClient.json`. `Players.*` significa tudo o que começa com `Players.`, e `*` significa tudo.

```json
"Roles": {
    "Event team": ["Creative.*", "Events.Manage", "Messages.*"]
},
"DeniedPermissions": {
    "Event team": ["Creative.DeleteKit"]
}
```

`"Enabled": false` nesse arquivo desliga a janela para todos neste servidor.

## Todas as permissões {#permissions}

As marcas mostram o que os cargos têm em um servidor novo. O dono tem todas. Algumas incluem outra: quem pode banir também pode remover banimentos, e quem pode alterar algo também pode vê-lo.

A [REST API](../api/index.md#permissions) tem permissões próprias, que começam com `REST.`

### Jogadores {#p-players}

| Permissão | O que permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Players.View` | Ver jogadores e seus perfis | ✓ | ✓ | ✓ |
| `Players.ViewIdentity` | Ver IDs e endereços IP | ✓ | ✓ | |
| `Players.Kick` | Expulsar jogadores | ✓ | ✓ | |
| `Players.Ban` | Banir jogadores | ✓ | ✓ | |
| `Players.Unban` | Desbanir jogadores | ✓ | ✓ | |
| `Players.ViewBans` | Ver quem está banido | ✓ | ✓ | |
| `Players.Warn` | Avisar jogadores | ✓ | ✓ | |
| `Players.ViewNotes` | Ler notas e avisos sobre jogadores | ✓ | ✓ | |
| `Players.AddNote` | Escrever notas sobre jogadores | ✓ | ✓ | |
| `Players.DeleteNote` | Excluir notas e retirar avisos | ✓ | | |
| `Players.SaveReason` | Salvar motivos para todos os admins | ✓ | | |
| `Players.DeleteReason` | Excluir motivos salvos | ✓ | | |
| `Players.ViewGifts` | Ver presentes para jogadores offline | ✓ | | |
| `Players.CancelGift` | Retirar presentes para jogadores offline | ✓ | | |
| `Players.TeleportTo` | Teleportar-se para jogadores | ✓ | ✓ | |
| `Players.Watch` | Observar jogadores | ✓ | ✓ | |
| `Players.Bring` | Trazer jogadores até si | ✓ | ✓ | |
| `Players.Hurt` | Ferir jogadores | ✓ | | |
| `Players.Kill` | Matar jogadores | ✓ | | |
| `Players.GiveItem` | Dar itens | ✓ | | |
| `Players.DeleteItem` | Excluir itens | ✓ | | |
| `Players.GivePal` | Dar Pals | ✓ | | |
| `Players.GiveEgg` | Dar ovos | ✓ | | |
| `Players.DeletePal` | Excluir pals | ✓ | | |
| `Players.Undo` | Desfazer o que os admins deram e excluíram | ✓ | | |
| `Players.GiveExp` | Dar experiência | ✓ | | |
| `Players.SetMoney` | Alterar dinheiro | ✓ | | |
| `Players.SetRelic` | Alterar efígies | ✓ | | |
| `Players.ChangeStatusPoints` | Alterar pontos de status | ✓ | | |
| `Players.ChangeTechnologyPoints` | Alterar pontos de tecnologia | ✓ | | |
| `Players.ChangeAncientPoints` | Alterar pontos de tecnologia antiga | ✓ | | |
| `Players.LearnTechnology` | Dar tecnologias | ✓ | | |
| `Players.ForgetTechnology` | Tirar tecnologias | ✓ | | |

### Log ao vivo {#p-log}

| Permissão | O que permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Log.Players` | Ver quem entra, sai e trapaceia | ✓ | ✓ | ✓ |

### Bases {#p-bases}

| Permissão | O que permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Bases.View` | Ver bases e construções | ✓ | ✓ | ✓ |
| `Bases.DestroyBase` | Destruir bases inteiras | ✓ | | |
| `Bases.DestroyInactive` | Destruir bases que ninguém mais usa | ✓ | | |
| `Bases.DestroyBuilding` | Destruir construções avulsas | ✓ | | |
| `Bases.ViewStored` | Ver as bases salvas | ✓ | | |
| `Bases.Store` | Salvar bases | ✓ | | |
| `Bases.PutBack` | Restaurar bases salvas | ✓ | | |
| `Bases.PlaceCopy` | Erguer cópias de bases salvas | ✓ | | |
| `Bases.DeleteStored` | Excluir bases salvas | ✓ | | |

### Mapa {#p-map}

| Permissão | O que permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Map.View` | Ver o mapa | ✓ | ✓ | ✓ |
| `Map.TeleportToBase` | Teleportar-se para bases | ✓ | ✓ | |
| `Map.TeleportToPoint` | Teleportar-se para qualquer lugar do mapa | ✓ | ✓ | |
| `Map.GoBack` | Voltar após um teleporte | ✓ | ✓ | |

### Histórico {#p-history}

| Permissão | O que permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `History.View` | Ler o histórico e o chat | ✓ | ✓ | |

### Estatísticas {#p-statistics}

| Permissão | O que permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Statistics.View` | Ver estatísticas | ✓ | ✓ | ✓ |

### Criativo {#p-creative}

| Permissão | O que permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Creative.SpawnPal` | Gerar Pals | ✓ | | |
| `Creative.SpawnNpc` | Gerar NPCs | ✓ | | |
| `Creative.Summon` | Executar invocações | ✓ | | |
| `Creative.GiveKit` | Dar kits | ✓ | | |
| `Creative.SaveKit` | Criar e alterar kits | ✓ | | |
| `Creative.DeleteKit` | Excluir kits | ✓ | | |
| `Creative.ResetOilrig` | Redefinir plataformas petrolíferas e o que foi destruído nelas | ✓ | | |
| `Creative.RestoreLaunchers` | Colocar de volta os lançadores de mísseis destruídos no mundo aberto | ✓ | | |

### Guildas {#p-guilds}

| Permissão | O que permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Guilds.View` | Ver guildas | ✓ | ✓ | ✓ |
| `Guilds.Create` | Criar guildas | ✓ | | |
| `Guilds.Rename` | Renomear guildas | ✓ | | |
| `Guilds.SetRank` | Alterar cargos de guilda | ✓ | | |
| `Guilds.Join` | Colocar jogadores em guildas | ✓ | | |
| `Guilds.Leave` | Tirar jogadores de guildas | ✓ | | |
| `Guilds.ViewStorage` | Ver Baús de Guilda e contêineres | ✓ | | |
| `Guilds.AddItem` | Colocar itens neles | ✓ | | |
| `Guilds.DeleteItem` | Excluir itens deles | ✓ | | |

### Mensagens {#p-messages}

| Permissão | O que permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Messages.SendToPlayer` | Escrever para um jogador | ✓ | ✓ | |
| `Messages.Broadcast` | Escrever para todos | ✓ | ✓ | |
| `Messages.Alert` | Mostrar um alerta a todos | ✓ | ✓ | |

### Chat da equipe {#p-staffchat}

| Permissão | O que permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `StaffChat.Read` | Ler o chat da equipe | ✓ | ✓ | |
| `StaffChat.Write` | Escreva no chat da equipe | ✓ | ✓ | |

### Denúncias {#p-reports}

| Permissão | O que permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Reports.View` | Ver o que os jogadores denunciam | ✓ | ✓ | |
| `Reports.Handle` | Assumir e fechar denúncias | ✓ | ✓ | |

### Eventos {#p-events}

| Permissão | O que permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Events.View` | Ver os eventos, o que o servidor faz sozinho | ✓ | | |
| `Events.Manage` | Criar e alterar eventos que fazem o que o cargo permite | ✓ | | |

### Zonas {#p-zones}

| Permissão | O que permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Zones.View` | Ver as zonas no mapa | ✓ | ✓ | ✓ |
| `Zones.Manage` | Desenhar, alterar e excluir zonas | ✓ | | |
| `Zones.Bypass` | Desligar para si as regras das zonas com /bypass | ✓ | ✓ | |

### Regras para jogadores {#p-rules}

| Permissão | O que permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Rules.View` | Ver as regras sobre o que os jogadores não podem fazer | ✓ | ✓ | |
| `Rules.Manage` | Criar, alterar e excluir essas regras | ✓ | | |
| `Rules.Bypass` | Desligar para si essas regras com /bypass | ✓ | ✓ | |

### Servidor {#p-server}

| Permissão | O que permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Server.View` | Ver como está o servidor | ✓ | ✓ | ✓ |

### Configurações do servidor {#p-settings}

| Permissão | O que permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Settings.View` | Ver as configurações do PalDefender | ✓ | | |
| `Settings.Change` | Alterar as configurações do PalDefender | ✓ | | |
| `Settings.ChangeBannedNames` | Mudar os nomes com que ninguém pode entrar | | | |

### Whitelist {#p-whitelist}

| Permissão | O que permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Whitelist.View` | Ver a whitelist | ✓ | | |
| `Whitelist.Add` | Colocar jogadores na lista de permissões | ✓ | | |
| `Whitelist.Remove` | Tirar jogadores da whitelist | ✓ | | |
| `Whitelist.Switch` | Ativar e desativar a whitelist | | | |

### Admins {#p-admins}

| Permissão | O que permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Admins.View` | Ver os admins | ✓ | | |
| `Admins.Invite` | Convidar admins | | | |
| `Admins.CancelInvite` | Cancelar convites | | | |
| `Admins.Revoke` | Retirar o acesso de admins | | | |
| `Roles.Manage` | Editar cargos e atribuí-los a contas | | | |
| `Audit.View` | Ler o que os admins fizeram | ✓ | | |

### Comandos do chat e trapaças {#p-commands}

| Permissão | O que permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Commands.UseOthers` | Usar os comandos de admin que não têm outra permissão, como /setadmin | | | |
| `Cheats.GodMode` | Ativar o modo deus para si | | | |

### Trapaças que o PalDefender permite a eles {#p-cheats-bypass}

| Permissão | O que permite | Admin | Moderador | Observador |
| --- | --- | :-: | :-: | :-: |
| `Cheats.Bypass.Give` | Trapaças de itens | | | |
| `Cheats.Bypass.Spawn` | Gerar Pals e funções de desenvolvedor | | | |
| `Cheats.Bypass.Spheres` | Esferas de Pal proibidas ou ausentes | | | |
| `Cheats.Bypass.PalStats` | Atributos de Pal e habilidades de ataque impossíveis | | | |
| `Cheats.Bypass.ImportPals` | Importar Pals proibidos | | | |
| `Cheats.Bypass.Damage` | Trapaças de dano | | | |
| `Cheats.Bypass.Ammo` | Trapaças de munição | | | |
| `Cheats.Bypass.Stamina` | Trapaças de fôlego | | | |
| `Cheats.Bypass.Fly` | Voar sem um Pal | | | |
| `Cheats.Bypass.Distance` | Pegar e abrir de longe | | | |
| `Cheats.Bypass.Craft` | Fabricar o que não está desbloqueado | | | |
| `Cheats.Bypass.Technology` | Tecnologias sem pontos suficientes | | | |
| `Cheats.Bypass.Dupe` | Duplicar itens | | | |
| `Cheats.Bypass.Containers` | Recipientes e inventários de outros jogadores | | | |
| `Cheats.Bypass.OthersPals` | Levantar e mover Pals de outros jogadores | | | |
| `Cheats.Bypass.Dismantle` | Desmontar construções de outros jogadores | | | |
| `Cheats.Bypass.Rename` | Renomear outros jogadores | | | |
| `Cheats.Bypass.Surgery` | Cirurgia de Pal sem o médico | | | |
| `Cheats.Bypass.Rewards` | Recompensas que o jogo não deve | | | |
| `Cheats.Bypass.Fishing` | Trapaças de pesca | | | |
| `Cheats.Bypass.FleaMarket` | Trapaças do mercado de pulgas | | | |
