# TwitterAPI.io user/followers_ids: the same call on Weir

`GET /twitter/user/followers_ids`: follower ids only, up to 5,000 a page.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/twitter/user/followers_ids
+ https://api.weirapp.io/compat/twitterapi-io/twitter/user/followers_ids
```

## Python

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/compat/twitterapi-io/twitter/user/followers_ids",
    params={"userName": "NASA"},
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
ids = r.json()["ids"]
```

## curl

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/twitter/user/followers_ids?userName=NASA" \
  -H "X-API-Key: $WEIR_API_KEY"
```

## Parameters

| Name | In | Type | Required | Example |
| --- | --- | --- | --- | --- |
| `userName` | query | string | no | `NASA` |
| `userId` | query | string | no |  |
| `count` | query | integer | no | accepted, without effect |
| `cursor` | query | string | no |  |

## Good to know

- About 70 ids a page, not 5,000: Weir reads whole follower profiles, so `count` is accepted and ignored.
- Each id costs 1 credit, about $0.10 to $0.17 per 1,000, and a large account takes many more calls than it did.

## Cost

1 credit a call + 1 per account, + 2 on the first page: 73 for a first page of 70 accounts. 1,000 accounts cost $0.102 to $0.169, depending on the pack. A failed call costs nothing.

## On Weir's own API

For new code, the same job in Weir's own form:

```bash
curl "https://api.weirapp.io/v1/x/users/NASA/followers" \
  -H "Authorization: Bearer $WEIR_API_KEY"
```

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/v1/x/users/NASA/followers",
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
page = r.json()
followers = page["data"]
next_cursor = page["meta"]["nextCursor"]  # None after the last page
```

- You get the whole profiles: take `id` from each.

| TwitterAPI.io's field | Weir's field | Note |
| --- | --- | --- |
| `ids[]` | `[u["id"] for u in data]` | Weir returns whole profiles |
| `screen_name`, `userName` | `username` |  |
| `followers_count`, `following_count` | `followersCount`, `followingCount` |  |
| `favourites_count`, `statuses_count` | `likeCount`, `statusesCount` |  |
| `profile_image_url_https`, `profile_banner_url` | `profileImageUrl`, `profileBannerUrl` |  |
| `isBlueVerified` | `verified` | The blue check |
| `created_at` | `createdAt` | ISO 8601 |
| `id`, `name`, `description`, `location`, `url`, `protected` | Same names |  |
| `media_tweets_count`, and the profile's link in `url` | `mediaCount`, `website` | With `details=true` |
| `email`, `can_dm` | None |  |

This page with more detail: [weirapp.io/migrate/twitterapi-io/user-followers-ids](https://weirapp.io/migrate/twitterapi-io/user-followers-ids). All endpoints: [docs](../README.md).
