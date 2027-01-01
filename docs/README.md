# TwitterAPI.io's endpoints on Weir

TwitterAPI.io shut down on 19 December 2026. Of its 42 endpoints, 31 work on Weir at the same paths under
`https://api.weirapp.io/compat/twitterapi-io`, with a Weir key in the same `X-API-Key` header. Each name leads to its page: the old call,
the new call in Python and curl, the parameters and the cost.

## Search and mentions

| Endpoint | What it does | On Weir |
| --- | --- | --- |
| [`GET /twitter/tweet/advanced_search`](endpoints/tweet-advanced-search.md) | Search posts by query, latest or top | works at the same path |
| [`GET /twitter/user/mentions`](endpoints/user-mentions.md) | Posts that mention an account | works at the same path |

## Posts, replies and quotes

| Endpoint | What it does | On Weir |
| --- | --- | --- |
| [`GET /twitter/tweets`](endpoints/tweets.md) | Posts by id, up to 50 a call | works at the same path |
| [`GET /twitter/article`](endpoints/article.md) | The X Article a post carries | works at the same path |
| [`GET /twitter/tweet/replies`](endpoints/tweet-replies.md) | Replies to a post, with an optional time window | works at the same path |
| [`GET /twitter/tweet/replies/v2`](endpoints/tweet-replies-v2.md) | Replies sorted by relevance, latest or likes | works at the same path |
| [`GET /twitter/tweet/thread_context`](endpoints/tweet-thread-context.md) | The conversation around a post | works at the same path |
| [`GET /twitter/tweet/quotes`](endpoints/tweet-quotes.md) | Posts quoting a post | works at the same path |
| [`GET /twitter/tweet/retweeters`](endpoints/tweet-retweeters.md) | Accounts that reposted a post | works at the same path |

## Accounts and timelines

| Endpoint | What it does | On Weir |
| --- | --- | --- |
| [`GET /twitter/user/info`](endpoints/user-info.md) | One account's profile | works at the same path |
| [`GET /twitter/user_about`](endpoints/user-about.md) | “About this account”: country, username changes | works at the same path |
| [`GET /twitter/user/batch_info_by_ids`](endpoints/user-batch-info-by-ids.md) | Profiles by account id | works at the same path |
| [`GET /twitter/user/search`](endpoints/user-search.md) | Accounts matching a name or keyword | works at the same path |
| [`GET /twitter/user/last_tweets`](endpoints/user-last-tweets.md) | An account's latest posts, with its pinned post | works at the same path |
| [`GET /twitter/user/tweet_timeline`](endpoints/user-tweet-timeline.md) | An account's timeline, by user id | works at the same path |
| [`GET /twitter/user/subscriptions`](endpoints/user-subscriptions.md) | Creators an account subscribes to | works at the same path |

## Followers and following

| Endpoint | What it does | On Weir |
| --- | --- | --- |
| [`GET /twitter/user/followers`](endpoints/user-followers.md) | An account's followers, up to 200 a page | works at the same path |
| [`GET /twitter/user/followers_ids`](endpoints/user-followers-ids.md) | Follower ids only, up to 5,000 a page | works at the same path |
| [`GET /twitter/user/followings`](endpoints/user-followings.md) | Accounts an account follows | works at the same path |
| [`GET /twitter/user/verifiedFollowers`](endpoints/user-verified-followers.md) | An account's followers with a blue check | another call does part of it |
| [`GET /twitter/user/check_follow_relationship`](endpoints/user-check-follow-relationship.md) | Whether one account follows another, and back | another call does part of it |

## Lists and Spaces

| Endpoint | What it does | On Weir |
| --- | --- | --- |
| [`GET /twitter/list/tweets`](endpoints/list-tweets.md) | A List's posts, with an optional time window | works at the same path |
| [`GET /twitter/list/tweets_timeline`](endpoints/list-tweets-timeline.md) | A List's timeline | works at the same path |
| [`GET /twitter/list/members`](endpoints/list-members.md) | The members of a List | works at the same path |
| [`GET /twitter/list/followers`](endpoints/list-followers.md) | Accounts that follow a List | another call does part of it |
| [`GET /twitter/spaces/detail`](endpoints/spaces-detail.md) | A Space's details | works at the same path |
| [`POST /twitter/list/add_member`](endpoints/list-add-member.md) | Add an account to a List (a write) | not on Weir |
| [`POST /twitter/list/remove_member`](endpoints/list-remove-member.md) | Remove an account from a List (a write) | not on Weir |

## Your account

| Endpoint | What it does | On Weir |
| --- | --- | --- |
| [`GET /oapi/my/info`](endpoints/my-info.md) | Your remaining credits | works at the same path |

## Trends and Communities

| Endpoint | What it does | On Weir |
| --- | --- | --- |
| [`GET /twitter/trends`](endpoints/trends.md) | Trending topics for a place (WOEID) | not on Weir |
| [`GET /twitter/community/info`](endpoints/community-info.md) | An X Community's details | not on Weir |
| [`GET /twitter/community/members`](endpoints/community-members.md) | A Community's members | not on Weir |
| [`GET /twitter/community/moderators`](endpoints/community-moderators.md) | A Community's moderators | not on Weir |
| [`GET /twitter/community/tweets`](endpoints/community-tweets.md) | A Community's posts | not on Weir |
| [`GET /twitter/community/get_tweets_from_all_community`](endpoints/community-get-tweets-from-all-community.md) | Search posts across all Communities | another call does part of it |

## Filter rules and the user stream

| Endpoint | What it does | On Weir |
| --- | --- | --- |
| [`POST /oapi/tweet_filter/add_rule`](endpoints/tweet-filter-add-rule.md) | Add a filter rule that pushes matching posts | works at the same path |
| [`GET /oapi/tweet_filter/get_rules`](endpoints/tweet-filter-get-rules.md) | List your filter rules | works at the same path |
| [`POST /oapi/tweet_filter/update_rule`](endpoints/tweet-filter-update-rule.md) | Change a rule's query, interval or on/off state | works at the same path |
| [`DELETE /oapi/tweet_filter/delete_rule`](endpoints/tweet-filter-delete-rule.md) | Delete a filter rule | works at the same path |
| [`POST /oapi/x_user_stream/add_user_to_monitor_tweet`](endpoints/x-user-stream-add-user-to-monitor-tweet.md) | Watch an account for new posts | works at the same path |
| [`GET /oapi/x_user_stream/get_user_to_monitor_tweet`](endpoints/x-user-stream-get-user-to-monitor-tweet.md) | List the accounts being watched | works at the same path |
| [`POST /oapi/x_user_stream/remove_user_to_monitor_tweet`](endpoints/x-user-stream-remove-user-to-monitor-tweet.md) | Stop watching an account | works at the same path |
