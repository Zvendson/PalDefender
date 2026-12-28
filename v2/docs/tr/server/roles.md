# Roller ve izinler

Rol, bir yöneticinin pencerede ve sohbetteki komutlarla neler yapabileceğini belirler; hiçbir yerde bundan fazlası mümkün değildir. Sunucu her bir eylemi denetler.

![Bir sunucunun yöneticileri ve rolleri](../../assets/client/admins.png)

## Roller {#roles}

| Rol | Kime |
| --- | --- |
| `Owner` | Siz. Her şeyi yapabilir. Değiştirilemez ve sunucuda her zaman en az bir sunucu sahibi kalır. |
| `Admin` | Güvendiğiniz kişiler. Neredeyse her şeyi yapabilir, ama yönetici davet edemez, rolleri düzenleyemez ve hile kullanamaz. |
| `Moderator` | Yardımcılar. İzler, uyarır, atar, yasaklar, ışınlanır ve şikâyetleri yanıtlar, ama hiçbir şey veremez. |
| `Viewer` | Yalnızca bakar: oyuncular, harita, loncalar ve istatistikler. |
| `Game admin` | Oyunun yönetici şifresiyle giriş yapan ve başka rolü olmayan kişiler, [aşağıya](#game-admin) bakın. |

*Yöneticiler* sayfasındaki *Yeni rol*, size ait bir rol oluşturur: bir ad ve işaretlenmiş eylemlerin listesi. Değişiklikler, çevrimiçi yöneticiler için de hemen etkili olur.

![Rol oluşturma](../../assets/client/role-editor.png)

- Hiç kimse kendisinde olmayan bir izni veremez veya kendisinden fazlasını yapabilen bir rolü değiştiremez.
- Başlangıçta rolleri yalnızca sunucu sahibi düzenleyebilir. `Roles.Manage` ile başka bir rol de bunu yapabilir.
- Birinin sahip olduğu bir rol silinemez.

## Birine rol verme {#giving}

İki yolu vardır. İkisi de *Yöneticiler* sayfasındadır.

**Tek kullanımlık şifreyle** (Client'ı olan herkes için çalışır): *Birini davet et* düğmesine basın, rolü seçin ve şifreyi iletin. Diğer oyuncu katılır, `Insert` tuşuna basar ve şifreyi girer. Şifre bir kez ve yalnızca seçtiğiniz süre boyunca geçerlidir.

**Bir hesaba** (Steam oyuncuları, Client olmadan da): *Bir hesaba rol ver* düğmesine basın ve bir oyuncu seçin veya bir UserId yazın. Oyuncu katılır katılmaz role sahip olur.

!!! warning "Hesaplara verilen roller hesap denetimi gerektirir"
    PalDefender böyle bir rolü ancak oyun hesabı doğruladıktan sonra verir. Xbox uygulamasının oyuncularında ve `-NoSteam` veya `bUseAuth=False` ile çalışan sunucularda bu doğrulama yapılmaz; orada herkes başkası gibi davranabilir. Bu durumda tek kullanımlık bir şifre veya oyuncunun kendine ait bir şifresini kullanın. Bu, kimsenin oynamasını engellemez.

## Kendilerine ait bir şifre {#passwords}

*Role sahip herkesten kendine ait bir şifre ister* seçeneği rolü daha güvenli yapar: yöneticileri her katıldıklarında giriş yapar ve o zamana kadar rol hiçbir şeye izin vermez.

- Client varsa şifreyi pencere sorar.
- Client yoksa: ilk seferde `/setlogin <password>`, sonrasında `/login <password>`.
- Beş yanlış şifreden sonra oyuncunun yeniden katılması gerekir.
- Unutuldu mu? *Yöneticiler* sayfasındaki *Şifreyi sıfırla* düğmesini kullanın. Sunucu yalnızca tuzlanmış bir Argon2id özeti saklar ve şifreyi kimseye gösteremez.

## Oyunun yöneticileri {#game-admin}

`/AdminPassword` veya `/adminlogin` ile giriş yapan ve kendi rolü olmayan kişi `Game admin` rolünü alır. Bu rolün nelere izin verdiğini değiştirebilirsiniz, ama rolü yeniden adlandıramaz veya silemezsiniz. Yalnızca komutlar içindir: yönetici şifresi pencereyi açmaz.

Kendi rolü olan kişi, yönetici şifresiyle de yalnızca o rolün izin verdiklerini alır. Şifrenin hangi adreslerden çalıştığını `useAdminWhitelist` ve `adminIPs` belirler.

## Yöneticilerin hileleri {#cheats}

Hile denetimleri bir yöneticiyi asla atmaz veya yasaklamaz. Hile yine de durdurulur ve diğer yöneticilere haber verilir. Bir rolün bir hileyi gerçekten kullanabilmesi için onu *PalDefender'ın izin verdiği hileler* altında işaretleyin. O zaman denetim ona karışmaz ve kimseye haber verilmez.

Sunucuyu çökerten veya başka bir oyuncu adına gelen isteklere yönelik denetimleri kimse kapatamaz.

## Asla izin verilmez {#denied}

Rol düzenleyicisindeki *Asla izin verilmez*, rolün verdiği her şeyden üstündür. *Oyuncular* izinlerinin hepsine sahip olan ama asla eşya vermemesi gereken bir rol için: *Oyuncular* seçeneğini işaretleyin ve *Eşyaları ver* iznini reddedin.

## Dosyada {#file}

Roller `PalDefender/AdminClient.json` dosyasındadır. `Players.*`, `Players.` ile başlayan her şey; `*` ise her şey demektir.

```json
"Roles": {
    "Event team": ["Creative.*", "Events.Manage", "Messages.*"]
},
"DeniedPermissions": {
    "Event team": ["Creative.DeleteKit"]
}
```

Bu dosyadaki `"Enabled": false`, pencereyi bu sunucudaki herkes için kapatır.

## Tüm izinler {#permissions}

İşaretler, yeni bir sunucuda rollerin nelere sahip olduğunu gösterir. Sunucu sahibi hepsine sahiptir. Bazı izinler bir başkasını da içerir: yasaklayabilen yasağı da kaldırabilir, bir şeyi değiştirebilen onu da görebilir.

[REST API](../api/index.md#permissions) için `REST.` ile başlayan ayrı izinler vardır.

### Oyuncular {#p-players}

| İzin | Neye izin verir | Yönetici | Moderatör | İzleyici |
| --- | --- | :-: | :-: | :-: |
| `Players.View` | Oyuncuları ve profillerini gör | ✓ | ✓ | ✓ |
| `Players.ViewIdentity` | Kimlikleri ve IP adreslerini gör | ✓ | ✓ | |
| `Players.Kick` | Oyuncuları at | ✓ | ✓ | |
| `Players.Ban` | Oyuncuları yasakla | ✓ | ✓ | |
| `Players.Unban` | Oyuncuların yasağını kaldır | ✓ | ✓ | |
| `Players.ViewBans` | Kimin yasaklı olduğunu gör | ✓ | ✓ | |
| `Players.Warn` | Oyuncuları uyar | ✓ | ✓ | |
| `Players.ViewNotes` | Oyuncular hakkındaki notları ve uyarıları oku | ✓ | ✓ | |
| `Players.AddNote` | Oyuncular hakkında not yaz | ✓ | ✓ | |
| `Players.DeleteNote` | Notları sil ve uyarıları geri al | ✓ | | |
| `Players.SaveReason` | Tüm yöneticiler için nedenleri kaydet | ✓ | | |
| `Players.DeleteReason` | Kayıtlı nedenleri sil | ✓ | | |
| `Players.ViewGifts` | Çevrimdışı oyuncuların hediyelerini gör | ✓ | | |
| `Players.CancelGift` | Çevrimdışı oyuncuların hediyelerini geri al | ✓ | | |
| `Players.TeleportTo` | Oyunculara ışınlan | ✓ | ✓ | |
| `Players.Watch` | Oyuncuları izle | ✓ | ✓ | |
| `Players.Bring` | Oyuncuları yanına getir | ✓ | ✓ | |
| `Players.Hurt` | Oyuncuları yaralama | ✓ | | |
| `Players.Kill` | Oyuncuları öldürme | ✓ | | |
| `Players.GiveItem` | Eşyaları ver | ✓ | | |
| `Players.DeleteItem` | Eşyaları sil | ✓ | | |
| `Players.GivePal` | Pal'ları ver | ✓ | | |
| `Players.GiveEgg` | Yumurtaları ver | ✓ | | |
| `Players.DeletePal` | Palleri sil | ✓ | | |
| `Players.Undo` | Yöneticilerin verdiklerini ve sildiklerini geri almak | ✓ | | |
| `Players.GiveExp` | Deneyim ver | ✓ | | |
| `Players.SetMoney` | Parayı değiştir | ✓ | | |
| `Players.SetRelic` | Heykelleri değiştir | ✓ | | |
| `Players.ChangeStatusPoints` | Durum puanlarını değiştir | ✓ | | |
| `Players.ChangeTechnologyPoints` | Teknoloji puanlarını değiştir | ✓ | | |
| `Players.ChangeAncientPoints` | Antik teknoloji puanlarını değiştir | ✓ | | |
| `Players.LearnTechnology` | Teknolojileri ver | ✓ | | |
| `Players.ForgetTechnology` | Teknolojileri geri al | ✓ | | |

### Canlı günlük {#p-log}

| İzin | Neye izin verir | Yönetici | Moderatör | İzleyici |
| --- | --- | :-: | :-: | :-: |
| `Log.Players` | Kimin katıldığını, ayrıldığını ve hile yaptığını gör | ✓ | ✓ | ✓ |

### Üsler {#p-bases}

| İzin | Neye izin verir | Yönetici | Moderatör | İzleyici |
| --- | --- | :-: | :-: | :-: |
| `Bases.View` | Üsleri ve yapıları gör | ✓ | ✓ | ✓ |
| `Bases.DestroyBase` | Tüm üsleri yok et | ✓ | | |
| `Bases.DestroyInactive` | Artık kimsenin kullanmadığı üsleri yık | ✓ | | |
| `Bases.DestroyBuilding` | Tek tek yapıları yık | ✓ | | |
| `Bases.ViewStored` | Kayıtlı üsleri görme | ✓ | | |
| `Bases.Store` | Üsleri kaydetme | ✓ | | |
| `Bases.PutBack` | Kayıtlı üsleri geri getirme | ✓ | | |
| `Bases.PlaceCopy` | Kayıtlı üslerin kopyalarını kurma | ✓ | | |
| `Bases.DeleteStored` | Kayıtlı üsleri silme | ✓ | | |

### Harita {#p-map}

| İzin | Neye izin verir | Yönetici | Moderatör | İzleyici |
| --- | --- | :-: | :-: | :-: |
| `Map.View` | Haritayı gör | ✓ | ✓ | ✓ |
| `Map.TeleportToBase` | Üslere ışınlan | ✓ | ✓ | |
| `Map.TeleportToPoint` | Haritada her yere ışınlan | ✓ | ✓ | |
| `Map.GoBack` | Işınlandıktan sonra geri dön | ✓ | ✓ | |

### Geçmiş {#p-history}

| İzin | Neye izin verir | Yönetici | Moderatör | İzleyici |
| --- | --- | :-: | :-: | :-: |
| `History.View` | Geçmişi ve sohbeti oku | ✓ | ✓ | |

### İstatistikler {#p-statistics}

| İzin | Neye izin verir | Yönetici | Moderatör | İzleyici |
| --- | --- | :-: | :-: | :-: |
| `Statistics.View` | İstatistikleri gör | ✓ | ✓ | ✓ |

### Yaratıcı {#p-creative}

| İzin | Neye izin verir | Yönetici | Moderatör | İzleyici |
| --- | --- | :-: | :-: | :-: |
| `Creative.SpawnPal` | Pal'ları çağır | ✓ | | |
| `Creative.SpawnNpc` | NPC'leri çağır | ✓ | | |
| `Creative.Summon` | Çağrıları çalıştır | ✓ | | |
| `Creative.GiveKit` | Kitleri ver | ✓ | | |
| `Creative.SaveKit` | Kit oluştur ve değiştir | ✓ | | |
| `Creative.DeleteKit` | Kitleri sil | ✓ | | |
| `Creative.ResetOilrig` | Petrol Kuyularını ve üzerlerinde yok edilenleri sıfırla | ✓ | | |
| `Creative.RestoreLaunchers` | Açık dünyada yok edilen füze rampalarını yeniden kurmak | ✓ | | |

### Loncalar {#p-guilds}

| İzin | Neye izin verir | Yönetici | Moderatör | İzleyici |
| --- | --- | :-: | :-: | :-: |
| `Guilds.View` | Loncaları gör | ✓ | ✓ | ✓ |
| `Guilds.Create` | Lonca kur | ✓ | | |
| `Guilds.Rename` | Loncaları yeniden adlandır | ✓ | | |
| `Guilds.SetRank` | Lonca rütbelerini değiştir | ✓ | | |
| `Guilds.Join` | Oyuncuları loncalara al | ✓ | | |
| `Guilds.Leave` | Oyuncuları loncalardan çıkar | ✓ | | |
| `Guilds.ViewStorage` | Lonca Sandıklarını ve konteynerleri gör | ✓ | | |
| `Guilds.AddItem` | İçlerine eşya koy | ✓ | | |
| `Guilds.DeleteItem` | İçlerinden eşya sil | ✓ | | |

### Mesajlar {#p-messages}

| İzin | Neye izin verir | Yönetici | Moderatör | İzleyici |
| --- | --- | :-: | :-: | :-: |
| `Messages.SendToPlayer` | Bir oyuncuya yaz | ✓ | ✓ | |
| `Messages.Broadcast` | Herkese yaz | ✓ | ✓ | |
| `Messages.Alert` | Herkese uyarı göster | ✓ | ✓ | |

### Ekip sohbeti {#p-staffchat}

| İzin | Neye izin verir | Yönetici | Moderatör | İzleyici |
| --- | --- | :-: | :-: | :-: |
| `StaffChat.Read` | Ekip sohbetini oku | ✓ | ✓ | |
| `StaffChat.Write` | Ekip sohbetine yaz | ✓ | ✓ | |

### Şikayetler {#p-reports}

| İzin | Neye izin verir | Yönetici | Moderatör | İzleyici |
| --- | --- | :-: | :-: | :-: |
| `Reports.View` | Oyuncuların bildirdiklerini gör | ✓ | ✓ | |
| `Reports.Handle` | Şikayetleri üstlen ve kapat | ✓ | ✓ | |

### Etkinlikler {#p-events}

| İzin | Neye izin verir | Yönetici | Moderatör | İzleyici |
| --- | --- | :-: | :-: | :-: |
| `Events.View` | Etkinlikleri, yani sunucunun kendiliğinden yaptıklarını gör | ✓ | | |
| `Events.Manage` | Rolün izinleri dahilinde etkinlik oluştur ve değiştir | ✓ | | |

### Bölgeler {#p-zones}

| İzin | Neye izin verir | Yönetici | Moderatör | İzleyici |
| --- | --- | :-: | :-: | :-: |
| `Zones.View` | Haritadaki bölgeleri gör | ✓ | ✓ | ✓ |
| `Zones.Manage` | Bölge çizme, değiştirme ve silme | ✓ | | |
| `Zones.Bypass` | Bölge kurallarını /bypass ile kendileri için kapat | ✓ | ✓ | |

### Oyuncu kuralları {#p-rules}

| İzin | Neye izin verir | Yönetici | Moderatör | İzleyici |
| --- | --- | :-: | :-: | :-: |
| `Rules.View` | Oyuncuların neleri yapamayacağına dair kuralları gör | ✓ | ✓ | |
| `Rules.Manage` | Bu kuralları oluşturma, değiştirme ve silme | ✓ | | |
| `Rules.Bypass` | Bu kuralları /bypass ile kendileri için kapat | ✓ | ✓ | |

### Sunucu {#p-server}

| İzin | Neye izin verir | Yönetici | Moderatör | İzleyici |
| --- | --- | :-: | :-: | :-: |
| `Server.View` | Sunucunun durumunu gör | ✓ | ✓ | ✓ |

### Sunucu ayarları {#p-settings}

| İzin | Neye izin verir | Yönetici | Moderatör | İzleyici |
| --- | --- | :-: | :-: | :-: |
| `Settings.View` | PalDefender ayarlarını gör | ✓ | | |
| `Settings.Change` | PalDefender ayarlarını değiştir | ✓ | | |
| `Settings.ChangeBannedNames` | Kimsenin katılamayacağı adları değiştirmek | | | |

### Beyaz liste {#p-whitelist}

| İzin | Neye izin verir | Yönetici | Moderatör | İzleyici |
| --- | --- | :-: | :-: | :-: |
| `Whitelist.View` | Beyaz listeyi gör | ✓ | | |
| `Whitelist.Add` | Oyuncuları beyaz listeye ekle | ✓ | | |
| `Whitelist.Remove` | Oyuncuları beyaz listeden çıkar | ✓ | | |
| `Whitelist.Switch` | Beyaz listeyi açıp kapat | | | |

### Yöneticiler {#p-admins}

| İzin | Neye izin verir | Yönetici | Moderatör | İzleyici |
| --- | --- | :-: | :-: | :-: |
| `Admins.View` | Yöneticileri gör | ✓ | | |
| `Admins.Invite` | Yöneticileri davet et | | | |
| `Admins.CancelInvite` | Davetleri iptal et | | | |
| `Admins.Revoke` | Yöneticilerin erişimini kaldır | | | |
| `Roles.Manage` | Rolleri düzenle ve hesaplara ver | | | |
| `Audit.View` | Yöneticilerin yaptıklarını oku | ✓ | | |

### Sohbet komutları ve hileler {#p-commands}

| İzin | Neye izin verir | Yönetici | Moderatör | İzleyici |
| --- | --- | :-: | :-: | :-: |
| `Commands.UseOthers` | Başka hiçbir iznin kapsamadığı yönetici komutlarını kullan; örneğin /setadmin | | | |
| `Cheats.GodMode` | Kendisi için tanrı modunu aç | | | |

### PalDefender'ın izin verdiği hileler {#p-cheats-bypass}

| İzin | Neye izin verir | Yönetici | Moderatör | İzleyici |
| --- | --- | :-: | :-: | :-: |
| `Cheats.Bypass.Give` | Eşya hileleri | | | |
| `Cheats.Bypass.Spawn` | Pal çağırma ve geliştirici işlevleri | | | |
| `Cheats.Bypass.Spheres` | Yasak veya sahip olunmayan Pal Küreleri | | | |
| `Cheats.Bypass.PalStats` | İmkânsız Pal değerleri ve saldırı becerileri | | | |
| `Cheats.Bypass.ImportPals` | Yasak Pal'ları içe aktarma | | | |
| `Cheats.Bypass.Damage` | Hasar hileleri | | | |
| `Cheats.Bypass.Ammo` | Mühimmat hileleri | | | |
| `Cheats.Bypass.Stamina` | Dayanıklılık hileleri | | | |
| `Cheats.Bypass.Fly` | Pal olmadan uçma | | | |
| `Cheats.Bypass.Distance` | Uzaktan toplama ve açma | | | |
| `Cheats.Bypass.Craft` | Kilidi açılmamış şeyleri üretme | | | |
| `Cheats.Bypass.Technology` | Yeterli puanı olmayan teknolojiler | | | |
| `Cheats.Bypass.Dupe` | Eşya çoğaltma | | | |
| `Cheats.Bypass.Containers` | Başka oyuncuların depoları ve envanterleri | | | |
| `Cheats.Bypass.OthersPals` | Başka oyuncuların Pal'larını kaldırma ve taşıma | | | |
| `Cheats.Bypass.Dismantle` | Başka oyuncuların yapılarını sökme | | | |
| `Cheats.Bypass.Rename` | Başka oyuncuların adını değiştirme | | | |
| `Cheats.Bypass.Surgery` | Doktorsuz Pal ameliyatı | | | |
| `Cheats.Bypass.Rewards` | Oyunun vermek zorunda olmadığı ödüller | | | |
| `Cheats.Bypass.Fishing` | Balıkçılık hileleri | | | |
| `Cheats.Bypass.FleaMarket` | Bit pazarı hileleri | | | |
