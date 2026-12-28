# Pengaturan

Semua pengaturan ada di `PalDefender/Config.json`. PalDefender membuat berkas ini saat pertama kali dijalankan dan menambahkan pengaturan baru dengan nilai bawaannya setelah pembaruan. Nilai yang kamu atur tidak pernah diubah.

- **Di dalam game**: *Pengaturan server* di jendela. Perubahan langsung berlaku.
- **Di dalam berkas**: simpan, lalu tulis `/reloadcfg` di obrolan atau lewat RCON. Server boleh tetap berjalan.

![Pengaturan di jendela](../../assets/client/server-settings.png)

!!! note "Tanda di dalam tabel"
    :material-key: Awalnya hanya pemilik yang boleh mengubahnya. :material-restart: Server perlu dimulai ulang.

Jika PalDefender tidak bisa membaca berkasnya, misalnya karena ada koma yang kurang, PalDefender menyebutkannya di log, tetap memakai pengaturan sebelumnya, dan tidak menyentuh berkas itu. Perbaiki lalu tulis `/reloadcfg`. JSON tidak mengenal komentar dan tidak boleh ada koma setelah entri terakhir.

## Hukuman dan peringatan {#punishments}

| Pengaturan | Bawaan | Yang dilakukannya |
| --- | --- | --- |
| `shouldWarnCheaters` | `true` | Memberi tahu pemain di obrolan bahwa mereka ketahuan curang. |
| `shouldWarnCheatersReason` | `false` | Juga memberi tahu mereka apa yang membuat mereka ketahuan. |
| `shouldKickCheaters` | `true` | Mengeluarkan pemain yang ketahuan curang. |
| `shouldBanCheaters` | `false` | Memban pemain yang ketahuan curang. |
| `shouldIPBanCheaters` | `false` | Memban alamat IP pemain yang ketahuan curang. Yang lain di alamat yang sama ikut diban. |
| `allowPlayerReports` | `true` | Membolehkan pemain melaporkan orang lain ke admin dengan /report di obrolan. |
| `warningsUntilKick` | `0` | Mulai dari jumlah peringatan admin ini, setiap peringatan baru juga mengeluarkan pemain. 0 berarti tidak pernah. |
| `warningsUntilBan` | `0` | Mulai dari jumlah peringatan admin ini, setiap peringatan baru juga memblokir pemain. 0 berarti tidak pernah. |
| `warningBanMinutes` | `0` | Berapa lama pemblokiran karena terlalu banyak peringatan berlaku, dalam menit. 0 berarti selamanya. |

## Pemeriksaan cheat {#checks}

