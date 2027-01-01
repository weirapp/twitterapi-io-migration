# TwitterAPI.io check_follow_relationship: what to use instead

`GET /twitter/user/check_follow_relationship`: whether one account follows another, and back.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. Weir does not have this endpoint: its compatible address answers HTTP 501 with a pointer.

## What to use instead

Page the source's `GET /v1/x/users/{user}/following` and look for the target's `id`; for the other direction, page the target's `/following`. The free [Twitter Follow Checker](https://weirapp.io/tools/twitter-follow-checker) does both.

- [Twitter Follow Checker](https://weirapp.io/tools/twitter-follow-checker)

## On Weir's own API

The nearest call:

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

- One check can take many pages: read the shorter of the two lists.
- Recent follows come first, so they are found quickest.

| TwitterAPI.io's field | Weir's field | Note |
| --- | --- | --- |
| `screen_name`, `userName` | `username` |  |
| `followers_count`, `following_count` | `followersCount`, `followingCount` |  |
| `favourites_count`, `statuses_count` | `likeCount`, `statusesCount` |  |
| `profile_image_url_https`, `profile_banner_url` | `profileImageUrl`, `profileBannerUrl` |  |
| `isBlueVerified` | `verified` | The blue check |
| `created_at` | `createdAt` | ISO 8601 |
| `id`, `name`, `description`, `location`, `url`, `protected` | Same names |  |
| `media_tweets_count`, and the profile's link in `url` | `mediaCount`, `website` | With `details=true` |
| `email`, `can_dm` | None |  |

This page with more detail: [weirapp.io/migrate/twitterapi-io/user-check-follow-relationship](https://weirapp.io/migrate/twitterapi-io/user-check-follow-relationship). All endpoints: [docs](../README.md).
