# 例

## curl {#curl}

全員にメッセージを送る：

```sh
curl -X POST "http://127.0.0.1:17993/v1/pdapi/messages/broadcast" \
     -H "Authorization: Bearer YOUR_TOKEN" \
     -H "Content-Type: application/json" \
     -d '{"Text": "Happy hour starts now!"}'
```

## Python {#python}

オンラインの人を調べて、全員に Cake を 5 個ずつ配る：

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

トークンはコードに直接書かず、この例のように環境変数に入れてください。

## JavaScript {#javascript}

プレイヤーを 1 日だけ BAN する（Discord ボットなどから）：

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

## 毎週土曜日のボス {#a-boss-every-saturday}

API で作るイベントです。`Days` の 64 は土曜日、`MinuteOfDay` の 1200 はサーバーの時計で 20:00 を表します。トークンには `REST.Events.Save` と `REST.Creative.Summon` が必要です。

```json
{
    "Name": "Saturday boss",
    "Enabled": true,
    "MinPlayers": 3,
    "Schedule": { "Rhythm": "Daily", "MinuteOfDay": 1200, "Days": 64 },
    "Steps": [ { "Action": "Summon", "Summon": "ArenaBoss" } ]
}
```
