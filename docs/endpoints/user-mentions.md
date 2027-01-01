# TwitterAPI.io user/mentions: the same call on Weir

`GET /twitter/user/mentions`: posts that mention an account.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/twitter/user/mentions
+ https://api.weirapp.io/compat/twitterapi-io/twitter/user/mentions
```

## Python

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/compat/twitterapi-io/twitter/user/mentions",
    params={"userName": "NASA", "sinceTime": 1796083200, "untilTime": 1796688000},
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
tweets = r.json()["tweets"]
```

## curl

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/twitter/user/mentions?userName=NASA&sinceTime=1796083200&untilTime=1796688000" \
  -H "X-API-Key: $WEIR_API_KEY"
```

## Parameters

| Name | In | Type | Required | Example |
| --- | --- | --- | --- | --- |
| `userName` | query | string | yes | `NASA` |
| `sinceTime` | query | integer | no | `1796083200` |
| `untilTime` | query | integer | no | `1796688000` |
| `cursor` | query | string | no |  |

## Good to know

- Pages hold about 20 posts.
- `sinceTime` is inclusive and `untilTime` exclusive, as before.

## Cost

1 credit a call + 1 per post: 21 for 20 posts. 1,000 posts cost $0.105 to $0.175, depending on the pack. A failed call costs nothing.

## On Weir's own API

For new code, the same job in Weir's own form:

```bash
curl "https://api.weirapp.io/v1/x/search" \
  -H "Authorization: Bearer $WEIR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "mentions": ["NASA"],
    "since": "2026-12-01T00:00:00Z",
    "until": "2026-12-08T00:00:00Z",
    "sort": "latest"
  }'
```

```python
import os

import requests

r = requests.post(
    "https://api.weirapp.io/v1/x/search",
    json={
        "mentions": ["NASA"],
        "since": "2026-12-01T00:00:00Z",
        "until": "2026-12-08T00:00:00Z",
        "sort": "latest",
    },
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
page = r.json()
posts = page["data"]
next_cursor = page["meta"]["nextCursor"]  # None after the last page
```

- Mentions are a search: put more operators in `query` in the same body, such as `-filter:replies`.
- Times are ISO 8601, such as `2026-12-01T00:00:00Z`, not Unix seconds.

| TwitterAPI.io's field | Weir's field | Note |
| --- | --- | --- |
| `tweets[]`, `has_next_page`, `next_cursor` | `data[]`, `meta.nextCursor` | `null` ends paging |
| `createdAt`: `Tue Dec 10 07:00:30 +0000 2024` | `createdAt`: ISO 8601 | Parse dates again |
| `author.userName`, `author.followers` | `author.username`, `author.followersCount` |  |
| `author.isBlueVerified`, `author.profilePicture` | `author.verified`, `author.profileImageUrl` | Six author fields; the compatible API has the whole profile |
| `quoted_tweet`, `retweeted_tweet` | `quotedPost`, `retweetedPost` | An object or `null` |
| `isReply`, `isQuote`, `isRetweet` | `inReplyToId`, `quotedPost`, `retweetedPost` | Test for `null` |
| `entities.hashtags[].text`, `user_mentions[].screen_name`, `urls[].expanded_url` | `entities.hashtags[]`, `mentions[]`, `urls[]` | Plain strings |
| `extendedEntities.media[]`: `media_url_https`, `video_info.variants[]` | `media[]`: `url`, `previewImageUrl`, `durationMs` | The full-size photo, or the best MP4 |
| `id`, `url`, `text`, `lang`, `conversationId`, `inReplyToId` | Same names | So are the six counts, `likeCount` to `bookmarkCount` |
| `source`, `inReplyToUsername`, `possiblySensitive`, `displayTextRange` | `details.source`, `.inReplyToUsername`, `.possiblySensitive`, `.shownText` | With `details=true` |

This page with more detail: [weirapp.io/migrate/twitterapi-io/user-mentions](https://weirapp.io/migrate/twitterapi-io/user-mentions). All endpoints: [docs](../README.md).
