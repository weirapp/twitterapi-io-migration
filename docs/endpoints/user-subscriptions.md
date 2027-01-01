# TwitterAPI.io user/subscriptions: the same call on Weir

`GET /twitter/user/subscriptions`: creators an account subscribes to.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/twitter/user/subscriptions
+ https://api.weirapp.io/compat/twitterapi-io/twitter/user/subscriptions
```

## Python

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/compat/twitterapi-io/twitter/user/subscriptions",
    params={"userId": "11348282"},
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
users = r.json()["users"]
```

## curl

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/twitter/user/subscriptions?userId=11348282" \
  -H "X-API-Key: $WEIR_API_KEY"
```

## Parameters

| Name | In | Type | Required | Example |
| --- | --- | --- | --- | --- |
| `userId` | query | string | yes | `11348282` |
| `cursor` | query | string | no |  |

## Good to know

- Often empty: many accounts subscribe to no one, or hide it.
- Pages hold 20 accounts. The first page also bills one profile lookup.

## Cost

1 credit a call + 1 per account, + 2 on the first page: 23 for a first page of 20 accounts. 1,000 accounts cost $0.105 to $0.175, depending on the pack. A failed call costs nothing.

## On Weir's own API

For new code, the same job in Weir's own form:

```bash
curl "https://api.weirapp.io/v1/x/users/11348282/subscriptions" \
  -H "Authorization: Bearer $WEIR_API_KEY"
```

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/v1/x/users/11348282/subscriptions",
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
page = r.json()
users = page["data"]
next_cursor = page["meta"]["nextCursor"]  # None after the last page
```

- `limit` sets the page size, up to 100.

| TwitterAPI.io's field | Weir's field | Note |
| --- | --- | --- |
| `users[]`, `has_next_page`, `next_cursor` | `data[]`, `meta.nextCursor` | `null` ends paging |
| `userName` | `username` |  |
| `followers`, `following` | `followersCount`, `followingCount` |  |
| `favouritesCount` | `likeCount` |  |
| `profilePicture`, `coverPicture` | `profileImageUrl`, `profileBannerUrl` |  |
| `isBlueVerified`, `pinnedTweetIds` | `verified`, `pinnedPostIds` |  |
| `unavailable`, `unavailableReason` | A `404` | `details.reason` is `suspended` when X says so |
| `id`, `name`, `url`, `description`, `location`, `statusesCount`, `protected` | Same names | `createdAt` too, as ISO 8601 |
| `mediaCount`, `verifiedType`, `isAutomated`, links in `profile_bio` | `mediaCount`, `verifiedType`, `automated`, `website`, `descriptionUrls` | On a list, with `details=true` |

This page with more detail: [weirapp.io/migrate/twitterapi-io/user-subscriptions](https://weirapp.io/migrate/twitterapi-io/user-subscriptions). All endpoints: [docs](../README.md).
