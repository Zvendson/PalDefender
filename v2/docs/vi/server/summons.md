# Triệu hồi

Triệu hồi là một con boss có vị trí, sức mạnh đặc biệt và phần thưởng. PalDefender đếm xem ai gây bao nhiêu sát thương, và trao cho những người chiến đấu giỏi nhất những gì bạn đã hứa.

![Một lần triệu hồi từ tệp](../../assets/client/summon.mp4)

## Trong ba bước {#steps}

1. Tạo một [mẫu](pal-templates.md) cho boss trong `PalDefender/Pals/Templates`.
2. Lưu tệp triệu hồi trong `PalDefender/Pals/Summons`, ví dụ với tên `ArenaBoss.json`.
3. Bắt đầu bằng `/summon ArenaBoss`, trên trang *Sáng tạo > Triệu hồi* của cửa sổ, hoặc bằng một [sự kiện](events.md).

```json
{
    "PalTemplate": "ArenaAnubis",
    "BossBattleName": "Arena Anubis",
    "X": 230,
    "Y": -486,
    "Z": 4097,
    "SpawnScale": 1.5,
    "DamageTakenMultiplier": 0.75,
    "DisableStatuses": ["Poison", "Burn", "Freeze"],
    "Rewards": {
        "1": { "Drops": [ { "ItemID": "Money", "Count": 50000 }, { "AncientTechnologyPoints": 3 } ] },
        "2": { "Drops": [ { "EXP": { "Min": 10000, "Max": 20000 } } ] },
        "Default": { "Drops": [ { "ItemID": "Money", "Count": 1000, "Chance": 75 } ] }
    }
}
```

`/getpos` hiện tọa độ của nơi bạn đang đứng.

## Boss {#boss}

| Trường | Mặc định | Nó làm gì |
| --- | --- | --- |
| `PalTemplate` | bắt buộc | Mẫu của boss. `HP` trong đó là lượng máu của boss. |
| `X`, `Y`, `Z` | bắt buộc | Nơi nó xuất hiện |
| `BossBattleName` | tên Pal | Tên của nó trong tin nhắn, nhật ký và Discord |
| `Uncapturable` | `false` | Không ai bắt được nó. |
| `CapturableAtHealthPercent` | `15` | Chỉ có thể bắt nó khi máu còn ở tỷ lệ này hoặc thấp hơn. |
| `DisableAI` | `false` | Nó đứng yên. |
| `SpawnScale` | `1` | Kích thước của nó |
| `DamageTakenMultiplier` | `1` | Nó nhận bao nhiêu sát thương. `0.5` là một nửa. |
| `DamageDealtMultiplier` | `1` | Nó gây bao nhiêu sát thương |
| `DisableStatuses` | không có | Những hiệu ứng không có tác dụng với nó, chẳng hạn `Poison`, `Burn`, `Freeze`, `Electrical`, `Stun`, `Sleep` |
| `DisableDamageMeter` | `false` | Không đếm sát thương. Khi đó `Default` được trao cho mọi người đang trực tuyến. |
| `Rewards` | không có | Người chơi nhận được gì |

## Phần thưởng {#rewards}

Khi boss chết hoặc bị bắt, mỗi người chơi đã gây sát thương được xếp hạng. PalDefender tìm phần thưởng của thứ hạng đó, chẳng hạn `"1"`, nếu không có thì lấy `"Default"`. Ai đã rời đi trước đó sẽ không nhận được gì.

![Một trận đấu boss bắt đầu](../../assets/client/boss-battle.mp4)

Mỗi mục trao đúng một thứ:

| Mục | Ví dụ |
| --- | --- |
| Vật phẩm | `{ "ItemID": "Money", "Count": 5000 }` |
| Trứng | `{ "EggID": "PalEgg_Dark_05", "PalTemplate": "RaidReward", "Level": 50 }` |
| Kinh nghiệm | `{ "EXP": 15000 }` |
| Điểm kỹ thuật | `{ "TechnologyPoints": 2 }` |
| Điểm kỹ thuật cổ đại | `{ "AncientTechnologyPoints": 1 }` |

- Thay cho một con số, bạn cũng có thể dùng một khoảng: `{ "Min": 100, "Max": 250 }`.
- `"Chance": 30` trao mục đó trong 30 trên 100 trường hợp, được gieo riêng cho từng người chơi.

## Chiến lợi phẩm ngẫu nhiên {#pools}

`Drops` gieo riêng từng mục. Với `Pools`, phần thưởng còn có thể chọn từ một nhóm:

```json
"1": {
    "Drops": [ { "ItemID": "Money", "Count": 10000 } ],
    "Pools": [
        {
            "Mode": "OneOf",
            "Chance": 35,
            "Entries": [
                { "ItemID": "AncientArmor", "Weight": 5 },
                { "ItemID": "AncientHelmet", "Weight": 5 },
                { "EggID": "PalEgg_Dark_05", "PalTemplate": "RaidReward", "Weight": 1 }
            ]
        },
        {
            "Mode": "Pick",
            "Rolls": 2,
            "Unique": false,
            "Entries": [
                { "ItemID": "Money", "Count": 5000, "Weight": 3 },
                { "ItemID": "AssaultRifleBullet", "Count": 100, "Weight": 1 }
            ]
        }
    ]
}
```

| `Mode` | Trao những gì |
| --- | --- |
| `OneOf` | Một mục. `Weight` cho biết khả năng xuất hiện của từng mục: 5 xuất hiện thường xuyên gấp năm lần 1. |
| `Pick` | Số mục bằng `Rolls`, chọn theo `Weight`. Với `"Unique": false`, một mục có thể xuất hiện nhiều lần. |
| `All` | Mọi mục |
| `Independent` | Từng mục theo `Chance` riêng |

`Chance` của nhóm cho biết nhóm trao gì đó thường xuyên đến mức nào. Nếu không có, nhóm luôn trao. Một mục cũng có thể có `Unique` riêng, ví dụ cho tiền được phép xuất hiện hai lần trong một nhóm mà các mục khác thì không.

## Kiểm tra lại {#check}

- Trước tiên hãy thử mẫu: `/givemepal_j ArenaAnubis`
- Nhật ký nêu các lỗi, và cả những trường không có tác dụng ở vị trí của chúng, chẳng hạn `Weight` trong `Drops`.
- `HealthMultiplier` và `HPMultiplier` không còn nữa. Hãy đặt `HP` trong mẫu.
- Boss bị hạ quá nhanh? Trước tiên hãy tăng `HP`, sau đó giảm `DamageTakenMultiplier`.
