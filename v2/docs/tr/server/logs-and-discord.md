# Günlükler, geçmiş ve Discord

## Günlük dosyaları {#logs}

PalDefender, `PalDefender/Logs` klasörüne yazar. Neyin yazılacağını, adı `log` ile başlayan [ayarlar](settings.md#logs) belirler. Çağrılan Pal'lara yapılan vuruşlar `Logs/SummonDamage` klasörüne yazılır.

## Geçmiş {#history}

Geçmiş, oyuncuların yaptıklarını saklar: katılmalar, sohbet, komutlar, yakalamalar, üretim, inşaat, ölümler, ticaret ve yöneticilerin yaptıkları. Pencerenin *Geçmiş* sayfasında okuyabilirsiniz. Bir SQLite veritabanı olan `PalDefender/History.db` dosyasında tutulur.

![Bir oyuncunun geçmişi](../../assets/client/history.png)

| Ayar | Ne yaptığı |
| --- | --- |
| `keepHistory` | Geçmişi saklar. |
| `keepHistoryDays` | Kaç gün saklanacağı. `0` süresiz demektir. |
| `recordPositions` | İzler ve ısı haritası için oyuncuların nerede bulunduğunu da saklar. |
| `keepPositionsDays` | Bunun kaç gün saklanacağı. Bütün gün hareket eden 32 oyuncu günde yaklaşık 6 MB yer kaplar. |

Şifreler, komutlar yazılmadan önce içlerinden çıkarılır.

## Discord {#discord}

PalDefender, Discord sunucunuzun kanallarına yazabilir.

1. Discord'da kanalın ayarlarını açın, ardından *Integrations* (Entegrasyonlar) ve *Webhooks* (Webhook'lar) bölümlerine gidip yeni bir tane oluşturun.
2. Adresini kopyalayın.
3. Adresi `Config.json` içindeki `PalWebhooks` bölümüne veya pencerede *Sunucu ayarları > Discord webhook'ları* altına yazın.

```json
"PalWebhooks": {
    "webhookURL_Chat": "https://discord.com/api/webhooks/...",
    "webhookURL_AntiCheats": "https://discord.com/api/webhooks/..."
}
```

| Webhook | Ne gerektirir |
| --- | --- |
| `webhookURL_Deaths` | `announcePlayerDeaths` veya `logPlayerDeaths` |
| `webhookURL_JoinLeave` | `announceConnections` |
| `webhookURL_Oilrig` | `announceOpenOilrigBoxes`, `announceHelicopterKills` |

[Diğerleri](settings.md#webhooks) başka bir şey gerektirmez. Hiçbir şey gelmiyor mu? Discord'un bir mesajı neden reddettiği günlükte yazar.

!!! warning "Adresi bir şifre gibi koruyun"
    Adresi bilen herkes kanalınıza yazabilir. Pencere adresi asla göstermez, yalnızca ayarlanıp ayarlanmadığını gösterir.

## Sunucu çöktüğünde {#crashes}

PalDefender, `PalDefender/Crashes` içine `Report.txt` dosyasını içeren bir klasör yazar: neyin çöktüğü, sürümler, yüklü modlar ve günlüğün son satırları. Oyuncu kimlikleri, IP adresleri ve şifreler yazılmaz.

Yardım için `Report.txt` dosyasını [Discord](https://discord.gg/bdTxPbwSEW) veya [GitHub](https://github.com/Ultimeit/PalDefender/issues) üzerinden gönderin. `Dump.dmp`, sunucunun belleğinin bir parçasıdır. Onu yalnızca güvendiğiniz kişilere gönderin.
