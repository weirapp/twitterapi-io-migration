# TwitterAPI.io tweets: the same call on Weir

`GET /twitter/tweets`: posts by id, up to 50 a call.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/twitter/tweets
+ https://api.weirapp.io/compat/twitterapi-io/twitter/tweets
```

## Python

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/compat/twitterapi-io/twitter/tweets",
    params={"tweet_ids": "2123110241130729542,2056871280599847054"},
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
tweets = r.json()["tweets"]
```

## curl

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/twitter/tweets?tweet_ids=2123110241130729542,2056871280599847054" \
  -H "X-API-Key: $WEIR_API_KEY"
```

## Parameters

| Name | In | Type | Required | Example |
| --- | --- | --- | --- | --- |
| `tweet_ids` | query | array | yes | `2123110241130729542,2056871280599847054` |

## Good to know

- Up to 100 ids a call, where TwitterAPI.io took 50.
- An id Weir can't return is left out and costs nothing.

## Cost

1 credit a call + 1 per post: 101 for 100 posts. 1,000 posts cost $0.101 to $0.168, depending on the pack. A failed call costs nothing.

## On Weir's own API

For new code, the same job in Weir's own form:

```bash
curl "https://api.weirapp.io/v1/x/posts?ids=2123110241130729542,2056871280599847054" \
  -H "Authorization: Bearer $WEIR_API_KEY"
```

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/v1/x/posts",
    params={"ids": "2123110241130729542,2056871280599847054"},
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
posts = r.json()["data"]
```

- Ids Weir can't return are listed in `meta.notFound`.
- One post on its own: `GET /v1/x/posts/{id}`.

| TwitterAPI.io's field | Weir's field | Note |
| --- | --- | --- |
| `tweets[]` | `data[]`, in the order asked | Missing ids in `meta.notFound` |
| `createdAt`: `Tue Dec 10 07:00:30 +0000 2024` | `createdAt`: ISO 8601 | Parse dates again |
| `author.userName`, `author.followers` | `author.username`, `author.followersCount` |  |
| `author.isBlueVerified`, `author.profilePicture` | `author.verified`, `author.profileImageUrl` | Six author fields; the compatible API has the whole profile |
| `quoted_tweet`, `retweeted_tweet` | `quotedPost`, `retweetedPost` | An object or `null` |
| `isReply`, `isQuote`, `isRetweet` | `inReplyToId`, `quotedPost`, `retweetedPost` | Test for `null` |
| `entities.hashtags[].text`, `user_mentions[].screen_name`, `urls[].expanded_url` | `entities.hashtags[]`, `mentions[]`, `urls[]` | Plain strings |
| `extendedEntities.media[]`: `media_url_https`, `video_info.variants[]` | `media[]`: `url`, `previewImageUrl`, `durationMs` | The full-size photo, or the best MP4 |
| `id`, `url`, `text`, `lang`, `conversationId`, `inReplyToId` | Same names | So are the six counts, `likeCount` to `bookmarkCount` |
| `source`, `inReplyToUsername`, `possiblySensitive`, `displayTextRange` | `details.source`, `.inReplyToUsername`, `.possiblySensitive`, `.shownText` | With `details=true` |

This page with more detail: [weirapp.io/migrate/twitterapi-io/tweets](https://weirapp.io/migrate/twitterapi-io/tweets). All endpoints: [docs](../README.md).
