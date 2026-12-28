# Rollen und Berechtigungen

Eine Rolle legt fest, was ein Admin im Fenster und mit Befehlen im Chat darf. Der Server prüft jede einzelne Aktion.

![Die Admins und Rollen eines Servers](../../assets/client/admins.png)

## Die Rollen {#roles}

| Rolle | Für |
| --- | --- |
| `Owner` | Du. Darf alles. Diese Rolle lässt sich nicht ändern, und der Server behält immer einen Besitzer. |
| `Admin` | Leute, denen du vertraust. Fast alles, aber keine Admins einladen, keine Rollen bearbeiten und keine Cheats benutzen. |
| `Moderator` | Helfer. Zuschauen, verwarnen, kicken, bannen, teleportieren und Meldungen bearbeiten, aber nichts geben. |
| `Viewer` | Schaut nur: Spieler, Karte, Gilden und Statistiken. |
| `Game admin` | Wer sich mit dem Admin-Passwort des Spiels anmeldet und keine andere Rolle hat, siehe [unten](#game-admin). |

*Neue Rolle* auf der Seite *Admins* erstellt eine eigene Rolle: ein Name und eine Liste angehakter Aktionen. Eine Änderung wirkt sofort, auch für Admins, die online sind.

![Eine Rolle erstellen](../../assets/client/role-editor.png)

- Niemand kann eine Berechtigung vergeben, die er selbst nicht hat, oder eine Rolle ändern, die mehr darf als er.
- Anfangs darf nur der Besitzer Rollen bearbeiten. Mit `Roles.Manage` darf es auch eine andere Rolle.
- Eine Rolle, die noch jemand hat, lässt sich nicht löschen.

## Jemandem eine Rolle geben {#giving}

Es gibt zwei Wege. Beide findest du auf der Seite *Admins*.

**Mit einem Einmalpasswort** (geht bei allen, die den Client haben): Wähle *Jemanden einladen*, dann die Rolle, und gib das Passwort weiter. Der andere Spieler tritt bei, drückt `Insert` und gibt es ein. Es gilt einmal, und nur so lange, wie du festgelegt hast.

**Für einen Account** (Steam-Spieler, auch ohne den Client): Wähle *Einem Account eine Rolle geben*, dann einen Spieler, oder tippe eine UserId ein. Er hat die Rolle, sobald er beitritt.

!!! warning "Rollen für Accounts brauchen die Accountprüfung"
    PalDefender gibt eine solche Rolle erst, wenn das Spiel den Account bestätigt hat. Das passiert nicht bei Spielern der Xbox-App und nicht auf Servern, die mit `-NoSteam` oder `bUseAuth=False` laufen, denn dort könnte sich jeder als jemand anderes ausgeben. Nimm dort ein Einmalpasswort oder ein eigenes Passwort. Am Spielen hindert das niemanden.

## Ein eigenes Passwort {#passwords}

*Verlangt von jedem mit dieser Rolle ein eigenes Passwort* macht eine Rolle sicherer: Ihre Admins melden sich bei jedem Beitritt an, und bis dahin erlaubt die Rolle nichts.

- Mit dem Client fragt das Fenster danach.
- Ohne den Client: beim ersten Mal `/setlogin <password>`, danach `/login <password>`.
- Nach fünf falschen Passwörtern muss der Spieler neu beitreten.
- Vergessen? Dafür gibt es *Passwort zurücksetzen* auf der Seite *Admins*. Der Server speichert nur einen Argon2id-Hash mit Salt und kann das Passwort niemandem zeigen.

## Admins des Spiels {#game-admin}

Wer sich mit `/AdminPassword` oder `/adminlogin` anmeldet und keine eigene Rolle hat, bekommt die Rolle `Game admin`. Du kannst ändern, was sie erlaubt, sie aber nicht umbenennen oder löschen. Sie gilt nur für Befehle: Das Admin-Passwort öffnet das Fenster nicht.

Wer eine eigene Rolle hat, darf nur, was diese Rolle erlaubt, auch mit dem Admin-Passwort. `useAdminWhitelist` und `adminIPs` legen fest, von welchen Adressen das Passwort gilt.

## Cheats von Admins {#cheats}

Die Cheat-Prüfungen kicken oder bannen einen Admin nie. Der Cheat wird trotzdem verhindert, und die anderen Admins erfahren davon. Soll eine Rolle einen Cheat wirklich benutzen dürfen, hak ihn unter *Cheats, die PalDefender zulässt* an. Dann lässt die Prüfung sie in Ruhe, und niemand erfährt davon.

Niemand kann die Prüfungen für Anfragen ausschalten, die den Server abstürzen lassen oder im Namen eines anderen Spielers kommen.

## Nie erlaubt {#denied}

*Nie erlaubt* im Rolleneditor hat Vorrang vor allem, was die Rolle gewährt. Eine Rolle soll alles unter *Spieler* dürfen, aber nie Gegenstände geben? Dann hak *Spieler* an und verweigere *Gegenstände geben*.

## In der Datei {#file}

Rollen stehen in `PalDefender/AdminClient.json`. `Players.*` meint alles, was mit `Players.` beginnt, und `*` meint alles.

```json
"Roles": {
    "Event team": ["Creative.*", "Events.Manage", "Messages.*"]
},
"DeniedPermissions": {
    "Event team": ["Creative.DeleteKit"]
}
```

`"Enabled": false` in dieser Datei schaltet das Fenster auf diesem Server für alle aus.

## Alle Berechtigungen {#permissions}

Die Häkchen zeigen, was die Rollen auf einem neuen Server haben. Der Besitzer hat alle. Manche schließen eine andere ein: Wer bannen darf, darf auch Banns aufheben, und wer etwas ändern darf, darf es auch sehen.

Die [REST API](../api/index.md#permissions) hat eigene Berechtigungen, die mit `REST.` beginnen.

### Spieler {#p-players}

| Berechtigung | Was sie erlaubt | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Players.View` | Spieler und ihre Profile sehen | ✓ | ✓ | ✓ |
| `Players.ViewIdentity` | IDs und IP-Adressen sehen | ✓ | ✓ | |
| `Players.Kick` | Spieler kicken | ✓ | ✓ | |
| `Players.Ban` | Spieler bannen | ✓ | ✓ | |
| `Players.Unban` | Spieler entbannen | ✓ | ✓ | |
| `Players.ViewBans` | Sehen, wer gebannt ist | ✓ | ✓ | |
| `Players.Warn` | Spieler verwarnen | ✓ | ✓ | |
| `Players.ViewNotes` | Notizen und Verwarnungen über Spieler lesen | ✓ | ✓ | |
| `Players.AddNote` | Notizen über Spieler schreiben | ✓ | ✓ | |
| `Players.DeleteNote` | Notizen löschen und Verwarnungen zurücknehmen | ✓ | | |
| `Players.SaveReason` | Gründe für alle Admins speichern | ✓ | | |
| `Players.DeleteReason` | Gespeicherte Gründe löschen | ✓ | | |
| `Players.ViewGifts` | Geschenke für Offline-Spieler sehen | ✓ | | |
| `Players.CancelGift` | Geschenke für Offline-Spieler zurücknehmen | ✓ | | |
| `Players.TeleportTo` | Zu Spielern teleportieren | ✓ | ✓ | |
| `Players.Watch` | Spielern zuschauen | ✓ | ✓ | |
| `Players.Bring` | Spieler zu sich holen | ✓ | ✓ | |
| `Players.Hurt` | Spieler verletzen | ✓ | | |
| `Players.Kill` | Spieler töten | ✓ | | |
| `Players.GiveItem` | Gegenstände geben | ✓ | | |
| `Players.DeleteItem` | Gegenstände löschen | ✓ | | |
| `Players.GivePal` | Pals geben | ✓ | | |
| `Players.GiveEgg` | Eier geben | ✓ | | |
| `Players.DeletePal` | Pals löschen | ✓ | | |
| `Players.Undo` | Rückgängig machen, was Admins gegeben und gelöscht haben | ✓ | | |
| `Players.GiveExp` | Erfahrung geben | ✓ | | |
| `Players.SetMoney` | Geld ändern | ✓ | | |
| `Players.SetRelic` | Lifmunk-Statuetten ändern | ✓ | | |
| `Players.ChangeStatusPoints` | Statuspunkte ändern | ✓ | | |
| `Players.ChangeTechnologyPoints` | Technologiepunkte ändern | ✓ | | |
| `Players.ChangeAncientPoints` | Antiktechnologiepunkte ändern | ✓ | | |
| `Players.LearnTechnology` | Technologien geben | ✓ | | |
| `Players.ForgetTechnology` | Technologien wegnehmen | ✓ | | |

### Live-Log {#p-log}

| Berechtigung | Was sie erlaubt | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Log.Players` | Sehen, wer beitritt, geht und cheatet | ✓ | ✓ | ✓ |

### Lager {#p-bases}

| Berechtigung | Was sie erlaubt | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Bases.View` | Lager und Gebäude sehen | ✓ | ✓ | ✓ |
| `Bases.DestroyBase` | Ganze Lager zerstören | ✓ | | |
| `Bases.DestroyInactive` | Lager zerstören, die niemand mehr nutzt | ✓ | | |
| `Bases.DestroyBuilding` | Einzelne Gebäude zerstören | ✓ | | |
| `Bases.ViewStored` | Die gesicherten Lager sehen | ✓ | | |
| `Bases.Store` | Lager sichern | ✓ | | |
| `Bases.PutBack` | Gesicherte Lager zurücksetzen | ✓ | | |
| `Bases.PlaceCopy` | Kopien gesicherter Lager errichten | ✓ | | |
| `Bases.DeleteStored` | Gesicherte Lager löschen | ✓ | | |

### Karte {#p-map}

| Berechtigung | Was sie erlaubt | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Map.View` | Die Karte sehen | ✓ | ✓ | ✓ |
| `Map.TeleportToBase` | Zu Lagern teleportieren | ✓ | ✓ | |
| `Map.TeleportToPoint` | Überallhin auf der Karte teleportieren | ✓ | ✓ | |
| `Map.GoBack` | Nach einem Teleport zurückkehren | ✓ | ✓ | |

### Verlauf {#p-history}

| Berechtigung | Was sie erlaubt | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `History.View` | Verlauf und Chat lesen | ✓ | ✓ | |

### Statistiken {#p-statistics}

| Berechtigung | Was sie erlaubt | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Statistics.View` | Statistiken sehen | ✓ | ✓ | ✓ |

### Kreativ {#p-creative}

| Berechtigung | Was sie erlaubt | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Creative.SpawnPal` | Pals spawnen | ✓ | | |
| `Creative.SpawnNpc` | NPCs spawnen | ✓ | | |
| `Creative.Summon` | Beschwörungen ausführen | ✓ | | |
| `Creative.GiveKit` | Kits geben | ✓ | | |
| `Creative.SaveKit` | Kits erstellen und ändern | ✓ | | |
| `Creative.DeleteKit` | Kits löschen | ✓ | | |
| `Creative.ResetOilrig` | Bohrinseln und das dort Zerstörte zurücksetzen | ✓ | | |
| `Creative.RestoreLaunchers` | Zerstörte Raketenwerfer in der offenen Welt wieder aufstellen | ✓ | | |

### Gilden {#p-guilds}

| Berechtigung | Was sie erlaubt | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Guilds.View` | Gilden sehen | ✓ | ✓ | ✓ |
| `Guilds.Create` | Gilden gründen | ✓ | | |
| `Guilds.Rename` | Gilden umbenennen | ✓ | | |
| `Guilds.SetRank` | Gildenränge ändern | ✓ | | |
| `Guilds.Join` | Spieler in Gilden aufnehmen | ✓ | | |
| `Guilds.Leave` | Spieler aus Gilden entfernen | ✓ | | |
| `Guilds.ViewStorage` | Gildentruhen und Behälter sehen | ✓ | | |
| `Guilds.AddItem` | Gegenstände hineinlegen | ✓ | | |
| `Guilds.DeleteItem` | Gegenstände von ihnen löschen | ✓ | | |

### Nachrichten {#p-messages}

| Berechtigung | Was sie erlaubt | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Messages.SendToPlayer` | Einem Spieler schreiben | ✓ | ✓ | |
| `Messages.Broadcast` | Allen schreiben | ✓ | ✓ | |
| `Messages.Alert` | Allen eine Warnung anzeigen | ✓ | ✓ | |

### Team-Chat {#p-staffchat}

| Berechtigung | Was sie erlaubt | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `StaffChat.Read` | Team-Chat lesen | ✓ | ✓ | |
| `StaffChat.Write` | In den Team-Chat schreiben | ✓ | ✓ | |

### Meldungen {#p-reports}

| Berechtigung | Was sie erlaubt | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Reports.View` | Meldungen der Spieler sehen | ✓ | ✓ | |
| `Reports.Handle` | Meldungen übernehmen und schließen | ✓ | ✓ | |

### Events {#p-events}

| Berechtigung | Was sie erlaubt | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Events.View` | Die Events sehen, also was der Server von selbst tut | ✓ | | |
| `Events.Manage` | Events erstellen und ändern, die tun, was die Rolle darf | ✓ | | |

### Zonen {#p-zones}

| Berechtigung | Was sie erlaubt | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Zones.View` | Die Zonen auf der Karte sehen | ✓ | ✓ | ✓ |
| `Zones.Manage` | Zonen zeichnen, ändern und löschen | ✓ | | |
| `Zones.Bypass` | Die Regeln von Zonen mit /bypass für sich ausschalten | ✓ | ✓ | |

### Spielerregeln {#p-rules}

| Berechtigung | Was sie erlaubt | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Rules.View` | Die Regeln sehen, was Spieler nicht dürfen | ✓ | ✓ | |
| `Rules.Manage` | Diese Regeln erstellen, ändern und löschen | ✓ | | |
| `Rules.Bypass` | Diese Regeln mit /bypass für sich ausschalten | ✓ | ✓ | |

### Server {#p-server}

| Berechtigung | Was sie erlaubt | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Server.View` | Sehen, wie es dem Server geht | ✓ | ✓ | ✓ |

### Servereinstellungen {#p-settings}

| Berechtigung | Was sie erlaubt | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Settings.View` | PalDefenders Einstellungen sehen | ✓ | | |
| `Settings.Change` | PalDefenders Einstellungen ändern | ✓ | | |
| `Settings.ChangeBannedNames` | Die Namen ändern, mit denen niemand beitreten darf | | | |

### Whitelist {#p-whitelist}

| Berechtigung | Was sie erlaubt | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Whitelist.View` | Die Whitelist sehen | ✓ | | |
| `Whitelist.Add` | Spieler auf die Whitelist setzen | ✓ | | |
| `Whitelist.Remove` | Spieler von der Whitelist nehmen | ✓ | | |
| `Whitelist.Switch` | Die Whitelist ein- und ausschalten | | | |

### Admins {#p-admins}

| Berechtigung | Was sie erlaubt | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Admins.View` | Die Admins sehen | ✓ | | |
| `Admins.Invite` | Admins einladen | | | |
| `Admins.CancelInvite` | Einladungen zurückziehen | | | |
| `Admins.Revoke` | Admins den Zugang entziehen | | | |
| `Roles.Manage` | Rollen bearbeiten und an Accounts vergeben | | | |
| `Audit.View` | Lesen, was Admins getan haben | ✓ | | |

### Chatbefehle und Cheats {#p-commands}

| Berechtigung | Was sie erlaubt | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Commands.UseOthers` | Die Admin-Befehle benutzen, für die es keine andere Berechtigung gibt, wie /setadmin | | | |
| `Cheats.GodMode` | Den Gottmodus für sich selbst einschalten | | | |

### Cheats, die PalDefender zulässt {#p-cheats-bypass}

| Berechtigung | Was sie erlaubt | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Cheats.Bypass.Give` | Gegenstands-Cheats | | | |
| `Cheats.Bypass.Spawn` | Pals spawnen und Entwicklerfunktionen | | | |
| `Cheats.Bypass.Spheres` | Verbotene und fehlende Pal-Sphären | | | |
| `Cheats.Bypass.PalStats` | Unmögliche Pal-Werte und Angriffsfähigkeiten | | | |
| `Cheats.Bypass.ImportPals` | Verbotene Pals importieren | | | |
| `Cheats.Bypass.Damage` | Schadens-Cheats | | | |
| `Cheats.Bypass.Ammo` | Munitions-Cheats | | | |
| `Cheats.Bypass.Stamina` | Ausdauer-Cheats | | | |
| `Cheats.Bypass.Fly` | Ohne Pal fliegen | | | |
| `Cheats.Bypass.Distance` | Aus großer Entfernung aufheben und öffnen | | | |
| `Cheats.Bypass.Craft` | Nicht Freigeschaltetes herstellen | | | |
| `Cheats.Bypass.Technology` | Technologien, für die nicht genug Punkte vorhanden sind | | | |
| `Cheats.Bypass.Dupe` | Gegenstände vervielfältigen | | | |
| `Cheats.Bypass.Containers` | Behälter und Inventare anderer Spieler | | | |
| `Cheats.Bypass.OthersPals` | Pals anderer Spieler hochheben und verschieben | | | |
| `Cheats.Bypass.Dismantle` | Gebäude anderer Spieler abbauen | | | |
| `Cheats.Bypass.Rename` | Andere Spieler umbenennen | | | |
| `Cheats.Bypass.Surgery` | Pal-Operationen ohne den Arzt | | | |
| `Cheats.Bypass.Rewards` | Belohnungen, die das Spiel nicht schuldet | | | |
| `Cheats.Bypass.Fishing` | Angel-Cheats | | | |
| `Cheats.Bypass.FleaMarket` | Flohmarkt-Cheats | | | |
