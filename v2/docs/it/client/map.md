# Mappa

Il mondo intero con ogni giocatore e ogni base, in tempo reale. Fai clic su uno di loro per i dettagli. Fai clic destro su un luogo per teletrasportarti lì, generare qualcosa, elencare gli edifici intorno o copiarne le coordinate.

![La mappa intera](../../assets/client/map-whole.png)

![Il menu di un luogo](../../assets/client/map-menu.png)

![Teletrasportarsi dalla mappa](../../assets/client/map-teleport.mp4)

!!! tip "Teletrasportati sulla terraferma"
    In mare aperto finisci sul fondale.

## Basi ed edifici {#bases}

Un clic su una base elenca i suoi edifici con età, salute e costruttore. Puoi distruggere un singolo edificio o l'intera base. PalDefender prima salva la base, così si può [ripristinare](../server/bases.md).

![Una base e i suoi edifici](../../assets/client/map-base.png)

L'età segue il tempo del gioco, non quello dell'orologio: una notte passata a dormire conta come ore.

## Zone {#zones}

*Nuova zona* sopra la mappa ne disegna una:

1. *Disegna un cerchio*: premi il pulsante del mouse al centro e trascina. *Disegna un'area con angoli*: fai clic su un angolo dopo l'altro, e chiudi l'area con un doppio clic.
2. Trascina il bordo o gli angoli finché non va bene, o l'interno per spostarla.
3. Dalle un nome, un colore e delle [regole](../server/zones-and-rules.md), e premi *Salva*. Prima di allora sul server non cambia nulla.

![Una zona e le sue regole](../../assets/client/zones.png)

## Percorsi {#trails}

*Mostra il suo percorso* nel menu di un giocatore disegna dove è andato nell'ultima ora, nell'ultimo giorno o nell'ultima settimana, anche se è offline. Passaci sopra il mouse per vedere l'ora, o seguilo con il cursore.

## Mappa di calore {#heatmap}

*Mappa di calore* mostra dove i giocatori passano il tempo, o dove è successo qualcosa: morti, catture, edifici e altro. Aiuta a trovare un buon posto per un mercato o un'arena.

![Dove i giocatori hanno passato il tempo](../../assets/client/map-heat.png)

I percorsi e la mappa di calore richiedono `recordPositions` nelle [impostazioni](../server/settings.md#history).
