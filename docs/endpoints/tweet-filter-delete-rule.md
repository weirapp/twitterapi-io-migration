# TwitterAPI.io tweet_filter/delete_rule: the same call on Weir

`DELETE /oapi/tweet_filter/delete_rule`: delete a filter rule.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/oapi/tweet_filter/delete_rule
+ https://api.weirapp.io/compat/twitterapi-io/oapi/tweet_filter/delete_rule
```

## Python

```python
import os

import requests

r = requests.delete(
    "https://api.weirapp.io/compat/twitterapi-io/oapi/tweet_filter/delete_rule",
    json={"rule_id": "RULE_ID"},
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
status = r.json()["status"]
```

## curl

```bash
curl -X DELETE "https://api.weirapp.io/compat/twitterapi-io/oapi/tweet_filter/delete_rule" \
  -H "X-API-Key: $WEIR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"rule_id": "RULE_ID"}'
```

## Parameters

| Name | In | Type | Required | Example |
| --- | --- | --- | --- | --- |
| `rule_id` | body | string | yes | `RULE_ID` |

## Good to know

- It deletes rules made at these addresses only. Any other id answers 404.
- The key needs Full access: you choose that when you make it. A key that only reads can list rules, not change them.
- What the rule had found goes with it. To keep that, stop the rule with `is_effect: 0`.

## Cost

Free to call. A failed call costs nothing.

## On Weir's own API

For new code, the same job in Weir's own form:

```bash
curl -X DELETE "https://api.weirapp.io/v1/monitors/MONITOR_ID" \
  -H "Authorization: Bearer $WEIR_API_KEY"
```

```python
import os

import requests

r = requests.delete(
    "https://api.weirapp.io/v1/monitors/MONITOR_ID",
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
```

- To stop a monitor without losing it, `PATCH` its `status` to `paused`.

| TwitterAPI.io's field | Weir's field | Note |
| --- | --- | --- |
| `rule_id` | The monitor's `id` |  |
| `tag` | `name` |  |
| `value` | `target.query` with `target.kind: "search"`, or `target.handles` with `"x_accounts"` | Accounts live, with Weir Pro |
| `interval_seconds` | `schedule`: `15min`, `hourly`, `daily` or `weekly` | 15 minutes is the fastest; a live list needs none |
| `is_effect`: `1` or `0` | `status`: `active` or `paused` |  |
| Matches pushed to a webhook or websocket | New posts as `monitor.result.created` events, to a webhook or `wss://api.weirapp.io/v1/stream` | Or Slack, Discord, Telegram, RSS |

This page with more detail: [weirapp.io/migrate/twitterapi-io/tweet-filter-delete-rule](https://weirapp.io/migrate/twitterapi-io/tweet-filter-delete-rule). All endpoints: [docs](../README.md).
