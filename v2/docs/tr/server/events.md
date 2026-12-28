# Etkinlikler

Etkinlik, seçtiğiniz saatte kendiliğinden bir şey yapar; hiçbir yönetici çevrimiçi değilken de: her akşam bir boss, her saat bir mesaj, bayramda hediyeler.

![Bir sunucunun etkinlikleri](../../assets/client/events.png)

## Etkinlik oluşturma {#make}

Pencerede *Etkinlikler* sayfasını açın ve *Yeni etkinlik* düğmesine basın. Sizden üç şey ister:

1. **Bir ad.**
2. **Ne zaman çalışacağı**: bir kez, düzenli aralıklarla veya haftanın belirli günlerinde belirli bir saatte. Her saat saniyesine kadar geçerlidir. Tekrarlanan etkinliklerin bir ilk çalışması ve bir bitişi olabilir.
3. **Ne yapacağı**: en fazla 10 adım. Örneğin sohbete yazma, duyuru gösterme, bir [çağrı](summons.md) başlatma, Pal çağırma veya çevrimiçi herkese eşya, Pal ya da kit verme.

![Ocak ayının hafta sonları için bir boss](../../assets/client/event-form.png)

*Şimdi çalıştır*, etkinliği hemen dener.

!!! tip "Hangi saat geçerli?"
    Saatleri kendi bilgisayarınızın saatine göre yazarsınız. Sunucu başka bir saat dilimindeyse pencere saatleri dönüştürür ve o anda sunucunun saatinin kaç olacağını gösterir.

## Bilmekte fayda var {#rules}

- Bir etkinlik, yeterince oyuncunun çevrimiçi olmasını şart koşabilir. Oyuncu sayısı azsa o çalışma atlanır.
- Bir şey çağıran etkinlikler en sık 10 dakikada bir çalışır ve en az bir çevrimiçi oyuncu gerektirir; böylece Pal'lar birikmez.
- Sunucu kapalıyken kaçırılan bir çalışma, gecikme 10 dakikadan azsa telafi edilir.
- Yalnızca kendi rolünüzün izin verdiği şeyleri yapan etkinlikler oluşturabilirsiniz. Oluşturmak için `Events.Manage`, görmek için `Events.View` gerekir.
- Bir sunucuda en fazla 50 etkinlik olabilir.

## Fikirler {#ideas}

| Etkinlik | Zaman | Adımlar |
| --- | --- | --- |
| Akşamın bossu | Her gün 20:00'de | Önce bir duyuru, ardından bir çağrı |
| Yeniden başlatma uyarısı | Her gün, yeniden başlatmadan 10 dakika önce | Bir duyuru |
| Kurallar | 2 saatte bir | Sohbette bir satır |
| Kış hediyesi | Bir kez, 24 Aralık'ta | Çevrimiçi herkese bir kit |
| Çifte hafta sonu | Cumadan pazara, 30 dakikada bir | Çevrimiçi herkese deneyim |

??? note "Events.json dosyası"
    PalDefender dosyayı birkaç saniye içinde yeniden okur. `Schedule` içinde bir `Rhythm` bulunur:

    | `Rhythm` | Diğer alanlar |
    | --- | --- |
    | `Once` | `At`: 1970'ten bu yana geçen saniye |
    | `Every` | İki çalışma arasındaki `Minutes` ve `Seconds`, toplam en az 10 saniye |
    | `Daily` | Sunucunun saatine göre `MinuteOfDay` ve `Seconds` (`1200`, 20:00 demektir) ve `Days`: pazar için 1, pazartesi için 2, salı için 4 ve böyle devam eder; değerler toplanır. 127 her gün demektir. |

    `Every` ve `Daily` için `From` ve `Until` yazılabilir; ikisi de 1970'ten bu yana geçen saniyedir. `Every` için `From` ilk çalışmadır.
