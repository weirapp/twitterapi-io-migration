# TwitterAPI.io list/members: the same call on Weir

`GET /twitter/list/members`: the members of a List.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/twitter/list/members
+ https://api.weirapp.io/compat/twitterapi-io/twitter/list/members
```

## Python

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/compat/twitterapi-io/twitter/list/members",
    params={"list_id": "4143408"},
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
members = r.json()["members"]
```

## curl

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/twitter/list/members?list_id=4143408" \
  -H "X-API-Key: $WEIR_API_KEY"
```

## Parameters

| Name | In | Type | Required | Example |
| --- | --- | --- | --- | --- |
| `list_id` | query | string | yes | `4143408` |
| `cursor` | query | string | no |  |

## Good to know

- Pages hold 20 accounts.

## Cost

1 credit a call + 1 per account: 101 for 100 accounts. 1,000 accounts cost $0.101 to $0.168, depending on the pack. A failed call costs nothing.

## On Weir's own API

For new code, the same job in Weir's own form:

```bash
curl "https://api.weirapp.io/v1/x/lists/4143408/members?limit=100" \
  -H "Authorization: Bearer $WEIR_API_KEY"
```

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/v1/x/lists/4143408/members",
    params={"limit": 100},
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
page = r.json()
members = page["data"]
next_cursor = page["meta"]["nextCursor"]  # None after the last page
```

- `limit` sets the page size, up to 100.
- The List itself (name, owner, counts): `GET /v1/x/lists/{id}`.

| TwitterAPI.io's field | Weir's field | Note |
| --- | --- | --- |
| `members[]`, `has_next_page`, `next_cursor` | `data[]`, `meta.nextCursor` | `null` ends paging |
| `userName` | `username` |  |
| `followers`, `following` | `followersCount`, `followingCount` |  |
| `favouritesCount` | `likeCount` |  |
| `profilePicture`, `coverPicture` | `profileImageUrl`, `profileBannerUrl` |  |
| `isBlueVerified`, `pinnedTweetIds` | `verified`, `pinnedPostIds` |  |
| `unavailable`, `unavailableReason` | A `404` | `details.reason` is `suspended` when X says so |
| `id`, `name`, `url`, `description`, `location`, `statusesCount`, `protected` | Same names | `createdAt` too, as ISO 8601 |
| `mediaCount`, `verifiedType`, `isAutomated`, links in `profile_bio` | `mediaCount`, `verifiedType`, `automated`, `website`, `descriptionUrls` | On a list, with `details=true` |

This page with more detail: [weirapp.io/migrate/twitterapi-io/list-members](https://weirapp.io/migrate/twitterapi-io/list-members). All endpoints: [docs](../README.md).
