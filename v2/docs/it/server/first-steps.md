# Primi passi

PalDefender protegge il tuo server fin dal primo avvio. Questi passi richiedono circa dieci minuti e ti danno il controllo.

## 1. Diventa il proprietario {#1-become-the-owner}

Finché il server non ha un proprietario, ogni avvio mostra una password monouso nella console:

```text
[AdminClient] This server has no owner yet. To become the owner, join it with the PalDefender Client, press Insert
[AdminClient] and enter this one-time password: XXXX-XXXX-XXXX-XXXX
```

Si trova anche nel file `PalDefender/AdminClientOwnerPassword.txt`.

1. [Installa il PalDefender Client](../client/installation.md) nel tuo gioco.
2. Entra nel tuo server e premi `Insert`.
3. Inserisci la password. Ora sei il proprietario, e da questo momento l'accesso avviene da solo quando entri.

!!! warning "Tienila per te"
    Chi inserisce per primo questa password diventa il proprietario. Smette di funzionare dopo l'uso, e fino ad allora ogni avvio ne crea una nuova.

Non vuoi la finestra? Accedi con il comando `/AdminPassword` del gioco e usa i [comandi](commands.md) nella chat. Prima aggiungi il tuo indirizzo IP ad `adminIPs`, vedi il prossimo passo.

## 2. Guarda le impostazioni {#2-look-at-the-settings}

Apri *Impostazioni del server* nella finestra, o `PalDefender/Config.json` in un editor. Guarda prima queste:

| Impostazione | Perché |
| --- | --- |
| `language` | La lingua in cui PalDefender parla ai tuoi giocatori |
| `MOTD` | Cosa leggono i giocatori quando entrano |
| `shouldKickCheaters`, `shouldBanCheaters` | Cosa succede a chi bara |
| `useWhitelist` | Se possono entrare solo i giocatori di un elenco |
| `adminIPs`, `useAdminWhitelist` | Da quali indirizzi IP funziona la password admin del gioco |
| `PalWebhooks` | Dove il tuo Discord riceve i messaggi |

La finestra salva subito ogni modifica. Dopo una modifica nel file, scrivi `/reloadcfg`.

![Le impostazioni del server nella finestra](../../assets/client/server-settings.png)

## 3. Fai entrare il tuo staff {#3-bring-in-your-staff}

Nella pagina *Admin*, *Invita qualcuno* crea una password monouso per un ruolo. Moderatori e osservatori ricevono ruoli propri, e puoi modificarli o crearne di nuovi. Vedi [ruoli](roles.md).

## 4. Dai forma al tuo mondo {#4-shape-your-world}

- Proteggi il punto di partenza o un mercato con una [zona](zones-and-rules.md).
- Vieta armi, edifici o tecnologie con una [regola per i giocatori](zones-and-rules.md#player-rules).
- Pianifica un boss per il fine settimana con un [evento](events.md).
- Fai sapere a Discord cosa succede con i [webhook](logs-and-discord.md#discord).

## 5. Impara a tornare indietro {#5-know-how-to-go-back}

- Ciò che gli admin danno ed eliminano si può [annullare](../client/moderation.md#undo).
- Una base distrutta da un admin si può [ripristinare](bases.md).
- PalDefender non sostituisce i backup del tuo mondo. Conserva quelli del gioco o del tuo host.
