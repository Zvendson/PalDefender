# Role i uprawnienia

Rola mówi, co wolno adminowi w oknie i w komendach na czacie. Serwer sprawdza każde pojedyncze działanie.

![Admini i role serwera](../../assets/client/admins.png)

## Role {#roles}

| Rola | Dla |
| --- | --- |
| `Owner` | Ty. Może wszystko. Tej roli nie można zmienić, a serwer zawsze zachowuje jednego właściciela. |
| `Admin` | Osoby, którym ufasz. Prawie wszystko, ale bez zapraszania adminów, edycji ról i używania oszustw. |
| `Moderator` | Pomocnicy. Obserwują, ostrzegają, wyrzucają, banują, teleportują i odpowiadają na zgłoszenia, ale niczego nie dają. |
| `Viewer` | Tylko ogląda: graczy, mapę, gildie i statystyki. |
| `Game admin` | Każdy, kto loguje się hasłem admina z gry i nie ma innej roli, zobacz [niżej](#game-admin). |

*Nowa rola* na stronie *Admini* tworzy twoją własną rolę: nazwę i listę zaznaczonych działań. Zmiana działa od razu, także u adminów, którzy są online.

![Tworzenie roli](../../assets/client/role-editor.png)

- Nikt nie może nadać uprawnienia, którego sam nie ma, ani zmienić roli, której wolno więcej niż jemu.
- Na początku role może edytować tylko właściciel. `Roles.Manage` pozwala na to także innej roli.
- Roli, którą ktoś ma, nie można usunąć.

## Nadawanie komuś roli {#giving}

Są dwa sposoby. Oba znajdziesz na stronie *Admini*.

**Hasłem jednorazowym** (działa dla każdego, kto ma klienta): *Zaproś kogoś*, wybierz rolę i przekaż hasło. Drugi gracz dołącza, naciska `Insert` i je wpisuje. Hasło działa raz i tylko przez wybrany przez ciebie czas.

**Kontu** (gracze Steam, także bez klienta): *Nadaj kontu rolę* i wybierz gracza albo wpisz UserId. Będzie mieć rolę od razu po dołączeniu.

!!! warning "Role dla kont wymagają weryfikacji konta"
    PalDefender nadaje taką rolę dopiero wtedy, gdy gra potwierdzi konto. Nie dzieje się tak u graczy z aplikacji Xbox ani na serwerach uruchomionych z `-NoSteam` lub `bUseAuth=False`, gdzie każdy może podać się za kogoś innego. Użyj tam hasła jednorazowego albo własnego hasła. Nikomu nie uniemożliwia to gry.

## Własne hasło {#passwords}

*Wymaga własnego hasła od każdego, kto ją ma* zwiększa bezpieczeństwo roli: jej admini logują się przy każdym dołączeniu, a do tego czasu rola na nic nie pozwala.

- Z klientem prosi o nie okno.
- Bez klienta: `/setlogin <password>` za pierwszym razem, potem `/login <password>`.
- Po pięciu błędnych hasłach gracz musi dołączyć ponownie.
- Hasło zapomniane? *Resetuj hasło* na stronie *Admini*. Serwer przechowuje tylko solony hash Argon2id i nikomu nie może go pokazać.

## Admini gry {#game-admin}

Kto loguje się przez `/AdminPassword` lub `/adminlogin` i nie ma własnej roli, dostaje rolę `Game admin`. Możesz zmienić to, na co pozwala, ale nie możesz zmienić jej nazwy ani jej usunąć. Dotyczy tylko komend: hasło admina nie otwiera okna.

Kto ma własną rolę, dostaje tylko to, na co ona pozwala, także z hasłem admina. `useAdminWhitelist` i `adminIPs` mówią, z jakich adresów działa hasło.

## Oszustwa adminów {#cheats}

Wykrywanie cheatów nigdy nie wyrzuca ani nie banuje admina. Oszustwo nadal jest zatrzymywane, a pozostali admini dostają informację. Aby rola naprawdę mogła użyć oszustwa, zaznacz je w sekcji *Oszustwa, na które PalDefender im pozwala*. Wtedy kontrola zostawia ich w spokoju i nikt nie dostaje informacji.

Nikt nie może wyłączyć kontroli żądań, które powodują awarię serwera lub przychodzą w imieniu innego gracza.

## Zawsze zabronione {#denied}

*Zawsze zabronione* w edytorze ról ma pierwszeństwo przed wszystkim, co rola przyznaje. Rola, która ma całą grupę *Gracze*, ale nigdy nie może dawać przedmiotów: zaznacz *Gracze* i zabroń *Daj przedmioty*.

## W pliku {#file}

Role są w `PalDefender/AdminClient.json`. `Players.*` oznacza wszystko, co zaczyna się od `Players.`, a `*` oznacza wszystko.

```json
"Roles": {
    "Event team": ["Creative.*", "Events.Manage", "Messages.*"]
},
"DeniedPermissions": {
    "Event team": ["Creative.DeleteKit"]
}
```

`"Enabled": false` w tym pliku wyłącza okno dla wszystkich na tym serwerze.

## Wszystkie uprawnienia {#permissions}

Znaczniki pokazują, co role mają na nowym serwerze. Właściciel ma wszystkie. Niektóre obejmują inne: kto może banować, może też zdejmować bany, a kto może coś zmieniać, może to też oglądać.

[REST API](../api/index.md#permissions) ma własne uprawnienia, które zaczynają się od `REST.`

### Gracze {#p-players}

| Uprawnienie | Na co pozwala | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Players.View` | Podgląd graczy i ich profili | ✓ | ✓ | ✓ |
| `Players.ViewIdentity` | Podgląd ID i adresów IP | ✓ | ✓ | |
| `Players.Kick` | Wyrzucanie graczy | ✓ | ✓ | |
| `Players.Ban` | Banowanie graczy | ✓ | ✓ | |
| `Players.Unban` | Odbanowywanie graczy | ✓ | ✓ | |
| `Players.ViewBans` | Podgląd zbanowanych graczy | ✓ | ✓ | |
| `Players.Warn` | Ostrzeganie graczy | ✓ | ✓ | |
| `Players.ViewNotes` | Czytanie notatek i ostrzeżeń o graczach | ✓ | ✓ | |
| `Players.AddNote` | Pisanie notatek o graczach | ✓ | ✓ | |
| `Players.DeleteNote` | Usuwanie notatek i cofanie ostrzeżeń | ✓ | | |
| `Players.SaveReason` | Zapisywanie powodów dla wszystkich adminów | ✓ | | |
| `Players.DeleteReason` | Usuwanie zapisanych powodów | ✓ | | |
| `Players.ViewGifts` | Podgląd prezentów dla graczy offline | ✓ | | |
| `Players.CancelGift` | Cofanie prezentów dla graczy offline | ✓ | | |
| `Players.TeleportTo` | Teleportacja do graczy | ✓ | ✓ | |
| `Players.Watch` | Obserwowanie graczy | ✓ | ✓ | |
| `Players.Bring` | Przenoszenie graczy do siebie | ✓ | ✓ | |
| `Players.Hurt` | Ranienie graczy | ✓ | | |
| `Players.Kill` | Zabijanie graczy | ✓ | | |
| `Players.GiveItem` | Daj przedmioty | ✓ | | |
| `Players.DeleteItem` | Usuwanie przedmiotów | ✓ | | |
| `Players.GivePal` | Daj Pale | ✓ | | |
| `Players.GiveEgg` | Daj jaja | ✓ | | |
| `Players.DeletePal` | Usuwanie Pali | ✓ | | |
| `Players.Undo` | Cofanie tego, co admini dali i usunęli | ✓ | | |
| `Players.GiveExp` | Daj doświadczenie | ✓ | | |
| `Players.SetMoney` | Zmiana pieniędzy | ✓ | | |
| `Players.SetRelic` | Zmiana posążków Lifmunka | ✓ | | |
| `Players.ChangeStatusPoints` | Zmiana punktów statusu | ✓ | | |
| `Players.ChangeTechnologyPoints` | Zmień Punkty Technologii | ✓ | | |
| `Players.ChangeAncientPoints` | Zmień Punkty Starożytnej Technologii | ✓ | | |
| `Players.LearnTechnology` | Daj technologie | ✓ | | |
| `Players.ForgetTechnology` | Odbieranie technologii | ✓ | | |

### Dziennik na żywo {#p-log}

| Uprawnienie | Na co pozwala | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Log.Players` | Podgląd, kto dołącza, wychodzi i oszukuje | ✓ | ✓ | ✓ |

### Bazy {#p-bases}

| Uprawnienie | Na co pozwala | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Bases.View` | Podgląd baz i budowli | ✓ | ✓ | ✓ |
| `Bases.DestroyBase` | Niszczenie całych baz | ✓ | | |
| `Bases.DestroyInactive` | Niszczenie baz, których nikt już nie używa | ✓ | | |
| `Bases.DestroyBuilding` | Niszczenie pojedynczych budowli | ✓ | | |
| `Bases.ViewStored` | Podgląd zachowanych baz | ✓ | | |
| `Bases.Store` | Zachowywanie baz | ✓ | | |
| `Bases.PutBack` | Przywracanie zachowanych baz | ✓ | | |
| `Bases.PlaceCopy` | Stawianie kopii zachowanych baz | ✓ | | |
| `Bases.DeleteStored` | Usuwanie zachowanych baz | ✓ | | |

### Mapa {#p-map}

| Uprawnienie | Na co pozwala | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Map.View` | Podgląd mapy | ✓ | ✓ | ✓ |
| `Map.TeleportToBase` | Teleportacja do baz | ✓ | ✓ | |
| `Map.TeleportToPoint` | Teleportacja w dowolne miejsce mapy | ✓ | ✓ | |
| `Map.GoBack` | Powrót po teleportacji | ✓ | ✓ | |

### Historia {#p-history}

| Uprawnienie | Na co pozwala | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `History.View` | Czytanie historii i czatu | ✓ | ✓ | |

### Statystyki {#p-statistics}

| Uprawnienie | Na co pozwala | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Statistics.View` | Podgląd statystyk | ✓ | ✓ | ✓ |

### Kreatywne {#p-creative}

| Uprawnienie | Na co pozwala | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Creative.SpawnPal` | Przywoływanie Pali | ✓ | | |
| `Creative.SpawnNpc` | Przywoływanie NPC | ✓ | | |
| `Creative.Summon` | Uruchamianie przywołań | ✓ | | |
| `Creative.GiveKit` | Daj zestawy | ✓ | | |
| `Creative.SaveKit` | Tworzenie i zmiana zestawów | ✓ | | |
| `Creative.DeleteKit` | Usuwanie zestawów | ✓ | | |
| `Creative.ResetOilrig` | Resetowanie platform wiertniczych i tego, co na nich zniszczono | ✓ | | |
| `Creative.RestoreLaunchers` | Ponowne stawianie zniszczonych wyrzutni rakiet w otwartym świecie | ✓ | | |

### Gildie {#p-guilds}

| Uprawnienie | Na co pozwala | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Guilds.View` | Podgląd gildii | ✓ | ✓ | ✓ |
| `Guilds.Create` | Tworzenie gildii | ✓ | | |
| `Guilds.Rename` | Zmiana nazw gildii | ✓ | | |
| `Guilds.SetRank` | Zmiana rang w gildiach | ✓ | | |
| `Guilds.Join` | Dodawanie graczy do gildii | ✓ | | |
| `Guilds.Leave` | Usuwanie graczy z gildii | ✓ | | |
| `Guilds.ViewStorage` | Podgląd skrzyń gildii i pojemników | ✓ | | |
| `Guilds.AddItem` | Wkładanie do nich przedmiotów | ✓ | | |
| `Guilds.DeleteItem` | Usuwanie z nich przedmiotów | ✓ | | |

### Wiadomości {#p-messages}

| Uprawnienie | Na co pozwala | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Messages.SendToPlayer` | Pisanie do gracza | ✓ | ✓ | |
| `Messages.Broadcast` | Pisanie do wszystkich | ✓ | ✓ | |
| `Messages.Alert` | Pokazywanie alertu wszystkim | ✓ | ✓ | |

### Czat ekipy {#p-staffchat}

| Uprawnienie | Na co pozwala | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `StaffChat.Read` | Czytanie czatu ekipy | ✓ | ✓ | |
| `StaffChat.Write` | Napisz na czacie ekipy | ✓ | ✓ | |

### Zgłoszenia {#p-reports}

| Uprawnienie | Na co pozwala | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Reports.View` | Podgląd zgłoszeń graczy | ✓ | ✓ | |
| `Reports.Handle` | Przejmowanie i zamykanie zgłoszeń | ✓ | ✓ | |

### Wydarzenia {#p-events}

| Uprawnienie | Na co pozwala | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Events.View` | Podgląd wydarzeń, czyli tego, co serwer robi sam | ✓ | | |
| `Events.Manage` | Tworzenie i zmiana wydarzeń wykonujących czynności dozwolone dla roli | ✓ | | |

### Strefy {#p-zones}

| Uprawnienie | Na co pozwala | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Zones.View` | Podgląd stref na mapie | ✓ | ✓ | ✓ |
| `Zones.Manage` | Rysowanie, zmienianie i usuwanie stref | ✓ | | |
| `Zones.Bypass` | Wyłączać dla siebie zasady stref przez /bypass | ✓ | ✓ | |

### Zasady dla graczy {#p-rules}

| Uprawnienie | Na co pozwala | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Rules.View` | Podgląd zasad określających, czego graczom nie wolno | ✓ | ✓ | |
| `Rules.Manage` | Tworzenie, zmiana i usuwanie tych zasad | ✓ | | |
| `Rules.Bypass` | Wyłączać dla siebie te zasady przez /bypass | ✓ | ✓ | |

### Serwer {#p-server}

| Uprawnienie | Na co pozwala | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Server.View` | Podgląd stanu serwera | ✓ | ✓ | ✓ |

### Ustawienia serwera {#p-settings}

| Uprawnienie | Na co pozwala | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Settings.View` | Podgląd ustawień PalDefender | ✓ | | |
| `Settings.Change` | Zmiana ustawień PalDefender | ✓ | | |
| `Settings.ChangeBannedNames` | Zmienianie nazw, z którymi nikt nie może dołączyć | | | |

### Biała lista {#p-whitelist}

| Uprawnienie | Na co pozwala | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Whitelist.View` | Podgląd białej listy | ✓ | | |
| `Whitelist.Add` | Dodawanie graczy do białej listy | ✓ | | |
| `Whitelist.Remove` | Usuwanie graczy z białej listy | ✓ | | |
| `Whitelist.Switch` | Włączanie i wyłączanie białej listy | | | |

### Admini {#p-admins}

| Uprawnienie | Na co pozwala | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Admins.View` | Podgląd adminów | ✓ | | |
| `Admins.Invite` | Zapraszanie adminów | | | |
| `Admins.CancelInvite` | Anulowanie zaproszeń | | | |
| `Admins.Revoke` | Odbieranie dostępu adminom | | | |
| `Roles.Manage` | Edycja ról i nadawanie ich kontom | | | |
| `Audit.View` | Czytanie, co zrobili admini | ✓ | | |

### Komendy czatu i cheaty {#p-commands}

| Uprawnienie | Na co pozwala | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Commands.UseOthers` | Używanie poleceń admina, dla których nie ma innego uprawnienia, np. /setadmin | | | |
| `Cheats.GodMode` | Włączanie sobie trybu boga | | | |

### Oszustwa, na które PalDefender im pozwala {#p-cheats-bypass}

| Uprawnienie | Na co pozwala | Admin | Moderator | Viewer |
| --- | --- | :-: | :-: | :-: |
| `Cheats.Bypass.Give` | Oszustwa z przedmiotami | | | |
| `Cheats.Bypass.Spawn` | Przywoływanie Palów i funkcje dla twórców | | | |
| `Cheats.Bypass.Spheres` | Zakazane i brakujące Pal Sfery | | | |
| `Cheats.Bypass.PalStats` | Niemożliwe statystyki Pali i umiejętności ataku | | | |
| `Cheats.Bypass.ImportPals` | Importowanie zakazanych Pali | | | |
| `Cheats.Bypass.Damage` | Oszustwa z obrażeniami | | | |
| `Cheats.Bypass.Ammo` | Oszustwa z amunicją | | | |
| `Cheats.Bypass.Stamina` | Oszustwa z wytrzymałością | | | |
| `Cheats.Bypass.Fly` | Latanie bez Pala | | | |
| `Cheats.Bypass.Distance` | Podnoszenie i otwieranie z daleka | | | |
| `Cheats.Bypass.Craft` | Wytwarzanie tego, co nie jest odblokowane | | | |
| `Cheats.Bypass.Technology` | Technologie bez wystarczającej liczby punktów | | | |
| `Cheats.Bypass.Dupe` | Powielanie przedmiotów | | | |
| `Cheats.Bypass.Containers` | Pojemniki i ekwipunki innych graczy | | | |
| `Cheats.Bypass.OthersPals` | Podnoszenie i przenoszenie Pali innych graczy | | | |
| `Cheats.Bypass.Dismantle` | Rozbieranie budowli innych graczy | | | |
| `Cheats.Bypass.Rename` | Zmiana nazw innych graczy | | | |
| `Cheats.Bypass.Surgery` | Operacje Pali bez lekarza | | | |
| `Cheats.Bypass.Rewards` | Nagrody, które się nie należą | | | |
| `Cheats.Bypass.Fishing` | Oszustwa przy łowieniu | | | |
| `Cheats.Bypass.FleaMarket` | Oszustwa na pchlim targu | | | |
