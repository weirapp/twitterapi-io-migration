# TwitterAPI.io remove_user_to_monitor_tweet: the same call on Weir

`POST /oapi/x_user_stream/remove_user_to_monitor_tweet`: stop watching an account.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/oapi/x_user_stream/remove_user_to_monitor_tweet
+ https://api.weirapp.io/compat/twitterapi-io/oapi/x_user_stream/remove_user_to_monitor_tweet
```

## Python

```python
import os

import requests

r = requests.post(
    "https://api.weirapp.io/compat/twitterapi-io/oapi/x_user_stream/remove_user_to_monitor_tweet",
    json={"id_for_user": "nasa"},
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
status = r.json()["status"]
```

## curl

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/oapi/x_user_stream/remove_user_to_monitor_tweet" \
  -H "X-API-Key: $WEIR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id_for_user": "nasa"}'
```

## Parameters

| Name | In | Type | Required | Example |
| --- | --- | --- | --- | --- |
| `id_for_user` | body | string | yes | `nasa` |

## Good to know

- The key needs Full access: you choose that when you make it. A key that only reads can list rules, not change them.
- Send the `id_for_user` that `get_user_to_monitor_tweet` gives, or the handle: they are the same.
- An account that is not watched answers 404.

## Cost

Free to call. A failed call costs nothing.

## On Weir's own API

For new code, the same job in Weir's own form:

```bash
curl "https://api.weirapp.io/v1/monitors/MONITOR_ID/accounts" \
  -H "Authorization: Bearer $WEIR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"remove": ["NASA"]}'
```

```python
import os

import requests

r = requests.post(
    "https://api.weirapp.io/v1/monitors/MONITOR_ID/accounts",
    json={"remove": ["NASA"]},
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
monitor = r.json()["data"]
```

- A live list keeps at least one account. Delete the monitor to stop it altogether.

| TwitterAPI.io's field | Weir's field | Note |
| --- | --- | --- |
| `x_user_name` | `target.handles`, with `target.kind: "x_accounts"` | Or `add` at `POST /v1/monitors/{id}/accounts` |
| `id_for_user` | The handle, in `remove` at the same address |  |
| `data[]`, the watched accounts | `target.handles` of the list, from `GET /v1/monitors/{id}` |  |
| New posts as they appeared | New posts in about 5 seconds | Weir Pro, up to 50 accounts |

This page with more detail: [weirapp.io/migrate/twitterapi-io/x-user-stream-remove-user-to-monitor-tweet](https://weirapp.io/migrate/twitterapi-io/x-user-stream-remove-user-to-monitor-tweet). All endpoints: [docs](../README.md).
