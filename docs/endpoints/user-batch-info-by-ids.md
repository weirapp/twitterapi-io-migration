# TwitterAPI.io user/batch_info_by_ids: the same call on Weir

`GET /twitter/user/batch_info_by_ids`: profiles by account id.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/twitter/user/batch_info_by_ids
+ https://api.weirapp.io/compat/twitterapi-io/twitter/user/batch_info_by_ids
```

## Python

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/compat/twitterapi-io/twitter/user/batch_info_by_ids",
    params={"userIds": "11348282,2244994945"},
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
users = r.json()["users"]
```

## curl

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/twitter/user/batch_info_by_ids?userIds=11348282,2244994945" \
  -H "X-API-Key: $WEIR_API_KEY"
```

## Parameters

| Name | In | Type | Required | Example |
| --- | --- | --- | --- | --- |
| `userIds` | query | string | yes | `11348282,2244994945` |

## Good to know

- Up to 100 ids a call; an id Weir can't return is left out and costs nothing.
- A profile costs 2 credits however it is fetched, so batches save time, not credits.

## Cost

1 credit a call + 2 per profile: 201 for 100 profiles. 1,000 profiles cost $0.201 to $0.335, depending on the pack. A failed call costs nothing.

## On Weir's own API

For new code, the same job in Weir's own form:

```bash
curl "https://api.weirapp.io/v1/x/users?ids=11348282,2244994945" \
  -H "Authorization: Bearer $WEIR_API_KEY"
```

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/v1/x/users",
    params={"ids": "11348282,2244994945"},
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
users = r.json()["data"]
```

- Ids Weir can't return are listed in `meta.notFound`.

| TwitterAPI.io's field | Weir's field | Note |
| --- | --- | --- |
| `users[]` | `data[]`, in the order asked | Missing ids in `meta.notFound` |
| `userName` | `username` |  |
| `followers`, `following` | `followersCount`, `followingCount` |  |
| `favouritesCount` | `likeCount` |  |
| `profilePicture`, `coverPicture` | `profileImageUrl`, `profileBannerUrl` |  |
| `isBlueVerified`, `pinnedTweetIds` | `verified`, `pinnedPostIds` |  |
| `unavailable`, `unavailableReason` | A `404` | `details.reason` is `suspended` when X says so |
| `id`, `name`, `url`, `description`, `location`, `statusesCount`, `protected` | Same names | `createdAt` too, as ISO 8601 |
| `mediaCount`, `verifiedType`, `isAutomated`, links in `profile_bio` | `mediaCount`, `verifiedType`, `automated`, `website`, `descriptionUrls` | On a list, with `details=true` |

This page with more detail: [weirapp.io/migrate/twitterapi-io/user-batch-info-by-ids](https://weirapp.io/migrate/twitterapi-io/user-batch-info-by-ids). All endpoints: [docs](../README.md).
