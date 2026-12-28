# Zone e regole per i giocatori

Una **zona** è una parte della mappa con regole proprie. Una **regola per i giocatori** vieta loro certe cose, ovunque o in alcune zone. Il modo più facile per creare entrambe è la finestra. I file sono per chi preferisce modificare a mano.

## Zone {#zones}

![Una zona e le sue regole](../../assets/client/zones.png)

| Regola | Cosa fa |
| --- | --- |
| *Nessuno può costruire* | Ciò che è già costruito lì resta. |
| *Proteggi gli edifici degli altri* | I giocatori non possono danneggiare gli edifici delle altre gilde. |
| PvP | Come nel resto del server, vietato qui, o consentito solo qui. Conta solo su un server con il PvP attivo. |
| Chi può entrare | Nessuno, o solo i giocatori di certi livelli. Gli altri vengono avvertiti, poi perdono salute o vengono teletrasportati fuori. |
| Messaggi | Cosa leggono i giocatori quando entrano ed escono. |

Come disegnarne una è spiegato nella pagina sulla [mappa](../client/map.md#zones). Un server ha 100 zone al massimo. I giocatori nei dungeon e nei combattimenti dell'arena sono esclusi.

Alcune idee:

- **Un punto di partenza sicuro**: nessuno può costruire, PvP vietato.
- **Un'arena**: PvP solo qui.
- **Un posto per principianti**: solo fino al livello 20.
- **Un'area chiusa per eventi**: chiusa finché non disattivi la zona.

??? note "Il file Zones.json"
    PalDefender lo rilegge entro pochi secondi dopo una modifica. Le coordinate sono quelle della mappa del gioco. Un'area con angoli ha `"Corners": [[x, y], [x, y], [x, y]]` invece di `Center` e `Radius`.

    ```json
    {
      "Zones": [
        {
          "Zone": 1,
          "Name": "Spawn",
          "Enabled": true,
          "Color": 0,
          "Center": [120, -340],
          "Radius": 60,
          "Rules": {
            "NoBuilding": true,
            "NoRaiding": false,
            "Pvp": "Forbidden",
            "Closed": false,
            "MinLevel": 0,
            "MaxLevel": 20,
            "Penalty": "Damage",
            "Percent": 5,
            "EverySeconds": 2,
            "GraceSeconds": 5,
            "EnterText": "Welcome!",
            "LeaveText": ""
          }
        }
      ]
    }
    ```

    - `Pvp` è `AsServer`, `Forbidden` o `OnlyHere`.
    - `Penalty` è `Damage` (toglie `Percent` della salute ogni `EverySeconds`), `SendOut` (teletrasporta fuori) o `Warn`. Inizia dopo `GraceSeconds`.

## Regole per i giocatori {#player-rules}

![Una regola sulle armi](../../assets/client/player-rules.png)

Una regola vieta una di queste cose:

| Cosa | Buono a sapersi |
| --- | --- |
| Costruzione | Ciò che i giocatori hanno costruito prima resta. |
| Imparare tecnologie | Se vuoi, i giocatori perdono anche ciò che hanno imparato prima. Non lo riottengono quando la regola viene tolta. |
| Combattere con le armi | L'arma può ancora sparare, ma non fa danni. |
| Macellare i Pal | |
| Cambiare il proprio nome | |
| Rinominare i Pal | |

Per le prime tre scegli le cose da un elenco, o vieti tutto. Una regola può valere solo in alcune zone, tranne che per tecnologie e nomi. Può anche escludere dei ruoli: crea un ruolo senza alcun permesso, solo per consentire ad alcuni giocatori più che ad altri.

??? note "Il file PlayerRules.json"
    ```json
    {
      "Rules": [
        {
          "Rule": 1,
          "Name": "No rockets at the market",
          "Enabled": true,
          "Forbids": "Attack",
          "Everything": false,
          "Things": ["Launcher*", "SkyGrenadeLauncher*"],
          "Zones": [1],
          "ExceptRoles": ["Sheriff"]
        }
      ]
    }
    ```

    - `Forbids` è `Build`, `Learn`, `Attack`, `Butcher`, `Rename` o `RenamePals`.
    - `Things` sono id, e `*` sta per lettere qualsiasi. Un'arma ha un id per ciascuna delle sue qualità.
    - `Zones` sono i numeri delle zone. Vuoto significa ovunque.
    - `"AlsoLearned": true` toglie anche le tecnologie che i giocatori hanno imparato prima. Una regola del genere deve indicare le sue tecnologie.

## Regole e admin {#bypass}

Le regole valgono anche per gli admin. Con `Zones.Bypass` o `Rules.Bypass`, un admin le disattiva per sé con `/bypass` nella chat, e le riattiva allo stesso modo. Tornano attive ogni volta che entra.
