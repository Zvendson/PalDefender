# Ayarlar

Tüm ayarlar `PalDefender/Config.json` dosyasındadır. PalDefender bu dosyayı ilk başlatmada oluşturur ve güncellemeden sonra yeni ayarları varsayılan değerleriyle ekler. Sizin belirlediğiniz bir değeri asla değiştirmez.

- **Oyunda**: pencerede *Sunucu ayarları*. Değişiklikler hemen etkili olur.
- **Dosyada**: dosyayı kaydedin, ardından sohbette veya RCON üzerinden `/reloadcfg` yazın. Sunucu çalışmaya devam edebilir.

![Penceredeki ayarlar](../../assets/client/server-settings.png)

!!! note "Tablolardaki işaretler"
    :material-key: Başlangıçta yalnızca sunucu sahibi değiştirebilir. :material-restart: Sunucunun yeniden başlatılması gerekir.

PalDefender dosyayı okuyamazsa, örneğin bir virgül eksik olduğu için, bunu günlüğe yazar, önceki ayarları korur ve dosyaya dokunmaz. Dosyayı düzeltin ve `/reloadcfg` yazın. JSON'da yorum olmaz ve son kayıttan sonra virgül konmaz.

## Cezalar ve uyarılar {#punishments}

| Ayar | Varsayılan | Ne yaptığı |
| --- | --- | --- |
| `shouldWarnCheaters` | `true` | Oyunculara sohbette hile yaparken yakalandıklarını söyler. |
| `shouldWarnCheatersReason` | `false` | Neyle yakalandıklarını da onlara söyler. |
| `shouldKickCheaters` | `true` | Hile yaparken yakalanan oyuncuları atar. |
| `shouldBanCheaters` | `false` | Hile yaparken yakalanan oyuncuları yasaklar. |
| `shouldIPBanCheaters` | `false` | Hile yaparken yakalanan oyuncuların IP adresini yasaklar. Aynı adresteki diğerleri de yasaklanır. |
| `allowPlayerReports` | `true` | Oyuncuların sohbette /report ile başkalarını yöneticilere bildirmesini sağlar. |
| `warningsUntilKick` | `0` | Bu kadar yönetici uyarısından itibaren her yeni uyarı da oyuncuyu atar. 0 ise asla. |
| `warningsUntilBan` | `0` | Bu kadar yönetici uyarısından itibaren her yeni uyarı da oyuncuyu yasaklar. 0 ise asla. |
| `warningBanMinutes` | `0` | Çok fazla uyarı yüzünden verilen yasağın kaç dakika süreceği. 0 ise kalıcı. |

## Hile denetimleri {#checks}

