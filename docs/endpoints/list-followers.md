# TwitterAPI.io list/followers: what to use instead

`GET /twitter/list/followers`: accounts that follow a List.

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. Weir does not have this endpoint: its compatible address answers HTTP 501 with a pointer.

## What to use instead

Weir can't list a List's followers. `GET /v1/x/lists/{id}` returns how many there are, with the List's name, owner and member count.

- [Twitter List API](https://weirapp.io/blog/twitter-list-api)
- [TwitterAPI.io alternatives](https://weirapp.io/compare/twitterapi-io-alternatives)

## On Weir's own API

The nearest call:

```bash
curl "https://api.weirapp.io/v1/x/lists/4143408" \
  -H "Authorization: Bearer $WEIR_API_KEY"
```

```python
import os

import requests

r = requests.get(
    "https://api.weirapp.io/v1/x/lists/4143408",
    headers={"Authorization": f"Bearer {os.environ['WEIR_API_KEY']}"},
    timeout=60,
)
r.raise_for_status()
list = r.json()["data"]
```

- The lookup has the List's follower count, not the followers.

This page with more detail: [weirapp.io/migrate/twitterapi-io/list-followers](https://weirapp.io/migrate/twitterapi-io/list-followers). All endpoints: [docs](../README.md).