| Pengaturan | Bawaan | Yang dilakukannya |
| --- | --- | --- |
| `itemSpawnDetectionEnabled` | `true` | Mendeteksi pemain yang membuat item dari ketiadaan. |
| `itemDupeDetectionEnabled` | `true` | Mencegah memindahkan atau membeli item berjumlah negatif, yang menggandakannya. |
| `inventoryProtectionEnabled` | `true` | Mencegah pemain mengambil atau menghancurkan item pemain lain. |
| `containerAccessDetectionEnabled` | `true` | Mendeteksi pemain yang merogoh wadah yang bukan miliknya. |
| `fleaMarketDetectionEnabled` | `true` | Mendeteksi cheat di pasar loak. |
| `fishingDetectionEnabled` | `true` | Mencegah menangkap ikan tanpa memancingnya dan memakai umpan milik orang lain. |
| `palAccessDetectionEnabled` | `true` | Mencegah mengambil, memindahkan, melepaskan, atau menjual Pal milik pemain lain. |
| `impersonationDetectionEnabled` | `true` | Mencegah permintaan atas nama pemain lain dan penunjukan Guild Master tanpa menjadi Guild Master. |
| `malformedRequestDetectionEnabled` | `true` | Mencegah permintaan dengan nilai yang dapat membuat server crash. |
| `rewardDetectionEnabled` | `true` | Mencegah mengambil hadiah emote yang tidak diberikan NPC mana pun, dan memesan ikan tanpa membayar. |
| `attackSkillDetectionEnabled` | `true` | Mencegah memberi Pal skill serangan yang belum dipelajari, atau lebih banyak dari yang muat. |
| `baseCampDupeDetectionEnabled` | `true` | Mencegah membangun di tepi paling luar markas, yang menggandakan item. |
| `flyDetectionEnabled` | `true` | Mendeteksi pemain yang terbang tanpa Pal untuk ditunggangi. |
| `interactionDistanceDetectionEnabled` | `true` | Mendeteksi pemain yang mengambil atau memakai benda yang terlalu jauh. |
| `lockedRecipeDetectionEnabled` | `true` | Mencegah membuat sesuatu yang belum dibuka pemain. |
| `workbenchRecipeDetectionEnabled` | `true` | Mencegah resep di meja kerja yang tidak memilikinya. |
| `techPointDetectionEnabled` | `true` | Mencegah membuka teknologi tanpa poin yang cukup. |
| `palSphereDetectionEnabled` | `true` | Mendeteksi pemain yang melempar Pal Sphere yang tidak mereka punya. |
| `illegalSphereDetectionEnabled` | `true` | Mendeteksi pemain yang memakai Pal Sphere yang tidak bisa didapat di game. |
| `palStatsDetectionEnabled` | `true` | Mendeteksi pemain yang menaikkan statistik Pal dengan cara yang tidak diizinkan game. |
| `punishIllegalPalStats` | `true` | Juga menghukum mereka. Jika dinonaktifkan, hanya ditulis ke log. |
| `surgeryDetectionEnabled` | `true` | Mencegah operasi pada Pal tanpa bicara dengan dokter. |
| `punishSurgeryExploit` | `true` | Juga menghukum pemain yang mencoba operasi tanpa dokter. Jika dinonaktifkan, hanya ditulis ke log. |
| `debugFunctionDetectionEnabled` | `true` | Mendeteksi pemain yang memakai fungsi game untuk developer. |
| `forgedDamageDetectionEnabled` | `true` | Mendeteksi kerusakan dan pembunuhan yang hanya diklaim pemain. |
| `pvpDetectionEnabled` | `true` | Mendeteksi kerusakan pada pemain lain dan Pal mereka saat server tidak mengizinkannya. |
| `liftDetectionEnabled` | `true` | Mencegah pemain mengangkat pemain lain dan Pal mereka. |
| `dismantleDetectionEnabled` | `true` | Mencegah pemain membongkar bangunan orang lain. |
| `renameDetectionEnabled` | `true` | Mencegah pemain mengganti nama pemain lain. |
| `doubleLoginDetectionEnabled` | `true` | Menolak akun bergabung jika sudah ada di server. |

## Stamina, kerusakan, dan Amunisi {#stamina}

| Pengaturan | Bawaan | Yang dilakukannya |
| --- | --- | --- |
| `staminaCheatDetectionEnabled` | `true` | Mendeteksi pemain yang Staminanya tidak pernah berkurang. |
| `staminaCheatDetectionThresholdSeconds` | `5` | Berapa detik hal itu harus berlangsung sebelum dihitung sebagai cheat. |
| `damageCheatDetectionEnabled` | `true` | Mendeteksi pemain yang memberikan kerusakan lebih besar dari kemampuannya. |
| `damageCheatDetectionTolerancePercent` | `25` | Berapa persen di atas batas yang masih diloloskan. |
| `damageCheatDetectionWeaponBasePowerMultiplier` | `3` | Berapa kali lipat kekuatan senjata yang boleh dimiliki sebuah serangan. |
| `ammoCheatDetectionEnabled` | `true` | Mendeteksi Senjata dengan amunisi yang mustahil. |

## Mengambil dari jauh {#picking-up}

| Pengaturan | Bawaan | Yang dilakukannya |
| --- | --- | --- |
| `antiVacuumEnabled` | `true` | Mencegah pemain mengambil benda dari jauh. |
| `antiVacuumMaxPickupDistance` | `800` | Seberapa jauh sesuatu boleh berada agar dapat diambil. 100 sama dengan satu meter. |
| `antiVacuumBlockAutoPickup` | `true` | Memeriksa item di tanah. |
| `antiVacuumBlockRelicObtain` | `true` | Memeriksa Patung Lifmunk di dunia. |
| `antiVacuumBlockNoteObtain` | `true` | Memeriksa catatan di dunia. |
| `antiVacuumBlockEggPickup` | `true` | Mencegah mengambil telur secara otomatis. |
| `antiVacuumShowBlockMessage` | `true` | Memberi tahu pemain bahwa mereka terlalu jauh. |
| `antiVacuumBlockMessage` | sebuah teks | Yang mereka baca saat terlalu jauh. |

