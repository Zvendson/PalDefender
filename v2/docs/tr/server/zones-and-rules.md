# Bölgeler ve oyuncu kuralları

**Bölge**, haritanın kendi kuralları olan bir parçasıdır. **Oyuncu kuralı**, oyunculara belirli şeyleri her yerde veya bazı bölgelerde yasaklar. İkisini de oluşturmanın en kolay yolu penceredir. Dosyalar, elle düzenlemeyi sevenler içindir.

## Bölgeler {#zones}

![Bir bölge ve kuralları](../../assets/client/zones.png)

| Kural | Ne yaptığı |
| --- | --- |
| *Kimse inşa edemez* | Orada zaten duranlar kalır. |
| *Başkalarının yapılarını koru* | Oyuncular diğer loncaların yapılarına zarar veremez. |
| PvP | Sunucunun geri kalanındaki gibi, burada yasak veya yalnızca burada serbest. Yalnızca PvP açık olan sunucularda önemlidir. |
| Kimler girebilir | Hiç kimse veya yalnızca belirli seviyelerdeki oyuncular. Diğerleri uyarılır, ardından can kaybeder veya dışarı ışınlanır. |
| Mesajlar | Oyuncuların girerken ve çıkarken okudukları. |

Nasıl çizileceği [harita](../client/map.md#zones) sayfasında anlatılır. Bir sunucuda en fazla 100 bölge olabilir. Zindanlardaki ve arena savaşlarındaki oyuncular bunun dışında tutulur.

Bazı fikirler:

- **Güvenli başlangıç noktası**: kimse inşa edemez, PvP yasak.
- **Arena**: PvP yalnızca burada.
- **Yeni başlayanlar için bir yer**: yalnızca 20. seviyeye kadar.
- **Kapalı etkinlik alanı**: siz bölgeyi kapatana kadar girilemez.

??? note "Zones.json dosyası"
    PalDefender, bir değişiklikten sonra dosyayı birkaç saniye içinde yeniden okur. Koordinatlar oyunun haritasındaki koordinatlardır. Köşeli bir alanda `Center` ve `Radius` yerine `"Corners": [[x, y], [x, y], [x, y]]` bulunur.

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

    - `Pvp` şunlardan biridir: `AsServer`, `Forbidden` veya `OnlyHere`.
    - `Penalty` şunlardan biridir: `Damage` (her `EverySeconds` saniyede canın `Percent` kadarını alır), `SendOut` (dışarı ışınlar) veya `Warn`. `GraceSeconds` geçtikten sonra başlar.

## Oyuncu kuralları {#player-rules}

![Silahlarla ilgili bir kural](../../assets/client/player-rules.png)

Bir kural şunlardan birini yasaklar:

| Ne | Bilmekte fayda var |
| --- | --- |
| İnşa | Oyuncuların önceden inşa ettikleri kalır. |
| Teknoloji öğrenme | İsterseniz oyuncular önceden öğrendiklerini de kaybeder. Kural kalktığında bunları geri almazlar. |
| Silahlarla savaşma | Silahla yine ateş edilebilir, ama hasar vermez. |
| Pal kesme | |
| Kendi adını değiştirme | |
| Pal'ları yeniden adlandırma | |

İlk üçü için nesneleri bir listeden seçer veya her şeyi yasaklarsınız. Bir kural, teknolojiler ve adlar dışında, yalnızca bazı bölgelerde geçerli olabilir. Bazı rolleri de kuralın dışında tutabilirsiniz: yalnızca bazı oyunculara diğerlerinden fazlasına izin vermek için hiçbir izni olmayan bir rol oluşturun.

??? note "PlayerRules.json dosyası"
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

    - `Forbids` şunlardan biridir: `Build`, `Learn`, `Attack`, `Butcher`, `Rename` veya `RenamePals`.
    - `Things` kimliklerden oluşur; `*` herhangi harflerin yerine geçer. Bir silahın her kalitesi için ayrı bir kimliği vardır.
    - `Zones`, bölgelerin numaralarıdır. Boşsa her yer demektir.
    - `"AlsoLearned": true`, oyuncuların önceden öğrendiği teknolojileri de geri alır. Böyle bir kural, teknolojilerini tek tek belirtmelidir.

## Kurallar ve yöneticiler {#bypass}

Kurallar yöneticiler için de geçerlidir. `Zones.Bypass` veya `Rules.Bypass` izni olan bir yönetici, sohbete `/bypass` yazarak kuralları kendisi için kapatır ve aynı şekilde yeniden açar. Yeniden katıldığında kurallar her zaman tekrar geçerli olur.
