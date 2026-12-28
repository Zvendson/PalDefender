# Installare PalDefender

Ti serve un server dedicato di Palworld su Windows o Linux a 64 bit. Se ne stai ancora cercando uno, vedi il nostro [partner](../partnerships.md).

!!! warning "La versione 2 è in beta"
    Può ancora avere dei bug. Provala prima su una copia del tuo server e dicci cosa non funziona. La versione stabile è la 1.10.2 e ha [un wiki tutto suo](https://ultimeit.github.io/PalDefender/).

Scarica la beta più recente della versione 2 da [GitHub Releases](https://github.com/Ultimeit/PalDefender/releases).

## Windows {#windows}

1. Ferma il server.
2. Estrai `PalDefender_Windows.zip`. Contiene `PalDefender.dll` e `d3d9.dll`.
3. Metti entrambi i file in `Pal/Binaries/Win64`, accanto a `PalServer-Win64-Shipping.exe`.
4. Avvia il server come sempre.

```text
Palworld_Server/
├── PalServer.exe
└── Pal/
    ├── Binaries/
    │   └── Win64/
    │       ├── PalServer-Win64-Shipping.exe
    │       ├── PalDefender.dll      <- put here
    │       ├── d3d9.dll             <- put here
    │       └── PalDefender/         <- made at the first start
    │           ├── Config.json
    │           ├── AdminClient.json
    │           ├── Logs/
    │           ├── Pals/
    │           └── RESTAPI/
    └── Saved/
```

## Linux {#linux}

Ti serve `libcurl4` per Discord e il segnale di attività (`sudo apt install libcurl4` su Debian e Ubuntu). Senza, tutto il resto funziona comunque. I server ARM non sono supportati.

1. Ferma il server.
2. Estrai `PalDefender_Linux.zip` e metti `PalDefender.so` in `Pal/Binaries/Linux`.
3. Assicurati che l'utente che esegue il server possa scrivere in quella cartella.
4. Avvia il server caricando prima PalDefender. Il percorso deve essere completo:

```sh
LD_PRELOAD="/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so" ./PalServer.sh
```

Con systemd, aggiungi questo alla sezione `[Service]` della unit:

```ini
Environment="LD_PRELOAD=/path/to/Palworld_Server/Pal/Binaries/Linux/PalDefender.so"
```

!!! tip "Docker"
    Se il server viene avviato da uno script di shell, usa `exec`. Solo così `docker stop` raggiunge il server, e PalDefender salva il mondo prima che si chiuda.

## Server Windows su Linux {#windows-server-on-linux}

La versione per Windows funziona anche con Wine o Proton. Segui i passi per Windows. Della configurazione di Wine o Proton devi occuparti tu.

## Funziona? {#is-it-running}

Lo dice la console all'avvio del server:

```text
PalDefender Anti Cheat v2.0.0 loaded!
```

`PalDefender failed to run on this server.` significa quasi sempre che non ha potuto creare la sua cartella. Controlla se il server può scrivere accanto al file. Per impostazione predefinita il server allora si ferma, così non funziona mai senza protezione.

## Aggiornare {#update}

1. Leggi le note della nuova versione. Se passi dalla versione 1, leggi [questa pagina](upgrade.md).
2. Ferma il server e fai una copia della cartella `PalDefender`.
3. Sostituisci i file con quelli nuovi e avvia il server.

Un aggiornamento non cambia mai le impostazioni che hai scelto. Le impostazioni nuove vengono aggiunte con il loro valore predefinito.

## Rimuovi {#remove}

Ferma il server ed elimina `PalDefender.dll` e `d3d9.dll`, oppure togli di nuovo `LD_PRELOAD`. La cartella `PalDefender` contiene le tue impostazioni, i ban e la cronologia. Eliminala solo se non ti servono più.
