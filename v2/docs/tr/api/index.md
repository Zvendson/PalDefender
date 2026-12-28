# REST API

REST API ile kendi programlarınız pencerenin yapabildiği her şeyi yapabilir: kimlerin çevrimiçi olduğunu gösteren bir web sitesi, yasaklama yapan bir Discord botu, eşya veren bir mağaza.

## API'yi açma {#start}

1. `PalDefender/RESTAPI/RESTConfig.json` dosyasını açın ve `"Enabled"` değerini `true` yapın.
2. Aşağıda anlatıldığı gibi bir jeton oluşturun.
3. Sunucuyu yeniden başlatın. Günlükte `Running PalDefender RESTAPI on port 17993` yazar.

| Alan | Varsayılan | Ne yaptığı |
| --- | --- | --- |
| `Enabled` | `false` | API'yi açar. |
| `Address` | `0.0.0.0` | API'ye nereden ulaşılabileceği. `127.0.0.1` yalnızca makinenin kendisidir. |
| `Port` | `17993` | Bağlantı noktası |
| `LogConsole` | `false` | İstekleri konsolda gösterir. |
| `DefaultPermissions` | yok | Jetonsuz bir isteğin neler yapabileceği. En iyisi boş bırakmaktır. |
| `Cors` | tümü | Hangi web sitelerinin API'yi tarayıcıdan kullanabileceği |

!!! danger "Bağlantı noktasını internete açmayın"
    API şifreli değildir. Programınız aynı makinede çalışıyorsa `Address` değerini `127.0.0.1` yapın. Dışarıdan erişmeniz gerekiyorsa önüne Caddy veya nginx gibi HTTPS kullanan bir ters vekil sunucu koyun.

## Jetonlar {#tokens}

`PalDefender/RESTAPI/Tokens` içindeki her dosya bir jetondur; yalnızca `TokenExample.json` hariçtir. O dosyayı kopyalayın, kopyaya başka bir ad verin ve içini değiştirin:

```json
{
    "Name": "Website",
    "Token": "a long random text that nobody can guess",
    "Permissions": ["REST.Players.List", "REST.Server.Status"]
}
```

Her program için ayrı bir jeton oluşturun. Jetonun adı geçmişte görünür, böylece neyi hangisinin yaptığını anlarsınız. `/reloadcfg` jetonları yeniden okur.

## İzinler {#permissions}

Bir adresin izni, `REST.` ile adresin iki bölümünden oluşur: `players/give-item` için `REST.Players.GiveItem`, `guilds/set-rank` için `REST.Guilds.SetRank` gerekir. `REST.Players.*` bütün bir gruba, `REST.*` ise her şeye izin verir.

Şunların adı farklıdır:

| Adres | İzin |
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
| `messages/send-as` | `REST.Messages.Send.` ve mesajın türü, örneğin `REST.Messages.Send.Alert` |
| `server/version` | `REST.Version.Read` |
| `server/reload-config` | `REST.Reload.Config` |

Yalnızca sunucu sahibinin değiştirebildiği ayarlar için jetonda ayrıca `REST.OwnerSettings` bulunmalıdır. Bir etkinlik için de her adımın izni gerekir.

## Bir istek {#request}

Tüm adresler `/v1/pdapi/` altındadır. Jetonu her istekle birlikte gönderin:

```sh
curl -H "Authorization: Bearer YOUR_TOKEN" \
     "http://127.0.0.1:17993/v1/pdapi/server/status"
```

- **Okuma** için `GET` kullanılır ve alanlar adresin içinde yer alır: `?Player=steam_76561190000000000&Part=Items`. [Okuma için tüm adresler](reading.md)
- **İşlem yapma** için `POST` kullanılır ve alanlar JSON olarak gönderilir. [Eylemler için tüm adresler](actions.md)

## Yanıt {#answer}

İşlem başarılıysa:

```json
{ "Success": true, "Action": "Broadcast", "Done": "Wrote to everyone: Hello." }
```

İşlem başarısızsa:

```json
{ "Error": { "Code": "REQUEST_FAILED", "Message": "There is no player nobody, or more than one: use their UserId or PlayerUId." } }
```

Programınız `Code` alanına baksın. `Message` insanlar içindir ve sunucunun dilinde yazılır.

| Durum | Anlamı |
| --- | --- |
| `400` | İstekte bir yanlışlık var veya işlem yapılamadı. `Message` nedenini söyler. |
| `401` | Jeton bilinmiyor. |
| `403` | Jetonun bu izni yok. `Message` iznin adını yazar. |
| `404` | Böyle bir adres yok. |

`SERVER_STARTING`, dünyanın henüz hazır olmadığı anlamına gelir. `REQUEST_TIMEOUT`, isteğin iptal mi edildiğini yoksa hâlâ yapılabileceğini mi söyler.
