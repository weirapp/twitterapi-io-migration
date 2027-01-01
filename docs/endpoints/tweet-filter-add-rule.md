# TwitterAPI.io tweet_filter/add_rule: the same call on Weir

`POST /oapi/tweet_filter/add_rule`: add a filter rule that pushes matching posts.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/oapi/tweet_filter/add_rule
+ https://api.weirapp.io/compat/twitterapi-io/oapi/tweet_filter/add_rule
```

## Python

```python
import os

import requests

r = requests.post(
    "https://api.weirapp.io/compat/twitterapi-io/oapi/tweet_filter/add_rule",
    json={"tag": "nasa", "value": "from:NASA OR from:SpaceX", "interval_seconds": 60},
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
rule_id = r.json()["rule_id"]
```

## curl

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/oapi/tweet_filter/add_rule" \
  -H "X-API-Key: $WEIR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "tag": "nasa",
    "value": "from:NASA OR from:SpaceX",
    "interval_seconds": 60
  }'
```

## Parameters

| Name | In | Type | Required | Example |
| --- | --- | --- | --- | --- |
| `tag` | body | string | yes | `nasa` |
| `value` | body | string | yes | `from:NASA OR from:SpaceX` |
| `interval_seconds` | body | number | no | accepted, without effect |

## Good to know

- A new rule is off until [update_rule](https://weirapp.io/migrate/twitterapi-io/tweet-filter-update-rule) sends `is_effect: 1`, as on TwitterAPI.io.
- The key needs Full access: you choose that when you make it. A key that only reads can list rules, not change them.
- A rule about accounts, such as `from:NASA OR from:SpaceX`, becomes a live list with Weir Pro, $29 a month: up to 50 accounts, each new post in about 5 seconds.
- Every other rule is a search that runs every 15 minutes at the fastest, whatever `interval_seconds` says. That takes any credit pack (2 such rules; 10 from $100 of packs). The free plan runs 1 rule, once a day.
- New tweets go to your webhook as TwitterAPI.io sent them, if you make it with that message format, and to the WebSocket at `wss://api.weirapp.io/compat/twitterapi-io/twitter/tweet/websocket`.

## Cost

Free to create. Each run costs 1 credit plus 1 per new post it stores. A failed call costs nothing.

## On Weir's own API

For new code, the same job in Weir's own form:

```bash
curl "https://api.weirapp.io/v1/monitors" \
  -H "Authorization: Bearer $WEIR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "nasa",
    "target": {"kind": "search", "query": "nasa moon lang:en", "sources": ["x"]},
    "schedule": "15min",
    "startFrom": "now",
    "webhookId": "WEBHOOK_ID"
  }'
```

```python
import os

import requests

r = requests.post(
    "https://api.weirapp.io/v1/monitors",
    json={
        "name": "nasa",
        "target": {"kind": "search", "query": "nasa moon lang:en", "sources": ["x"]},
        "schedule": "15min",
        "startFrom": "now",
        "webhookId": "WEBHOOK_ID",
    },
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
monitor_id = r.json()["data"]["id"]
```

- Not real-time: a search runs every 15 minutes at best, then sends only what is new.
- A 15-minute schedule needs any credit pack (2 such monitors; 10 from $100 of packs). The free plan runs 1 daily or weekly monitor.
- Managing monitors is free. Each run costs 1 credit plus 1 per new post it stores: a 15-minute monitor runs 96 times a day.

| TwitterAPI.io's field | Weir's field | Note |
| --- | --- | --- |
| `rule_id` | The monitor's `id` |  |
| `tag` | `name` |  |
| `value` | `target.query` with `target.kind: "search"`, or `target.handles` with `"x_accounts"` | Accounts live, with Weir Pro |
| `interval_seconds` | `schedule`: `15min`, `hourly`, `daily` or `weekly` | 15 minutes is the fastest; a live list needs none |
| `is_effect`: `1` or `0` | `status`: `active` or `paused` |  |
| Matches pushed to a webhook or websocket | New posts as `monitor.result.created` events, to a webhook or `wss://api.weirapp.io/v1/stream` | Or Slack, Discord, Telegram, RSS |

This page with more detail: [weirapp.io/migrate/twitterapi-io/tweet-filter-add-rule](https://weirapp.io/migrate/twitterapi-io/tweet-filter-add-rule). All endpoints: [docs](../README.md).
