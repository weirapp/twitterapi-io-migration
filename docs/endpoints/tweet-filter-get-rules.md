# TwitterAPI.io tweet_filter/get_rules: the same call on Weir

`GET /oapi/tweet_filter/get_rules`: list your filter rules.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/oapi/tweet_filter/get_rules
+ https://api.weirapp.io/compat/twitterapi-io/oapi/tweet_filter/get_rules
```

## Python

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/compat/twitterapi-io/oapi/tweet_filter/get_rules",
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
rules = r.json()["rules"]
```

## curl

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/oapi/tweet_filter/get_rules" \
  -H "X-API-Key: $WEIR_API_KEY"
```

## Good to know

- It lists the rules made at these addresses, with `is_effect` for each. Monitors you made in the dashboard stay out, so a program that tidies up its rules can't delete them.
- `tag`, `value` and `interval_seconds` come back as you sent them.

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

- Up to 25 monitors a page by default; `limit` goes to 100.

| TwitterAPI.io's field | Weir's field | Note |
| --- | --- | --- |
| `rule_id` | The monitor's `id` |  |
| `tag` | `name` |  |
| `value` | `target.query` with `target.kind: "search"`, or `target.handles` with `"x_accounts"` | Accounts live, with Weir Pro |
| `interval_seconds` | `schedule`: `15min`, `hourly`, `daily` or `weekly` | 15 minutes is the fastest; a live list needs none |
| `is_effect`: `1` or `0` | `status`: `active` or `paused` |  |
| Matches pushed to a webhook or websocket | New posts as `monitor.result.created` events, to a webhook or `wss://api.weirapp.io/v1/stream` | Or Slack, Discord, Telegram, RSS |

This page with more detail: [weirapp.io/migrate/twitterapi-io/tweet-filter-get-rules](https://weirapp.io/migrate/twitterapi-io/tweet-filter-get-rules). All endpoints: [docs](../README.md).
