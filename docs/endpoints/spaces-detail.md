# TwitterAPI.io spaces/detail: the same call on Weir

`GET /twitter/spaces/detail`: a Space's details.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/twitter/spaces/detail
+ https://api.weirapp.io/compat/twitterapi-io/twitter/spaces/detail
```

## Python

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/compat/twitterapi-io/twitter/spaces/detail",
    params={"space_id": "SPACE_ID"},
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
space = r.json()["data"]
```

## curl

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/twitter/spaces/detail?space_id=SPACE_ID" \
  -H "X-API-Key: $WEIR_API_KEY"
```

## Parameters

| Name | In | Type | Required | Example |
| --- | --- | --- | --- | --- |
| `space_id` | query | string | no | `SPACE_ID` |

## Good to know

- Listeners are included, at no extra cost.
- A Space that doesn't exist can't be read, and costs nothing.

## Cost

1 credit a call + 2 per Space: 3 credits a call. 1,000 Spaces cost $0.30 to $0.50, depending on the pack. A failed call costs nothing.

## On Weir's own API

For new code, the same job in Weir's own form:

```bash
curl "https://api.weirapp.io/v1/x/spaces/SPACE_ID" \
  -H "Authorization: Bearer $WEIR_API_KEY"
```

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/v1/x/spaces/SPACE_ID",
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
space = r.json()["data"]
```

- Listeners come only with `listeners=true`.
- A Space that doesn't exist is a `404`.

| TwitterAPI.io's field | Weir's field | Note |
| --- | --- | --- |
| `data.space` | `data` |  |
| `id`, `title`, `state` | Same names | `NotStarted`, `Running` or `Ended` |
| `created_at`, `scheduled_start`, `updated_at` | `createdAt`, `scheduledStart`, `updatedAt` |  |
| `creator` | `creator`, `creatorId` |  |
| `participants` | `participants.admins`, `speakers`, `listeners` | Listeners only with `listeners=true` |
| `stats` | `totalLiveListeners`, `totalReplayWatched`, `participantCount` |  |
| `media_key`, `is_subscribed`, `settings` | None | Weir adds `startedAt`, `endedAt` and replay flags |

This page with more detail: [weirapp.io/migrate/twitterapi-io/spaces-detail](https://weirapp.io/migrate/twitterapi-io/spaces-detail). All endpoints: [docs](../README.md).
