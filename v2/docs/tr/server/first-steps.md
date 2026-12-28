# İlk adımlar

PalDefender, sunucunuzu ilk başlatmadan itibaren korur. Bu adımlar yaklaşık on dakika sürer ve denetimi size verir.

## 1. Sunucu sahibi olun {#1-become-the-owner}

Sunucunun sahibi olmadığı sürece her başlatmada konsolda tek kullanımlık bir şifre gösterilir:

```text
[AdminClient] This server has no owner yet. To become the owner, join it with the PalDefender Client, press Insert
[AdminClient] and enter this one-time password: XXXX-XXXX-XXXX-XXXX
```

Şifre `PalDefender/AdminClientOwnerPassword.txt` dosyasında da yazar.

1. Oyununuza [PalDefender Client'ı kurun](../client/installation.md).
2. Sunucunuza katılın ve `Insert` tuşuna basın.
3. Şifreyi girin. Artık sunucu sahibi sizsiniz ve bundan sonra katıldığınızda girişiniz kendiliğinden yapılır.

!!! warning "Kimseyle paylaşmayın"
    Bu şifreyi ilk giren kişi sunucu sahibi olur. Şifre bir kez kullanıldıktan sonra geçersizdir; o zamana kadar her başlatmada yenisi oluşturulur.

Pencereyi istemiyor musunuz? Oyunun kendi `/AdminPassword` komutuyla giriş yapın ve sohbetteki [komutları](commands.md) kullanın. Önce IP adresinizi `adminIPs` listesine ekleyin, sonraki adıma bakın.

## 2. Ayarlara bakın {#2-look-at-the-settings}

Pencerede *Sunucu ayarları* sayfasını veya bir düzenleyicide `PalDefender/Config.json` dosyasını açın. Önce şunlara bakın:

| Ayar | Neden |
| --- | --- |
| `language` | PalDefender'ın oyuncularınızla konuştuğu dil |
| `MOTD` | Oyuncuların katıldıklarında okudukları |
| `shouldKickCheaters`, `shouldBanCheaters` | Hilecilere ne olacağı |
| `useWhitelist` | Yalnızca listedeki oyuncuların katılıp katılamayacağı |
| `adminIPs`, `useAdminWhitelist` | Oyunun yönetici şifresinin hangi IP adreslerinden çalışacağı |
| `PalWebhooks` | Discord'unuzun nereden takip edeceği |

Pencere bir değişikliği hemen kaydeder. Dosyada değişiklik yaptıktan sonra `/reloadcfg` yazın.

![Pencerede sunucunun ayarları](../../assets/client/server-settings.png)

## 3. Ekibinizi dahil edin {#3-bring-in-your-staff}

*Yöneticiler* sayfasındaki *Birini davet et*, bir rol için tek kullanımlık şifre oluşturur. Moderatörlerin ve izleyicilerin kendi rolleri vardır; bunları değiştirebilir veya yenilerini oluşturabilirsiniz. [Roller](roles.md) sayfasına bakın.

## 4. Dünyanızı şekillendirin {#4-shape-your-world}

- Başlangıç noktasını veya bir pazarı bir [bölgeyle](zones-and-rules.md) koruyun.
- Bir [oyuncu kuralıyla](zones-and-rules.md#player-rules) silahları, yapıları veya teknolojileri yasaklayın.
- Bir [etkinlikle](events.md) hafta sonu için bir boss planlayın.
- [Webhook'larla](logs-and-discord.md#discord) olanları Discord'a bildirin.

## 5. Geri dönüş yollarını bilin {#5-know-how-to-go-back}

- Yöneticilerin verdikleri ve sildikleri [geri alınabilir](../client/moderation.md#undo).
- Bir yöneticinin yıktığı üs [geri getirilebilir](bases.md).
- PalDefender dünyanızın yedeklerinin yerini tutmaz. Oyunun veya barındırma firmanızın yedeklerini saklayın.
