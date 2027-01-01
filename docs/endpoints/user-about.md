# TwitterAPI.io user_about: the same call on Weir

`GET /twitter/user_about`: “About this account”: country, username changes.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/twitter/user_about
+ https://api.weirapp.io/compat/twitterapi-io/twitter/user_about
```

## Python

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/compat/twitterapi-io/twitter/user_about",
    params={"userName": "NASA"},
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
about = r.json()["data"]
```

## curl

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/twitter/user_about?userName=NASA" \
  -H "X-API-Key: $WEIR_API_KEY"
```

## Parameters

| Name | In | Type | Required | Example |
| --- | --- | --- | --- | --- |
| `userName` | query | string | no | `NASA` |

## Good to know

- A protected account can't be read: X shows its details only to accounts it approved.
- A numeric id costs one more profile lookup (2 credits) than a username.

## Cost

1 credit a call + 2 per profile: 3 credits a call. 1,000 profiles cost $0.30 to $0.50, depending on the pack. A failed call costs nothing.

## On Weir's own API

For new code, the same job in Weir's own form:

```bash
curl "https://api.weirapp.io/v1/x/users/NASA/about" \
  -H "Authorization: Bearer $WEIR_API_KEY"
```

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/v1/x/users/NASA/about",
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
about = r.json()["data"]
```

- A protected account is a `404`.
- Identity verification comes as `verificationInfo`.

| TwitterAPI.io's field | Weir's field | Note |
| --- | --- | --- |
| `data.about_profile.account_based_in` | `data.aboutProfile.accountBasedIn` |  |
| `about_profile.location_accurate` | `aboutProfile.locationAccurate` |  |
| `about_profile.source` | `aboutProfile.source` | How it connects to X |
| `about_profile.username_changes` | `aboutProfile.usernameChanges` | `count` and `lastChangedAt` |
| `userName`, `isBlueVerified` | `username`, `verified` |  |
| `id`, `name`, `createdAt`, `protected` | Same names |  |
| `about_profile.learn_more_url`, `affiliate_username` | None |  |

This page with more detail: [weirapp.io/migrate/twitterapi-io/user-about](https://weirapp.io/migrate/twitterapi-io/user-about). All endpoints: [docs](../README.md).
