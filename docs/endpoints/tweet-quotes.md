# TwitterAPI.io tweet/quotes: the same call on Weir

`GET /twitter/tweet/quotes`: posts quoting a post.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/twitter/tweet/quotes
+ https://api.weirapp.io/compat/twitterapi-io/twitter/tweet/quotes
```

## Python

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/compat/twitterapi-io/twitter/tweet/quotes",
    params={"tweetId": "2123110241130729542"},
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
quotes = r.json()["tweets"]
```

## curl

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/twitter/tweet/quotes?tweetId=2123110241130729542" \
  -H "X-API-Key: $WEIR_API_KEY"
```

## Parameters

| Name | In | Type | Required | Example |
| --- | --- | --- | --- | --- |
| `tweetId` | query | string | yes | `2123110241130729542` |
| `sinceTime` | query | integer | no |  |
| `untilTime` | query | integer | no |  |
| `includeReplies` | query | boolean | no |  |
| `cursor` | query | string | no |  |

## Good to know

- Pages hold 20 quotes, newest first.
- With `sinceTime` or `untilTime`, the call becomes a search for quotes, where `includeReplies` applies, as it did on TwitterAPI.io.

## Cost

1 credit a call + 1 per post: 21 for 20 posts. 1,000 posts cost $0.105 to $0.175, depending on the pack. A failed call costs nothing.

## On Weir's own API

For new code, the same job in Weir's own form:

```bash
curl "https://api.weirapp.io/v1/x/posts/2123110241130729542/quotes?sort=latest" \
  -H "Authorization: Bearer $WEIR_API_KEY"
```

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/v1/x/posts/2123110241130729542/quotes",
    params={"sort": "latest"},
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
page = r.json()
quotes = page["data"]
next_cursor = page["meta"]["nextCursor"]  # None after the last page
```

- Each quote carries the quoted post as `quotedPost`; `sort` takes `latest` or `top`.
- For a time window, search with `quotedPostId`, `since` and `until` in the body.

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

This page with more detail: [weirapp.io/migrate/twitterapi-io/tweet-quotes](https://weirapp.io/migrate/twitterapi-io/tweet-quotes). All endpoints: [docs](../README.md).
