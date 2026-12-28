# Tutti i file

Tutto ciò che PalDefender conserva è nella cartella `PalDefender`: in `Pal/Binaries/Win64` su Windows, in `Pal/Binaries/Linux` su Linux.

| File o cartella | Cosa contiene |
| --- | --- |
| `Config.json` | Le [impostazioni](settings.md) |
| `AdminClient.json` | [Ruoli](roles.md), admin, inviti e la chiave del server. Non condividerlo mai. |
| `AdminClientOwnerPassword.txt` | La password monouso per il primo proprietario, finché non viene usata |
| `Banlist.json` | I [ban](moderation.md#bans) |
| `WhiteList.json` | La [whitelist](moderation.md#whitelist) |
| `Moderation.json` | Motivi salvati, note e avvertimenti |
| `Reports.json`, `StaffChat.json`, `Gifts.json` | Segnalazioni, la chat dello staff e i regali per i giocatori offline |
| `Players.json` | Ogni giocatore mai entrato, con nomi, indirizzi IP e tempo di gioco. Senza `savePlayerIPs` gli indirizzi non vengono salvati. |
| `Zones.json`, `PlayerRules.json` | [Zone e regole per i giocatori](zones-and-rules.md) |
| `Events.json` | [Eventi](events.md) |
| `Kits.json` | [Kit](../client/creative.md#kits) |
| `Undo.json` | Cosa hanno dato ed eliminato gli admin di recente |
| `History.db` | La [cronologia](logs-and-discord.md#history) |
| `StoredBases/` | [Basi salvate](bases.md) |
| `DeletedBases/` | Cosa c'era in ogni base distrutta, da leggere |
| `Pals/Templates/` | [Modelli di Pal](pal-templates.md) |
| `Pals/Summons/` | [Evocazioni](summons.md) |
| `Pals/ImportRules/` | [Regole di importazione](import-rules.md) |
| `Pals/Deleted/` | Una copia di ogni Pal eliminato da un admin |
| `RESTAPI/` | Le impostazioni e i token della [REST API](../api/index.md) |
| `Logs/` | I [file di log](logs-and-discord.md#logs) |
| `Crashes/` | Un rapporto per ogni [crash](logs-and-discord.md#crashes) |

## Modificare a mano {#editing}

- Dopo una modifica in `Config.json`, `WhiteList.json` o `Banlist.json`, scrivi `/reloadcfg`.
- `Zones.json`, `PlayerRules.json`, `Events.json` e `Moderation.json` vengono riletti da soli.
- Se un file contiene un errore, PalDefender lo segnala nel log, mantiene ciò che aveva e non sovrascrive il tuo file.

## Backup {#backups}

Copia ogni tanto l'intera cartella, preferibilmente a server spento. È legata al mondo del server: basi salvate, regali e annullamenti non funzionano in un altro mondo, tranne le [copie di basi](bases.md#copy).
