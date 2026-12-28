# 範例

## curl {#curl}

傳訊息給所有人：

```sh
curl -X POST "http://127.0.0.1:17993/v1/pdapi/messages/broadcast" \
     -H "Authorization: Bearer YOUR_TOKEN" \
     -H "Content-Type: application/json" \
     -d '{"Text": "Happy hour starts now!"}'
```

## Python {#python}

查看誰在線上，並送每人五個蛋糕：

```python
import os
import requests

BASE = "http://127.0.0.1:17993/v1/pdapi/"
HEADERS = {"Authorization": "Bearer " + os.environ["PALDEFENDER_TOKEN"]}


def read(path, **fields):
    answer = requests.get(BASE + path, params=fields, headers=HEADERS, timeout=30).json()
    if "Error" in answer:
        raise RuntimeError(answer["Error"]["Message"])
    return answer


def do(path, **fields):
    answer = requests.post(BASE + path, json=fields, headers=HEADERS, timeout=30).json()
    if "Error" in answer:
        raise RuntimeError(answer["Error"]["Message"])
    return answer


online = [player["Name"] for player in read("players/list")["Players"] if player["Online"]]
print("Online:", ", ".join(online) or "nobody")

if online:
    do("players/give-item", Players="Online", Item="Cake", Amount=5)
    do("messages/alert", Text="A gift: five cakes for everyone!")
```

不要把權杖寫在程式碼裡。像這個範例一樣，放在環境變數中。

## JavaScript {#javascript}

封鎖玩家一天，例如從 Discord 機器人執行：

```js
const base = "http://127.0.0.1:17993/v1/pdapi/";

async function act(path, fields) {
  const response = await fetch(base + path, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${process.env.PALDEFENDER_TOKEN}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify(fields),
  });
  const answer = await response.json();
  if (answer.Error) throw new Error(answer.Error.Message);
  return answer;
}

await act("players/ban", {
  Player: "steam_76561190000000000",
  Reason: "Griefing",
  Minutes: 1440,
});
```

## 每週六的頭目 {#a-boss-every-saturday}

透過 API 建立活動。`Days` 的 64 是星期六，`MinuteOfDay` 的 1200 是伺服器時鐘的 20:00。權杖需要 `REST.Events.Save` 和 `REST.Creative.Summon`。

```json
{
    "Name": "Saturday boss",
    "Enabled": true,
    "MinPlayers": 3,
    "Schedule": { "Rhythm": "Daily", "MinuteOfDay": 1200, "Days": 64 },
    "Steps": [ { "Action": "Summon", "Summon": "ArenaBoss" } ]
}
```
