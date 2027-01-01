# TwitterAPI.io tweet/retweeters: the same call on Weir

`GET /twitter/tweet/retweeters`: accounts that reposted a post.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/twitter/tweet/retweeters
+ https://api.weirapp.io/compat/twitterapi-io/twitter/tweet/retweeters
```

## Python

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/compat/twitterapi-io/twitter/tweet/retweeters",
    params={"tweetId": "2123110241130729542"},
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
users = r.json()["users"]
```

## curl

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/twitter/tweet/retweeters?tweetId=2123110241130729542" \
  -H "X-API-Key: $WEIR_API_KEY"
```

## Parameters

| Name | In | Type | Required | Example |
| --- | --- | --- | --- | --- |
| `tweetId` | query | string | yes | `2123110241130729542` |
| `cursor` | query | string | no |  |

## Good to know

- Pages hold 20 accounts.
- X may cap the list for very widely reposted posts.
- Likes are private on X, so no API lists who liked a post.

## Cost

1 credit a call + 1 per account: 101 for 100 accounts. 1,000 accounts cost $0.101 to $0.168, depending on the pack. A failed call costs nothing.

## On Weir's own API

For new code, the same job in Weir's own form:

```bash
curl "https://api.weirapp.io/v1/x/posts/2123110241130729542/retweeters?limit=100" \
  -H "Authorization: Bearer $WEIR_API_KEY"
```

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/v1/x/posts/2123110241130729542/retweeters",
    params={"limit": 100},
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

This page with more detail: [weirapp.io/migrate/twitterapi-io/tweet-retweeters](https://weirapp.io/migrate/twitterapi-io/tweet-retweeters). All endpoints: [docs](../README.md).
