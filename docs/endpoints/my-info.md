# TwitterAPI.io my/info: the same call on Weir

`GET /oapi/my/info`: your remaining credits.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/oapi/my/info
+ https://api.weirapp.io/compat/twitterapi-io/oapi/my/info
```

## Python

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/compat/twitterapi-io/oapi/my/info",
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
credits = r.json()["recharge_credits"]
```

## curl

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/oapi/my/info" \
  -H "X-API-Key: $WEIR_API_KEY"
```

## Good to know

- `recharge_credits` is your Weir balance, counted in Weir credits.
- Free to call.

## Cost

Free to call. A failed call costs nothing.

## On Weir's own API

For new code, the same job in Weir's own form:

```bash
curl "https://api.weirapp.io/v1/usage" \
  -H "Authorization: Bearer $WEIR_API_KEY"
```

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/v1/usage",
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
credits = r.json()["data"]["balance"]
```

- `GET /v1/usage` also returns what you can spend now (`available`) and this month's free grant.
- `GET /v1/whoami` names the account and the key's scopes.

| TwitterAPI.io's field | Weir's field | Note |
| --- | --- | --- |
| `recharge_credits` | `data.balance` | Free, referral and bought credits |
| None | `data.available` | The balance less calls in flight |
| None | `data.freeGrant` | This month's free credits |

This page with more detail: [weirapp.io/migrate/twitterapi-io/my-info](https://weirapp.io/migrate/twitterapi-io/my-info). All endpoints: [docs](../README.md).
