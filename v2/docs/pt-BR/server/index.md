# Servidor

O PalDefender roda dentro do seu servidor dedicado. Ele examina cada pedido que o jogo de um jogador envia e impede o que o próprio jogo deixaria passar. Os jogadores não precisam de nada para isso.

- É novo aqui? [Instale o PalDefender](installation.md) e depois siga os [primeiros passos](first-steps.md).
- Vem da versão 1? Leia [o que muda com a 2.0](upgrade.md).

## O que acontece com trapaceiros {#what-happens-to-cheaters}

O PalDefender bloqueia a trapaça e a registra no log. O que mais acontece é você quem decide: um aviso, uma expulsão, um banimento ou um banimento de IP. Isso é definido nas [configurações](settings.md#punishments), e por padrão um trapaceiro é avisado e expulso, não banido.

- Cada verificação pode ser ligada e desligada separadamente. No início, todas estão ligadas.
- Algumas verificações só bloqueiam e registram, porque o lag pode parecer trapaça: vigor, dano acima do possível, pesca, Pals de outros, nomes forjados, pedidos malformados, recompensas e habilidades de ataque.
- Os admins nunca são expulsos nem banidos por trapaça. Ela é impedida mesmo assim, e os outros admins são avisados. Um cargo pode permitir certas trapaças, veja [trapaças de admins](roles.md#cheats).
- *Jogadores suspeitos*, na janela, lista quem foi pego e com o quê.

![Jogadores suspeitos na janela de administração](../../assets/client/suspects.png)

## O que o PalDefender verifica {#what-paldefender-checks}

| Área | O que ele impede |
| --- | --- |
| Itens | Criar itens do nada, duplicá-los, tirá-los do inventário ou dos baús de outros |
| Pals | Atributos e habilidades impossíveis, invocar Pals, pegar ou vender os Pals de outros, Pal Spheres proibidas |
| Dano | Dano e mortes forjados, munição impossível, acertos em jogadores sem PvP |
| Movimento | Voar sem um Pal, vigor infinito, pegar coisas de muito longe |
| Construção | Desmontar as construções de outros, construir na borda de uma base para duplicar itens |
| Progresso | Tecnologias sem pontos, receitas não desbloqueadas, cirurgia sem o médico |
| Mercado | Comprar com os itens de outros, alterar o mercado de outra guilda |
| Identidade | Pedidos em nome de outro jogador, renomear outros, entrar duas vezes com a mesma conta |
| Estabilidade | Pedidos com valores que derrubam o servidor |

As [configurações](settings.md#checks) listam cada verificação e como ligá-la ou desligá-la.

## O que mais ele faz {#what-else-it-does}

- [Comandos](commands.md) no chat e via RCON
- [Cargos](roles.md) que dizem o que cada admin pode fazer
- [Banimentos com prazo, avisos, denúncias, whitelist e nomes](moderation.md)
- [Zonas e regras para jogadores](zones-and-rules.md)
- [Eventos](events.md) que são executados sozinhos
- [Bases salvas](bases.md) e uma lista das inativas
- [Modelos de Pals](pal-templates.md) e [invocações](summons.md) com recompensas para os melhores combatentes
- [Logs, histórico e Discord](logs-and-discord.md)
- Salvar o mundo antes que o servidor pare, também com `Ctrl+C`, `docker stop` e `systemctl stop`

## O que o PalDefender envia {#privacy}

A cada 10 segundos, o PalDefender informa a `pallink.net` que o servidor está rodando: o id do mundo, o país do idioma do sistema, as versões do PalDefender e do Palworld, a plataforma, o tempo ligado, quantos jogadores estão online, quantos podem entrar no máximo e quantos ele conhece. Ele nunca envia nomes, ids ou endereços IP de jogadores, nem o chat, nem os dados salvos.

Os webhooks do Discord só são usados quando você os define. Os relatórios de travamento ficam no seu servidor.
