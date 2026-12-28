# Wie sicher ist das?

Das Fenster ist nur eine Ansicht. Alles, was es tut, ist eine Anfrage, und der Server beantwortet nur, was deine Rolle erlaubt.

- **Der Server prüft jede Anfrage.** Ein veränderter Client bekommt nicht mehr als ein ehrlicher.
- **IDs bleiben auf dem Server.** Ohne `Players.ViewIdentity` lässt PalDefender UserIds, PlayerUIds und IP-Adressen weg. Sie erreichen den Client nie.
- **Du wirst an einem Schlüssel erkannt, nicht an einem Namen.** Der Client erzeugt beim ersten Start ein Schlüsselpaar. Der Server kennt nur den öffentlichen Schlüssel.
- **Der Schlüssel ist an dich gebunden.** Er liegt in `%LOCALAPPDATA%\PalDefenderClient`, von Windows für dein Benutzerkonto verschlüsselt. Eine Kopie auf einem anderen PC ist nutzlos. Der Server prüft außerdem, ob er zu deinem Steam- oder Xbox-Account gehört.
- **Auch der Server wird erkannt.** Ändert sich sein Schlüssel, warnt dich das Fenster.
- **Die Verbindung ist verschlüsselt**: X25519, XChaCha20-Poly1305 und Ed25519. Einmalpasswörter werden nie gesendet, der Client beweist nur, dass er sie kennt.
- **Alles wird aufgeschrieben.** Was Admins tun, steht im Verlauf, wo andere Admins es nachlesen können.

## Was du tun kannst {#you}

- Gib allen nur die Rolle, die sie brauchen. [Rollen](../server/roles.md)
- Poste ein Einmalpasswort nie in einem öffentlichen Kanal.
- Entzieh auf der Seite *Admins* eine Rolle, sobald jemand dein Team verlässt.
- Gib `AdminClient.json` des Servers und `Identity.key` deines PCs nie weiter.

## Neuer PC? {#new-pc}

Der Schlüssel lässt sich nicht umziehen. Bitte einen Admin um eine neue Einladung. Bist du der einzige Besitzer, dann lösche deinen Eintrag unter `Admins` in `AdminClient.json`, während der Server aus ist: Beim nächsten Start hat der Server keinen Besitzer und zeigt ein neues Einmalpasswort.
