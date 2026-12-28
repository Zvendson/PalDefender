# Installare il client

Il client è composto da due file per il tuo gioco. Il server ha bisogno di PalDefender 2.0.

1. Scarica `PalDefenderClient.zip` da [GitHub Releases](https://github.com/Ultimeit/PalDefender/releases).
2. Chiudi il gioco.
3. Metti `d3d9.dll` e `PalDefenderClient.dll` nella cartella del gioco:

| Gioco | Cartella |
| --- | --- |
| Steam | `Pal/Binaries/Win64`, accanto a `Palworld-Win64-Shipping.exe` |
| App Xbox | `Pal/Binaries/WinGDK`, accanto a `Palworld-WinGDK-Shipping.exe` |

4. Avvia il gioco. Una finestra ti dà il benvenuto.

![La finestra di benvenuto](../../assets/client/welcome.png)

!!! tip "Trovare la cartella"
    **Steam**: clic destro su Palworld, poi Gestisci e Sfoglia i file locali. **App Xbox**: i tre puntini accanto al gioco, poi Gestisci, File e Sfoglia.

!!! warning "Due file diversi con lo stesso nome"
    Anche il server ha un `d3d9.dll`, ma è un altro file. Usa quello di `PalDefenderClient.zip` per il tuo gioco, e quello di `PalDefender_Windows.zip` per il server.

## La tua configurazione {#setup}

La finestra di benvenuto ti chiede il tasto rapido, il controller, la lingua e l'aspetto. Puoi cambiare tutto più tardi in *Impostazioni*.

![Scegliere il tasto rapido, il controller e l'aspetto](../../assets/client/welcome-setup.png)

## Nel gioco dell'app Xbox {#xbox}

Gli stessi due file funzionano anche lì. Per un server, il tuo gioco di Steam e quello di Xbox sono due account, quindi ognuno ha bisogno del proprio invito.

![La finestra nel gioco dell'app Xbox](../../assets/client/xbox.png)

## Dopo un aggiornamento del gioco {#update}

Il client conosce determinate versioni del gioco. Con una nuova resta disattivato finché non esce un nuovo client, e `PalDefenderClient.log` accanto al gioco lo segnala. Il gioco stesso funziona come sempre. Scarica la nuova versione e sostituisci entrambi i file.

## Rimuovi {#remove}

Elimina `d3d9.dll` e `PalDefenderClient.dll`. Le tue impostazioni sono in `PalDefenderClient.json`, nella stessa cartella.
