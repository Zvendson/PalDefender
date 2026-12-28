# Eventi

Un evento fa qualcosa da solo all'ora che scegli tu, anche quando nessun admin è online: un boss ogni sera, un messaggio ogni ora, regali in un giorno di festa.

![Gli eventi di un server](../../assets/client/events.png)

## Crearne uno {#make}

Apri *Eventi* nella finestra e premi *Nuovo evento*. Ti chiede tre cose:

1. **Un nome.**
2. **Quando si svolge**: una volta, a intervalli regolari, o a un'ora in certi giorni della settimana. Ogni orario è preciso al secondo. Ciò che si ripete può avere una prima esecuzione e una fine.
3. **Cosa fa**: fino a 10 passaggi, come scrivere nella chat, mostrare un avviso, eseguire un'[evocazione](summons.md), generare un Pal, o dare oggetti, Pal o un kit a tutti quelli online.

![Un boss per i fine settimana di gennaio](../../assets/client/event-form.png)

*Esegui ora* prova subito un evento.

!!! tip "Quale orologio?"
    Scrivi gli orari del tuo PC. Se il server è in un altro fuso orario, la finestra li converte e mostra che ora segnerà l'orologio del server.

## Buono a sapersi {#rules}

- Un evento può aspettare che siano online abbastanza giocatori. Se sono troppo pochi, quell'esecuzione viene saltata.
- Un evento che genera qualcosa si svolge al massimo ogni 10 minuti e richiede almeno un giocatore online, così i Pal non si accumulano.
- Se il server era spento, un'esecuzione viene recuperata quando è in ritardo di meno di 10 minuti.
- Puoi creare solo eventi che fanno ciò che il tuo ruolo consente. Per crearli serve `Events.Manage`, per vederli `Events.View`.
- Un server ha 50 eventi al massimo.

## Idee {#ideas}

| Evento | Quando | Passaggi |
| --- | --- | --- |
| Boss della sera | Ogni giorno alle 20:00 | Un avviso, poi un'evocazione |
| Avviso di riavvio | Ogni giorno, 10 minuti prima del tuo riavvio | Un avviso |
| Regole | Ogni 2 ore | Una riga nella chat |
| Regalo d'inverno | Una volta, il 24 dicembre | Un kit per tutti quelli online |
| Fine settimana doppio | Ogni 30 minuti, da venerdì a domenica | Esperienza per tutti quelli online |

??? note "Il file Events.json"
    PalDefender lo rilegge entro pochi secondi. `Schedule` ha un `Rhythm`:

    | `Rhythm` | Altri campi |
    | --- | --- |
    | `Once` | `At`: secondi dal 1970 |
    | `Every` | `Minutes` e `Seconds` tra due esecuzioni, insieme almeno 10 secondi |
    | `Daily` | `MinuteOfDay` e `Seconds` secondo l'orologio del server (`1200` sono le 20:00), e `Days`: 1 per domenica, 2 per lunedì, 4 per martedì e così via, sommati. 127 è ogni giorno. |

    `Every` e `Daily` possono avere `From` e `Until`, entrambi in secondi dal 1970. Per `Every`, `From` è la prima esecuzione.
