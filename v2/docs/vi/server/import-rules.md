# Quy tắc nhập

Các quy tắc này cho biết người chơi được mang những Pal nào từ Palbox toàn cầu vào máy chủ của bạn, và chúng được mạnh đến mức nào.

| Tệp trong `PalDefender/Pals/ImportRules` | Dùng để làm gì |
| --- | --- |
| `Default.json` | Quy tắc cho mọi Pal |
| `Anubis.json` | Quy tắc cho một Pal. Tên tệp là [id của Pal](https://paldeck.cc/pals). |
| `ExampleDefault.json`, `ExampleOverride.json` | Các ví dụ. PalDefender không đọc chúng. |

## Một ví dụ {#example}

```json
{
    "PalSelectionMode": "AllowAllExceptBanned",
    "BannedPalIDs": ["JetDragon"],
    "MaxValueLimitAction": "ClampToMaxValues",
    "DisallowedPassivesAction": "RemoveFromPal",
    "DisallowedPassives": ["Legend", "Vampire"],
    "MaxLevel": 50,
    "MaxRank": 5,
    "PalSouls": { "Health": 20, "Attack": 20, "Defense": 20, "CraftSpeed": 20 },
    "IVs": { "Health": 100, "AttackMelee": 100, "AttackShot": 100, "Defense": 100 }
}
```

Ở đây, mọi Pal trừ Jetragon đều được vào. Những gì quá mạnh sẽ bị hạ xuống, và hai kỹ năng bị động sẽ bị gỡ bỏ.

## Mọi trường {#fields}

| Trường | Nó làm gì |
| --- | --- |
| `PalSelectionMode` | `AllowAllExceptBanned` cho phép tất cả trừ `BannedPalIDs`. `AllowOnlyListed` chỉ cho phép `AllowedPalIDs`. Chỉ có trong `Default.json`. |
| `AllowedPalIDs`, `BannedPalIDs` | Các danh sách cho tùy chọn đó. Chỉ có trong `Default.json`. |
| `MaxValueLimitAction` | Điều gì xảy ra với Pal vượt giới hạn: `BlockImport` từ chối nó, `ClampToMaxValues` hạ nó xuống. |
| `MaxLevel`, `MaxRank`, `PalSouls`, `IVs` | Các giới hạn, tối đa 255 |
| `DisallowedPassives` | Những kỹ năng bị động bạn không muốn |
| `DisallowedPassivesAction` | `BlockImport` từ chối Pal, `RemoveFromPal` gỡ bỏ các kỹ năng bị động. |
| `ConditionMode` | `RequirePalCaptureCount` chỉ cho người chơi mang một Pal vào sau khi họ đã bắt đủ số con cùng loài. `None` không đòi hỏi gì. |
| `RequiredCaptureCount` | Số lượng cần bắt |
| `AllowGenderNone` | Pal không có giới tính có được vào không |
| `BanIfPalIsImpossible` | Coi một Pal không thể tồn tại là gian lận |
| `Disabled` | `true` tắt các quy tắc này |

Máy chủ mới không cấm Pal nào. Tệp từ phiên bản cũ vẫn giữ những gì nó cấm.
