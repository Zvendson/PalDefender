# Ruoli e permessi

Un ruolo dice cosa può fare un admin nella finestra e con i comandi nella chat. Il server controlla ogni singola azione.

![Gli admin e i ruoli di un server](../../assets/client/admins.png)

## I ruoli {#roles}

| Ruolo | Per |
| --- | --- |
| `Owner` | Tu. Può fare tutto. Non si può modificare, e il server mantiene sempre un proprietario. |
| `Admin` | Persone di cui ti fidi. Quasi tutto, ma non invitare admin, modificare ruoli e usare trucchi. |
| `Moderator` | Aiutanti. Osservano, avvertono, espellono, bannano, si teletrasportano e rispondono alle segnalazioni, ma non danno nulla. |
| `Viewer` | Guarda soltanto: giocatori, mappa, gilde e statistiche. |
| `Game admin` | Chi accede con la password admin del gioco e non ha un altro ruolo, vedi [sotto](#game-admin). |

*Nuovo ruolo* nella pagina *Admin* crea un ruolo tutto tuo: un nome e un elenco di azioni spuntate. Una modifica ha effetto subito, anche per gli admin online.

![Creare un ruolo](../../assets/client/role-editor.png)

- Nessuno può dare un permesso che non ha, né modificare un ruolo che può fare più di quanto può fare lui.
- All'inizio solo il proprietario può modificare i ruoli. `Roles.Manage` lo consente anche a un altro ruolo.
- Un ruolo assegnato a qualcuno non si può eliminare.

## Dare un ruolo a qualcuno {#giving}

Ci sono due modi. Entrambi sono nella pagina *Admin*.

**Con una password monouso** (funziona per tutti quelli che hanno il client): *Invita qualcuno*, scegli il ruolo e comunica la password. L'altro giocatore entra, preme `Insert` e la inserisce. Funziona una volta sola, e solo per il tempo che hai scelto.

**A un account** (giocatori di Steam, anche senza il client): *Dai un ruolo a un account*, e scegli un giocatore o scrivi uno UserId. Ha il ruolo appena entra.

!!! warning "I ruoli per gli account richiedono la verifica dell'account"
    PalDefender dà un ruolo del genere solo dopo che il gioco ha confermato l'account. Questo non avviene per i giocatori dell'app Xbox, né sui server avviati con `-NoSteam` o `bUseAuth=False`, dove chiunque potrebbe fingersi qualcun altro. Lì usa una password monouso o una password personale. A nessuno viene impedito di giocare per questo.

## Una password personale {#passwords}

*Chiede a tutti quelli che lo hanno una password personale* rende un ruolo più sicuro: i suoi admin accedono ogni volta che entrano, e fino ad allora il ruolo non consente nulla.

- Con il client, la chiede la finestra.
- Senza il client: `/setlogin <password>` la prima volta, `/login <password>` da allora in poi.
- Dopo cinque password sbagliate, il giocatore deve entrare di nuovo.
- L'ha dimenticata? *Reimposta la password* nella pagina *Admin*. Il server conserva solo un hash Argon2id con salt e non può mostrarla a nessuno.

## Admin del gioco {#game-admin}

Chi accede con `/AdminPassword` o `/adminlogin` e non ha un ruolo proprio riceve il ruolo `Game admin`. Puoi cambiare ciò che consente, ma non rinominarlo o eliminarlo. Vale solo per i comandi: la password admin non apre la finestra.

Chi ha un ruolo proprio ottiene solo ciò che quel ruolo consente, anche con la password admin. `useAdminWhitelist` e `adminIPs` dicono da quali indirizzi funziona la password.

## Trucchi degli admin {#cheats}

Un admin non viene mai espulso o bannato dai controlli anti-trucco. Il trucco viene comunque fermato, e gli altri admin vengono avvisati. Per permettere davvero a un ruolo di usare un trucco, spuntalo in *Trucchi che PalDefender consente loro di usare*. Allora il controllo li lascia in pace e nessuno viene avvisato.

Nessuno può disattivare i controlli per le richieste che mandano in crash il server o che arrivano a nome di un altro giocatore.

## Mai consentito {#denied}

*Mai consentito* nell'editor dei ruoli prevale su tutto ciò che il ruolo concede. Un ruolo che ha tutto di *Giocatori* ma non deve mai dare oggetti: spunta *Giocatori*, e nega *Dai oggetti*.

## Nel file {#file}

I ruoli sono in `PalDefender/AdminClient.json`. `Players.*` significa tutto ciò che inizia con `Players.`, e `*` significa tutto.

```json
"Roles": {
    "Event team": ["Creative.*", "Events.Manage", "Messages.*"]
},
"DeniedPermissions": {
    "Event team": ["Creative.DeleteKit"]
}
```

`"Enabled": false` in questo file disattiva la finestra per tutti su questo server.

## Tutti i permessi {#permissions}

I segni di spunta mostrano cosa hanno i ruoli su un server nuovo. Il proprietario li ha tutti. Alcuni ne includono un altro: chi può bannare può anche revocare un ban, e chi può modificare qualcosa può anche vederlo.

La [REST API](../api/index.md#permissions) ha permessi propri, che iniziano con `REST.`

### Giocatori {#p-players}

| Permesso | Cosa consente | Admin | Moderatore | Osservatore |
| --- | --- | :-: | :-: | :-: |
| `Players.View` | Vedere i giocatori e i loro profili | ✓ | ✓ | ✓ |
| `Players.ViewIdentity` | Vedere ID e indirizzi IP | ✓ | ✓ | |
| `Players.Kick` | Espellere giocatori | ✓ | ✓ | |
| `Players.Ban` | Bannare giocatori | ✓ | ✓ | |
| `Players.Unban` | Sbannare giocatori | ✓ | ✓ | |
| `Players.ViewBans` | Vedere chi è bannato | ✓ | ✓ | |
| `Players.Warn` | Avvertire giocatori | ✓ | ✓ | |
| `Players.ViewNotes` | Leggere note e avvertimenti sui giocatori | ✓ | ✓ | |
| `Players.AddNote` | Scrivere note sui giocatori | ✓ | ✓ | |
| `Players.DeleteNote` | Eliminare note e ritirare avvertimenti | ✓ | | |
| `Players.SaveReason` | Salvare motivi per tutti gli admin | ✓ | | |
| `Players.DeleteReason` | Eliminare motivi salvati | ✓ | | |
| `Players.ViewGifts` | Vedere i regali per i giocatori offline | ✓ | | |
| `Players.CancelGift` | Ritirare i regali per i giocatori offline | ✓ | | |
| `Players.TeleportTo` | Teletrasportarsi dai giocatori | ✓ | ✓ | |
| `Players.Watch` | Osservare i giocatori | ✓ | ✓ | |
| `Players.Bring` | Portare giocatori da sé | ✓ | ✓ | |
| `Players.Hurt` | Ferire i giocatori | ✓ | | |
| `Players.Kill` | Uccidere i giocatori | ✓ | | |
| `Players.GiveItem` | Dai oggetti | ✓ | | |
| `Players.DeleteItem` | Eliminare oggetti | ✓ | | |
| `Players.GivePal` | Dai Pal | ✓ | | |
| `Players.GiveEgg` | Dai uova | ✓ | | |
| `Players.DeletePal` | Eliminare Pal | ✓ | | |
| `Players.Undo` | Annullare ciò che gli admin hanno dato ed eliminato | ✓ | | |
| `Players.GiveExp` | Dai esperienza | ✓ | | |
| `Players.SetMoney` | Modificare il denaro | ✓ | | |
| `Players.SetRelic` | Modificare le Statue di Lifmunk | ✓ | | |
| `Players.ChangeStatusPoints` | Modificare i punti statistica | ✓ | | |
| `Players.ChangeTechnologyPoints` | Modifica punti tecnologia | ✓ | | |
| `Players.ChangeAncientPoints` | Modifica punti tecnologia antica | ✓ | | |
| `Players.LearnTechnology` | Dai tecnologie | ✓ | | |
| `Players.ForgetTechnology` | Togliere tecnologie | ✓ | | |

### Log in diretta {#p-log}

| Permesso | Cosa consente | Admin | Moderatore | Osservatore |
| --- | --- | :-: | :-: | :-: |
| `Log.Players` | Vedere chi entra, esce e bara | ✓ | ✓ | ✓ |

### Basi {#p-bases}

| Permesso | Cosa consente | Admin | Moderatore | Osservatore |
| --- | --- | :-: | :-: | :-: |
| `Bases.View` | Vedere basi ed edifici | ✓ | ✓ | ✓ |
| `Bases.DestroyBase` | Distruggere intere basi | ✓ | | |
| `Bases.DestroyInactive` | Distruggere basi che nessuno usa più | ✓ | | |
| `Bases.DestroyBuilding` | Distruggere singoli edifici | ✓ | | |
| `Bases.ViewStored` | Vedere le basi salvate | ✓ | | |
| `Bases.Store` | Salvare le basi | ✓ | | |
| `Bases.PutBack` | Ripristinare le basi salvate | ✓ | | |
| `Bases.PlaceCopy` | Costruire copie delle basi salvate | ✓ | | |
| `Bases.DeleteStored` | Eliminare le basi salvate | ✓ | | |

### Mappa {#p-map}

| Permesso | Cosa consente | Admin | Moderatore | Osservatore |
| --- | --- | :-: | :-: | :-: |
| `Map.View` | Vedere la mappa | ✓ | ✓ | ✓ |
| `Map.TeleportToBase` | Teletrasportarsi alle basi | ✓ | ✓ | |
| `Map.TeleportToPoint` | Teletrasportarsi ovunque sulla mappa | ✓ | ✓ | |
| `Map.GoBack` | Tornare indietro dopo un teletrasporto | ✓ | ✓ | |

### Cronologia {#p-history}

| Permesso | Cosa consente | Admin | Moderatore | Osservatore |
| --- | --- | :-: | :-: | :-: |
| `History.View` | Leggere la cronologia e la chat | ✓ | ✓ | |

### Statistiche {#p-statistics}

| Permesso | Cosa consente | Admin | Moderatore | Osservatore |
| --- | --- | :-: | :-: | :-: |
| `Statistics.View` | Vedere le statistiche | ✓ | ✓ | ✓ |

### Creativa {#p-creative}

| Permesso | Cosa consente | Admin | Moderatore | Osservatore |
| --- | --- | :-: | :-: | :-: |
| `Creative.SpawnPal` | Generare Pal | ✓ | | |
| `Creative.SpawnNpc` | Generare NPC | ✓ | | |
| `Creative.Summon` | Eseguire evocazioni | ✓ | | |
| `Creative.GiveKit` | Dai kit | ✓ | | |
| `Creative.SaveKit` | Creare e modificare kit | ✓ | | |
| `Creative.DeleteKit` | Eliminare kit | ✓ | | |
| `Creative.ResetOilrig` | Ripristinare le piattaforme petrolifere e ciò che viene distrutto su di esse | ✓ | | |
| `Creative.RestoreLaunchers` | Ripristinare i lanciamissili distrutti nel mondo aperto | ✓ | | |

### Gilde {#p-guilds}

| Permesso | Cosa consente | Admin | Moderatore | Osservatore |
| --- | --- | :-: | :-: | :-: |
| `Guilds.View` | Vedere le gilde | ✓ | ✓ | ✓ |
| `Guilds.Create` | Creare gilde | ✓ | | |
| `Guilds.Rename` | Rinominare le gilde | ✓ | | |
| `Guilds.SetRank` | Modificare i ranghi di gilda | ✓ | | |
| `Guilds.Join` | Mettere giocatori nelle gilde | ✓ | | |
| `Guilds.Leave` | Togliere giocatori dalle gilde | ✓ | | |
| `Guilds.ViewStorage` | Vedere i forzieri della gilda e i contenitori | ✓ | | |
| `Guilds.AddItem` | Metterci oggetti | ✓ | | |
| `Guilds.DeleteItem` | Eliminare oggetti da loro | ✓ | | |

### Messaggi {#p-messages}

| Permesso | Cosa consente | Admin | Moderatore | Osservatore |
| --- | --- | :-: | :-: | :-: |
| `Messages.SendToPlayer` | Scrivere a un giocatore | ✓ | ✓ | |
| `Messages.Broadcast` | Scrivere a tutti | ✓ | ✓ | |
| `Messages.Alert` | Mostrare un avviso a tutti | ✓ | ✓ | |

### Chat dello staff {#p-staffchat}

| Permesso | Cosa consente | Admin | Moderatore | Osservatore |
| --- | --- | :-: | :-: | :-: |
| `StaffChat.Read` | Leggere la chat dello staff | ✓ | ✓ | |
| `StaffChat.Write` | Scrivere nella chat dello staff | ✓ | ✓ | |

### Segnalazioni {#p-reports}

| Permesso | Cosa consente | Admin | Moderatore | Osservatore |
| --- | --- | :-: | :-: | :-: |
| `Reports.View` | Vedere cosa segnalano i giocatori | ✓ | ✓ | |
| `Reports.Handle` | Prendere in carico e chiudere segnalazioni | ✓ | ✓ | |

### Eventi {#p-events}

| Permesso | Cosa consente | Admin | Moderatore | Osservatore |
| --- | --- | :-: | :-: | :-: |
| `Events.View` | Vedere gli eventi, ciò che il server fa da solo | ✓ | | |
| `Events.Manage` | Creare e modificare eventi che fanno ciò che il ruolo consente | ✓ | | |

### Zone {#p-zones}

| Permesso | Cosa consente | Admin | Moderatore | Osservatore |
| --- | --- | :-: | :-: | :-: |
| `Zones.View` | Vedere le zone sulla mappa | ✓ | ✓ | ✓ |
| `Zones.Manage` | Disegnare, modificare ed eliminare le zone | ✓ | | |
| `Zones.Bypass` | Disattivare per sé le regole delle zone con /bypass | ✓ | ✓ | |

### Regole per i giocatori {#p-rules}

| Permesso | Cosa consente | Admin | Moderatore | Osservatore |
| --- | --- | :-: | :-: | :-: |
| `Rules.View` | Vedere le regole su ciò che i giocatori non possono fare | ✓ | ✓ | |
| `Rules.Manage` | Creare, modificare ed eliminare quelle regole | ✓ | | |
| `Rules.Bypass` | Disattivare per sé quelle regole con /bypass | ✓ | ✓ | |

### Server {#p-server}

| Permesso | Cosa consente | Admin | Moderatore | Osservatore |
| --- | --- | :-: | :-: | :-: |
| `Server.View` | Vedere come sta il server | ✓ | ✓ | ✓ |

### Impostazioni del server {#p-settings}

| Permesso | Cosa consente | Admin | Moderatore | Osservatore |
| --- | --- | :-: | :-: | :-: |
| `Settings.View` | Vedere le impostazioni di PalDefender | ✓ | | |
| `Settings.Change` | Modificare le impostazioni di PalDefender | ✓ | | |
| `Settings.ChangeBannedNames` | Modificare i nomi con cui nessuno può entrare | | | |

### Whitelist {#p-whitelist}

| Permesso | Cosa consente | Admin | Moderatore | Osservatore |
| --- | --- | :-: | :-: | :-: |
| `Whitelist.View` | Vedere la whitelist | ✓ | | |
| `Whitelist.Add` | Aggiungere giocatori alla whitelist | ✓ | | |
| `Whitelist.Remove` | Rimuovere giocatori dalla whitelist | ✓ | | |
| `Whitelist.Switch` | Attivare e disattivare la whitelist | | | |

### Admin {#p-admins}

| Permesso | Cosa consente | Admin | Moderatore | Osservatore |
| --- | --- | :-: | :-: | :-: |
| `Admins.View` | Vedere gli admin | ✓ | | |
| `Admins.Invite` | Invitare admin | | | |
| `Admins.CancelInvite` | Annullare inviti | | | |
| `Admins.Revoke` | Togliere l'accesso agli admin | | | |
| `Roles.Manage` | Modificare i ruoli e darli agli account | | | |
| `Audit.View` | Leggere cosa hanno fatto gli admin | ✓ | | |

### Comandi della chat e cheat {#p-commands}

| Permesso | Cosa consente | Admin | Moderatore | Osservatore |
| --- | --- | :-: | :-: | :-: |
| `Commands.UseOthers` | Usare i comandi admin per cui non c'è un altro permesso, come /setadmin | | | |
| `Cheats.GodMode` | Attivare la modalità dio per sé | | | |

### Trucchi che PalDefender consente loro di usare {#p-cheats-bypass}

| Permesso | Cosa consente | Admin | Moderatore | Osservatore |
| --- | --- | :-: | :-: | :-: |
| `Cheats.Bypass.Give` | Trucchi per gli oggetti | | | |
| `Cheats.Bypass.Spawn` | Generare Pal e funzioni per sviluppatori | | | |
| `Cheats.Bypass.Spheres` | Sfere Pal vietate o non possedute | | | |
| `Cheats.Bypass.PalStats` | Statistiche Pal e abilità d'attacco impossibili | | | |
| `Cheats.Bypass.ImportPals` | Importare Pal vietati | | | |
| `Cheats.Bypass.Damage` | Trucchi per i danni | | | |
| `Cheats.Bypass.Ammo` | Trucchi per le munizioni | | | |
| `Cheats.Bypass.Stamina` | Trucchi per la resistenza | | | |
| `Cheats.Bypass.Fly` | Volare senza un Pal | | | |
| `Cheats.Bypass.Distance` | Raccogliere e aprire da lontano | | | |
| `Cheats.Bypass.Craft` | Fabbricare ciò che non è sbloccato | | | |
| `Cheats.Bypass.Technology` | Tecnologie senza punti sufficienti | | | |
| `Cheats.Bypass.Dupe` | Duplicare oggetti | | | |
| `Cheats.Bypass.Containers` | Contenitori e inventari di altri giocatori | | | |
| `Cheats.Bypass.OthersPals` | Sollevare e spostare Pal di altri giocatori | | | |
| `Cheats.Bypass.Dismantle` | Smantellare edifici di altri giocatori | | | |
| `Cheats.Bypass.Rename` | Rinominare altri giocatori | | | |
| `Cheats.Bypass.Surgery` | Chirurgia dei Pal senza il medico | | | |
| `Cheats.Bypass.Rewards` | Ricompense non dovute dal gioco | | | |
| `Cheats.Bypass.Fishing` | Trucchi per la pesca | | | |
| `Cheats.Bypass.FleaMarket` | Trucchi per il mercatino | | | |
