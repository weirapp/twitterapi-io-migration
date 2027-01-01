# TwitterAPI.io user/followings: the same call on Weir

`GET /twitter/user/followings`: accounts an account follows.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/twitter/user/followings
+ https://api.weirapp.io/compat/twitterapi-io/twitter/user/followings
```

## Python

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/compat/twitterapi-io/twitter/user/followings",
    params={"userName": "NASA"},
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
following = r.json()["followings"]
```

## curl

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/twitter/user/followings?userName=NASA" \
  -H "X-API-Key: $WEIR_API_KEY"
```

## Parameters

| Name | In | Type | Required | Example |
| --- | --- | --- | --- | --- |
| `userName` | query | string | yes | `NASA` |
| `cursor` | query | string | no |  |
| `pageSize` | query | integer | no | accepted, without effect |

## Good to know

- X picks the page size, about 70, so `pageSize` is accepted and ignored.

## Cost

1 credit a call + 1 per account, + 2 on the first page: 73 for a first page of 70 accounts. 1,000 accounts cost $0.102 to $0.169, depending on the pack. A failed call costs nothing.

## On Weir's own API

For new code, the same job in Weir's own form:

```bash
curl "https://api.weirapp.io/v1/x/users/NASA/following" \
  -H "Authorization: Bearer $WEIR_API_KEY"
```

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/v1/x/users/NASA/following",
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
page = r.json()
following = page["data"]
next_cursor = page["meta"]["nextCursor"]  # None after the last page
```

- The path is `/following`, without the s.

| TwitterAPI.io's field | Weir's field | Note |
| --- | --- | --- |
| `followings[]`, `has_next_page`, `next_cursor` | `data[]`, `meta.nextCursor` | `null` ends paging |
| `screen_name`, `userName` | `username` |  |
| `followers_count`, `following_count` | `followersCount`, `followingCount` |  |
| `favourites_count`, `statuses_count` | `likeCount`, `statusesCount` |  |
| `profile_image_url_https`, `profile_banner_url` | `profileImageUrl`, `profileBannerUrl` |  |
| `isBlueVerified` | `verified` | The blue check |
| `created_at` | `createdAt` | ISO 8601 |
| `id`, `name`, `description`, `location`, `url`, `protected` | Same names |  |
| `media_tweets_count`, and the profile's link in `url` | `mediaCount`, `website` | With `details=true` |
| `email`, `can_dm` | None |  |

This page with more detail: [weirapp.io/migrate/twitterapi-io/user-followings](https://weirapp.io/migrate/twitterapi-io/user-followings). All endpoints: [docs](../README.md).
