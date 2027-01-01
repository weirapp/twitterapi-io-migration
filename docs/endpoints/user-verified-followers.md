# TwitterAPI.io user/verifiedFollowers: what to use instead

`GET /twitter/user/verifiedFollowers`: an account's followers with a blue check.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. Weir does not have this endpoint: its compatible address answers HTTP 501 with a pointer.

## What to use instead

Page `GET /v1/x/users/{user}/followers` and keep the accounts with `verified: true`. The free [Verified Followers Checker](https://weirapp.io/tools/twitter-verified-followers) does it for an account's newest followers.

- [Verified Followers Checker](https://weirapp.io/tools/twitter-verified-followers)
- [Count verified followers](https://weirapp.io/blog/count-verified-followers)

## On Weir's own API

The nearest call:

```bash
curl "https://api.weirapp.io/v1/x/users/11348282/followers" \
  -H "Authorization: Bearer $WEIR_API_KEY"
```

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/v1/x/users/11348282/followers",
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
page = r.json()
followers = page["data"]
next_cursor = page["meta"]["nextCursor"]  # None after the last page
```

- You pay for every follower read, verified or not.
- For a large account, sample the newest pages rather than reading them all.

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

This page with more detail: [weirapp.io/migrate/twitterapi-io/user-verified-followers](https://weirapp.io/migrate/twitterapi-io/user-verified-followers). All endpoints: [docs](../README.md).
