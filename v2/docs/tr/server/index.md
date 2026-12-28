# Sunucu

PalDefender, özel sunucunuzun içinde çalışır. Bir oyuncunun oyunundan gelen her isteği inceler ve oyunun kendisinin geçireceği hileleri durdurur. Oyuncuların bunun için bir şeye ihtiyacı yoktur.

- Yeni misiniz? [PalDefender'ı kurun](installation.md), ardından [ilk adımları](first-steps.md) izleyin.
- Sürüm 1'den mi geliyorsunuz? [2.0 ile nelerin değiştiğini](upgrade.md) okuyun.

## Hilecilere ne olacağı {#what-happens-to-cheaters}

PalDefender hileyi engeller ve günlüğe yazar. Başka ne olacağı size bağlıdır: uyarı, atma, yasak veya IP yasağı. Buna [ayarlar](settings.md#punishments) karar verir; varsayılan olarak bir hileci uyarılır ve atılır, yasaklanmaz.

- Her denetimin kendi anahtarı vardır. Başlangıçta hepsi açıktır.
- Bazı denetimler yalnızca engeller ve günlüğe yazar, çünkü gecikme hile gibi görünebilir: dayanıklılık, mümkün olanın üzerindeki hasar, balıkçılık, başkalarının Pal'ları, sahte adlar, bozuk istekler, ödüller ve saldırı becerileri.
- Yöneticiler hile nedeniyle asla atılmaz veya yasaklanmaz. Hile yine de durdurulur ve diğer yöneticilere haber verilir. Bir rol tek tek hilelere izin verebilir, [yöneticilerin hileleri](roles.md#cheats) bölümüne bakın.
- Penceredeki *Şüpheli oyuncular*, kimin ne yaparken yakalandığını listeler.

![Yönetici penceresinde şüpheli oyuncular](../../assets/client/suspects.png)

## PalDefender neleri denetler {#what-paldefender-checks}

| Alan | Neyi durdurur |
| --- | --- |
| Eşyalar | Yoktan eşya oluşturma, eşya kopyalama, başkalarının envanterinden veya sandıklarından eşya alma |
| Pal'lar | İmkânsız değerler ve beceriler, hileyle Pal çağırma, başkalarının Pal'larını alma veya satma, yasak Pal Küreleri |
| Hasar | Sahte hasar ve öldürmeler, imkânsız mühimmat, PvP kapalıyken oyunculara vurma |
| Hareket | Pal olmadan uçma, sınırsız dayanıklılık, uzaktan eşya toplama |
| İnşa | Başkalarının yapılarını sökme, eşya kopyalamak için üssün kenarında inşa etme |
| İlerleme | Puansız teknolojiler, kilidi açılmamış tarifler, doktorsuz ameliyat |
| Pazar | Başkalarının eşyalarıyla satın alma, başka bir loncanın pazarını değiştirme |
| Kimlik | Başka bir oyuncu adına istek gönderme, başkalarının adını değiştirme, tek hesapla iki kez katılma |
| Kararlılık | Sunucuyu çökerten değerler içeren istekler |

[Ayarlar](settings.md#checks) sayfası her denetimi anahtarıyla birlikte listeler.

## Başka neler yapar {#what-else-it-does}

- Sohbette ve RCON üzerinden [komutlar](commands.md)
- Her yöneticinin neler yapabileceğini belirleyen [roller](roles.md)
- [Süreli yasaklar, uyarılar, şikâyetler, beyaz liste ve adlar](moderation.md)
- [Bölgeler ve oyuncu kuralları](zones-and-rules.md)
- Kendiliğinden çalışan [etkinlikler](events.md)
- [Kayıtlı üsler](bases.md) ve etkin olmayanların listesi
- [Pal şablonları](pal-templates.md) ve en iyi savaşçılara ödül veren [çağrılar](summons.md)
- [Günlükler, geçmiş ve Discord](logs-and-discord.md)
- Sunucu durmadan önce dünyayı kaydetme; `Ctrl+C`, `docker stop` ve `systemctl stop` ile durdurulduğunda da

## PalDefender dışarıya ne gönderir {#privacy}

PalDefender, sunucunun çalıştığını 10 saniyede bir `pallink.net` adresine bildirir: dünyanın kimliği, sistem dilinin ülkesi, PalDefender ve Palworld sürümleri, platform, çalışma süresi, çevrimiçi oyuncu sayısı, en fazla oyuncu sayısı ve bilinen oyuncu sayısı. Oyuncuların adlarını, kimliklerini veya IP adreslerini, sohbeti ya da kayıt dosyalarını asla göndermez.

Discord webhook'ları yalnızca siz ayarlarsanız kullanılır. Çökme raporları sunucunuzda kalır.
