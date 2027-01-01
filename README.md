# TwitterAPI.io migration: keep your code, change one line

TwitterAPI.io shut down on 19 December 2026. Every call to `api.twitterapi.io` now returns **HTTP 410** with the
code `service_discontinued`, and a new key or a retry does not help.

[Weir](https://weirapp.io) answers 31 of its 42 endpoints **at the same paths, with the same `X-API-Key` header,
the same parameter names and the same response format**. For most programs that means one changed address and a
new key:

```diff
- https://api.twitterapi.io
+ https://api.weirapp.io/compat/twitterapi-io
```

```bash
curl "https://api.weirapp.io/compat/twitterapi-io/twitter/user/info?userName=NASA" -H "X-API-Key: $WEIR_API_KEY"
```

A key is free: [sign up](https://weirapp.io/signup), 2,000 credits a month, no card. We make Weir, so test it with
your own calls before you rely on it.

## Which of your calls keep working?

`scan.py` reads your project and tells you, line by line. It needs no packages, uses no network and changes nothing:

```bash
curl -O https://raw.githubusercontent.com/weirapp/twitterapi-io-migration/main/scan.py
python scan.py path/to/your/project
```

```text
  ok   /twitter/tweet/advanced_search               bot.py:2
  NO   /twitter/user/verifiedFollowers              bot.py:4
       instead: read /twitter/user/followers and keep those with isBlueVerified

1 call(s) keep working, 1 need another way.
```

| Keeps working (31) | |
| --- | --- |
| Search | `/twitter/tweet/advanced_search`, `/twitter/user/mentions`, `/twitter/user/search` |
| Posts | `/twitter/tweets`, `/twitter/tweet/replies`, `/twitter/tweet/replies/v2`, `/twitter/tweet/thread_context`, `/twitter/tweet/quotes`, `/twitter/tweet/retweeters`, `/twitter/article` |
| Accounts | `/twitter/user/info`, `/twitter/user_about`, `/twitter/user/batch_info_by_ids`, `/twitter/user/last_tweets`, `/twitter/user/tweet_timeline`, `/twitter/user/subscriptions` |
| Followers | `/twitter/user/followers`, `/twitter/user/followers_ids`, `/twitter/user/followings` |
| Lists and Spaces | `/twitter/list/tweets`, `/twitter/list/tweets_timeline`, `/twitter/list/members`, `/twitter/spaces/detail` |
| Live alerts | `/oapi/tweet_filter/add_rule`, `get_rules`, `update_rule`, `delete_rule`, `/oapi/x_user_stream/add_user_to_monitor_tweet`, `get_user_to_monitor_tweet`, `remove_user_to_monitor_tweet` |
| WebSocket | `wss://ws.twitterapi.io/twitter/tweet/websocket` |
| Balance | `/oapi/my/info` |

| Does not work (11) | What to use |
| --- | --- |
| Writing: `list/add_member`, `list/remove_member` | X's own API. Weir only reads |
| `trends`, `community/*`, `list/followers` | No replacement on Weir |
| `user/verifiedFollowers`, `user/check_follow_relationship` | Read `followers` or `followings` and filter |

An unsupported path answers HTTP 501 with a pointer instead of failing in silence. Every endpoint has its own page
with the old call, the new call and the cost: [weirapp.io/migrate/twitterapi-io](https://weirapp.io/migrate/twitterapi-io).

## Python, Node.js, n8n

- **Python:** [`examples/search.py`](examples/search.py), standard library only.
- **Node.js:** [`examples/search.mjs`](examples/search.mjs), no packages.
- **n8n and other no-code tools:** in the HTTP Request node, replace the start of the address and put the Weir key
  into the header `X-API-Key`. Everything after `/twitter/` stays.
- **A package that fixes the address in its code:** look for a `base_url` or `baseUrl` option. If there is none,
  replace the address in your copy.

## Filter rules, webhooks and the WebSocket

They keep their format too. Change the address and the key, and add your rules once more:

```diff
- wss://ws.twitterapi.io/twitter/tweet/websocket
+ wss://api.weirapp.io/compat/twitterapi-io/twitter/tweet/websocket
```

- **Speed:** a rule about accounts (`from:NASA OR from:SpaceX`) is live with [Weir Pro](https://weirapp.io/twitter-alerts),
  $29 a month for up to 50 accounts: each new post in about 5 seconds. A rule with keywords is a search that runs every
  15 minutes at the fastest, whatever `interval_seconds` says.
- **Key:** choose Full access when you make it. A key that only reads can list rules and hear the WebSocket, not add rules.
- **Webhook receivers:** make the webhook at [weirapp.io/dashboard/webhooks](https://weirapp.io/dashboard/webhooks) with the
  message format TwitterAPI.io. The message is the same. `X-API-Key` holds a value that you choose there, never an API key:
  let your receiver compare it with that value.
- **WebSocket client:** [`examples/websocket_client.py`](examples/websocket_client.py).

The steps with code: [weirapp.io/blog/twitterapi-io-webhook-websocket](https://weirapp.io/blog/twitterapi-io-webhook-websocket).

## If a coding agent does the work

Give it [this skill](skills/twitterapi-io-migration/SKILL.md): it lists your calls, changes the address and the key,
and shows what needs another way.

```bash
npx skills add weirapp/twitterapi-io-migration
```

Or paste this into Claude Code, Codex or Cursor:

```text
TwitterAPI.io was shut down on 19 December 2026 and answers HTTP 410. In this project, replace the base address
https://api.twitterapi.io with https://api.weirapp.io/compat/twitterapi-io and read the key for the X-API-Key header
from the environment variable WEIR_API_KEY. Paths, parameters and response fields stay as they are. Then run
https://raw.githubusercontent.com/weirapp/twitterapi-io-migration/main/scan.py on the project and show me the calls
that need another way. Do not change anything else.
```

## If you used its MCP server

Weir has a hosted MCP server for Claude, ChatGPT, Codex, Cursor and other AI apps. It reads the same public data: search,
posts, replies, threads, profiles and followers. It only reads, and you sign in instead of pasting a key.

```bash
# Claude Code
claude mcp add --transport http weir https://api.weirapp.io/mcp
# Codex
codex mcp add weir --url https://api.weirapp.io/mcp
```

Other apps take it as a configuration:

```json
{ "mcpServers": { "weir": { "type": "http", "url": "https://api.weirapp.io/mcp" } } }
```

All tools, and the steps for each app: [github.com/weirapp/x-twitter-mcp](https://github.com/weirapp/x-twitter-mcp).

## What is different

- **Page sizes and limits are Weir's.** A follower page holds about 70 accounts, and one bulk lookup takes 100 post ids.
- **HTTP 429 means wait.** The header `Retry-After` says how long. Free accounts wait when X is busy; paying ones go first.
- **HTTP 402 means the credits are used up.** An empty search costs 1 credit, a failed call costs nothing.
- **Old cursors do not work.** Start each list again from its first page.

## What does it cost?

A search costs 1 credit plus 1 for each post it returns: $0.105 to $0.175 for 1,000 posts, depending on the pack.
TwitterAPI.io took $0.15. Followers and long lists of profiles cost **more** on Weir than they did there. If you mostly
pull followers, compare first: [14 alternatives with prices](https://weirapp.io/compare/twitterapi-io-alternatives).
Until 31 January 2027, people who come from TwitterAPI.io get
[50% more credits on their first pack](https://weirapp.io/switch/twitterapi-io).

## Questions

**Will I get my money back from TwitterAPI.io?** Its notice at twitterapi.io says that unused paid balances are
refunded to the original payment method, in batches within 7 to 14 business days.

**Is Weir connected with TwitterAPI.io or X?** No. Weir is independent of both.

**Something answers differently than before?** Open an issue here with the path and the field, without your key, or
write to support@weirapp.io.

## License

MIT. The names TwitterAPI.io, X and Twitter belong to their owners and are used here only to say what this is for.
