# RCON

PalDefender, [komutlarını](commands.md) oyunun RCON'una ekler. Her RCON programı çalışır.

## API'yi açma {#turn-it-on}

RCON, Palworld'ün kendisine aittir. `PalWorldSettings.ini` içinde `RCONEnabled=True` yazın, bir `AdminPassword` seçin ve sunucuyu yeniden başlatın. `RCONPort` değerini değiştirmediyseniz bağlantı noktası `25575` olur.

!!! danger "RCON bağlantı noktasını asla internete açmayın"
    RCON şifreli değildir ve şifreyi bilen herkes her şeyi yapabilir. Onu makinenin kendisinde, ev ağınızda veya bir VPN üzerinden kullanın.

## Kullanım {#use-it}

- Komutları eğik çizgi olmadan gönderin: `kick steam_76561190000000000 "Spamming"`
- `getrconcmds`, tüm komutları ve her birinin kaç kelime gerektirdiğini listeler.
- Her komut tam olarak bir yanıt gönderir. `version` ve bazı başka komutlar JSON olarak yanıt verir.
- RCON her şeyi yapabilir. Roller yalnızca sohbette, pencerede ve REST API'de geçerlidir.

## Bozuk gelen harfler {#base64}

Bazı RCON programları `ä`, `я` veya `漢` gibi harfleri bozar. Böyle bir komutu Base64 olarak gönderin. PalDefender bunu kendiliğinden tanır ve yanıtı da Base64 olarak verir. Düz komutlar aynı anda çalışmaya devam eder.

`RCONbase64` neredeyse hiç gerekmez: komut olmayan çok kısa metinleri Base64 olarak gönderen programlar içindir.

## Daha iyisi: REST API {#better-the-rest-api}

Kendi araçlarınız için [REST API](../api/index.md) daha iyi bir seçimdir. Her program için bir jetonu, izinleri ve programların okuyabileceği yanıtları vardır.
