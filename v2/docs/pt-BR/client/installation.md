# Instalar o cliente

O cliente são dois arquivos para o seu próprio jogo. O servidor precisa do PalDefender 2.0.

1. Baixe `PalDefenderClient.zip` em [GitHub Releases](https://github.com/Ultimeit/PalDefender/releases).
2. Feche o jogo.
3. Coloque `d3d9.dll` e `PalDefenderClient.dll` na pasta do jogo:

| Jogo | Pasta |
| --- | --- |
| Steam | `Pal/Binaries/Win64`, ao lado de `Palworld-Win64-Shipping.exe` |
| App Xbox | `Pal/Binaries/WinGDK`, ao lado de `Palworld-WinGDK-Shipping.exe` |

4. Inicie o jogo. Uma janela dá as boas-vindas.

![A janela de boas-vindas](../../assets/client/welcome.png)

!!! tip "Como achar a pasta"
    **Steam**: clique com o botão direito em Palworld, depois em Gerenciar e Explorar arquivos locais. **App Xbox**: os três pontos ao lado do jogo, depois Gerenciar, Arquivos e Procurar.

!!! warning "Dois arquivos diferentes com o mesmo nome"
    O servidor também tem um `d3d9.dll`, mas é outro. Use o de `PalDefenderClient.zip` para o seu jogo e o de `PalDefender_Windows.zip` para o servidor.

## Suas preferências {#setup}

A janela de boas-vindas pergunta sobre o atalho, o controle, o idioma e a aparência. Você pode mudar tudo depois em *Configurações*.

![Escolher o atalho, o controle e a aparência](../../assets/client/welcome-setup.png)

## No jogo do app Xbox {#xbox}

Os mesmos dois arquivos funcionam nele. Para o servidor, o seu jogo da Steam e o do Xbox são duas contas, e por isso cada um precisa do seu próprio convite.

![A janela no jogo do app Xbox](../../assets/client/xbox.png)

## Depois de uma atualização do jogo {#update}

O cliente conhece determinadas versões do jogo. Em uma versão nova, ele fica desligado até sair um cliente novo, e o `PalDefenderClient.log`, ao lado do jogo, avisa isso. O jogo em si funciona como sempre. Baixe a nova versão e substitua os dois arquivos.

## Remover {#remove}

Exclua `d3d9.dll` e `PalDefenderClient.dll`. As suas configurações estão em `PalDefenderClient.json`, ao lado deles.
