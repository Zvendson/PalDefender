# Ustawienia

Wszystkie ustawienia są w `PalDefender/Config.json`. PalDefender tworzy ten plik przy pierwszym uruchomieniu, a po aktualizacji dodaje nowe ustawienia z wartością domyślną. Nigdy nie zmienia wartości, którą ustawisz.

- **W grze**: *Ustawienia serwera* w oknie. Zmiana działa od razu.
- **W pliku**: zapisz go, a potem wpisz `/reloadcfg` na czacie lub przez RCON. Serwer może dalej działać.

![Ustawienia w oknie](../../assets/client/server-settings.png)

!!! note "Znaki w tabelach"
    :material-key: Na początku może to zmieniać tylko właściciel. :material-restart: Wymaga ponownego uruchomienia serwera.

Jeśli PalDefender nie może odczytać pliku, na przykład dlatego, że brakuje przecinka, informuje o tym w logu, zachowuje poprzednie ustawienia i nie rusza pliku. Popraw go i wpisz `/reloadcfg`. JSON nie zna komentarzy ani przecinka po ostatnim wpisie.

## Kary i ostrzeżenia {#punishments}

| Ustawienie | Domyślnie | Co robi |
| --- | --- | --- |
| `shouldWarnCheaters` | `true` | Informuje graczy na czacie, że przyłapano ich na oszukiwaniu. |
| `shouldWarnCheatersReason` | `false` | Mówi im też, na czym zostali przyłapani. |
| `shouldKickCheaters` | `true` | Wyrzuca graczy przyłapanych na oszukiwaniu. |
| `shouldBanCheaters` | `false` | Banuje graczy przyłapanych na oszukiwaniu. |
| `shouldIPBanCheaters` | `false` | Banuje adres IP graczy przyłapanych na oszukiwaniu. Inni z tym samym adresem też dostają bana. |
| `allowPlayerReports` | `true` | Pozwala graczom zgłaszać innych adminom przez /report na czacie. |
| `warningsUntilKick` | `0` | Od tej liczby ostrzeżeń od adminów każde kolejne powoduje też wyrzucenie gracza. 0 oznacza nigdy. |
| `warningsUntilBan` | `0` | Od tej liczby ostrzeżeń od adminów każde kolejne powoduje też zbanowanie gracza. 0 oznacza nigdy. |
| `warningBanMinutes` | `0` | Jak długo trwa ban za zbyt wiele ostrzeżeń, w minutach. 0 na zawsze. |

## Wykrywanie cheatów {#checks}

