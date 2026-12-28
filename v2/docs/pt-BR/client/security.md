# É seguro?

A janela só mostra as coisas. Tudo o que ela faz é um pedido, e o servidor só responde ao que o seu cargo permite.

- **O servidor verifica cada pedido.** Um cliente modificado não consegue nada além do que um honesto consegue.
- **Os ids ficam no servidor.** Sem `Players.ViewIdentity`, o PalDefender omite UserIds, PlayerUIds e endereços IP. Eles nunca chegam ao cliente.
- **Você é reconhecido por uma chave, não por um nome.** O cliente cria um par de chaves na primeira vez que é iniciado. O servidor conhece só a pública.
- **A chave é vinculada a você.** Ela fica em `%LOCALAPPDATA%\PalDefenderClient`, criptografada pelo Windows para a sua conta. Uma cópia em outro PC não serve para nada. O servidor também verifica se ela pertence à sua conta da Steam ou do Xbox.
- **O servidor também é reconhecido.** Se a chave dele mudar, a janela avisa você.
- **A conexão é criptografada**: X25519, XChaCha20-Poly1305 e Ed25519. As senhas de uso único nunca são enviadas, o cliente só prova que as conhece.
- **Tudo fica registrado.** O que os admins fazem está no histórico, onde outros admins podem ler.

## O que você pode fazer {#you}

- Dê a cada pessoa só o cargo de que ela precisa. [Cargos](../server/roles.md)
- Nunca publique uma senha de uso único em um canal público.
- Retire o cargo na página *Admins* assim que alguém sair da sua equipe.
- Nunca compartilhe o `AdminClient.json` do servidor nem o `Identity.key` do seu PC.

## PC novo? {#new-pc}

A chave não pode ser transferida. Peça um novo convite a um admin. Se você é o único dono, exclua a sua entrada em `Admins`, no `AdminClient.json`, com o servidor desligado: na próxima inicialização, o servidor não tem dono e mostra uma nova senha de uso único.
