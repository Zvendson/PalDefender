# FAQ

## Geral {#general}

??? question "Meus jogadores precisam instalar alguma coisa?"
    Não. O PalDefender roda no servidor. Os jogadores entram como sempre, na Steam, no Xbox, no PlayStation e no Mac. Só os admins que querem a janela instalam o cliente.

??? question "Versão 1.10.2 ou versão 2?"
    Use a 1.10.2 se o seu servidor precisa simplesmente funcionar. Use a versão 2 se você quer a janela de administração, os cargos ou os eventos e não se incomoda com bugs.

??? question "Quanto custa?"
    Nada. Se você gostar, pode nos apoiar no [Ko-fi](https://ko-fi.com/T6T014OZZB).

??? question "Funciona com crossplay?"
    Sim. O PalDefender trata igual os jogadores de todas as plataformas. A única diferença: só se pode dar um cargo a uma conta no caso de jogadores da Steam. Os demais usam uma senha de uso único ou uma senha própria.

??? question "Funciona no modo para um jogador ou quando eu hospedo pelo jogo?"
    Não. É preciso ter um servidor dedicado.

??? question "Ele deixa o servidor mais lento?"
    Você não deve notar nada. O histórico e os arquivos são gravados em paralelo ao jogo, e assim o servidor não espera pelo disco. Só os logs detalhados, como `logAllDamage`, gravam muito.

??? question "Funciona com UE4SS e outros mods?"
    Sim, o PalDefender funciona junto com o UE4SS no Windows. Se algo quebrar, rode o servidor primeiro só com o PalDefender e depois adicione os mods um a um.

??? question "O PalDefender coleta dados?"
    Ele nos informa que um servidor está rodando, com as versões e o número de jogadores. Ele nunca envia nomes, ids, endereços IP nem o chat. Veja [o que ele envia](server/index.md#privacy).

## Instalação {#installing}

??? question "Como sei que ele está rodando?"
    O console mostra `PalDefender Anti Cheat v2.0.0 loaded!`, e há uma pasta `PalDefender` ao lado do programa do servidor.

??? question "A pasta PalDefender não está lá."
    No Windows, confira se os dois arquivos, `PalDefender.dll` e `d3d9.dll`, estão em `Pal/Binaries/Win64` e se nenhum antivírus os removeu de lá. No Linux, confira o caminho completo em `LD_PRELOAD` e se o servidor pode gravar em `Pal/Binaries/Linux`.

??? question "O servidor trava ao iniciar."
    1. Retire todos os outros mods e tente de novo.
    2. Confira se o PalDefender está na versão mais nova e se é compatível com a versão do jogo.
    3. No Windows, instale o [Visual C++ Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist).
    4. Renomeie a pasta `PalDefender` e inicie de novo. Se agora funcionar, a causa era um dos seus arquivos.
    5. Pergunte no [Discord](https://discord.gg/bdTxPbwSEW), com o `Report.txt` de `PalDefender/Crashes`.

??? question "O Palworld foi atualizado. E agora?"
    Procure uma nova versão do PalDefender antes de atualizar o servidor. Uma versão antiga pode não iniciar com um jogo novo, e nesse caso, por padrão, o servidor para em vez de rodar sem proteção. O cliente também precisa de uma versão nova.

??? question "Minha hospedagem não me deixa enviar arquivos DLL."
    Pergunte ao suporte se mods são permitidos. No nosso [parceiro](partnerships.md), você pode acessar todos os arquivos do seu servidor.

## Admins e cargos {#admins}

??? question "Perdi a primeira senha do dono."
    Enquanto o servidor não tem dono, cada inicialização cria uma nova. Procure no console, no log ou em `PalDefender/AdminClientOwnerPassword.txt`.

??? question "Outra pessoa se tornou dona, ou perdi a minha chave."
    Pare o servidor, exclua o dono errado ou antigo em `Admins`, no arquivo `PalDefender/AdminClient.json`, e inicie-o. Sem dono, o servidor cria uma nova senha de uso único.

??? question "Meus comandos de admin são recusados por causa de uma whitelist."
    A senha de admin do jogo só funciona a partir dos endereços em `adminIPs`. Adicione o seu em `Config.json` e escreva `/reloadcfg` via RCON, ou reinicie. Você também pode desligar `useAdminWhitelist`, mas aí qualquer um que descubra a senha é admin. É melhor dar um [cargo](server/roles.md) a si mesmo.

??? question "Um admin sem o cliente pode usar comandos?"
    Sim. Com um cargo, ele escreve os comandos no chat. Se o cargo pedir uma senha, ele entra com `/login`.

??? question "Por que um comando diz que o meu cargo não permite?"
    Cada comando precisa de uma permissão. A [lista de comandos](server/commands.md) diz qual, e o dono pode marcá-la no seu cargo.

??? question "Qual id eu uso para um jogador?"
    O UserId, como `steam_76561190000000000`. `/iwantplayerlist` mostra os ids na lista de jogadores do jogo. Na janela, basta clicar no nome.

## Trapaças e banimentos {#cheats}

??? question "Bani alguém por engano."
    Remova o banimento na página *Banimentos* ou escreva `/unban <player>`. Para um banimento de IP, escreva `/unbanip <address>`.

??? question "Bani a mim mesmo."
    Remova o banimento via RCON, ou pare o servidor e exclua a sua entrada em `PalDefender/Banlist.json`.

??? question "Um jogador honesto foi expulso."
    Lag e mods podem parecer trapaça. Veja o que foi detectado e desligue essa verificação ou deixe-a mais tolerante, veja [expulso sem motivo](server/moderation.md#false). Por favor, conte para nós.

??? question "Como faço para só observar, sem punir ninguém?"
    Desligue `shouldWarnCheaters`, `shouldKickCheaters`, `shouldBanCheaters` e `shouldIPBanCheaters`. O PalDefender continua bloqueando as trapaças e as registra no log.

??? question "Como posso testar?"
    Escreva `/imcheater`. Isso mostra o que o seu servidor faz com um trapaceiro. Se você é admin, só recebe um aviso.

??? question "Os admins também são pegos?"
    A trapaça é impedida, mas as verificações nunca expulsam nem banem admins. Os outros admins são avisados. Um cargo pode ter permissão para certas trapaças, veja [trapaças de admins](server/roles.md#cheats).

## O mundo {#world}

??? question "Uma base foi destruída. Posso recuperá-la?"
    Se foi um admin que a destruiu: sim, com [um clique](server/bases.md#put-back). Se foi uma invasão ou os próprios jogadores: só se alguém a tinha salvado antes. Caso contrário, você precisa de um backup do mundo.

??? question "Posso mudar uma base de lugar?"
    Sim. Salve a base, coloque uma [cópia](server/bases.md#copy) no novo lugar e destrua a antiga. Os Pals não vão junto com a cópia.

??? question "Como proíbo uma tecnologia ou uma arma?"
    Com uma [regra para jogadores](server/zones-and-rules.md#player-rules).

??? question "Por que o meu evento não é executado?"
    Veja a lista na página *Eventos*: ela diz quando será a próxima execução e qual foi o resultado da última. Muitas vezes havia poucos jogadores online, ou o evento já terminou. *Executar agora* serve para testar.

??? question "O horário do meu evento está errado."
    Na janela, você digita o horário do seu próprio PC. No arquivo `Events.json`, um horário diário segue o relógio do servidor, que muitas vezes é UTC.

??? question "Meu modelo ou minha invocação não funciona."
    O arquivo precisa ser um JSON válido, na pasta certa, e os ids precisam ser exatos. O log diz o que está errado. Veja [modelos](server/pal-templates.md#help) e [invocações](server/summons.md#check).

## A janela {#client}

??? question "O atalho não faz nada. Por quê?"
    A janela abre em servidores que rodam o PalDefender com o cliente de administração ligado, e só se você for admin neles ou se o servidor aceitar uma senha. Em qualquer outro lugar, a tecla continua sendo a do jogo. Veja [entrar](client/sign-in.md#no-window).

??? question "Preciso digitar uma senha toda vez?"
    Não. O cliente cria uma chave própria neste PC, e o servidor se lembra dela. Depois disso você já entra com o login feito.

??? question "Eu uso o jogo da Steam e o do app Xbox."
    O cliente funciona nos dois. Para um servidor são duas contas, então cada uma tem a própria chave e precisa do próprio convite.

??? question "Os jogadores veem que eu uso?"
    A janela é desenhada só no seu PC. O que você faz com ela é feito pelo servidor, e o PalDefender grava no histórico, onde outros admins podem ler.

??? question "O jogo foi atualizado e a janela sumiu."
    O cliente só inicia em versões do jogo que conhece. Baixe a versão mais nova dele; o PalDefenderClient.log ao lado do jogo diz quais ele conhece.

??? question "Posso usar com um controle?"
    Sim, veja [controle](client/settings.md#controller).

??? question "Existe uma janela para os consoles PlayStation ou Xbox?"
    Não, os consoles não rodam mods. Neles, os admins usam os comandos no chat.

??? question "Onde ficam minhas configurações?"
    Em PalDefenderClient.json, ao lado de PalDefenderClient.dll. Exclua esse arquivo para começar de novo.

## Programas {#programs}

??? question "A REST API responde 401 ou 403."
    `401`: o token é desconhecido. Confira a linha `Authorization: Bearer <token>` e se o arquivo não se chama `TokenExample.json`. `403`: o token não tem a permissão, e a resposta diz qual é necessária.

??? question "Meu programa parou de funcionar com a versão 2.0."
    Os endereços mudaram. Veja [migrar da versão 1](api/moving.md).

??? question "As letras chegam corrompidas via RCON."
    Envie o comando em Base64, veja [RCON](server/rcon.md#base64), ou use a [REST API](api/index.md).

??? question "Nada chega ao Discord."
    Confira o endereço do webhook e se o anúncio de que ele precisa está ligado. Veja [Discord](server/logs-and-discord.md#discord). O log diz por que o Discord recusou uma mensagem.

## Ajuda {#help}

??? question "Onde consigo ajuda?"
    No nosso [Discord](https://discord.gg/bdTxPbwSEW). Diga as versões do PalDefender e do jogo, o que você fez e o que aconteceu, e anexe o arquivo mais novo de `PalDefender/Logs`.

??? question "Onde informo um erro ou uma trapaça nova?"
    No [GitHub](https://github.com/Ultimeit/PalDefender/issues). Se outras pessoas puderem abusar disso, escreva em particular a um moderador no Discord.