| Ayar | Varsayılan | Ne yaptığı |
| --- | --- | --- |
| `itemSpawnDetectionEnabled` | `true` | Yoktan eşya üreten oyuncuları yakalar. |
| `itemDupeDetectionEnabled` | `true` | Negatif sayıda eşya taşımayı veya satın almayı engeller; bu eşya kopyalar. |
| `inventoryProtectionEnabled` | `true` | Oyuncuların başkalarının eşyalarını almasını veya yok etmesini engeller. |
| `containerAccessDetectionEnabled` | `true` | Kendilerine ait olmayan depolara erişen oyuncuları yakalar. |
| `fleaMarketDetectionEnabled` | `true` | Bit pazarındaki hileleri yakalar. |
| `fishingDetectionEnabled` | `true` | Balık tutmadan balık almayı ve başkalarının yemini harcamayı engeller. |
| `palAccessDetectionEnabled` | `true` | Başka oyuncuların Pal'larını almayı, taşımayı, serbest bırakmayı veya satmayı engeller. |
| `impersonationDetectionEnabled` | `true` | Başka bir oyuncunun adına istek göndermeyi ve lonca lideri olmadan lonca lideri atamayı engeller. |
| `malformedRequestDetectionEnabled` | `true` | Sunucuyu çökertebilecek değerler içeren istekleri engeller. |
| `rewardDetectionEnabled` | `true` | Hiçbir NPC'nin vermediği ifade ödüllerini almayı ve ödemeden balık sipariş etmeyi engeller. |
| `attackSkillDetectionEnabled` | `true` | Pal'lara öğrenmedikleri veya sığandan fazla saldırı becerisi vermeyi engeller. |
| `baseCampDupeDetectionEnabled` | `true` | Bir üssün en kenarına inşa etmeyi engeller; bu eşya kopyalar. |
| `flyDetectionEnabled` | `true` | Üzerine binip uçacağı bir Pal olmadan uçan oyuncuları yakalar. |
| `interactionDistanceDetectionEnabled` | `true` | Çok uzaktaki şeyleri toplayan veya kullanan oyuncuları yakalar. |
| `lockedRecipeDetectionEnabled` | `true` | Oyuncunun henüz açmadığı şeyleri üretmesini engeller. |
| `workbenchRecipeDetectionEnabled` | `true` | Bir tezgâhta olmayan tariflerin kullanılmasını engeller. |
| `techPointDetectionEnabled` | `true` | Yeterli puan olmadan teknoloji açmayı engeller. |
| `palSphereDetectionEnabled` | `true` | Sahip olmadıkları Pal Kürelerini atan oyuncuları yakalar. |
| `illegalSphereDetectionEnabled` | `true` | Oyunda kimsenin elde edemeyeceği Pal Küreleri kullanan oyuncuları yakalar. |
| `palStatsDetectionEnabled` | `true` | Bir Pal'ın değerlerini oyunun izin vermediği şekilde yükselten oyuncuları yakalar. |
| `punishIllegalPalStats` | `true` | Onları da cezalandırır. Kapalıysa yalnızca günlüğe yazar. |
| `surgeryDetectionEnabled` | `true` | Doktorla konuşmadan pallerde ameliyat yapılmasını engeller. |
| `punishSurgeryExploit` | `true` | Doktor olmadan ameliyat deneyen oyuncuları da cezalandırır. Kapalıysa yalnızca günlüğe yazar. |
| `debugFunctionDetectionEnabled` | `true` | Oyunun geliştiricilere özel işlevlerini kullanan oyuncuları yakalar. |
| `forgedDamageDetectionEnabled` | `true` | Bir oyuncunun yalnızca iddia ettiği hasarı ve öldürmeleri yakalar. |
| `pvpDetectionEnabled` | `true` | Sunucu izin vermezken diğer oyunculara ve pallerine verilen hasarı yakalar. |
| `liftDetectionEnabled` | `true` | Oyuncuların diğer oyuncuları ve Pal'larını kaldırmasını engeller. |
| `dismantleDetectionEnabled` | `true` | Oyuncuların başkalarının yapılarını sökmesini engeller. |
| `renameDetectionEnabled` | `true` | Oyuncuların diğer oyuncuların adını değiştirmesini engeller. |
| `doubleLoginDetectionEnabled` | `true` | Zaten sunucuda olan bir hesabın katılmasını reddeder. |

## Dayanıklılık, hasar ve cephane {#stamina}

| Ayar | Varsayılan | Ne yaptığı |
| --- | --- | --- |
| `staminaCheatDetectionEnabled` | `true` | Dayanıklılığı hiç azalmayan oyuncuları yakalar. |
| `staminaCheatDetectionThresholdSeconds` | `5` | Bunun hile sayılması için kaç saniye sürmesi gerektiği. |
| `damageCheatDetectionEnabled` | `true` | Verebileceğinden fazla hasar veren oyuncuları yakalar. |
| `damageCheatDetectionTolerancePercent` | `25` | Mümkün olanın yüzde kaç üstüne hâlâ izin verileceği. |
| `damageCheatDetectionWeaponBasePowerMultiplier` | `3` | Bir vuruşun silahın gücünün kaç katına çıkabileceği. |
| `ammoCheatDetectionEnabled` | `true` | İmkânsız mermiye sahip silahları yakalar. |

## Uzaktan toplama {#picking-up}

| Ayar | Varsayılan | Ne yaptığı |
| --- | --- | --- |
| `antiVacuumEnabled` | `true` | Oyuncuların uzaktan eşya toplamasını engeller. |
| `antiVacuumMaxPickupDistance` | `800` | Bir şeyin toplanabileceği en büyük uzaklık. 100 bir metredir. |
| `antiVacuumBlockAutoPickup` | `true` | Yerdeki eşyaları denetler. |
| `antiVacuumBlockRelicObtain` | `true` | Dünyadaki heykelleri denetler. |
| `antiVacuumBlockNoteObtain` | `true` | Dünyadaki notları denetler. |
| `antiVacuumBlockEggPickup` | `true` | Yumurtaların otomatik toplanmasını engeller. |
| `antiVacuumShowBlockMessage` | `true` | Oyuncuya çok uzakta olduğunu söyler. |
| `antiVacuumBlockMessage` | bir metin | Çok uzakta olduklarında okudukları. |

## Kimler katılabilir {#joining}

