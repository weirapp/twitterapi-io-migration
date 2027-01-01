# TwitterAPI.io user/tweet_timeline: the same call on Weir

`GET /twitter/user/tweet_timeline`: an account's timeline, by user id.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/twitter/user/tweet_timeline
+ https://api.weirapp.io/compat/twitterapi-io/twitter/user/tweet_timeline
```

## Python

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/compat/twitterapi-io/twitter/user/tweet_timeline",
    params={"userId": "11348282"},
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
tweets = r.json()["tweets"]
```

## curl

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/twitter/user/tweet_timeline?userId=11348282" \
  -H "X-API-Key: $WEIR_API_KEY"
```

## Parameters

| Name | In | Type | Required | Example |
| --- | --- | --- | --- | --- |
| `userId` | query | string | no | `11348282` |
| `includeReplies` | query | boolean | no |  |
| `includeParentTweet` | query | boolean | no | accepted, without effect |
| `cursor` | query | string | no |  |

## Good to know

- `includeParentTweet` is accepted and ignored: parent posts don't come with the page.
- Pages hold 20 posts. The first page also bills one profile lookup (2 credits).
- X keeps the newest 800 or so posts on this tab; with `includeReplies`, the replies tab reaches 3,200.

## Cost

1 credit a call + 1 per post, + 2 on the first page: 23 for a first page of 20 posts. 1,000 posts cost $0.105 to $0.175, depending on the pack. A failed call costs nothing.

## On Weir's own API

For new code, the same job in Weir's own form:

```bash
curl "https://api.weirapp.io/v1/x/users/11348282/posts" \
  -H "Authorization: Bearer $WEIR_API_KEY"
```

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/v1/x/users/11348282/posts",
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
page = r.json()
posts = page["data"]
next_cursor = page["meta"]["nextCursor"]  # None after the last page
```

- Read parent posts by id with `GET /v1/x/posts?ids=`, from each reply's `inReplyToId`.
- `{user}` takes the id or the username.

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

This page with more detail: [weirapp.io/migrate/twitterapi-io/user-tweet-timeline](https://weirapp.io/migrate/twitterapi-io/user-tweet-timeline). All endpoints: [docs](../README.md).
