# TwitterAPI.io article: the same call on Weir

`GET /twitter/article`: the X Article a post carries.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. This endpoint works on Weir at the same path, with the same parameters, the same `X-API-Key` header and the same response format. Change the address and the key:

```diff
- https://api.twitterapi.io/twitter/article
+ https://api.weirapp.io/compat/twitterapi-io/twitter/article
```

## Python

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/compat/twitterapi-io/twitter/article",
    params={"tweet_id": "2056871280599847054"},
    headers={"X-API-Key": os.environ["WEIR_API_KEY"]},
    timeout=60,
)
r.raise_for_status()
article = r.json()["article"]
```

## curl

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/twitter/article?tweet_id=2056871280599847054" \
  -H "X-API-Key: $WEIR_API_KEY"
```

## Parameters

| Name | In | Type | Required | Example |
| --- | --- | --- | --- | --- |
| `tweet_id` | query | string | yes | `2056871280599847054` |

## Cost

1 credit a call + 1 per post: 2 credits a call. 1,000 posts cost $0.20 to $0.333, depending on the pack. A failed call costs nothing.

## On Weir's own API

For new code, the same job in Weir's own form:

```bash
curl "https://api.weirapp.io/v1/x/posts/2056871280599847054/article" \
  -H "Authorization: Bearer $WEIR_API_KEY"
```

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/v1/x/posts/2056871280599847054/article",
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
article = r.json()["data"]
```

- The body comes three ways: plain `text`, `markdown`, and X's own `blocks`.
- Likes, replies and views are on the post, not the Article: `GET /v1/x/posts/{id}`.
- An x.com/i/article/ link carries the Article's own id: use `GET /v1/x/articles/{id}` for that.

| TwitterAPI.io's field | Weir's field | Note |
| --- | --- | --- |
| `article` | `data` |  |
| `title`, `preview_text` | `title`, `previewText` |  |
| `cover_media_img_url` | `coverImage.url` |  |
| `contents[]` | `blocks[]`, `text`, `markdown` | The body three ways |
| `createdAt` | `publishedAt`, `updatedAt` |  |
| `author` | `author` | Six fields, as on a post |
| `likeCount`, `replyCount`, `quoteCount`, `viewCount` | On the post | `GET /v1/x/posts/{id}` |

This page with more detail: [weirapp.io/migrate/twitterapi-io/article](https://weirapp.io/migrate/twitterapi-io/article). All endpoints: [docs](../README.md).
