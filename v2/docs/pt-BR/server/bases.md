# Bases

O PalDefender pode salvar uma base inteira e restaurá-la depois. Isso ajuda você quando uma base foi destruída por engano.

![Uma base é destruída e restaurada](../../assets/client/undo-base.mp4)

## Bases salvas {#stored}

Antes que um admin destrua uma base, seja de que forma for, o PalDefender a salva. Você também pode salvar uma a qualquer momento. Uma base salva contém as construções, o que há nos baús e nas máquinas, e os Pals que trabalham nela. O Baú de Guilda não faz parte de uma base.

![As bases salvas](../../assets/client/stored-bases.png)

Bases que os jogadores desmontam ou que invasões destroem **não** são salvas.

### Restaurar {#put-back}

*Restaurar* em *Guildas > Bases salvas*, ou `/putbackbase last`. O servidor continua rodando, e ninguém da guilda precisa estar online.

- Nada é duplicado: Pals, armas e armaduras que já estão em outro lugar ficam lá.
- Os itens comuns que alguém tirou antes de a base ser destruída voltam mesmo assim.
- A restauração é recusada enquanto a base ainda existe, quando a guilda não existe mais ou já tem todas as bases que pode ter, e quando outra base está perto demais.

### Colocar uma cópia {#copy}

*Copiar* coloca as mesmas construções em outro lugar, para qualquer guilda. É bom para bases iniciais e locais de eventos. Também funciona em outro mundo: copie para lá o arquivo de `PalDefender/StoredBases`.

![Copiar uma base para outra guilda](../../assets/client/copy-base.png)

- Você escolhe o lugar e a direção. O terreno não é verificado: uma base feita em uma encosta só se encaixa em uma encosta parecida.
- Os Pals nunca são copiados. O conteúdo dos baús só vai junto se você marcar essa opção, e então passa a existir em dobro.
- Os limites de bases da guilda e do mundo também valem para cópias.

### Por quanto tempo são guardadas {#kept}

O que o PalDefender salvou por conta própria é removido depois de 90 dias, ou quando há 200 mais novas. O que você mesmo salvou fica até você excluir.

## Bases inativas {#inactive}

*Guildas > Bases inativas* lista as bases das guildas em que ninguém esteve online por um certo número de dias. Marque as que você quer remover. O PalDefender nunca destrói uma base por conta própria.

- Antes de cada base, o PalDefender verifica de novo se alguém da guilda esteve online nesse meio-tempo.
- Cada uma é salva antes, e assim pode ser restaurada.
- Se o PalDefender não souber de todos os membros quando estiveram online pela última vez, a base não pode ser marcada.
