# Server

PalDefender funziona dentro il tuo server dedicato. Esamina ogni richiesta inviata dal gioco di un giocatore, e ferma ciò che il gioco stesso lascerebbe passare. Ai giocatori non serve nulla.

- È la prima volta? [Installa PalDefender](installation.md), poi segui i [primi passi](first-steps.md).
- Vieni dalla versione 1? Leggi [cosa cambia con la 2.0](upgrade.md).

## Cosa succede a chi bara {#what-happens-to-cheaters}

PalDefender blocca il trucco e lo scrive nel log. Il resto lo decidi tu: un avvertimento, un'espulsione, un ban o un ban dell'IP. Lo stabiliscono le [impostazioni](settings.md#punishments), e per impostazione predefinita chi bara viene avvertito ed espulso, non bannato.

- Ogni controllo ha il proprio interruttore. All'inizio sono tutti attivi.
- Alcuni controlli bloccano e registrano soltanto, perché il lag può sembrare un trucco: resistenza, danni oltre il possibile, pesca, Pal altrui, nomi falsificati, richieste malformate, ricompense e abilità d'attacco.
- Gli admin non vengono mai espulsi o bannati per un trucco. Viene comunque fermato, e gli altri admin vengono avvisati. Un ruolo può consentire singoli trucchi, vedi [trucchi degli admin](roles.md#cheats).
- *Giocatori sospetti* nella finestra elenca chi è stato scoperto, e con quale trucco.

![I giocatori sospetti nella finestra di amministrazione](../../assets/client/suspects.png)

## Cosa controlla PalDefender {#what-paldefender-checks}

| Ambito | Cosa ferma |
| --- | --- |
| Oggetti | Creare oggetti dal nulla, duplicarli, prenderli dall'inventario o dai forzieri altrui |
| Pal | Statistiche e abilità impossibili, generazione di Pal, prendere o vendere i Pal altrui, Pal Sphere vietate |
| Danni | Danni e uccisioni falsificati, munizioni impossibili, colpi ai giocatori senza PvP |
| Movimento | Volare senza un Pal, resistenza infinita, raccogliere cose da molto lontano |
| Costruzione | Demolire gli edifici altrui, costruire al margine di una base per duplicare oggetti |
| Progressi | Tecnologie senza punti, ricette non sbloccate, chirurgia senza il medico |
| Mercato | Comprare con gli oggetti altrui, modificare il mercato di un'altra gilda |
| Identità | Richieste a nome di un altro giocatore, rinominare altri, entrare due volte con lo stesso account |
| Stabilità | Richieste con valori che mandano in crash il server |

Le [impostazioni](settings.md#checks) elencano ogni controllo con il suo interruttore.

## Cos'altro fa {#what-else-it-does}

- [Comandi](commands.md) nella chat e tramite RCON
- [Ruoli](roles.md) che stabiliscono cosa può fare ogni admin
- [Ban a termine, avvertimenti, segnalazioni, whitelist e nomi](moderation.md)
- [Zone e regole per i giocatori](zones-and-rules.md)
- [Eventi](events.md) che si svolgono da soli
- [Basi salvate](bases.md) e un elenco di quelle inattive
- [Modelli di Pal](pal-templates.md) ed [evocazioni](summons.md) con ricompense per i migliori combattenti
- [Log, cronologia e Discord](logs-and-discord.md)
- Salvataggio del mondo prima che il server si fermi, anche con `Ctrl+C`, `docker stop` e `systemctl stop`

## Cosa invia PalDefender {#privacy}

Ogni 10 secondi PalDefender comunica a `pallink.net` che il server è in funzione: l'id del mondo, il paese della lingua di sistema, le versioni di PalDefender e Palworld, la piattaforma, il tempo di attività, quanti giocatori sono online, quanti possono entrare al massimo e quanti ne conosce. Non invia mai nomi, id o indirizzi IP dei giocatori, chat o salvataggi.

I webhook di Discord si usano solo se li imposti. I rapporti sui crash restano sul tuo server.
