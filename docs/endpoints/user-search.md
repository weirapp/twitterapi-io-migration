# TwitterAPI.io user/search: the same call on Weir

`GET /twitter/user/search`: accounts matching a name or keyword.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/twitter/user/search
+ https://api.weirapp.io/compat/twitterapi-io/twitter/user/search
```

## Python

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/compat/twitterapi-io/twitter/user/search",
    params={"query": "NASA"},
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
users = r.json()["users"]
```

## curl

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/twitter/user/search?query=NASA" \
  -H "X-API-Key: $WEIR_API_KEY"
```

## Parameters

| Name | In | Type | Required | Example |
| --- | --- | --- | --- | --- |
| `query` | query | string | no | `NASA` |
| `cursor` | query | string | no |  |

## Good to know

- Pages hold up to 20 accounts, ranked by X's people search.

## Cost

1 credit a call + 1 per account: 21 for 20 accounts. 1,000 accounts cost $0.105 to $0.175, depending on the pack. A failed call costs nothing.

## On Weir's own API

For new code, the same job in Weir's own form:

```bash
curl "https://api.weirapp.io/v1/x/users/search" \
  -H "Authorization: Bearer $WEIR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "NASA", "limit": 20}'
```

```python
import os

import requests

r = requests.post(
    "https://api.weirapp.io/v1/x/users/search",
    json={"query": "NASA", "limit": 20},
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
page = r.json()
users = page["data"]
next_cursor = page["meta"]["nextCursor"]  # None after the last page
```

- The query goes in a `POST` with a JSON body.

| TwitterAPI.io's field | Weir's field | Note |
| --- | --- | --- |
| `users[]`, `has_next_page`, `next_cursor` | `data[]`, `meta.nextCursor` | `null` ends paging |
| `screen_name`, `userName` | `username` |  |
| `followers_count`, `following_count` | `followersCount`, `followingCount` |  |
| `favourites_count`, `statuses_count` | `likeCount`, `statusesCount` |  |
| `profile_image_url_https`, `profile_banner_url` | `profileImageUrl`, `profileBannerUrl` |  |
| `isBlueVerified` | `verified` | The blue check |
| `created_at` | `createdAt` | ISO 8601 |
| `id`, `name`, `description`, `location`, `url`, `protected` | Same names |  |
| `media_tweets_count`, and the profile's link in `url` | `mediaCount`, `website` | With `details=true` |
| `email`, `can_dm` | None |  |

This page with more detail: [weirapp.io/migrate/twitterapi-io/user-search](https://weirapp.io/migrate/twitterapi-io/user-search). All endpoints: [docs](../README.md).
