# TwitterAPI.io advanced_search: the same call on Weir

`GET /twitter/tweet/advanced_search`: search posts by query, latest or top.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/twitter/tweet/advanced_search
+ https://api.weirapp.io/compat/twitterapi-io/twitter/tweet/advanced_search
```

## Python

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/compat/twitterapi-io/twitter/tweet/advanced_search",
    params={"query": "from:NASA", "queryType": "Latest"},
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
tweets = r.json()["tweets"]
```

## curl

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/twitter/tweet/advanced_search?query=from:NASA&queryType=Latest" \
  -H "X-API-Key: $WEIR_API_KEY"
```

## Parameters

| Name | In | Type | Required | Example |
| --- | --- | --- | --- | --- |
| `query` | query | string | yes | `from:NASA` |
| `queryType` | query | string | yes | `Latest` |
| `cursor` | query | string | no |  |

## Good to know

- Pages hold about 20 posts, as X serves them.

## Cost

1 credit a call + 1 per post: 21 for 20 posts. 1,000 posts cost $0.105 to $0.175, depending on the pack. A failed call costs nothing.

## On Weir's own API

For new code, the same job in Weir's own form:

```bash
curl "https://api.weirapp.io/v1/x/search" \
  -H "Authorization: Bearer $WEIR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "from:NASA", "sort": "latest", "limit": 20}'
```

```python
import os

import requests

r = requests.post(
    "https://api.weirapp.io/v1/x/search",
    json={"query": "from:NASA", "sort": "latest", "limit": 20},
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
page = r.json()
posts = page["data"]
next_cursor = page["meta"]["nextCursor"]  # None after the last page
```

- Search is a `POST` with a JSON body; the query string moves over unchanged.
- The body also takes filters as fields (`fromUsers`, `since`, `until`, `minLikes`, `sinceId` and more), and `limit` can make a page smaller.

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

This page with more detail: [weirapp.io/migrate/twitterapi-io/tweet-advanced-search](https://weirapp.io/migrate/twitterapi-io/tweet-advanced-search). All endpoints: [docs](../README.md).
