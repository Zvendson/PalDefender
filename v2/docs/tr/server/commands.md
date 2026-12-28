# Komutlar

Komutları oyunun sohbetine yazın veya eğik çizgi olmadan [RCON](rcon.md) üzerinden gönderin.

- `<this>` zorunludur, `[this]` ise isteğe bağlıdır.
- **Oyuncu**, `steam_76561190000000000` veya `gdk_2535400000000000` gibi bir UserId ya da bir PlayerUId demektir. `/iwantplayerlist` bunları oyunun oyuncu listesinde gösterir; penceredeki profillerde de yer alırlar.
- **RCON**, komutun orada da çalışıp çalışmadığını söyler. RCON'un oyunda bir karakteri yoktur, bu yüzden her zaman bir yer veya oyuncu belirtilmelidir.
- **İzin**, bir [rolün](roles.md) komut için ihtiyaç duyduğu izindir.

!!! tip "Kimlikleri nerede bulurum?"
    [paldeck.cc](https://paldeck.cc/) şunların kimliklerini listeler: [eşyalar](https://paldeck.cc/items), [Pal'lar](https://paldeck.cc/pals), [teknolojiler](https://paldeck.cc/technology), [yapılar](https://paldeck.cc/buildings), [Pasif Yetenekler](https://paldeck.cc/passives) ve [beceriler](https://paldeck.cc/skills). Pencerede ise her şeyi adıyla seçersiniz.

![PalDefender'ın sohbetteki yanıtları](../../assets/server/chat.png)

## Her oyuncu için {#players}

| Komut | Ne yaptığı |
| --- | --- |
| `/w <player> <message>`, `/whisper` | Yalnızca bir oyuncuya yazar. Burada oyuncunun adı da kullanılabilir. |
| `/r <message>`, `/reply` | Size en son yazan kişiye yanıt verir. |
| `/report <player> <reason>` | Bir oyuncuyu yöneticilere bildirir. |
| `/setlogin <password>` | Rolü olan oyuncular için: şifreyi belirler. |
| `/login <password>` | Rolü olan oyuncular için: giriş yapar. |
| `/adminlogin <password>` | `/AdminPassword` gibi, sunucunun yönetici şifresiyle giriş yapar. |

## Moderasyon {#moderation}

| Komut | Ne yaptığı | RCON | İzin |
| --- | --- | :-: | --- |
| `/kick <player> [reason]` | Bir oyuncuyu atar. | ✓ | `Players.Kick` |
| `/ban <player> [reason]` | Bir oyuncuyu kalıcı olarak yasaklar. | ✓ | `Players.Ban` |
| `/tempban <player> <length> [reason]` | `30m`, `12h`, `7d` veya `2w` gibi bir süre için yasaklar. | ✓ | `Players.Ban` |
| `/ipban <player> [reason]` | Çevrimiçi bir oyuncunun IP adresini yasaklar. | ✓ | `Players.Ban` |
| `/banip <address>` | Bir IP adresini yasaklar. | ✓ | `Players.Ban` |
| `/unban <player> [reason]` | Bir yasağı kaldırır. | ✓ | `Players.Unban` |
| `/unbanip <address>` | Bir IP adresinin yasağını kaldırır. | ✓ | `Players.Unban` |
| `/getip <player>` | Bir oyuncunun IP adresini gösterir. | ✓ | `Players.ViewIdentity` |
| `/whitelist_add <player>` | Bir oyuncuyu beyaz listeye ekler. | ✓ | `Whitelist.Add` |
| `/whitelist_remove <player>` | Bir oyuncuyu beyaz listeden çıkarır. | ✓ | `Whitelist.Remove` |
| `/whitelist_get` | Beyaz listeyi gösterir. | ✓ | `Whitelist.View` |
| `/spectate` | Oyunun izleyici modunu açar. | | `Commands.UseOthers` |
| `/imcheater` | Hilecilere ne olduğunu kendi üzerinizde dener. | | `Commands.UseOthers` |

## Oyuncular {#characters}

| Komut | Ne yaptığı | RCON | İzin |
| --- | --- | :-: | --- |
| `/tp …` | Işınlar, [aşağıya](#tp) bakın. | ✓ | `Players.TeleportTo`, `Players.Bring`, `Map.TeleportToPoint` |
| `/getpos [player]` | Sizin veya bir oyuncunun nerede durduğunu gösterir. | ✓ | `Map.View` |
| `/hurt <player> <amount> [attacker]` | Can azaltır: `50` gibi bir puan veya `25%` gibi bir oran. | ✓ | `Players.Hurt` |
| `/kill <player> [attacker]` | Bir oyuncuyu öldürür. | ✓ | `Players.Kill` |
| `/give_exp <player> <amount>` | Deneyim verir. | ✓ | `Players.GiveExp` |
| `/givestats <player> [amount]` | Kullanılmamış durum puanı verir. Eksi bir sayı puanları geri alır. | ✓ | `Players.ChangeStatusPoints` |
| `/givetechpoints <player> [amount]` | Teknoloji Puanı verir. | ✓ | `Players.ChangeTechnologyPoints` |
| `/givebosstechpoints <player> [amount]` | Antik Teknoloji Puanı verir. | ✓ | `Players.ChangeAncientPoints` |
| `/learntech <player> <technology>` | Bir teknolojiyi veya `all` ile hepsini öğretir. | ✓ | `Players.LearnTechnology` |
| `/unlearntech <player> <technology>` | Bir teknolojiyi veya `all` ile hepsini geri alır. | ✓ | `Players.ForgetTechnology` |
| `/renameplayer <player> <name>` | Bir oyuncunun adını değiştirir. | ✓ | `Commands.UseOthers` |
| `/setguildleader <player>` | Bir oyuncuyu loncasının lideri yapar. | ✓ | `Guilds.SetRank` |

Şunlar aynısını sizin için yapar ve oyuncu belirtmeniz gerekmez: `/giveme_exp`, `/givemestats`, `/givemetechpoints`, `/givemebosstechpoints`.

## Eşyalar {#items}

| Komut | Ne yaptığı | RCON | İzin |
| --- | --- | :-: | --- |
| `/give <player> <item> [amount]` | Bir eşya verir. | ✓ | `Players.GiveItem` |
| `/giveitems <player> <item>[:<amount>] …` | Birkaç eşya verir, örneğin `Wood:50 Stone:20`. | ✓ | `Players.GiveItem` |
| `/giveme <item> [amount]` | Size bir eşya verir. | | `Players.GiveItem` |
| `/delitem <player> <item> [amount]` | Bir eşyayı siler. `all` hepsini siler. | ✓ | `Players.DeleteItem` |
| `/delitems <player> <item>[:<amount>] …` | Birkaç eşyayı siler. | ✓ | `Players.DeleteItem` |
| `/clearinv <player> <container> …` | `items`, `keyitems`, `armor`, `weapons`, `food`, `dropslot` bölümlerinden birini veya `all` ile hepsini boşaltır. | ✓ | `Players.DeleteItem` |
| `/give_relic <player> <type> [amount]` | Belirli bir [türden](#relics) Lifmunk Figürü verir. | ✓ | `Players.SetRelic` |
| `/giveme_relic <type> [amount]` | Size Lifmunk Figürü verir. | | `Players.SetRelic` |

## Pal'lar {#pals}

| Komut | Ne yaptığı | RCON | İzin |
| --- | --- | :-: | --- |
| `/givepal <player> <Pal> [level]` | Bir Pal verir. | ✓ | `Players.GivePal` |
| `/givemepal <Pal> [level]` | Size bir Pal verir. | | `Players.GivePal` |
| `/givepal_j <player> <template>` | Bir [şablondan](pal-templates.md) Pal verir. | ✓ | `Players.GivePal` |
| `/givemepal_j <template>` | Size bir şablondan Pal verir. | | `Players.GivePal` |
| `/giveegg <player> <egg> <Pal> [level]` | İçinde o Pal'ın bulunduğu bir [yumurta](#eggs) verir. | ✓ | `Players.GiveEgg` |
| `/givemeegg <egg> <Pal> [level]` | Size böyle bir yumurta verir. | | `Players.GiveEgg` |
| `/giveegg_j <player> <egg> <template> [level]` | İçinde şablondan bir Pal bulunan bir yumurta verir. | ✓ | `Players.GiveEgg` |
| `/givemeegg_j <egg> <template> [level]` | Size böyle bir yumurta verir. | | `Players.GiveEgg` |
| `/jetragon`, `/catwaifu` | Size çok güçlü bir Jetragon veya karakterinizi güçlendiren bir Pal verir. | | `Players.GivePal` |
| `/exportpals [player]` | Bir oyuncunun tüm Pal'larını şablon olarak kaydeder. | ✓ | `Commands.UseOthers` |
| `/deletepals <player> [filter]` | Pal'ları siler, [aşağıya](#deletepals) bakın. | ✓ | `Players.DeletePal` |

## Çağırma {#spawning}

| Komut | Ne yaptığı | RCON | İzin |
| --- | --- | :-: | --- |
| `/spawnpal <Pal> [X Y Z] [level]` | Yakınınızda veya belirli bir yerde Pal çağırır. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex <Pal> [X Y Z] [level]` | Aynısını yapar ve kimin ne kadar hasar verdiğini sayar. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_j <template> [X Y Z]` | Bir [şablondan](pal-templates.md) Pal çağırır. | ✓ | `Creative.SpawnPal` |
| `/spawnpal_ex_j <template> [X Y Z]` | Aynısını yapar ve hasarı sayar. | ✓ | `Creative.SpawnPal` |
| `/spawnnpc <NPC> [X Y Z] [level]` | Bir NPC çağırır. | ✓ | `Creative.SpawnNpc` |
| `/summon <file>` | Bir [çağrıyı](summons.md) ödülleriyle birlikte başlatır. | ✓ | `Creative.Summon` |
| `/resetoilrig <rig> [part]` | Petrol kuyularını sıfırlar, [aşağıya](#resetoilrig) bakın. | | `Creative.ResetOilrig` |

## Üsler {#bases}

| Komut | Ne yaptığı | RCON | İzin |
| --- | --- | :-: | --- |
| `/getnearestbase [X Y Z]` | En yakın üssün kime ait olduğunu söyler. | ✓ | `Bases.View` |
| `/gotonearestbase [X Y Z]` | Sizi oraya ışınlar. | | `Map.TeleportToBase` |
| `/killnearestbase [X Y Z]` | Onu yıkar. PalDefender önce üssü kaydeder. | ✓ | `Bases.DestroyBase` |
| `/storebase [meters] [X Y]` | En yakın üssü [kaydeder](bases.md). | ✓ | `Bases.Store` |
| `/storedbases` | En yeni 10 kayıtlı üssü listeler. | ✓ | `Bases.ViewStored` |
| `/putbackbase <number or last> [force]` | Kayıtlı bir üssü geri getirir. | ✓ | `Bases.PutBack` |
| `/placebase <number or last> [degrees] [items] [force]` | Durduğunuz yere loncanız için bir kopya kurar. | | `Bases.PlaceCopy` |
| `/findbases …` | Kimsenin kullanmadığı üsleri bulur, [aşağıya](#findbases) bakın. | ✓ | `Commands.UseOthers` |
| `/exportguilds` | Tüm loncaları `PalDefender/guildexport.json` dosyasına yazar. | ✓ | `Commands.UseOthers` |

## Sunucu {#server}

| Komut | Ne yaptığı | RCON | İzin |
| --- | --- | :-: | --- |
| `/version` | Oyunun ve PalDefender'ın sürümlerini gösterir. | ✓ | `Server.View` |
| `/reloadcfg` | Ayarları, beyaz listeyi ve yasakları yeniden okur. | ✓ | `Commands.UseOthers` |
| `/pgbroadcast <message>` | Sohbette herkese yazar. | ✓ | `Messages.Broadcast` |
| `/alert <message>` | Herkese büyük bir duyuru gösterir. | ✓ | `Messages.Alert` |
| `/send <type> <player> <message>` | Bir oyuncuya yazar: `msg`, `log`, `ilog`, `vilog` veya `alert`. | ✓ | `Messages.SendToPlayer` |
| `/settime <hour>` | Saati ayarlar: `0` ile `23` arası, `day` veya `night`. | ✓ | `Commands.UseOthers` |
| `/togglepvp` | Sunucu yeniden başlatılana kadar PvP'yi açar veya kapatır. | | `Commands.UseOthers` |
| `/setting …` | Çalışan oyunun ayarlarını okur ve değiştirir, [aşağıya](#setting) bakın. | ✓ | `Commands.UseOthers` |
| `/setadmin <player>` | Bir oyuncuyu oyunun yöneticisi yapar veya bu yetkiyi geri alır. Yetki, oyuncu ayrılınca sona erer. | ✓ | `Commands.UseOthers` |
| `/addadminip <address>` | `adminIPs` listesine bir adres ekler. | ✓ | `Commands.UseOthers` |
| `/iwantplayerlist` | Tüm oyuncuların kimliklerini oyunun menüsünde gösterir. | ✓ | `Commands.UseOthers` |
| `/gettechids`, `/getskinids` | Teknolojilerin veya görünümlerin kimliklerini listeler. | ✓ | `Commands.UseOthers` |
| `/getrconcmds` | RCON komutlarını listeler. | yalnızca | |

![Bir uyarı](../../assets/server/alert.webp)

## Kendiniz {#self}

| Komut | Ne yaptığı | İzin |
| --- | --- | --- |
| `/godmode [on or off]` | Hiçbir şey size zarar vermez ve yiyeceğe ihtiyacınız olmaz. | `Cheats.GodMode` |
| `/admingun`, `/agun` | Vurduğu her şeyi yok eden bir silah verir. Öldüğünüzde veya ayrıldığınızda silah kaybolur. Bir sandığın içindekileri de silmek için sandığa çömelerek ateş edin. | `Commands.UseOthers` |
| `/bypass [on or off]` | [Bölgelerin kurallarını ve oyuncu kurallarını](zones-and-rules.md#bypass) sizin için kapatır. | `Zones.Bypass`, `Rules.Bypass` |
| `/adminlogout` | Yönetici haklarınızı sonlandırır. | |

## Bazı komutlar hakkında daha fazlası {#more-about-some-commands}

### /tp {#tp}

| Komut | Kim nereye gider |
| --- | --- |
| `/tp <player>` | Siz, oyuncunun yanına |
| `/tp <player> <player>` | İlk oyuncu, ikincinin yanına |
| `/tp <X> <Y> [Z]` | Siz, haritadaki o yere |
| `/tp <player> <X> <Y> [Z]` | Oyuncu, o yere |
| `/tp home` | Siz, loncanızın en yakın üssüne |
| `/tp oilrig`, `/tp oilrig:Lv60` | Siz, bir petrol kuyusuna: `Lv30`, `Lv55` veya `Lv60` |

`Z` yoksa PalDefender zemini kendisi arar.

### /deletepals {#deletepals}

!!! danger "Filtre yoksa oyuncunun tüm Pal'ları silinir"
    PalDefender'ın anlamadığı bir filtre hiçbir şeyi silmez.

| Filtre | Örnek |
| --- | --- |
| `ID` | `ID Anubis, PinkLizard` |
| `Nick` | `Nick Fluffy` |
| `Gender` | `Gender male` |
| `Level`, `Rank` | `Level>10`, `Rank<=3`, `Level!=50` |
| `Lucky` | `Lucky true` |
| `Passives` | `Passives CraftSpeed_up1,Rare` |
| `Limit` | `Limit 3` en fazla üç tane siler |

```text
/deletepals steam_76561190000000000 ID Anubis Level<20 Limit 3
```

### /resetoilrig {#resetoilrig}

`<rig>` şunlardan biridir: `lv30`, `lv55`, `lv60` veya `all`. `[part]` ise `cannons`, `gastanks`, `enemies` veya `helicopter` olabilir; yazılmazsa bütün kuyu baştan başlar. `/resetoilrig launchers`, açık dünyadaki yıkılmış füze rampalarını yeniden kurar; oyun bunu hiç yapmaz.

Kuyuda bulunan oyuncular yeni bir gaz tankını ancak oradan uzaklaşıp döndükten sonra görür.

### /findbases {#findbases}

```text
/findbases [empty|inactive|unused|all] [days=30] [builds<=5]
/findbases visit inactive days=14
/findbases next
/findbases kill next
```

`visit` sizi bulduğu ilk üsse, `next` bir sonrakine götürür; `kill` ise baktığınız üssü yıkar. Pencere aynısını bir listeyle yapar, [etkin olmayan üsler](bases.md#inactive) bölümüne bakın.

### /setting {#setting}

```text
/setting list death
/setting PalDeathPenaltyTime get
/setting PalDeathPenaltyTime set 10
```

Yalnızca çalışan oyunu değiştirir ve yeniden başlatmadan sonra kaybolur. Oyuncuların oyunları eski değeri gösterebilir. Kalıcı değişiklikler için `PalWorldSettings.ini` dosyasını kullanın.

### Yumurtalar {#eggs}

Bir yumurtanın adı `PalEgg_`, elementi ve `01` ile `05` arasındaki boyutundan oluşur, örneğin `PalEgg_Dragon_05`. Elementler şunlardır: `Normal`, `Fire`, `Water`, `Leaf`, `Electricity`, `Ice`, `Earth`, `Dark` ve `Dragon`.

### Lifmunk Figürleri {#relics}

`CapturePower`, `HungerReduction`, `SwimSpeed`, `FoodDecayReduction`, `JumpPower`, `GliderSpeed`, `ClimbSpeed`, `StatusAilmentResist`, `StaminaReduction`, `SphereHoming`, `ExpBonus`, `RainbowPassiveRate`, `MoveSpeed`
