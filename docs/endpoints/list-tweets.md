# TwitterAPI.io list/tweets: the same call on Weir

`GET /twitter/list/tweets`: a List's posts, with an optional time window.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/twitter/list/tweets
+ https://api.weirapp.io/compat/twitterapi-io/twitter/list/tweets
```

## Python

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/compat/twitterapi-io/twitter/list/tweets",
    params={"listId": "4143408"},
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
tweets = r.json()["tweets"]
```

## curl

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/twitter/list/tweets?listId=4143408" \
  -H "X-API-Key: $WEIR_API_KEY"
```

## Parameters

| Name | In | Type | Required | Example |
| --- | --- | --- | --- | --- |
| `listId` | query | string | yes | `4143408` |
| `sinceTime` | query | integer | no |  |
| `untilTime` | query | integer | no |  |
| `includeReplies` | query | boolean | no |  |
| `cursor` | query | string | no |  |

## Good to know

- X picks the page size, up to about 100 posts.
- With `sinceTime`, `untilTime` or `includeReplies=false`, the call becomes a search of the members' posts.

## Cost

1 credit a call + 1 per post: 101 for 100 posts. 1,000 posts cost $0.101 to $0.168, depending on the pack. A failed call costs nothing.

## On Weir's own API

For new code, the same job in Weir's own form:

```bash
curl "https://api.weirapp.io/v1/x/lists/4143408/posts" \
  -H "Authorization: Bearer $WEIR_API_KEY"
```

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/v1/x/lists/4143408/posts",
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
page = r.json()
posts = page["data"]
next_cursor = page["meta"]["nextCursor"]  # None after the last page
```

- For a time window, search with `listId`, `since` and `until` in the body.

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

This page with more detail: [weirapp.io/migrate/twitterapi-io/list-tweets](https://weirapp.io/migrate/twitterapi-io/list-tweets). All endpoints: [docs](../README.md).
