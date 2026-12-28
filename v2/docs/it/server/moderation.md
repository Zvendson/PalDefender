# Giocatori e moderazione

Ban, avvertimenti, segnalazioni, la whitelist, nomi e chat. Tutto funziona nella [finestra](../client/moderation.md), con i [comandi](commands.md) e tramite la [REST API](../api/index.md).

## Ban {#bans}

![Chi è bannato, e fino a quando](../../assets/client/bans.png)

- Un ban vale per sempre, o termina dopo il tempo che scegli: `/tempban <player> 7d Griefing`
- Il giocatore legge il motivo e la scadenza quando prova a entrare.
- Un ban dell'IP tiene fuori anche tutti gli altri che usano lo stesso indirizzo, per esempio una famiglia. È meglio bannare l'account.
- I ban sono in `PalDefender/Banlist.json`. Un ban scaduto vi resta come inattivo.

## Avvertimenti e note {#warnings}

Un avvertimento viene mostrato al giocatore, subito o al suo prossimo ingresso. Una nota è solo per gli admin. Entrambi restano nel profilo del giocatore.

Un server può agire da solo dopo un certo numero di avvertimenti:

```json
"warningsUntilKick": 2,
"warningsUntilBan": 3,
"warningBanMinutes": 1440
```

Qui il secondo avvertimento espelle, e il terzo banna per un giorno. `0` disattiva la funzione. Un avvertimento che ritiri non conta più.

## Segnalazioni {#reports}

Ogni giocatore può scrivere `/report <player> <reason>` nella chat: una volta al minuto, e con tre segnalazioni aperte al massimo. Gli admin le vedono in *Moderazione* e ricevono un avviso. `allowPlayerReports` disattiva la funzione.

![La segnalazione di un giocatore](../../assets/client/moderation.png)

## Whitelist {#whitelist}

Con `useWhitelist` attivo possono entrare solo i giocatori dell'elenco. Una voce è uno UserId, un indirizzo IP o un intervallo come `192.0.2.*`. `whitelistMessage` è ciò che leggono gli altri: mettici il tuo Discord.

![La whitelist](../../assets/client/whitelist.png)

!!! tip "Non chiuderti fuori"
    Mettiti nell'elenco prima di attivarla.

## Nomi {#names}

| Impostazione | Cosa fa |
| --- | --- |
| `bannedNames` | I giocatori con un testo del genere nel nome non possono entrare. |
| `reservedNames` | Nomi che nessuno può avere, come `Admin` o `Moderator`. Contano anche quelli simili, come `Adm1n`. `*` sta per qualsiasi cosa. Gli admin con un ruolo possono usarli. |
| `uniquePlayerNames` | Due giocatori non possono avere lo stesso nome. Il secondo riceve un numero. |

A nessuno viene impedito di entrare per un nome riservato: riceve il nome `Player` e un numero. I nomi `PalDefender` e `SYSTEM` sono sempre occupati.

## Chat {#chat}

- **Messaggi privati**: `/w <player> <message>` e `/r <message>`. Gli admin possono leggerli nella cronologia. `allowWhispers` li disattiva.
- **Chi riceve una riga**: Palworld invia ogni riga a ogni gioco e la nasconde soltanto lì. Con `hideChatFromOthers`, la chat di gilda, la chat nelle vicinanze e i messaggi privati arrivano solo a chi sono destinati.
- **Parole**: un messaggio che contiene una delle `bannedChatWords` non viene inviato.
- **Il nome di PalDefender**: `chatSenderName` è il nome con cui scrive.
- **La chat nella finestra**: `shareChatHistory` permette a ogni giocatore che ha il client di leggere la chat globale passata.

## Espulso per niente? {#false}

Il lag e altre mod possono sembrare trucchi. Se un giocatore viene segnalato di continuo anche se gioca onestamente:

1. Guarda in *Giocatori sospetti* o nel log quale controllo è scattato.
2. Trova il suo interruttore nelle [impostazioni](settings.md#checks), disattivalo, o allenta il suo limite.
3. Diccelo su [Discord](https://discord.gg/bdTxPbwSEW), con le righe del log.
