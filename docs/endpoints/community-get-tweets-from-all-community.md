# TwitterAPI.io get_tweets_from_all_community: what to use instead

`GET /twitter/community/get_tweets_from_all_community`: search posts across all Communities.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. Weir does not have this endpoint: its compatible address answers HTTP 501 with a pointer.

## What to use instead

Weir's search takes the same query and sort, over public posts in general. It can't limit results to Communities.

- [advanced_search on Weir](https://weirapp.io/migrate/twitterapi-io/tweet-advanced-search)
- [TwitterAPI.io alternatives](https://weirapp.io/compare/twitterapi-io-alternatives)

## On Weir's own API

The nearest call:

```bash
curl "https://api.weirapp.io/v1/x/search" \
  -H "Authorization: Bearer $WEIR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "rocket launch", "sort": "latest"}'
```

```python
import os

import requests

r = requests.post(
    "https://api.weirapp.io/v1/x/search",
    json={"query": "rocket launch", "sort": "latest"},
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
page = r.json()
posts = page["data"]
next_cursor = page["meta"]["nextCursor"]  # None after the last page
```

- The search covers public posts in general: it can't keep only Community posts.

| TwitterAPI.io's field | Weir's field | Note |
| --- | --- | --- |
| `createdAt`: `Tue Dec 10 07:00:30 +0000 2024` | `createdAt`: ISO 8601 | Parse dates again |
| `author.userName`, `author.followers` | `author.username`, `author.followersCount` |  |
| `author.isBlueVerified`, `author.profilePicture` | `author.verified`, `author.profileImageUrl` | Six author fields; the compatible API has the whole profile |
| `quoted_tweet`, `retweeted_tweet` | `quotedPost`, `retweetedPost` | An object or `null` |
| `isReply`, `isQuote`, `isRetweet` | `inReplyToId`, `quotedPost`, `retweetedPost` | Test for `null` |
| `entities.hashtags[].text`, `user_mentions[].screen_name`, `urls[].expanded_url` | `entities.hashtags[]`, `mentions[]`, `urls[]` | Plain strings |
| `extendedEntities.media[]`: `media_url_https`, `video_info.variants[]` | `media[]`: `url`, `previewImageUrl`, `durationMs` | The full-size photo, or the best MP4 |
| `id`, `url`, `text`, `lang`, `conversationId`, `inReplyToId` | Same names | So are the six counts, `likeCount` to `bookmarkCount` |
| `source`, `inReplyToUsername`, `possiblySensitive`, `displayTextRange` | `details.source`, `.inReplyToUsername`, `.possiblySensitive`, `.shownText` | With `details=true` |

This page with more detail: [weirapp.io/migrate/twitterapi-io/community-get-tweets-from-all-community](https://weirapp.io/migrate/twitterapi-io/community-get-tweets-from-all-community). All endpoints: [docs](../README.md).
