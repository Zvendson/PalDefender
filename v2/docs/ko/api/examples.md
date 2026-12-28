# 예시

## curl {#curl}

모두에게 메시지 보내기:

```sh
curl -X POST "http://127.0.0.1:17993/v1/pdapi/messages/broadcast" \
     -H "Authorization: Bearer YOUR_TOKEN" \
     -H "Content-Type: application/json" \
     -d '{"Text": "Happy hour starts now!"}'
```

## Python {#python}

접속 중인 플레이어를 확인하고 모두에게 케이크 다섯 개 지급하기:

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

토큰은 코드에 직접 넣지 마세요. 여기서처럼 환경 변수에 두세요.

## JavaScript {#javascript}

플레이어를 하루 동안 차단하기(예: Discord 봇에서):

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

## 매주 토요일에 나오는 보스 {#a-boss-every-saturday}

API로 만드는 이벤트입니다. `Days` 64는 토요일이고, `MinuteOfDay` 1200은 서버 시계로 20:00입니다. 토큰에는 `REST.Events.Save`와 `REST.Creative.Summon`이 필요합니다.

```json
{
    "Name": "Saturday boss",
    "Enabled": true,
    "MinPlayers": 3,
    "Schedule": { "Rhythm": "Daily", "MinuteOfDay": 1200, "Days": 64 },
    "Steps": [ { "Action": "Summon", "Summon": "ArenaBoss" } ]
}
```
