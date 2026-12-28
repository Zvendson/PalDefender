# Mapa

O mundo inteiro com todos os jogadores e todas as bases, ao vivo. Clique em um deles para ver os detalhes. Clique com o botão direito em um local para se teleportar até lá, invocar algo, listar as construções ao redor ou copiar as coordenadas.

![O mapa inteiro](../../assets/client/map-whole.png)

![O menu de um local](../../assets/client/map-menu.png)

![Teleportar-se pelo mapa](../../assets/client/map-teleport.mp4)

!!! tip "Teleporte-se para terra firme"
    Em mar aberto, você vai parar no fundo do mar.

## Bases e construções {#bases}

Um clique em uma base lista as construções dela com idade, vida e quem construiu. Você pode destruir uma única construção ou a base inteira. O PalDefender salva a base antes, para que ela possa ser [restaurada](../server/bases.md).

![Uma base e suas construções](../../assets/client/map-base.png)

A idade segue o tempo do jogo, não o do relógio de parede: uma noite passada dormindo conta como horas.

## Zonas {#zones}

*Nova zona*, acima do mapa, desenha uma:

1. *Desenhar um círculo*: aperte o botão do mouse no centro e arraste. *Desenhar uma área com cantos*: clique em um canto após o outro e feche a área com um clique duplo.
2. Arraste a borda ou os cantos até ficar do jeito certo, ou o interior para mover a zona.
3. Dê a ela um nome, uma cor e [regras](../server/zones-and-rules.md), e clique em *Salvar*. Antes disso, nada muda no servidor.

![Uma zona e suas regras](../../assets/client/zones.png)

## Trajetos {#trails}

*Mostrar o trajeto dele*, no menu de um jogador, desenha por onde ele andou na última hora, no último dia ou na última semana, mesmo que esteja offline. Passe o mouse sobre a linha para ver o horário, ou acompanhe o jogador com o controle deslizante.

## Mapa de calor {#heatmap}

*Mapa de calor* mostra onde os jogadores passam o tempo, ou onde algo aconteceu: mortes, capturas, construções e mais. Isso ajuda a achar um bom lugar para um mercado ou uma arena.

![Onde os jogadores passaram o tempo](../../assets/client/map-heat.png)

Os trajetos e o mapa de calor precisam de `recordPositions` nas [configurações](../server/settings.md#history).
