# Oyuncular ve moderasyon

Yasaklar, uyarılar, şikâyetler, beyaz liste, adlar ve sohbet. Hepsi [pencerede](../client/moderation.md), [komutlarla](commands.md) ve [REST API](../api/index.md) üzerinden çalışır.

## Yasaklar {#bans}

![Kimin ne zamana kadar yasaklı olduğu](../../assets/client/bans.png)

- Bir yasak kalıcıdır veya seçtiğiniz sürenin sonunda biter: `/tempban <player> 7d Griefing`
- Oyuncu, katılmaya çalıştığında nedeni ve bitiş zamanını okur.
- IP yasağı, aynı adresi kullanan herkesi, örneğin bütün bir aileyi de dışarıda bırakır. Hesabı yasaklamayı tercih edin.
- Yasaklar `PalDefender/Banlist.json` dosyasındadır. Süresi dolan bir yasak orada etkin değil olarak kalır.

## Uyarılar ve notlar {#warnings}

Uyarı, oyuncuya hemen veya bir sonraki katılışında gösterilir. Not yalnızca yöneticiler içindir. İkisi de oyuncunun profilinde kalır.

Sunucu, belirli sayıda uyarıdan sonra kendiliğinden harekete geçebilir:

```json
"warningsUntilKick": 2,
"warningsUntilBan": 3,
"warningBanMinutes": 1440
```

Burada ikinci uyarı oyuncuyu atar, üçüncüsü bir günlüğüne yasaklar. `0` bunu kapatır. Geri çektiğiniz bir uyarı artık sayılmaz.

## Şikayetler {#reports}

Her oyuncu sohbete `/report <player> <reason>` yazabilir: dakikada bir kez ve kişi başına en fazla üç açık şikâyet. Yöneticiler bunları *Moderasyon* altında görür ve bir bildirim alır. `allowPlayerReports` ile kapatılabilir.

![Bir oyuncunun şikâyeti](../../assets/client/moderation.png)

## Beyaz liste {#whitelist}

`useWhitelist` açıkken yalnızca listedeki oyuncular katılabilir. Bir kayıt; UserId, IP adresi veya `192.0.2.*` gibi bir aralıktır. `whitelistMessage`, diğerlerinin okuduğu metindir: oraya Discord adresinizi yazın.

![Beyaz liste](../../assets/client/whitelist.png)

!!! tip "Kendinizi dışarıda bırakmayın"
    Açmadan önce kendinizi listeye ekleyin.

## Adlar {#names}

| Ayar | Ne yaptığı |
| --- | --- |
| `bannedNames` | Adında böyle bir metin geçen oyuncular katılamaz. |
| `reservedNames` | `Admin` veya `Moderator` gibi kimsenin alamayacağı adlar. `Adm1n` gibi benzerleri de sayılır. `*` herhangi bir şeyin yerine geçer. Rolü olan yöneticiler bunları kullanabilir. |
| `uniquePlayerNames` | İki oyuncu aynı adı taşıyamaz. İkincisinin adına bir sayı eklenir. |

Ayrılmış bir ad yüzünden kimsenin katılması engellenmez: o oyunculara `Player` ve bir sayıdan oluşan bir ad verilir. `PalDefender` ve `SYSTEM` adları her zaman ayrılmıştır.

## Sohbet {#chat}

- **Özel mesajlar**: `/w <player> <message>` ve `/r <message>`. Yöneticiler bunları geçmişte okuyabilir. `allowWhispers` ile kapatılabilir.
- **Bir satırı kim alır**: Palworld her satırı her oyuna gönderir ve yalnızca orada gizler. `hideChatFromOthers` açıkken lonca sohbeti, yakın sohbet ve özel mesajlar yalnızca ilgili kişilere gider.
- **Kelimeler**: `bannedChatWords` içindeki kelimelerden birini içeren mesaj gönderilmez.
- **PalDefender'ın adı**: `chatSenderName`, mesajlarını yazarken kullandığı addır.
- **Penceredeki sohbet**: `shareChatHistory`, Client'ı olan her oyuncunun geçmişteki genel sohbeti okumasına izin verir.

## Boş yere mi atıldı? {#false}

Gecikme ve diğer modlar hile gibi görünebilir. Bir oyuncu dürüst oynadığı hâlde tekrar tekrar yakalanıyorsa:

1. *Şüpheli oyuncular* altında veya günlükte hangi denetimin yakaladığına bakın.
2. [Ayarlarda](settings.md#checks) o denetimin anahtarını bulun; kapatın veya sınırını gevşetin.
3. Günlükteki satırlarla birlikte bize [Discord](https://discord.gg/bdTxPbwSEW) üzerinden bildirin.