| Ayar | Varsayılan | Ne yaptığı |
| --- | --- | --- |
| `useWhitelist` :material-key: | `false` | Yalnızca beyaz listedeki oyuncuların katılmasına izin verir. |
| `whitelistMessage` | bir metin | Beyaz listede olmayan oyuncuların okuduğu metin. |
| `bannedNames` :material-key: | `anquan666`, `Goldberg` | Adında bu metinlerden biri olan oyuncuların katılmasını reddeder. Büyük harfler önemlidir. |
| `uniquePlayerNames` | `true` | İki oyuncunun, büyük küçük harf fark etmeden, aynı adı taşımasını önler. Alınmış bir adla katılan, sonuna bir sayı alır. |
| `reservedNames` | [bir liste](moderation.md#names) | Büyük küçük harf fark etmeden hiçbir oyuncunun kullanamayacağı adlar; * herhangi bir şey demektir. Bunlardan biriyle katılan kişinin adı Player ve bir sayı olur. PalDefender'ın kendi adını, bu liste olmasa da kimse alamaz. |

## Sohbet ve metinler {#texts}

| Ayar | Varsayılan | Ne yaptığı |
| --- | --- | --- |
| `language` | `en` | PalDefender'ın sohbette ve oyunculara konuştuğu dil. Günlük dosyaları İngilizce kalır. |
| `chatSenderName` | `PalDefender` | PalDefender'ın sohbette yazdığı ad. Oyun SYSTEM adını mavi, diğer adları beyaz gösterir ve başka bir adla uzun mesajlar birkaç parça hâlinde gelir. |
| `MOTD` | üç satır | Oyuncuların katılınca sohbette okuduğu, satır satır. {PlayerName} ve {ServerName} doldurulur. |
| `bannedChatWords` | `mmoexp`, `mm0exp` | Bu kelimelerden birini içeren sohbet mesajlarını engeller. Oyun yöneticileri yazabilir. |
| `allowWhispers` | `true` | Oyuncuların /w ile birbirine fısıldamasını ve /r ile yanıtlamasını sağlar. Yöneticiler bunu geçmişten okuyabilir. |
| `hideChatFromOthers` | `true` | Lonca sohbetini, yakındaki oyuncuların sohbetini ve özel mesajları yalnızca okuyabilecek oyunculara gönderir. Bu olmadan her oyuncunun oyunu mesajların hepsini alır ve yalnızca gizler. |
| `chatBypassWait` | `true` | Oyuncuların istedikleri kadar hızlı yazmasına izin verir. Kapalıysa oyunun bekleme süresi kalır. |
| `chatMessageMaxLen` | `128` | Sohbetteki bir satırın ne kadar uzun olabileceği. PalDefender kendi uzun satırlarını böler ve daha uzun komutları kabul etmez. |

## Sohbetteki duyurular {#announcements}

| Ayar | Varsayılan | Ne yaptığı |
| --- | --- | --- |
| `announceConnections` | `false` | Kimin katılıp ayrıldığını sohbette söyler. |
| `announceAdminConnections` | `false` | Bunu yöneticiler için de söyler. |
| `announcePunishments` | `false` | Kimin hile yüzünden atıldığını veya yasaklandığını sohbette söyler. |
| `announcePlayerDeaths` | `false` | Kimin nasıl öldüğünü sohbette söyler. |
| `announceOpenOilrigBoxes` | `false` | Bir Petrol Kuyusundaki son sandığı kimin açtığını sohbette söyler. |
| `announceHelicopterKills` | `false` | Bir Petrol Kuyusunun helikopterini kimin düşürdüğünü sohbette söyler. |
| `announcePlayerSummons` | `false` | Oyuncuların hangi akın boss'larını çağırdığını sohbette söyler. |
| `announceAdminSummons` | `false` | Yöneticilerin hangi Pal'ları nerede çağırdığını sohbette söyler. |
| `announceAdminSummonsKill` | `true` | Yöneticinin çağırdığı bir Pal'ı kimin öldürdüğünü sohbette söyler. |

## Oyun kuralları {#rules}

| Ayar | Varsayılan | Ne yaptığı |
| --- | --- | --- |
| `blockEmergencyRespawn` | `true` | Oyun menüsündeki acil yeniden doğmayı kapatır. |
| `palStatsMaxRank` | `-1` | Oyuncuların bir Pal'ın istatistiklerini ne kadar artırabileceği. 0 hiç artırılamaz, -1 oyunun izin verdiği kadar. |
| `bannedBaseWorkers` | `KingWhale`, `BOSS_KingWhale`, `BOSS_KingWhale_otomo` | Üste çalışamayan Pal'ların kimlikleri. Alfa Pal'lar gibi varyantların kendilerine ait bir girdisi olmalı. |
| `oilrigChestLockSeconds` | `300` | Büyük bir Petrol Kuyusu'nun son sandığını kaç saniye boyunca yalnızca helikopteri düşüren loncanın açabileceği. 0 ise kilit yok. |
| `droppedPalPickupRange` | `99999` | Bırakılmış bir Pal'ın toplanabileceği en büyük uzaklık. 100 bir metredir. |
| `treeHitPauseSeconds` | `0.1` | Ağaçlara yapılan iki vuruş arasında geçmesi gereken saniye sayısı. |
| `pvpMaxToBuildingDamage` | `100` | Başkalarının yapılarına bir vuruşun verebileceği en fazla hasar. 0 ise hiç. |

## Oyuncu geçmişi {#history}

| Ayar | Varsayılan | Ne yaptığı |
| --- | --- | --- |
| `keepHistory` :material-key: :material-restart: | `true` | Oyuncuların ve yöneticilerin yaptıklarını saklar. |
| `keepHistoryDays` :material-key: :material-restart: | `90` | Bunun kaç gün saklanacağı; daha eskisi silinir. 0 ise süresiz. |
| `recordPositions` :material-key: | `true` | Haritadaki izler ve ısı haritası için oyuncuların nerede olduğunu saklar. Bunun için geçmiş açık olmalıdır. |
| `keepPositionsDays` :material-key: :material-restart: | `7` | Oyuncuların konumlarının kaç gün saklanacağı; ama geçmişin geri kalanından daha uzun değil. Hiç dinlenmeyen 32 oyuncu günde 6 MB yer kaplar. |
| `shareChatHistory` | `true` | Genel sohbeti yalnızca yöneticilerin değil, PalDefender Client kullanan her oyuncunun okumasını sağlar. |
| `shareChatSinceFirstJoin` | `true` | Yalnızca ilk katıldıklarından beri yazılanları okurlar. |

## Günlük dosyaları {#logs}

| Ayar | Varsayılan | Ne yaptığı |
| --- | --- | --- |
| `logChat` | `true` | Sohbeti günlüğe yazar. |
| `logPlayerLogins` | `true` | Kimin katılıp ayrıldığını günlüğe yazar. |
| `logPlayerDeaths` | `true` | Kimin nasıl öldüğünü günlüğe yazar. |
| `logPlayerBuildings` | `true` | Oyuncuların inşa ettiklerini ve söktüklerini günlüğe yazar. |
| `logPlayerSummons` | `true` | Oyuncuların hangi Akın Boss'larını çağırdığını günlüğe yazar. |
| `logPlayerCaptures` | `true` | Oyuncuların hangi Pal'ları yakaladığını günlüğe yazar. |
| `logCraftings` | `true` | Oyuncuların ürettiklerini günlüğe yazar. |
| `logTechUnlocks` | `true` | Oyuncuların hangi Teknolojileri açtığını günlüğe yazar. |
| `logFleaMarket` | `true` | Bit pazarında satılan ve alınanları günlüğe yazar. |
| `logOpenOilrigBoxes` | `true` | Petrol Kuyularının sandıklarını kimin açtığını günlüğe yazar. |
| `logHelicopterKills` | `true` | Petrol Kuyularının helikopterlerini kimin düşürdüğünü günlüğe yazar. |
| `logPlayerDamage` | `false` | Oyuncuların verdiği hasarı günlüğe yazar. Bu çok fazladır. |
| `logSummonDamage` | `true` | Çağrılmış bir Pal'a yapılan ve onun yaptığı her vuruşu ayrı bir dosyaya yazar. |
| `logAllDamage` | `false` | Herkese yapılan her vuruşu ayrı bir dosyaya yazar. Yoğun bir sunucuda bu çok fazladır. |
| `logPlayerIP` | `true` | Oyuncuların IP adresini adlarının yanına yazar. |
| `logPlayerUID` | `false` | Oyuncuların PlayerUId'sini adlarının yanına yazar. |
| `savePlayerIPs` | `true` | Oyuncuların IP adreslerini Players.json'da tutar. |
| `logRCON` | `false` | RCON üzerinden gelen komutları günlüğe yazar. |
| `logNetworking` | `false` | Oyuncu oyunlarının sunucudan istediklerini ayrı bir dosyaya yazar. Bu çok fazladır. |
| `logNetworkingToConsole` | `true` | Sunucu konsolunda da gösterir. |

## Discord webhook'ları {#webhooks}

| Ayar | Varsayılan | Ne yaptığı |
| --- | --- | --- |
| `PalWebhooks.webhookURL_Chat` :material-key: | boş | PalDefender'ın sohbeti gönderdiği yer. |
| `PalWebhooks.webhookURL_GuildChat` :material-key: | boş | PalDefender'ın loncaların sohbetini gönderdiği yer. |
| `PalWebhooks.webhookURL_Commands` :material-key: | boş | PalDefender'ın kullanılan komutları gönderdiği yer. |
| `PalWebhooks.webhookURL_Deaths` :material-key: | boş | PalDefender'ın kimin öldüğünü gönderdiği yer. |
| `PalWebhooks.webhookURL_JoinLeave` :material-key: | boş | PalDefender'ın kimin katılıp ayrıldığını gönderdiği yer. |
| `PalWebhooks.webhookURL_Summons` :material-key: | boş | PalDefender'ın çağrılanları gönderdiği yer. |
| `PalWebhooks.webhookURL_Oilrig` :material-key: | boş | PalDefender'ın Petrol Kuyularında olanları gönderdiği yer. |
| `PalWebhooks.webhookURL_AntiCheats` :material-key: | boş | PalDefender'ın kimin hile yaparken yakalandığını gönderdiği yer. |

## Yönetici komutları {#commands}

| Ayar | Varsayılan | Ne yaptığı |
| --- | --- | --- |
| `useAdminWhitelist` :material-key: | `true` | Sohbette yönetici komutlarını yalnızca yönetici IP adreslerinden kabul eder. |
| `adminIPs` :material-key: | `127.0.0.1` | Yöneticilerin IP adresleri. |
| `adminAutoLogin` :material-key: | `false` | Yönetici IP adresinden katılan herkesi şifresiz oyun yöneticisi yapar. |
| `allowGodmodeOnehit` :material-key: | `false` | Tanrı modundaki yöneticiler tek vuruşta öldürür. |
| `preventAdminPasswordInChat` :material-key: | `true` | Sunucunun yönetici şifresini içeren sohbet mesajlarını engeller. |

## Sunucu ve RCON {#server}

| Ayar | Varsayılan | Ne yaptığı |
| --- | --- | --- |
| `exitServerOnStartupFailure` :material-restart: | `true` | PalDefender başlayamazsa sunucuyu durdurur; böylece sunucu asla korumasız çalışmaz. |
| `RCONTimeout` | `31` | Komut gelmeyen bir RCON bağlantısının kaç saniye sonra kapatılacağı. |
| `RCONbase64` | `false` | RCON üzerinden gelen ve Base64 olarak okunabilen her şeyi Base64 sayar. PalDefender Base64'ü bu olmadan da tanır, bu yüzden neredeyse hiç gerekmez. |

## Günün mesajı {#motd}

`MOTD`, satırlardan oluşan bir listedir. PalDefender şu kelimeleri doldurur:

`{ServerName}`, `{PlayerName}`, `{Difficulty}`, `{DeathPenalty}`, `{IsPvP}`, `{IsHardcore}`, `{FriendlyFire}`, `{ExpRate}`, `{PalCaptureRate}`, `{PalSpawnNumRate}`, `{EnemyDropItemRate}`, `{PalEggDefaultHatchingTime}`, `{DayTimeSpeedRate}`, `{NightTimeSpeedRate}`, `{PalStomachDecreaceRate}`, `{PalStaminaDecreaceRate}`, `{SupplyDropSpan}`, `{BaseCampMaxNumInGuild}`, `{MaxBuildingLimitNum}`, `{AllowGlobalPalboxExport}`, `{AllowGlobalPalboxImport}`

```json
"MOTD": [
    "Welcome {PlayerName} to {ServerName}!",
    "Experience: x{ExpRate}. Have fun!"
]
```

## Diller {#languages}

`language` şunlardan birini alır: `de`, `en`, `es`, `es-MX`, `fr`, `id`, `it`, `ja`, `ko`, `pl`, `pt-BR`, `ru`, `th`, `tr`, `vi`, `zh-Hans`, `zh-Hant`.

Sohbet mesajları, komutların yanıtları, atma ve yasaklama nedenleri ile REST API için geçerlidir. Günlük dosyaları ve konsol İngilizce kalır; eşyaların ve Pal'ların adları da öyle. PalDefender, `MOTD` gibi kendi varsayılan metinlerini siz değiştirmediğiniz sürece çevirir.
