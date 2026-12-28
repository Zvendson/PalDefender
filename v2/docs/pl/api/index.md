# REST API

Dzięki REST API twoje własne programy mogą robić wszystko to, co okno: strona, która pokazuje, kto jest online, bot Discord, który banuje, sklep, który daje przedmioty.

## Włącz je {#start}

1. Otwórz `PalDefender/RESTAPI/RESTConfig.json` i ustaw `"Enabled"` na `true`.
2. Utwórz token, patrz niżej.
3. Uruchom serwer ponownie. W logu pojawi się `Running PalDefender RESTAPI on port 17993`.

| Pole | Domyślnie | Co robi |
| --- | --- | --- |
| `Enabled` | `false` | Włącza API. |
| `Address` | `0.0.0.0` | Skąd można się z nim połączyć. `127.0.0.1` oznacza tylko ten sam komputer. |
| `Port` | `17993` | Port |
| `LogConsole` | `false` | Pokazuje żądania w konsoli. |
| `DefaultPermissions` | brak | Co wolno żądaniu bez tokenu. Najlepiej zostaw puste. |
| `Cors` | wszystkie | Które strony internetowe mogą używać API z przeglądarki |

!!! danger "Nie otwieraj portu na internet"
    API nie jest szyfrowane. Jeśli twój program działa na tym samym komputerze, ustaw `Address` na `127.0.0.1`. Jeśli potrzebujesz dostępu z zewnątrz, postaw przed API reverse proxy z HTTPS, na przykład Caddy lub nginx.

## Tokeny {#tokens}

Każdy plik w `PalDefender/RESTAPI/Tokens` jest tokenem, z wyjątkiem `TokenExample.json`. Skopiuj ten plik, nadaj kopii inną nazwę i zmień jej treść:

```json
{
    "Name": "Website",
    "Token": "a long random text that nobody can guess",
    "Permissions": ["REST.Players.List", "REST.Server.Status"]
}
```

Utwórz osobny token dla każdego programu. Jego nazwa pojawia się w historii, więc widzisz, który program co zrobił. `/reloadcfg` wczytuje tokeny ponownie.

## Uprawnienia {#permissions}

Uprawnienie do adresu to `REST.` i dwie części tego adresu: `players/give-item` wymaga `REST.Players.GiveItem`, a `guilds/set-rank` wymaga `REST.Guilds.SetRank`. `REST.Players.*` pozwala na całą grupę, a `REST.*` na wszystko.

Te mają inną nazwę:

| Adres | Uprawnienie |
| --- | --- |
| `players/inventory` | `REST.Items.Read` |
| `players/pals` | `REST.Pals.Read` |
| `players/technologies` | `REST.Techs.Read` |
| `players/progression` | `REST.Progression.Read` |
| `players/learn-technology`, `players/forget-technology` | `REST.Techs.Learn`, `REST.Techs.Forget` |
| `players/give-pal-templates` | `REST.PalTemplates.Give` |
| `guilds/details` | `REST.Guild.Read` |
| `bans/list` | `REST.Banlist.Read` |
| `bans/add`, `bans/remove` | `REST.Punishments.Ban`, `REST.Punishments.Unban` |
| `bans/add-ip`, `bans/remove-ip` | `REST.Punishments.BanIP`, `REST.Punishments.UnbanIP` |
| `messages/send-as` | `REST.Messages.Send.` i rodzaj, na przykład `REST.Messages.Send.Alert` |
| `server/version` | `REST.Version.Read` |
| `server/reload-config` | `REST.Reload.Config` |

Do ustawień, które może zmieniać tylko właściciel, token potrzebuje też `REST.OwnerSettings`. Do wydarzenia potrzebuje uprawnień dla każdego jego kroku.

## Żądanie {#request}

Wszystkie adresy zaczynają się od `/v1/pdapi/`. Do każdego żądania dołącz token:

```sh
curl -H "Authorization: Bearer YOUR_TOKEN" \
     "http://127.0.0.1:17993/v1/pdapi/server/status"
```

- **Odczyt** to `GET` z polami w adresie: `?Player=steam_76561190000000000&Part=Items`. [Wszystkie adresy do odczytu](reading.md)
- **Wykonanie działania** to `POST` z polami jako JSON. [Wszystkie adresy działań](actions.md)

## Odpowiedź {#answer}

Gdy się udało:

```json
{ "Success": true, "Action": "Broadcast", "Done": "Wrote to everyone: Hello." }
```

Gdy się nie udało:

```json
{ "Error": { "Code": "REQUEST_FAILED", "Message": "There is no player nobody, or more than one: use their UserId or PlayerUId." } }
```

Niech twój program sprawdza `Code`. `Message` jest dla ludzi i w języku serwera.

| Status | Co oznacza |
| --- | --- |
| `400` | Coś w żądaniu się nie zgadza albo nie dało się go wykonać. `Message` mówi co. |
| `401` | Token jest nieznany. |
| `403` | Token nie ma uprawnienia. `Message` podaje jego nazwę. |
| `404` | Nie ma takiego adresu. |

`SERVER_STARTING` oznacza, że świat nie jest jeszcze gotowy. `REQUEST_TIMEOUT` mówi, czy żądanie zostało porzucone, czy może jeszcze zostać wykonane.
