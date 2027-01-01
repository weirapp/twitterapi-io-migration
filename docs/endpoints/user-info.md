# TwitterAPI.io user/info: the same call on Weir

`GET /twitter/user/info`: one account's profile.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/twitter/user/info
+ https://api.weirapp.io/compat/twitterapi-io/twitter/user/info
```

## Python

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/compat/twitterapi-io/twitter/user/info",
    params={"userName": "NASA"},
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
user = r.json()["data"]
```

## curl

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/twitter/user/info?userName=NASA" \
  -H "X-API-Key: $WEIR_API_KEY"
```

## Parameters

| Name | In | Type | Required | Example |
| --- | --- | --- | --- | --- |
| `userName` | query | string | no | `NASA` |

## Good to know

- Profiles are cached for up to 30 minutes, so counts can trail x.com by that much.
- A missing account costs nothing. The compatible API answers it as TwitterAPI.io did: `status: "error"`, or `unavailable` for a suspended account.

## Cost

1 credit a call + 2 per profile: 3 credits a call. 1,000 profiles cost $0.30 to $0.50, depending on the pack. A failed call costs nothing.

## On Weir's own API

For new code, the same job in Weir's own form:

```bash
curl "https://api.weirapp.io/v1/x/users/NASA" \
  -H "Authorization: Bearer $WEIR_API_KEY"
```

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/v1/x/users/NASA",
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
user = r.json()["data"]
```

- A missing or suspended account is a `404`; `details.reason` says `suspended` when X does.
- Many at once by id: `GET /v1/x/users?ids=`, up to 100.

| TwitterAPI.io's field | Weir's field | Note |
| --- | --- | --- |
| `userName` | `username` |  |
| `followers`, `following` | `followersCount`, `followingCount` |  |
| `favouritesCount` | `likeCount` |  |
| `profilePicture`, `coverPicture` | `profileImageUrl`, `profileBannerUrl` |  |
| `isBlueVerified`, `pinnedTweetIds` | `verified`, `pinnedPostIds` |  |
| `unavailable`, `unavailableReason` | A `404` | `details.reason` is `suspended` when X says so |
| `id`, `name`, `url`, `description`, `location`, `statusesCount`, `protected` | Same names | `createdAt` too, as ISO 8601 |
| `mediaCount`, `verifiedType`, `isAutomated`, links in `profile_bio` | `mediaCount`, `verifiedType`, `automated`, `website`, `descriptionUrls` | On a list, with `details=true` |

This page with more detail: [weirapp.io/migrate/twitterapi-io/user-info](https://weirapp.io/migrate/twitterapi-io/user-info). All endpoints: [docs](../README.md).
