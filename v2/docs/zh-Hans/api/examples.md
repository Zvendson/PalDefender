# 示例

## curl {#curl}

给所有人发消息：

```sh
curl -X POST "http://127.0.0.1:17993/v1/pdapi/messages/broadcast" \
     -H "Authorization: Bearer YOUR_TOKEN" \
     -H "Content-Type: application/json" \
     -d '{"Text": "Happy hour starts now!"}'
```

## Python {#python}

查看谁在线，并给每人五个蛋糕：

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

不要把令牌写进代码。可以像这里一样，把它放在环境变量中。

## JavaScript {#javascript}

封禁一名玩家一天，例如通过 Discord 机器人：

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

## 每周六出现一个首领 {#a-boss-every-saturday}

通过 API 创建活动。`Days` 为 64 表示星期六，`MinuteOfDay` 为 1200 表示服务器时间 20:00。令牌需要 `REST.Events.Save` 和 `REST.Creative.Summon` 权限。

```json
{
    "Name": "Saturday boss",
    "Enabled": true,
    "MinPlayers": 3,
    "Schedule": { "Rhythm": "Daily", "MinuteOfDay": 1200, "Days": 64 },
    "Steps": [ { "Action": "Summon", "Summon": "ArenaBoss" } ]
}
```
