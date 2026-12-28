# Contoh

## curl {#curl}

Menulis ke semua orang:

```sh
curl -X POST "http://127.0.0.1:17993/v1/pdapi/messages/broadcast" \
     -H "Authorization: Bearer YOUR_TOKEN" \
     -H "Content-Type: application/json" \
     -d '{"Text": "Happy hour starts now!"}'
```

## Python {#python}

Siapa yang online, dan lima kue untuk semuanya:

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

Jangan taruh token di dalam kode. Simpan misalnya di variabel lingkungan seperti di sini.

## JavaScript {#javascript}

Mem-ban pemain selama satu hari, misalnya dari bot Discord:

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

## Bos setiap Sabtu {#a-boss-every-saturday}

Sebuah event lewat API. `Days` 64 adalah Sabtu, dan `MinuteOfDay` 1200 adalah pukul 20.00 menurut jam server. Tokennya membutuhkan `REST.Events.Save` dan `REST.Creative.Summon`.

```json
{
    "Name": "Saturday boss",
    "Enabled": true,
    "MinPlayers": 3,
    "Schedule": { "Rhythm": "Daily", "MinuteOfDay": 1200, "Days": 64 },
    "Steps": [ { "Action": "Summon", "Summon": "ArenaBoss" } ]
}
```
