# TwitterAPI.io add_user_to_monitor_tweet: the same call on Weir

`POST /oapi/x_user_stream/add_user_to_monitor_tweet`: watch an account for new posts.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/oapi/x_user_stream/add_user_to_monitor_tweet
+ https://api.weirapp.io/compat/twitterapi-io/oapi/x_user_stream/add_user_to_monitor_tweet
```

## Python

```python
import os

import requests

r = requests.post(
    "https://api.weirapp.io/compat/twitterapi-io/oapi/x_user_stream/add_user_to_monitor_tweet",
    json={"x_user_name": "NASA"},
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
status = r.json()["status"]
```

## curl

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/oapi/x_user_stream/add_user_to_monitor_tweet" \
  -H "X-API-Key: $WEIR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"x_user_name": "NASA"}'
```

## Parameters

| Name | In | Type | Required | Example |
| --- | --- | --- | --- | --- |
| `x_user_name` | body | string | yes | `NASA` |

## Good to know

- The key needs Full access: you choose that when you make it. A key that only reads can list rules, not change them.
- Watching accounts live comes with Weir Pro, $29 a month: up to 50 accounts, each new post, reply, quote or repost in about 5 seconds. Without it, adding an account answers 409.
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
    "name": "Accounts I watch",
    "target": {"kind": "x_accounts", "handles": ["NASA"], "includeReplies": true},
    "webhookId": "WEBHOOK_ID"
  }'
```

```python
import os

import requests

r = requests.post(
    "https://api.weirapp.io/v1/monitors",
    json={
        "name": "Accounts I watch",
        "target": {"kind": "x_accounts", "handles": ["NASA"], "includeReplies": True},
        "webhookId": "WEBHOOK_ID",
    },
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
monitor_id = r.json()["data"]["id"]
```

- A live list comes with Weir Pro, $29 a month: up to 50 accounts, each new post in about 5 seconds.
- Without it, an `x_user` monitor watches one account every 15 minutes at best, with any credit pack.
- Managing monitors is free. A live list costs 1 credit per post and nothing for watching.
- `POST /v1/monitors/{id}/accounts` adds and removes accounts of a list without sending the whole list.

| TwitterAPI.io's field | Weir's field | Note |
| --- | --- | --- |
| `x_user_name` | `target.handles`, with `target.kind: "x_accounts"` | Or `add` at `POST /v1/monitors/{id}/accounts` |
| `id_for_user` | The handle, in `remove` at the same address |  |
| `data[]`, the watched accounts | `target.handles` of the list, from `GET /v1/monitors/{id}` |  |
| New posts as they appeared | New posts in about 5 seconds | Weir Pro, up to 50 accounts |

This page with more detail: [weirapp.io/migrate/twitterapi-io/x-user-stream-add-user-to-monitor-tweet](https://weirapp.io/migrate/twitterapi-io/x-user-stream-add-user-to-monitor-tweet). All endpoints: [docs](../README.md).
