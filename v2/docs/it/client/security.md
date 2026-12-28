# Quanto è sicuro?

La finestra è solo una vista. Tutto ciò che fa è una richiesta, e il server risponde solo a ciò che il tuo ruolo consente.

- **Il server controlla ogni richiesta.** Un client modificato non ottiene nulla di più di uno onesto.
- **Gli id restano sul server.** Senza `Players.ViewIdentity`, PalDefender omette UserId, PlayerUId e indirizzi IP. Non arrivano mai al client.
- **Ti riconosce da una chiave, non da un nome.** Il client crea una coppia di chiavi al primo avvio. Il server conosce solo quella pubblica.
- **La chiave è legata a te.** Si trova in `%LOCALAPPDATA%\PalDefenderClient`, cifrata da Windows per il tuo account. Una copia su un altro PC è inutile. Il server controlla anche che appartenga al tuo account Steam o Xbox.
- **Anche il server è riconosciuto.** Se la sua chiave cambia, la finestra ti avvisa.
- **Il collegamento è cifrato**: X25519, XChaCha20-Poly1305 ed Ed25519. Le password monouso non vengono mai inviate: il client dimostra soltanto di conoscerle.
- **Tutto viene registrato.** Ciò che fanno gli admin è nella cronologia, dove altri admin possono leggerlo.

## Cosa puoi fare {#you}

- Dai a ciascuno solo il ruolo che gli serve. [Ruoli](../server/roles.md)
- Non pubblicare mai una password monouso in un canale pubblico.
- Togli il ruolo nella pagina *Admin* appena qualcuno lascia il tuo staff.
- Non condividere mai `AdminClient.json` del server o `Identity.key` del tuo PC.

## Un PC nuovo? {#new-pc}

La chiave non si può spostare. Chiedi un nuovo invito a un admin. Se sei l'unico proprietario, elimina la tua voce sotto `Admins` in `AdminClient.json` mentre il server è spento: al prossimo avvio il server non ha un proprietario e mostra una nuova password monouso.
