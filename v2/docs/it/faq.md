# Domande frequenti

## Generale {#general}

??? question "I miei giocatori devono installare qualcosa?"
    No. PalDefender funziona sul server. I giocatori entrano come sempre, da Steam, Xbox, PlayStation e Mac. Solo gli admin che vogliono la finestra installano il client.

??? question "Versione 1.10.2 o versione 2?"
    Scegli la 1.10.2 se il tuo server deve semplicemente funzionare. Scegli la versione 2 se vuoi la finestra di amministrazione, i ruoli o gli eventi e puoi convivere con qualche bug.

??? question "Quanto costa?"
    Nulla. Se ti piace, puoi sostenerci su [Ko-fi](https://ko-fi.com/T6T014OZZB).

??? question "Funziona con il crossplay?"
    Sì. PalDefender tratta allo stesso modo i giocatori di tutte le piattaforme. L'unica differenza: si può dare un ruolo a un account solo per i giocatori di Steam. Tutti gli altri usano una password monouso o una password personale.

??? question "Funziona in giocatore singolo, o quando ospito la partita dal gioco?"
    No. Serve un server dedicato.

??? question "Rende il server più lento?"
    Non dovresti accorgertene. La cronologia e i file vengono scritti in parallelo al gioco, così il server non aspetta il disco. Solo i log dettagliati, come `logAllDamage`, scrivono molto.

??? question "Funziona con UE4SS e altre mod?"
    Sì, PalDefender funziona insieme a UE4SS su Windows. Se qualcosa non va, avvia prima il server solo con PalDefender, poi aggiungi le mod una alla volta.

??? question "PalDefender raccoglie dati?"
    Ci comunica che un server è in funzione, con le sue versioni e il numero di giocatori. Non invia mai nomi, id, indirizzi IP o chat. Vedi [cosa invia](server/index.md#privacy).

## Installazione {#installing}

??? question "Come faccio a sapere che funziona?"
    La console mostra `PalDefender Anti Cheat v2.0.0 loaded!`, e accanto al programma del server c'è una cartella `PalDefender`.

??? question "La cartella PalDefender non c'è."
    Su Windows, controlla che entrambi i file, `PalDefender.dll` e `d3d9.dll`, siano in `Pal/Binaries/Win64` e che nessun antivirus li abbia spostati. Su Linux, controlla il percorso completo in `LD_PRELOAD` e che il server possa scrivere in `Pal/Binaries/Linux`.

??? question "Il server va in crash all'avvio."
    1. Togli tutte le altre mod e riprova.
    2. Controlla che PalDefender sia aggiornato all'ultima versione e adatto alla versione del gioco.
    3. Su Windows, installa il [Visual C++ Redistributable](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist).
    4. Rinomina la cartella `PalDefender` e riavvia. Se ora funziona, la causa era uno dei tuoi file.
    5. Chiedi su [Discord](https://discord.gg/bdTxPbwSEW), allegando `Report.txt` da `PalDefender/Crashes`.

??? question "Palworld è stato aggiornato. E adesso?"
    Cerca una nuova versione di PalDefender prima di aggiornare il server. Una versione vecchia potrebbe non avviarsi con un gioco nuovo, e per impostazione predefinita il server allora si ferma invece di funzionare senza protezione. Anche il client ha bisogno di una nuova versione.

??? question "Il mio host non mi lascia caricare file DLL."
    Chiedi alla loro assistenza se le mod sono consentite. Con il nostro [partner](partnerships.md) puoi accedere a tutti i file del tuo server.

## Admin e ruoli {#admins}

??? question "Ho perso la prima password del proprietario."
    Finché il server non ha un proprietario, ogni avvio ne crea una nuova. Guarda nella console, nel log o in `PalDefender/AdminClientOwnerPassword.txt`.

??? question "Qualcun altro è diventato proprietario, o ho perso la mia chiave."
    Ferma il server, elimina il proprietario sbagliato o vecchio sotto `Admins` in `PalDefender/AdminClient.json`, e avvialo. Senza un proprietario, il server crea una nuova password monouso.

??? question "I miei comandi da admin vengono rifiutati per via di una whitelist."
    La password admin del gioco funziona solo dagli indirizzi in `adminIPs`. Aggiungi il tuo in `Config.json` e scrivi `/reloadcfg` tramite RCON, oppure riavvia. Puoi anche disattivare `useAdminWhitelist`, ma allora chiunque scopra la password è admin. Meglio darti un [ruolo](server/roles.md).

??? question "Un admin senza client può usare i comandi?"
    Sì. Con un ruolo può scrivere i comandi nella chat. Se il ruolo chiede una password, accede con `/login`.

??? question "Perché un comando dice che il mio ruolo non lo consente?"
    Ogni comando richiede un permesso. L'[elenco dei comandi](server/commands.md) dice quale, e il proprietario può spuntarlo nel tuo ruolo.

??? question "Quale id uso per un giocatore?"
    Lo UserId, come `steam_76561190000000000`. `/iwantplayerlist` mostra gli id nell'elenco dei giocatori del gioco. Nella finestra basta fare clic sul nome.

## Trucchi e ban {#cheats}

??? question "Ho bannato qualcuno per sbaglio."
    Revoca il ban nella pagina *Ban*, o scrivi `/unban <player>`. Per un ban dell'IP, scrivi `/unbanip <address>`.

??? question "Ho bannato me stesso."
    Revoca il ban tramite RCON, oppure ferma il server ed elimina la tua voce in `PalDefender/Banlist.json`.

??? question "Un giocatore onesto è stato espulso."
    Lag e mod possono sembrare trucchi. Guarda cosa è stato notato, e disattiva quel controllo o rendilo meno severo, vedi [espulso per niente](server/moderation.md#false). Faccelo sapere, per favore.

??? question "Come faccio a osservare soltanto, senza punire nessuno?"
    Disattiva `shouldWarnCheaters`, `shouldKickCheaters`, `shouldBanCheaters` e `shouldIPBanCheaters`. PalDefender blocca comunque i trucchi e li scrive nel log.

??? question "Come faccio a provarlo?"
    Scrivi `/imcheater`. Mostra cosa fa il tuo server a chi bara. Se sei admin, te lo dice soltanto.

??? question "Vengono scoperti anche gli admin?"
    Il trucco viene fermato, ma i controlli non espellono e non bannano mai gli admin. Gli altri admin vengono avvisati. A un ruolo si possono consentire singoli trucchi, vedi [trucchi degli admin](server/roles.md#cheats).

## Il mondo {#world}

??? question "Una base è stata distrutta. Posso riaverla?"
    Se l'ha distrutta un admin: sì, con [un clic](server/bases.md#put-back). Se è stata un'incursione o i giocatori stessi: solo se qualcuno l'aveva salvata prima. Altrimenti ti serve un backup del mondo.

??? question "Posso spostare una base?"
    Sì. Salvala, metti una [copia](server/bases.md#copy) nel nuovo posto, e distruggi quella vecchia. I Pal non vengono copiati.

??? question "Come vieto una tecnologia o un'arma?"
    Con una [regola per i giocatori](server/zones-and-rules.md#player-rules).

??? question "Perché il mio evento non parte?"
    Guarda l'elenco nella pagina *Eventi*: dice quando si svolgerà la prossima volta e com'è andata l'ultima. Spesso c'erano troppo pochi giocatori online, o l'evento è terminato. *Esegui ora* lo mette alla prova.

??? question "L'ora del mio evento è sbagliata."
    Nella finestra scrivi l'ora del tuo PC. Nel file `Events.json`, un orario giornaliero segue l'orologio del server, che spesso è UTC.

??? question "Il mio modello o la mia evocazione non funziona."
    Il file deve essere JSON valido, nella cartella giusta, e gli id devono essere esatti. Il log dice cosa è sbagliato. Vedi [modelli](server/pal-templates.md#help) ed [evocazioni](server/summons.md#check).

## La finestra {#client}

??? question "Il tasto rapido non fa nulla. Perché?"
    La finestra si apre sui server che usano PalDefender con il client di amministrazione attivato, e solo se lì sei admin o se il server accetta una password. Altrove il tasto resta quello del gioco. Vedi [accesso](client/sign-in.md#no-window).

??? question "Devo inserire la password ogni volta?"
    No. Il client crea una chiave sua su questo PC e il server la ricorda. Poi accedi automaticamente quando entri.

??? question "Uso il gioco su Steam e quello dell'app Xbox."
    Il client funziona in entrambi. Per un server sono due account, quindi ognuno ha la sua chiave e richiede il suo invito.

??? question "I giocatori vedono che lo uso?"
    La finestra viene visualizzata solo sul tuo PC. Ciò che fai viene eseguito dal server e PalDefender lo scrive nella cronologia, dove altri admin possono leggerlo.

??? question "Il gioco è stato aggiornato e la finestra è sparita."
    Il client parte solo nelle versioni del gioco che conosce. Scarica la versione più recente; PalDefenderClient.log accanto al gioco dice quali conosce.

??? question "Posso usarlo con un controller?"
    Sì, vedi [controller](client/settings.md#controller).

??? question "Esiste una finestra per le console PlayStation o Xbox?"
    No, le console non supportano le mod. Lì gli admin usano i comandi nella chat.

??? question "Dove sono le mie impostazioni?"
    In PalDefenderClient.json, accanto a PalDefenderClient.dll. Elimina quel file per ricominciare da capo.

## Programmi {#programs}

??? question "La REST API risponde 401 o 403."
    `401`: il token è sconosciuto. Controlla la riga `Authorization: Bearer <token>`, e che il file non si chiami `TokenExample.json`. `403`: il token non ha il permesso, e la risposta dice quale gli serve.

??? question "Il mio programma ha smesso di funzionare con la versione 2.0."
    Gli indirizzi sono cambiati. Vedi [passare dalla versione 1](api/moving.md).

??? question "Tramite RCON le lettere arrivano rovinate."
    Invia il comando come Base64, vedi [RCON](server/rcon.md#base64), o usa la [REST API](api/index.md).

??? question "Su Discord non arriva nulla."
    Controlla l'indirizzo del webhook, e se l'annuncio di cui ha bisogno è attivo. Vedi [Discord](server/logs-and-discord.md#discord). Il log dice perché Discord ha rifiutato un messaggio.

## Aiuto {#help}

??? question "Dove trovo aiuto?"
    Sul nostro [Discord](https://discord.gg/bdTxPbwSEW). Dicci le versioni di PalDefender e del gioco, cosa hai fatto e cosa è successo, e allega il file più recente da `PalDefender/Logs`.

??? question "Dove segnalo un errore o un nuovo trucco?"
    Su [GitHub](https://github.com/Ultimeit/PalDefender/issues). Se altri potrebbero abusarne, scrivi invece in privato a un moderatore su Discord.
