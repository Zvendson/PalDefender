# Mẫu Pal

Mẫu mô tả một Pal trong một tệp: loài, cấp độ, kỹ năng, kỹ năng bị động và nhiều hơn nữa. Bạn có thể dùng mẫu để tặng Pal, tạo Pal, đặt Pal vào trứng, hoặc làm boss cho một lần [triệu hồi](summons.md).

!!! tip "Dễ hơn làm bằng tay"
    [paldeck.cc/creator](https://paldeck.cc/creator) tạo các tệp này cho bạn. Trong cửa sổ, hộp thoại *Tặng Pal* làm điều tương tự mà không cần tệp nào.

## Cách sử dụng {#use}

1. Lưu tệp trong `PalDefender/Pals/Templates`, ví dụ với tên `ArenaAnubis.json`. Thư mục con trong đó cũng dùng được.
2. Thử nó: `/givemepal_j ArenaAnubis`
3. Dùng nó: `/givepal_j`, `/spawnpal_j`, `/giveegg_j`, một lần triệu hồi hoặc [REST API](../api/index.md).

`/exportpals <player>` lưu các Pal của một người chơi thành mẫu, một khởi đầu tốt để bạn tự làm mẫu.

## Một ví dụ nhỏ {#example}

```json
{
    "PalID": "Anubis",
    "Nickname": "Arena Anubis",
    "Level": 50,
    "PartnerSkillLevel": 1,
    "HP": 3500,
    "SAN": 100,
    "PalSouls": { "Health": 10, "Attack": 10, "Defense": 10, "CraftSpeed": 0 },
    "IVs": { "Health": 80, "AttackMelee": 80, "AttackShot": 80, "Defense": 80 },
    "ActiveSkills": ["SandTornado", "Unique_Anubis_GroundPunch", "RockLance"],
    "Passives": ["Legend", "CraftSpeed_up3"],
    "ExtraWorkSuitabilities": { "Mining": 2 }
}
```

Chỉ cần `PalID`. Những gì bạn bỏ qua sẽ nhận giá trị mặc định của game.

## Mọi trường {#fields}

| Trường | Ý nghĩa |
| --- | --- |
| `PalID` | [Id của Pal](https://paldeck.cc/pals). Nó thường khác với tên của Pal. |
| `UniqueNPCID` | Id của một NPC, để tạo NPC đó |
| `Nickname` | Tên riêng của Pal |
| `SkinId` | Một trang phục. `/getskinids` liệt kê chúng. |
| `Gender` | `Male`, `Female` hoặc `None` |
| `Level`, `Exp` | Cấp độ và kinh nghiệm |
| `Shiny` | `true` làm cho Pal thành Pal may mắn |
| `PartnerSkillLevel` | Cấp độ của kỹ năng đồng đội, ít nhất là 1 |
| `CondensedPals` | Bao nhiêu Pal đã được cô đặc vào nó |
| `FriendshipPoints` | Độ tin cậy của nó |
| `HP`, `SP`, `MP`, `Shield` | Máu, thể lực, mana và khiên. `HP` cũng là lượng máu tối đa của Pal được tạo ra. |
| `Hunger`, `MaxHunger`, `SAN` | Độ no và tinh thần |
| `CraftSpeed`, `Support` | Tốc độ làm việc và hỗ trợ |
| `PalSouls` | Linh hồn: `Health`, `Attack`, `Defense`, `CraftSpeed` |
| `IVs` | Tư chất: `Health`, `AttackMelee`, `AttackShot`, `Defense` |
| `ActiveSkills` | Các [kỹ năng](https://paldeck.cc/skills) nó dùng |
| `LearntSkills` | Những kỹ năng khác mà nó biết |
| `Passives` | Các [kỹ năng bị động](https://paldeck.cc/passives) của nó, bốn trong game thông thường |
| `ExtraWorkSuitabilities` | Cấp độ làm việc cộng thêm, chẳng hạn `"Mining": 2` |
| `DisableWorkPreferences` | Danh sách những việc nó không làm |
| `PhysicalHealth` | `Healthful`, `MinorInjury`, `Severe`, `Dying` |
| `WorkerSick` | `None`, `Cold`, `Sprain`, `Bulimia`, `GastricUlcer`, `Fracture`, `Weakness`, `DepressionSprain`, `DisturbingElement` |

Các loại công việc là `EmitFlame`, `Watering`, `Seeding`, `GenerateElectricity`, `Handcraft`, `Collection`, `Deforest`, `Mining`, `OilExtraction`, `ProductMedicine`, `Cool`, `Transport`, `MonsterFarm`.

## Không hoạt động? {#help}

- Tệp phải là JSON hợp lệ: không có chú thích, không có dấu phẩy sau mục cuối cùng.
- Hãy kiểm tra các id từng chữ cái một.
- Nhật ký cho biết tệp sai ở đâu.
