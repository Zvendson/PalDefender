# Basi

PalDefender può salvare una base intera e ripristinarla più tardi. È la tua salvezza quando una base è stata distrutta per sbaglio.

![Una base viene distrutta e ripristinata](../../assets/client/undo-base.mp4)

## Basi salvate {#stored}

Prima che un admin distrugga una base, in qualunque modo, PalDefender la salva. Puoi anche salvarne una in qualsiasi momento. Una base salvata contiene i suoi edifici, il contenuto dei suoi forzieri e delle sue macchine, e i Pal che ci lavorano. Il forziere della gilda non fa parte di una base.

![Le basi salvate](../../assets/client/stored-bases.png)

Le basi che i giocatori smontano o che le incursioni distruggono **non** vengono salvate.

### Ripristinala {#put-back}

*Ripristina* in *Gilde > Basi salvate*, oppure `/putbackbase last`. Il server continua a funzionare, e nessuno della gilda deve essere online.

- Nulla viene duplicato: Pal, armi e armature che nel frattempo si trovano altrove restano lì.
- Gli oggetti comuni che qualcuno ha preso prima che la base venisse distrutta, invece, tornano.
- Il ripristino viene rifiutato se la base è ancora in piedi, se la gilda non esiste più o ha già tutte le basi che può avere, e se un'altra base è troppo vicina.

### Mettere una copia {#copy}

*Copia* mette gli stessi edifici in un altro posto, per qualsiasi gilda. È utile per basi iniziali e luoghi per eventi. Funziona anche in un altro mondo: copia lì il file da `PalDefender/StoredBases`.

![Copiare una base per un'altra gilda](../../assets/client/copy-base.png)

- Scegli tu il posto e la direzione. Il terreno non viene controllato: una base costruita su un pendio va bene solo su un pendio simile.
- I Pal non vengono mai copiati. Il contenuto dei forzieri viene incluso solo se lo spunti, e allora esiste due volte.
- I limiti di basi della gilda e del mondo valgono anche per le copie.

### Per quanto tempo vengono conservate {#kept}

Ciò che PalDefender ha salvato da solo sparisce dopo 90 giorni, o quando ce ne sono 200 più recenti. Ciò che hai salvato tu resta finché non lo elimini.

## Basi inattive {#inactive}

*Gilde > Basi inattive* elenca le basi delle gilde di cui nessuno è stato online per un certo numero di giorni. Spunta quelle che vuoi rimuovere. PalDefender non distrugge mai una base da solo.

- Prima di ogni base, PalDefender controlla di nuovo se qualcuno della gilda è stato online nel frattempo.
- Ognuna viene prima salvata, così si può ripristinare.
- Se PalDefender non sa per ogni membro quando è stato online l'ultima volta, la base non si può spuntare.
