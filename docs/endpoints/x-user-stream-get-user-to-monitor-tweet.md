# TwitterAPI.io get_user_to_monitor_tweet: the same call on Weir

`GET /oapi/x_user_stream/get_user_to_monitor_tweet`: list the accounts being watched.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/oapi/x_user_stream/get_user_to_monitor_tweet
+ https://api.weirapp.io/compat/twitterapi-io/oapi/x_user_stream/get_user_to_monitor_tweet
```

## Python

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/compat/twitterapi-io/oapi/x_user_stream/get_user_to_monitor_tweet",
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
watched = r.json()["data"]
```

## curl

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/oapi/x_user_stream/get_user_to_monitor_tweet" \
  -H "X-API-Key: $WEIR_API_KEY"
```

## Good to know

- `id_for_user` is the handle in lower case, and `x_user_id` is always `0`.
- `is_monitor_tweet` is `0` while the list is paused, for example after Weir Pro has ended.

## Cost

Free to call. A failed call costs nothing.

## On Weir's own API

For new code, the same job in Weir's own form:

```bash
curl "https://api.weirapp.io/v1/monitors" \
  -H "Authorization: Bearer $WEIR_API_KEY"
```

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/v1/monitors",
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
monitors = r.json()["data"]
```

- A live list is a monitor with `target.kind: "x_accounts"`.

| TwitterAPI.io's field | Weir's field | Note |
| --- | --- | --- |
| `x_user_name` | `target.handles`, with `target.kind: "x_accounts"` | Or `add` at `POST /v1/monitors/{id}/accounts` |
| `id_for_user` | The handle, in `remove` at the same address |  |
| `data[]`, the watched accounts | `target.handles` of the list, from `GET /v1/monitors/{id}` |  |
| New posts as they appeared | New posts in about 5 seconds | Weir Pro, up to 50 accounts |

This page with more detail: [weirapp.io/migrate/twitterapi-io/x-user-stream-get-user-to-monitor-tweet](https://weirapp.io/migrate/twitterapi-io/x-user-stream-get-user-to-monitor-tweet). All endpoints: [docs](../README.md).
