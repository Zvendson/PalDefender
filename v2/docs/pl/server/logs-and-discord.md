# Logi, historia i Discord

## Pliki logów {#logs}

PalDefender zapisuje logi w `PalDefender/Logs`. O tym, co trafia do logów, decydują [ustawienia](settings.md#logs), które zaczynają się od `log`. Trafienia przywołanych Pali znajdziesz w `Logs/SummonDamage`.

## Historia {#history}

Historia przechowuje to, co robili gracze: dołączenia, czat, komendy, złapania, wytwarzanie, budowanie, śmierci, handel i to, co robili admini. Przeczytasz ją na stronie *Historia* w oknie. Znajduje się w `PalDefender/History.db`, bazie danych SQLite.

![Historia jednego gracza](../../assets/client/history.png)

| Ustawienie | Co robi |
| --- | --- |
| `keepHistory` | Prowadzi historię. |
| `keepHistoryDays` | Przez ile dni. `0` oznacza na stałe. |
| `recordPositions` | Zapisuje też, gdzie byli gracze, na potrzeby tras i mapy cieplnej. |
| `keepPositionsDays` | Przez ile dni to przechowywać. 32 graczy, którzy cały dzień są w ruchu, zajmuje około 6 MB dziennie. |

Hasła są usuwane z komend, zanim zostaną zapisane.

## Discord {#discord}

PalDefender może pisać na kanałach twojego Discord.

1. Na Discord otwórz ustawienia kanału, potem *Integrations* i *Webhooks*, i utwórz nowy webhook.
2. Skopiuj jego adres.
3. Wklej go do `PalWebhooks` w `Config.json` albo do *Ustawienia serwera > Webhooki Discord* w oknie.

```json
"PalWebhooks": {
    "webhookURL_Chat": "https://discord.com/api/webhooks/...",
    "webhookURL_AntiCheats": "https://discord.com/api/webhooks/..."
}
```

| Webhook | Czego potrzebuje |
| --- | --- |
| `webhookURL_Deaths` | `announcePlayerDeaths` lub `logPlayerDeaths` |
| `webhookURL_JoinLeave` | `announceConnections` |
| `webhookURL_Oilrig` | `announceOpenOilrigBoxes`, `announceHelicopterKills` |

[Pozostałe](settings.md#webhooks) nie potrzebują niczego więcej. Nic nie dociera? Log mówi, dlaczego Discord odrzucił wiadomość.

!!! warning "Traktuj ten adres jak hasło"
    Każdy, kto go ma, może pisać na twoim kanale. Okno nigdy go nie pokazuje. Widać tylko, czy jest ustawiony.

## Gdy serwer ulegnie awarii {#crashes}

PalDefender zapisuje w `PalDefender/Crashes` folder z plikiem `Report.txt`: co uległo awarii, wersje, wczytane mody i ostatnie wiersze logu. Id graczy, adresy IP i hasła są pomijane.

Jeśli potrzebujesz pomocy, wyślij `Report.txt` na [Discord](https://discord.gg/bdTxPbwSEW) lub [GitHub](https://github.com/Ultimeit/PalDefender/issues). `Dump.dmp` to fragment pamięci serwera. Wysyłaj go tylko osobom, którym ufasz.
