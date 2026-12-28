# Primeiros passos

O PalDefender protege o seu servidor desde a primeira inicialização. Estes passos levam cerca de dez minutos e dão a você o controle sobre ele.

## 1. Torne-se o dono {#1-become-the-owner}

Enquanto o servidor não tem dono, cada inicialização mostra uma senha de uso único no console:

```text
[AdminClient] This server has no owner yet. To become the owner, join it with the PalDefender Client, press Insert
[AdminClient] and enter this one-time password: XXXX-XXXX-XXXX-XXXX
```

Ela também está no arquivo `PalDefender/AdminClientOwnerPassword.txt`.

1. [Instale o PalDefender Client](../client/installation.md) no seu jogo.
2. Entre no seu servidor e aperte `Insert`.
3. Digite a senha. Agora você é o dono, e a partir daí é autenticado quando entra no servidor.

!!! warning "Guarde-a para você"
    Quem digitar essa senha primeiro se torna o dono. Ela deixa de funcionar depois de usada, e até lá cada inicialização cria uma nova.

Você não quer a janela? Entre com o `/AdminPassword` do próprio jogo e use os [comandos](commands.md) no chat. Antes, adicione o seu endereço IP a `adminIPs`, veja o próximo passo.

## 2. Veja as configurações {#2-look-at-the-settings}

Abra *Configurações do servidor* na janela, ou `PalDefender/Config.json` em um editor. Veja primeiro estas:

| Configuração | Por quê |
| --- | --- |
| `language` | O idioma em que o PalDefender fala com os seus jogadores |
| `MOTD` | O que os jogadores leem quando entram |
| `shouldKickCheaters`, `shouldBanCheaters` | O que acontece com trapaceiros |
| `useWhitelist` | Se só podem entrar jogadores de uma lista |
| `adminIPs`, `useAdminWhitelist` | A partir de quais endereços IP a senha de admin do jogo funciona |
| `PalWebhooks` | O que o seu Discord acompanha |

A janela salva uma mudança na hora. Depois de uma mudança no arquivo, escreva `/reloadcfg`.

![As configurações do servidor na janela](../../assets/client/server-settings.png)

## 3. Traga a sua equipe {#3-bring-in-your-staff}

Na página *Admins*, *Convidar alguém* cria uma senha de uso único para um cargo. Moderadores e observadores têm cargos próprios, e você pode alterá-los ou criar novos. Veja [cargos](roles.md).

## 4. Dê forma ao seu mundo {#4-shape-your-world}

- Proteja o ponto inicial ou um mercado com uma [zona](zones-and-rules.md).
- Proíba armas, construções ou tecnologias com uma [regra para jogadores](zones-and-rules.md#player-rules).
- Planeje um chefe para o fim de semana com um [evento](events.md).
- Conte ao Discord o que acontece com [webhooks](logs-and-discord.md#discord).

## 5. Saiba como voltar atrás {#5-know-how-to-go-back}

- O que os admins dão e excluem pode ser [desfeito](../client/moderation.md#undo).
- Uma base que um admin destrói pode ser [restaurada](bases.md).
- O PalDefender não substitui os backups do seu mundo. Mantenha os do jogo ou os da sua hospedagem.