## Siapa yang boleh bergabung {#joining}

| Pengaturan | Bawaan | Yang dilakukannya |
| --- | --- | --- |
| `useWhitelist` :material-key: | `false` | Hanya mengizinkan pemain di whitelist untuk bergabung. |
| `whitelistMessage` | sebuah teks | Yang dibaca pemain yang tidak ada di whitelist. |
| `bannedNames` :material-key: | `anquan666`, `Goldberg` | Menolak pemain bergabung jika namanya berisi salah satu teks ini. Huruf kapital diperhitungkan. |
| `uniquePlayerNames` | `true` | Mencegah dua pemain memiliki nama yang sama, huruf besar maupun kecil. Yang bergabung dengan nama terpakai mendapat angka di belakangnya. |
| `reservedNames` | [sebuah daftar](moderation.md#names) | Nama yang tidak boleh dipakai pemain, huruf besar atau kecil; * berarti apa saja. Siapa pun yang masuk dengan nama itu dinamai Player dan sebuah angka. Tidak ada yang bisa memakai nama PalDefender, juga tanpa daftar ini. |

## Obrolan dan teks {#texts}

| Pengaturan | Bawaan | Yang dilakukannya |
| --- | --- | --- |
| `language` | `en` | Bahasa yang digunakan PalDefender di obrolan dan untuk pemain. Berkas log tetap dalam bahasa Inggris. |
| `chatSenderName` | `PalDefender` | Nama yang dipakai PalDefender untuk menulis di obrolan. Game menampilkan SYSTEM dengan warna biru dan nama lain dengan warna putih, dan pesan panjang datang dalam beberapa bagian dengan nama lain. |
| `MOTD` | tiga baris | Yang dibaca pemain di obrolan saat bergabung, baris demi baris. {PlayerName} dan {ServerName} akan diisi. |
| `bannedChatWords` | `mmoexp`, `mm0exp` | Menahan pesan obrolan yang berisi salah satu kata ini. Admin game boleh menulisnya. |
| `allowWhispers` | `true` | Pemain bisa saling menulis secara pribadi dengan /w dan membalas dengan /r. Admin bisa membacanya di riwayat. |
| `hideChatFromOthers` | `true` | Mengirim obrolan Guild, obrolan untuk pemain di sekitar, dan pesan pribadi hanya kepada pemain yang boleh membacanya. Tanpa ini, game setiap pemain menerima semua pesan, lalu hanya menyembunyikannya. |
| `chatBypassWait` | `true` | Memungkinkan pemain menulis secepat yang mereka mau. Jika dinonaktifkan, jeda bawaan game tetap berlaku. |
| `chatMessageMaxLen` | `128` | Seberapa panjang satu baris dalam obrolan. PalDefender memecah baris yang lebih panjang menjadi beberapa bagian secara otomatis, dan tidak menerima perintah yang lebih panjang. |

## Pengumuman di obrolan {#announcements}

| Pengaturan | Bawaan | Yang dilakukannya |
| --- | --- | --- |
| `announceConnections` | `false` | Mengumumkan di obrolan siapa yang bergabung dan keluar. |
| `announceAdminConnections` | `false` | Mengumumkannya juga untuk admin. |
| `announcePunishments` | `false` | Mengumumkan di obrolan siapa yang dikeluarkan atau diblokir karena curang. |
| `announcePlayerDeaths` | `false` | Mengumumkan di obrolan siapa yang mati, dan bagaimana. |
| `announceOpenOilrigBoxes` | `false` | Mengumumkan di obrolan siapa yang membuka peti terakhir Rig Minyak. |
| `announceHelicopterKills` | `false` | Mengumumkan di obrolan siapa yang menjatuhkan helikopter Rig Minyak. |
| `announcePlayerSummons` | `false` | Mengumumkan di obrolan Bos Serangan apa yang dipanggil pemain. |
| `announceAdminSummons` | `false` | Mengumumkan di obrolan Pal apa yang dimunculkan admin, dan di mana. |
| `announceAdminSummonsKill` | `true` | Mengumumkan di obrolan siapa yang membunuh Pal yang dimunculkan admin. |

## Aturan game {#rules}

| Pengaturan | Bawaan | Yang dilakukannya |
| --- | --- | --- |
| `blockEmergencyRespawn` | `true` | Mematikan respawn darurat di menu game. |
| `palStatsMaxRank` | `-1` | Seberapa jauh pemain boleh menaikkan stat Pal. 0 berarti tidak sama sekali, -1 berarti sejauh yang diizinkan game. |
| `bannedBaseWorkers` | `KingWhale`, `BOSS_KingWhale`, `BOSS_KingWhale_otomo` | ID Pal yang tidak bisa bekerja di Markas. Varian, seperti Pal Alfa, memerlukan entri sendiri. |
| `oilrigChestLockSeconds` | `300` | Berapa detik hanya guild yang menjatuhkan helikopter boleh membuka peti terakhir rig minyak besar. 0 berarti tanpa kunci. |
| `droppedPalPickupRange` | `99999` | Seberapa jauh Pal yang dijatuhkan boleh berada agar dapat diambil. 100 sama dengan satu meter. |
| `treeHitPauseSeconds` | `0.1` | Berapa detik harus berlalu di antara dua pukulan pada pohon. |
| `pvpMaxToBuildingDamage` | `100` | Kerusakan terbesar yang ditimbulkan satu pukulan pada bangunan milik orang lain. 0 berarti tidak ada. |

## Riwayat pemain {#history}

| Pengaturan | Bawaan | Yang dilakukannya |
| --- | --- | --- |
| `keepHistory` :material-key: :material-restart: | `true` | Menyimpan apa yang dilakukan pemain dan admin. |
| `keepHistoryDays` :material-key: :material-restart: | `90` | Berapa hari itu disimpan; yang lebih lama dihapus. 0 berarti selamanya. |
| `recordPositions` :material-key: | `true` | Menyimpan lokasi pemain, untuk jejak dan peta panas di peta. Riwayat harus aktif. |
| `keepPositionsDays` :material-key: :material-restart: | `7` | Berapa hari lokasi pemain disimpan, tetapi tidak lebih lama dari riwayat lainnya. 32 pemain yang tidak pernah beristirahat menghabiskan 6 MB per hari. |
| `shareChatHistory` | `true` | Membolehkan setiap pemain dengan PalDefender Client membaca obrolan global, bukan hanya admin. |
| `shareChatSinceFirstJoin` | `true` | Mereka hanya membaca apa yang ditulis sejak pertama kali bergabung. |

## Berkas log {#logs}

| Pengaturan | Bawaan | Yang dilakukannya |
| --- | --- | --- |
| `logChat` | `true` | Menulis obrolan ke log. |
| `logPlayerLogins` | `true` | Menulis ke log siapa yang bergabung dan keluar. |
| `logPlayerDeaths` | `true` | Menulis ke log siapa yang mati, dan bagaimana. |
| `logPlayerBuildings` | `true` | Menulis ke log apa yang dibangun dan dibongkar pemain. |
| `logPlayerSummons` | `true` | Menulis ke log bos Serangan apa yang dipanggil pemain. |
| `logPlayerCaptures` | `true` | Menulis ke log Pals apa saja yang ditangkap pemain. |
| `logCraftings` | `true` | Menulis ke log apa yang dibuat pemain. |
| `logTechUnlocks` | `true` | Menulis ke log teknologi apa yang dibuka pemain. |
| `logFleaMarket` | `true` | Menulis ke log apa yang dijual dan dibeli di pasar loak. |
| `logOpenOilrigBoxes` | `true` | Menulis ke log siapa yang membuka peti rig minyak. |
| `logHelicopterKills` | `true` | Menulis ke log siapa yang menjatuhkan helikopter rig minyak. |
| `logPlayerDamage` | `false` | Menulis kerusakan yang diberikan pemain ke log. Ini sangat banyak. |
| `logSummonDamage` | `true` | Menulis setiap pukulan pada dan oleh Pal yang dimunculkan ke berkas tersendiri. |
| `logAllDamage` | `false` | Menulis setiap pukulan pada siapa pun ke berkas tersendiri. Di server ramai, ini sangat banyak. |
| `logPlayerIP` | `true` | Menulis alamat IP pemain di samping namanya. |
| `logPlayerUID` | `false` | Menulis PlayerUId pemain di samping namanya. |
| `savePlayerIPs` | `true` | Menyimpan alamat IP pemain di Players.json. |
| `logRCON` | `false` | Menulis perintah yang datang lewat RCON ke log. |
| `logNetworking` | `false` | Menulis apa yang diminta game pemain dari server ke berkas tersendiri. Ini sangat banyak. |
| `logNetworkingToConsole` | `true` | Juga menampilkannya di konsol server. |

## Webhook Discord {#webhooks}

| Pengaturan | Bawaan | Yang dilakukannya |
| --- | --- | --- |
| `PalWebhooks.webhookURL_Chat` :material-key: | kosong | Tempat PalDefender mengirim obrolan. |
| `PalWebhooks.webhookURL_GuildChat` :material-key: | kosong | Tempat PalDefender mengirim obrolan Guild. |
| `PalWebhooks.webhookURL_Commands` :material-key: | kosong | Tempat PalDefender mengirim perintah yang dipakai. |
| `PalWebhooks.webhookURL_Deaths` :material-key: | kosong | Tempat PalDefender mengirim siapa yang mati. |
| `PalWebhooks.webhookURL_JoinLeave` :material-key: | kosong | Tempat PalDefender mengirim siapa yang bergabung dan keluar. |
| `PalWebhooks.webhookURL_Summons` :material-key: | kosong | Tempat PalDefender mengirim apa yang dipanggil. |
| `PalWebhooks.webhookURL_Oilrig` :material-key: | kosong | Tempat PalDefender mengirim kejadian di Rig Minyak. |
| `PalWebhooks.webhookURL_AntiCheats` :material-key: | kosong | Tempat PalDefender mengirim siapa yang ketahuan curang. |

## Perintah admin {#commands}

| Pengaturan | Bawaan | Yang dilakukannya |
| --- | --- | --- |
| `useAdminWhitelist` :material-key: | `true` | Hanya menerima perintah admin di obrolan dari alamat IP admin. |
| `adminIPs` :material-key: | `127.0.0.1` | Alamat IP admin. |
| `adminAutoLogin` :material-key: | `false` | Menjadikan siapa pun yang bergabung dari alamat IP admin sebagai admin game, tanpa kata sandi. |
| `allowGodmodeOnehit` :material-key: | `false` | Admin dalam godmode membunuh dengan satu pukulan. |
| `preventAdminPasswordInChat` :material-key: | `true` | Menahan pesan obrolan yang berisi kata sandi admin server. |

## Server dan RCON {#server}

| Pengaturan | Bawaan | Yang dilakukannya |
| --- | --- | --- |
| `exitServerOnStartupFailure` :material-restart: | `true` | Menghentikan server jika PalDefender tidak bisa mulai, agar server tidak pernah berjalan tanpa perlindungan. |
| `RCONTimeout` | `31` | Setelah berapa detik tanpa perintah koneksi RCON ditutup. |
| `RCONbase64` | `false` | Membaca semua yang lewat RCON sebagai Base64 bila bisa dibaca begitu. PalDefender mengenali Base64 juga tanpa ini, jadi hampir tidak pernah diperlukan. |

## Pesan hari ini {#motd}

`MOTD` adalah daftar baris. PalDefender mengisi kata-kata ini:

`{ServerName}`, `{PlayerName}`, `{Difficulty}`, `{DeathPenalty}`, `{IsPvP}`, `{IsHardcore}`, `{FriendlyFire}`, `{ExpRate}`, `{PalCaptureRate}`, `{PalSpawnNumRate}`, `{EnemyDropItemRate}`, `{PalEggDefaultHatchingTime}`, `{DayTimeSpeedRate}`, `{NightTimeSpeedRate}`, `{PalStomachDecreaceRate}`, `{PalStaminaDecreaceRate}`, `{SupplyDropSpan}`, `{BaseCampMaxNumInGuild}`, `{MaxBuildingLimitNum}`, `{AllowGlobalPalboxExport}`, `{AllowGlobalPalboxImport}`

```json
"MOTD": [
    "Welcome {PlayerName} to {ServerName}!",
    "Experience: x{ExpRate}. Have fun!"
]
```

## Bahasa {#languages}

`language` menerima salah satu dari ini: `de`, `en`, `es`, `es-MX`, `fr`, `id`, `it`, `ja`, `ko`, `pl`, `pt-BR`, `ru`, `th`, `tr`, `vi`, `zh-Hans`, `zh-Hant`.

Ini berlaku untuk pesan obrolan, jawaban perintah, alasan kick dan ban, serta REST API. Berkas log dan konsol tetap berbahasa Inggris, begitu juga nama item dan Pal. PalDefender menerjemahkan teks bawaannya sendiri, misalnya `MOTD`, selama kamu tidak mengubahnya.