| Ustawienie | Domyślnie | Co robi |
| --- | --- | --- |
| `itemSpawnDetectionEnabled` | `true` | Wyłapuje graczy, którzy tworzą przedmioty z niczego. |
| `itemDupeDetectionEnabled` | `true` | Blokuje przenoszenie lub kupowanie ujemnej liczby przedmiotów, co je kopiuje. |
| `inventoryProtectionEnabled` | `true` | Nie pozwala graczom brać ani niszczyć przedmiotów innych graczy. |
| `containerAccessDetectionEnabled` | `true` | Wyłapuje graczy, którzy sięgają do cudzych pojemników. |
| `fleaMarketDetectionEnabled` | `true` | Wyłapuje oszustwa na pchlim targu. |
| `fishingDetectionEnabled` | `true` | Blokuje zdobywanie ryb bez łowienia ich oraz zużywanie cudzej przynęty. |
| `palAccessDetectionEnabled` | `true` | Blokuje zabieranie, przenoszenie, wypuszczanie i sprzedawanie Pali innych graczy. |
| `impersonationDetectionEnabled` | `true` | Blokuje żądania w imieniu innego gracza oraz mianowanie mistrza gildii bez bycia nim. |
| `malformedRequestDetectionEnabled` | `true` | Blokuje żądania z wartościami, które mogą zawiesić serwer. |
| `rewardDetectionEnabled` | `true` | Blokuje odbieranie nagród za emotki, których nie daje żaden NPC, oraz zamawianie ryb bez płacenia. |
| `attackSkillDetectionEnabled` | `true` | Blokuje dawanie Palom umiejętności ataku, których się nie nauczyły, lub większej ich liczby, niż się mieści. |
| `baseCampDupeDetectionEnabled` | `true` | Blokuje budowanie na samym skraju bazy, co kopiuje przedmioty. |
| `flyDetectionEnabled` | `true` | Wyłapuje graczy, którzy latają bez Pala do latania. |
| `interactionDistanceDetectionEnabled` | `true` | Wyłapuje graczy, którzy podnoszą lub używają rzeczy zbyt odległych. |
| `lockedRecipeDetectionEnabled` | `true` | Blokuje wytwarzanie tego, czego gracz jeszcze nie odblokował. |
| `workbenchRecipeDetectionEnabled` | `true` | Blokuje receptury na warsztacie, który ich nie ma. |
| `techPointDetectionEnabled` | `true` | Blokuje odblokowanie technologii bez wystarczającej liczby punktów. |
| `palSphereDetectionEnabled` | `true` | Wyłapuje graczy, którzy rzucają Pal Sferami, których nie mają. |
| `illegalSphereDetectionEnabled` | `true` | Wykrywa graczy, którzy używają Pal Sfer, których nie da się zdobyć w grze. |
| `palStatsDetectionEnabled` | `true` | Wyłapuje graczy, którzy podnoszą statystyki Pala w sposób niedozwolony w grze. |
| `punishIllegalPalStats` | `true` | Także ich karze. Po wyłączeniu tylko zapisuje to w logu. |
| `surgeryDetectionEnabled` | `true` | Blokuje operacje na Palach bez rozmowy z lekarzem. |
| `punishSurgeryExploit` | `true` | Karze też graczy, którzy próbują operacji bez lekarza. Po wyłączeniu tylko zapisuje to w logu. |
| `debugFunctionDetectionEnabled` | `true` | Wyłapuje graczy, którzy używają funkcji gry dla deweloperów. |
| `forgedDamageDetectionEnabled` | `true` | Wyłapuje obrażenia i zabójstwa, które gracz tylko zgłasza jako swoje. |
| `pvpDetectionEnabled` | `true` | Wyłapuje obrażenia zadawane innym graczom i ich Palom, gdy serwer na to nie pozwala. |
| `liftDetectionEnabled` | `true` | Nie pozwala graczom podnosić innych graczy i ich Pali. |
| `dismantleDetectionEnabled` | `true` | Nie pozwala graczom rozbierać cudzych budowli. |
| `renameDetectionEnabled` | `true` | Nie pozwala graczom zmieniać nazw innym graczom. |
| `doubleLoginDetectionEnabled` | `true` | Nie wpuszcza konta, które jest już na serwerze. |

## Wytrzymałość, obrażenia i amunicja {#stamina}

| Ustawienie | Domyślnie | Co robi |
| --- | --- | --- |
| `staminaCheatDetectionEnabled` | `true` | Wyłapuje graczy, którym wytrzymałość nigdy nie spada. |
| `staminaCheatDetectionThresholdSeconds` | `5` | Przez ile sekund musi to trwać, by uznać to za oszustwo. |
| `damageCheatDetectionEnabled` | `true` | Wyłapuje graczy, którzy zadają więcej obrażeń, niż mogą. |
| `damageCheatDetectionTolerancePercent` | `25` | O ile procent ponad dozwoloną wartość można jeszcze przepuścić. |
| `damageCheatDetectionWeaponBasePowerMultiplier` | `3` | Ile razy większa może być moc broni przy trafieniu. |
| `ammoCheatDetectionEnabled` | `true` | Wyłapuje broń z niemożliwą amunicją. |

## Podnoszenie z daleka {#picking-up}

| Ustawienie | Domyślnie | Co robi |
| --- | --- | --- |
| `antiVacuumEnabled` | `true` | Nie pozwala graczom podnosić rzeczy z daleka. |
| `antiVacuumMaxPickupDistance` | `800` | Jak daleko może być coś, by to podnieść. 100 to jeden metr. |
| `antiVacuumBlockAutoPickup` | `true` | Sprawdza przedmioty na ziemi. |
| `antiVacuumBlockRelicObtain` | `true` | Sprawdza posążki Lifmunka w świecie. |
| `antiVacuumBlockNoteObtain` | `true` | Sprawdza notatki w świecie. |
| `antiVacuumBlockEggPickup` | `true` | Blokuje automatyczne podnoszenie jaj. |
| `antiVacuumShowBlockMessage` | `true` | Mówi graczowi, że był zbyt daleko. |
| `antiVacuumBlockMessage` | tekst | Co czytają, gdy są zbyt daleko. |

