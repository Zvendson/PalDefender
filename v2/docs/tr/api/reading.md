# Okuma

Bu adresler yalnızca okur. `GET` kullanın ve alanları adrese yazın: `players/profile?Player=steam_76561190000000000&Part=Items`

`Player` bir UserId, bir PlayerUId veya çevrimiçi birinin adıdır.

## Oyuncular {#players}

| Adres | Alanlar | Ne yanıt verir |
| --- | --- | --- |
| `players/list` | | Şimdiye kadar görülen her oyuncu |
| `players/find` | `Text`, `Key`, `Limit` | Geçmişteki oyuncular |
| `players/profile` | `Player`, `Part`, `Offset`, `Limit` | Bir profil, çevrimdışıyken de. `Part` şunlardan biridir: `Overview`, `Items`, `Pals`, `Bases` veya `Statistics`. |
| `players/inventory` | `Player` | Çevrimiçi bir oyuncunun eşyaları |
| `players/pals` | `Player` | Oyuncunun Pal'ları |
| `players/technologies` | `Player` | Oyuncunun teknolojileri |
| `players/progression` | `Player` | Seviye, puanlar ve Lifmunk Figürleri |
| `players/notes` | `Player` | Notlar ve uyarılar |
| `bans/overview`, `bans/list` | | Yasaklar ve kayıtlı nedenler veya yalnızca yasaklar |
| `gifts/list` | | Bekleyen hediyeler |
| `reports/list` | | Şikayetler |

## Dünya {#world}

| Adres | Alanlar | Ne yanıt verir |
| --- | --- | --- |
| `map/overview` | `Offline` | Oyuncular, üsler ve bulundukları yerler |
| `map/buildings` | `Base` veya `Near` (`x,y`) ile `Radius` | Yapılar |
| `map/trail` | `Player`, `Since`, `Until`, `Limit` | Bir oyuncunun nerelere gittiği |
| `map/heat` | `Player`, `Kinds`, `Since`, `Until`, `Limit` | Oyuncuların nerede bulunduğu veya bir olayın nerede gerçekleştiği |
| `zones/list`, `rules/list` | | Bölgeler ve oyuncu kuralları |
| `oilrigs/list` | | Petrol kuyularında nelerin yıkıldığı |
| `guilds/list` | | Üyeleri ve üsleriyle loncalar |
| `guilds/details` | `Guild` | Bir lonca hakkında her şey |
| `guilds/storage` | `Guild`, `Container` | Bir loncanın depoları veya birinin içindekiler. `GuildChest` lonca sandığıdır. |
| `items/owners` | `Item` | Bir eşyanın kimde olduğu: çevrimiçi oyuncular ve depolar |
| `items/offline-owners` | `Item` | Aynısı, çevrimdışı oyuncular için |
| `bases/inactive` | `Days` | Belirtilen süre boyunca kimsenin kullanmadığı üsler |
| `bases/cleanup` | | Etkin olmayan üslerin kaldırılmasının ne durumda olduğu |
| `bases/stored` | | Kayıtlı üsler |

## Geçmiş ve sohbet {#history}

| Adres | Alanlar | Ne yanıt verir |
| --- | --- | --- |
| `history/events` | `Player`, `Text`, `Kinds`, `Since`, `Until`, `Before`, `Limit` | Olanlar, en yenisi başta |
| `history/suspects` | | Kimlerin hile yaparken yakalandığı |
| `messages/chat` | `Before`, `Limit` | Genel sohbet |
| `staff-chat/read` | | Ekip sohbeti |
| `undo/list` | | Nelerin geri alınabileceği |

`Kinds`, virgülle ayrılmış olarak şunlardan biri veya birkaçıdır: `Joined`, `Left`, `Chat`, `Command`, `Capture`, `Craft`, `Build`, `Dismantle`, `TechUnlock`, `Death`, `MarketListed`, `MarketBought`, `MarketCancelled`, `LevelUp`, `Summon`, `OilrigBox`, `HelicopterKill`, `AdminAction`.

Zamanlar, 1970'ten bu yana geçen saniye olarak verilir.

## Sunucu {#server}

| Adres | Alanlar | Ne yanıt verir |
| --- | --- | --- |
| `server/status` | | Oyuncular, kare hızı, gün ve saat, çalışma süresi, sürümler |
| `server/version` | | PalDefender sürümü |
| `server/catalog` | | Tüm eşyaların, Pal'ların, NPC'lerin ve Lifmunk Figürlerinin kimlikleri ve adları |
| `creative/list` | | Kitler ve çağrılar |
| `events/list` | | Etkinlikler ve her birinin bir sonraki çalışma zamanı |
| `admins/list` | | Yöneticiler, roller ve açık davetler |
| `settings/list` | | Ayarlar. Webhook'lar için yalnızca ayarlanıp ayarlanmadıkları gösterilir. |
| `whitelist/list` | | Beyaz liste |
