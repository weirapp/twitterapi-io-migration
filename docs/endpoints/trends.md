# TwitterAPI.io trends: what to use instead

`GET /twitter/trends`: trending topics for a place (WOEID).

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. Weir does not have this endpoint: its compatible address answers HTTP 501 with a pointer.

## What to use instead

Weir has no trends endpoint. X's own API serves trends by place, and a top-sorted search with `min_faves:` on Weir shows what is taking off within a topic you name.

- [Twitter trends API](https://weirapp.io/blog/twitter-trends-api)
- [Find trends on X](https://weirapp.io/blog/find-trends-on-twitter)
- [TwitterAPI.io alternatives](https://weirapp.io/compare/twitterapi-io-alternatives)

This page with more detail: [weirapp.io/migrate/twitterapi-io/trends](https://weirapp.io/migrate/twitterapi-io/trends). All endpoints: [docs](../README.md).
