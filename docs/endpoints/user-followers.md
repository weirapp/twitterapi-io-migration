# TwitterAPI.io user/followers: the same call on Weir

`GET /twitter/user/followers`: an account's followers, up to 200 a page.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/twitter/user/followers
+ https://api.weirapp.io/compat/twitterapi-io/twitter/user/followers
```

## Python

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/compat/twitterapi-io/twitter/user/followers",
    params={"userName": "NASA"},
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
followers = r.json()["followers"]
```

## curl

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/twitter/user/followers?userName=NASA" \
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
- Mostly newest first, as X lists them. A protected account's followers can't be read.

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

- The last page's `meta.nextCursor` is `null`.

| TwitterAPI.io's field | Weir's field | Note |
| --- | --- | --- |
| `followers[]`, `has_next_page`, `next_cursor` | `data[]`, `meta.nextCursor` | `null` ends paging |
| `screen_name`, `userName` | `username` |  |
| `followers_count`, `following_count` | `followersCount`, `followingCount` |  |
| `favourites_count`, `statuses_count` | `likeCount`, `statusesCount` |  |
| `profile_image_url_https`, `profile_banner_url` | `profileImageUrl`, `profileBannerUrl` |  |
| `isBlueVerified` | `verified` | The blue check |
| `created_at` | `createdAt` | ISO 8601 |
| `id`, `name`, `description`, `location`, `url`, `protected` | Same names |  |
| `media_tweets_count`, and the profile's link in `url` | `mediaCount`, `website` | With `details=true` |
| `email`, `can_dm` | None |  |

This page with more detail: [weirapp.io/migrate/twitterapi-io/user-followers](https://weirapp.io/migrate/twitterapi-io/user-followers). All endpoints: [docs](../README.md).