## Kto może dołączyć {#joining}

| Ustawienie | Domyślnie | Co robi |
| --- | --- | --- |
| `useWhitelist` :material-key: | `false` | Wpuszcza tylko graczy z białej listy. |
| `whitelistMessage` | tekst | Co czytają gracze spoza białej listy. |
| `bannedNames` :material-key: | `anquan666`, `Goldberg` | Nie wpuszcza graczy, których nazwa zawiera któryś z tych tekstów. Wielkość liter ma znaczenie. |
| `uniquePlayerNames` | `true` | Pilnuje, by dwóch graczy nie miało tej samej nazwy, bez względu na wielkość liter. Kto dołączy z zajętą, dostaje za nią numer. |
| `reservedNames` | [lista](moderation.md#names) | Nazwy, których żaden gracz nie może mieć, niezależnie od wielkości liter; * oznacza dowolny ciąg znaków. Kto dołączy z taką nazwą, otrzyma nazwę Player i numer. Nikt nie może mieć też nazwy PalDefendera, nawet bez tej listy. |

## Czat i teksty {#texts}

| Ustawienie | Domyślnie | Co robi |
| --- | --- | --- |
| `language` | `en` | Język, którym PalDefender mówi na czacie i do graczy. Pliki logów pozostają po angielsku. |
| `chatSenderName` | `PalDefender` | Nazwa, pod którą PalDefender pisze na czacie. Gra pokazuje SYSTEM na niebiesko, a każdą inną nazwę na biało, a długie wiadomości przychodzą pod inną nazwą w kilku częściach. |
| `MOTD` | trzy wiersze | Co gracze czytają na czacie po dołączeniu, linia po linii. {PlayerName} i {ServerName} są uzupełniane. |
| `bannedChatWords` | `mmoexp`, `mm0exp` | Zatrzymuje wiadomości czatu zawierające którekolwiek z tych słów. Admini gry mogą je pisać. |
| `allowWhispers` | `true` | Pozwala graczom pisać do siebie prywatnie przez /w i odpowiadać przez /r. Admini mogą to przeczytać w historii. |
| `hideChatFromOthers` | `true` | Wysyła czat gildii, czat dla pobliskich graczy i prywatne wiadomości tylko do graczy, którzy mogą je odczytać. Bez tego trafiają one do gry każdego gracza, a gra tylko je ukrywa. |
| `chatBypassWait` | `true` | Pozwala graczom pisać tak szybko, jak chcą. Wyłączone zachowuje przerwę narzucaną przez grę. |
| `chatMessageMaxLen` | `128` | Jak długa może być linia na czacie. PalDefender dzieli dłuższe wiadomości na kilka i nie przyjmuje dłuższych komend. |

## Ogłoszenia na czacie {#announcements}

| Ustawienie | Domyślnie | Co robi |
| --- | --- | --- |
| `announceConnections` | `false` | Informuje na czacie, kto dołącza i wychodzi. |
| `announceAdminConnections` | `false` | Mówi to też o adminach. |
| `announcePunishments` | `false` | Informuje na czacie, kogo wyrzucono lub zbanowano za oszukiwanie. |
| `announcePlayerDeaths` | `false` | Informuje na czacie, kto zginął i jak. |
| `announceOpenOilrigBoxes` | `false` | Informuje na czacie, kto otworzył ostatnią skrzynię platformy wiertniczej. |
| `announceHelicopterKills` | `false` | Informuje na czacie, kto zestrzelił helikopter platformy wiertniczej. |
| `announcePlayerSummons` | `false` | Informuje na czacie, jakich bossów najazdu przywołują gracze. |
| `announceAdminSummons` | `false` | Informuje na czacie, jakie Pale przywołują admini i gdzie. |
| `announceAdminSummonsKill` | `true` | Informuje na czacie, kto zabił Pala przywołanego przez admina. |

## Zasady gry {#rules}

| Ustawienie | Domyślnie | Co robi |
| --- | --- | --- |
| `blockEmergencyRespawn` | `true` | Wyłącza awaryjne odrodzenie w menu gry. |
| `palStatsMaxRank` | `-1` | Jak bardzo gracze mogą podnosić statystyki Pala. 0 wcale, -1 tyle, ile pozwala gra. |
| `bannedBaseWorkers` | `KingWhale`, `BOSS_KingWhale`, `BOSS_KingWhale_otomo` | Identyfikatory Pali, które nie mogą pracować w bazie. Warianty, np. alfy, wymagają osobnych wpisów. |
| `oilrigChestLockSeconds` | `300` | Przez ile sekund tylko gildia, która zestrzeliła helikopter, może otworzyć ostatnią skrzynię dużej platformy wiertniczej. 0 wyłącza blokadę. |
| `droppedPalPickupRange` | `99999` | Jak daleko może być porzucony Pal, by go podnieść. 100 to jeden metr. |
| `treeHitPauseSeconds` | `0.1` | Ile sekund musi minąć między dwoma uderzeniami w drzewa. |
| `pvpMaxToBuildingDamage` | `100` | Największe obrażenia, jakie cios zadaje cudzym budowlom. 0 oznacza brak. |

## Historia gracza {#history}

| Ustawienie | Domyślnie | Co robi |
| --- | --- | --- |
| `keepHistory` :material-key: :material-restart: | `true` | Przechowuje to, co robią gracze i admini. |
| `keepHistoryDays` :material-key: :material-restart: | `90` | Przez ile dni to jest przechowywane; starsze jest usuwane. 0 na zawsze. |
| `recordPositions` :material-key: | `true` | Zapisuje położenie graczy na potrzeby śladów i mapy cieplnej. Wymaga włączonej historii. |
| `keepPositionsDays` :material-key: :material-restart: | `7` | Przez ile dni przechowywane są miejsca pobytu graczy, ale nie dłużej niż reszta historii. 32 graczy, którzy nigdy nie odpoczywają, zajmuje 6 MB dziennie. |
| `shareChatHistory` | `true` | Pozwala każdemu graczowi korzystającemu z PalDefender Client czytać czat globalny, nie tylko adminom. |
| `shareChatSinceFirstJoin` | `true` | Czytają tylko to, co napisano od ich pierwszego dołączenia. |

## Pliki logów {#logs}

| Ustawienie | Domyślnie | Co robi |
| --- | --- | --- |
| `logChat` | `true` | Zapisuje czat w logu. |
| `logPlayerLogins` | `true` | Zapisuje w logu, kto dołącza i wychodzi. |
| `logPlayerDeaths` | `true` | Zapisuje w logu, kto zginął i jak. |
| `logPlayerBuildings` | `true` | Zapisuje w logu, co gracze budują i rozbierają. |
| `logPlayerSummons` | `true` | Zapisuje w logu, jakich bossów najazdu przywołują gracze. |
| `logPlayerCaptures` | `true` | Zapisuje w logu, jakie Pale łapią gracze. |
| `logCraftings` | `true` | Zapisuje w logu, co gracze wytwarzają. |
| `logTechUnlocks` | `true` | Zapisuje w logu, jakie technologie odblokowują gracze. |
| `logFleaMarket` | `true` | Zapisuje w logu, co jest sprzedawane i kupowane na pchlim targu. |
| `logOpenOilrigBoxes` | `true` | Zapisuje w logu, kto otwiera skrzynie platform wiertniczych. |
| `logHelicopterKills` | `true` | Zapisuje w logu, kto zestrzeliwuje helikoptery platform wiertniczych. |
| `logPlayerDamage` | `false` | Zapisuje w logu obrażenia zadawane przez graczy. To bardzo dużo. |
| `logSummonDamage` | `true` | Zapisuje w osobnym pliku każdy cios zadany przywołanemu Palowi i przez niego. |
| `logAllDamage` | `false` | Zapisuje w osobnym pliku każdy cios zadany komukolwiek. Na ruchliwym serwerze to bardzo dużo. |
| `logPlayerIP` | `true` | Wypisuje adres IP graczy obok ich nazwy. |
| `logPlayerUID` | `false` | Wypisuje PlayerUId graczy obok ich nazwy. |
| `savePlayerIPs` | `true` | Przechowuje adresy IP graczy w Players.json. |
| `logRCON` | `false` | Zapisuje w logu komendy przychodzące przez RCON. |
| `logNetworking` | `false` | Zapisuje w osobnym pliku, o co gry graczy proszą serwer. To bardzo dużo. |
| `logNetworkingToConsole` | `true` | Pokazuje to też w konsoli serwera. |

## Webhooki Discord {#webhooks}

| Ustawienie | Domyślnie | Co robi |
| --- | --- | --- |
| `PalWebhooks.webhookURL_Chat` :material-key: | puste | Gdzie PalDefender publikuje czat. |
| `PalWebhooks.webhookURL_GuildChat` :material-key: | puste | Gdzie PalDefender publikuje czat gildii. |
| `PalWebhooks.webhookURL_Commands` :material-key: | puste | Gdzie PalDefender publikuje używane komendy. |
| `PalWebhooks.webhookURL_Deaths` :material-key: | puste | Gdzie PalDefender publikuje, kto zginął. |
| `PalWebhooks.webhookURL_JoinLeave` :material-key: | puste | Gdzie PalDefender publikuje, kto dołącza i wychodzi. |
| `PalWebhooks.webhookURL_Summons` :material-key: | puste | Gdzie PalDefender publikuje przywołania. |
| `PalWebhooks.webhookURL_Oilrig` :material-key: | puste | Gdzie PalDefender publikuje to, co dzieje się na platformach wiertniczych. |
| `PalWebhooks.webhookURL_AntiCheats` :material-key: | puste | Gdzie PalDefender publikuje, kto zostaje przyłapany na oszukiwaniu. |

## Komendy admina {#commands}

| Ustawienie | Domyślnie | Co robi |
| --- | --- | --- |
| `useAdminWhitelist` :material-key: | `true` | Przyjmuje komendy admina na czacie tylko z adresów IP adminów. |
| `adminIPs` :material-key: | `127.0.0.1` | Adresy IP adminów. |
| `adminAutoLogin` :material-key: | `false` | Kto dołącza z adresu IP admina, zostaje adminem gry bez hasła. |
| `allowGodmodeOnehit` :material-key: | `false` | Admini w trybie boga zabijają jednym ciosem. |
| `preventAdminPasswordInChat` :material-key: | `true` | Zatrzymuje wiadomości czatu, które zawierają hasło admina serwera. |

## Serwer i RCON {#server}

| Ustawienie | Domyślnie | Co robi |
| --- | --- | --- |
| `exitServerOnStartupFailure` :material-restart: | `true` | Zatrzymuje serwer, gdy PalDefender nie może się uruchomić, by serwer nigdy nie działał bez ochrony. |
| `RCONTimeout` | `31` | Po ilu sekundach bez komendy połączenie RCON jest zamykane. |
| `RCONbase64` | `false` | Odczytuje jako Base64 wszystko, co przychodzi przez RCON i da się tak odczytać. PalDefender rozpoznaje Base64 także bez tego, więc prawie nigdy nie jest to potrzebne. |

## Wiadomość dnia {#motd}

`MOTD` to lista wierszy. PalDefender podstawia w nich te słowa:

`{ServerName}`, `{PlayerName}`, `{Difficulty}`, `{DeathPenalty}`, `{IsPvP}`, `{IsHardcore}`, `{FriendlyFire}`, `{ExpRate}`, `{PalCaptureRate}`, `{PalSpawnNumRate}`, `{EnemyDropItemRate}`, `{PalEggDefaultHatchingTime}`, `{DayTimeSpeedRate}`, `{NightTimeSpeedRate}`, `{PalStomachDecreaceRate}`, `{PalStaminaDecreaceRate}`, `{SupplyDropSpan}`, `{BaseCampMaxNumInGuild}`, `{MaxBuildingLimitNum}`, `{AllowGlobalPalboxExport}`, `{AllowGlobalPalboxImport}`

```json
"MOTD": [
    "Welcome {PlayerName} to {ServerName}!",
    "Experience: x{ExpRate}. Have fun!"
]
```

## Języki {#languages}

`language` przyjmuje jedną z tych wartości: `de`, `en`, `es`, `es-MX`, `fr`, `id`, `it`, `ja`, `ko`, `pl`, `pt-BR`, `ru`, `th`, `tr`, `vi`, `zh-Hans`, `zh-Hant`.

Dotyczy to wiadomości na czacie, odpowiedzi na komendy, powodów wyrzuceń i banów oraz REST API. Pliki logów i konsola pozostają po angielsku, podobnie jak nazwy przedmiotów i Pali. PalDefender tłumaczy własne teksty domyślne, takie jak `MOTD`, dopóki ich nie zmienisz.
