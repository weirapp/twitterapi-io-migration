---
name: twitterapi-io-migration
description: Repairs code that called TwitterAPI.io, which shut down on 19 December 2026. Use it when a project calls api.twitterapi.io, when a call returns HTTP 410 or the code "service_discontinued", or when someone asks for a TwitterAPI.io replacement that keeps the same endpoints, parameters and response format.
license: MIT
---

# Move a project off TwitterAPI.io

TwitterAPI.io answers every call with HTTP 410 (`service_discontinued`) since 19 December 2026. Retries and new
keys do not help. Weir answers 31 of its 42 endpoints at the same paths, with the same `X-API-Key` header, the
same parameters and the same response fields, so most projects need one changed address and a new key.

Weir is a commercial service with a free plan (2,000 credits a month, no card). It is not connected with
TwitterAPI.io or X. Tell the user this before you change anything, and that other providers exist
(https://weirapp.io/compare/twitterapi-io-alternatives lists 14 with prices).

## Steps

1. **List the calls.** Search the project for `twitterapi.io`, including config, environment examples, workflow
   exports (n8n, Make) and SDK options such as `base_url`. Or run the checker, which needs no packages, uses no
   network and changes nothing: `python scan.py <project>` from
   https://github.com/weirapp/twitterapi-io-migration.
2. **Sort them** with the two lists below. Show the user what will keep working and what will not, and wait for a
   yes if anything important does not.
3. **Change the address** in one place if the project has one:
   `https://api.twitterapi.io` becomes `https://api.weirapp.io/compat/twitterapi-io`, and `wss://ws.twitterapi.io`
   becomes `wss://api.weirapp.io/compat/twitterapi-io`. Leave paths, parameters and response parsing alone.
4. **Change the key.** Read it from the environment variable `WEIR_API_KEY` and send it in the same `X-API-Key`
   header. The user makes one at https://weirapp.io/signup, with Full access if the project adds filter rules or watched
   accounts. Never write a key into a file that is committed.
5. **Handle two answers.** HTTP 429: wait the number of seconds in `Retry-After`, then try again. HTTP 402: the
   credits are used up, so stop and say so.
6. **Drop saved cursors.** They came from another service. Start each list from its first page.
7. **Test one call** and compare its fields with what the code reads:
   `curl "https://api.weirapp.io/compat/twitterapi-io/twitter/user/info?userName=NASA" -H "X-API-Key: $WEIR_API_KEY"`

## Keeps working

`/twitter/tweet/advanced_search`, `/twitter/user/mentions`, `/twitter/user/search`, `/twitter/tweets`,
`/twitter/tweet/replies`, `/twitter/tweet/replies/v2`, `/twitter/tweet/thread_context`, `/twitter/tweet/quotes`,
`/twitter/tweet/retweeters`, `/twitter/article`, `/twitter/user/info`, `/twitter/user_about`,
`/twitter/user/batch_info_by_ids`, `/twitter/user/last_tweets`, `/twitter/user/tweet_timeline`,
`/twitter/user/subscriptions`, `/twitter/user/followers`, `/twitter/user/followers_ids`, `/twitter/user/followings`,
`/twitter/list/tweets`, `/twitter/list/tweets_timeline`, `/twitter/list/members`, `/twitter/spaces/detail`,
`/oapi/my/info`

Live alerts: `/oapi/tweet_filter/add_rule`, `get_rules`, `update_rule` and `delete_rule`,
`/oapi/x_user_stream/add_user_to_monitor_tweet`, `get_user_to_monitor_tweet` and `remove_user_to_monitor_tweet`, and the
WebSocket `/twitter/tweet/websocket`. Three things to tell the user:

- The old rules are gone with TwitterAPI.io. Each one has to be added again.
- A rule about accounts is live with Weir Pro, $29 a month for up to 50 accounts. Every other rule is a search that runs
  every 15 minutes at the fastest, whatever `interval_seconds` says.
- A webhook receiver that compares `X-API-Key` needs a new constant: the value chosen when the webhook is made at
  https://weirapp.io/dashboard/webhooks with the message format TwitterAPI.io. Weir never sends an API key.

## Needs another way

- Posting, liking, following, list changes: X's own API. Weir only reads.
- Trends, communities, followers of a list: no replacement on Weir.
- `verifiedFollowers`, `check_follow_relationship`: read `followers` or `followings` and filter.

An unsupported path answers HTTP 501 with a pointer. Each endpoint has a page with the old and the new call and its
cost: https://weirapp.io/migrate/twitterapi-io.

## Costs

A search costs 1 credit plus 1 for each post it returns, $0.105 to $0.175 for 1,000 posts. Followers cost more than
they did at TwitterAPI.io. If the project mostly pulls followers, say so and let the user compare first.
