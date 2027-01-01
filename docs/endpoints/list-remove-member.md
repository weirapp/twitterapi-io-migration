# TwitterAPI.io list/remove_member: what to use instead

`POST /twitter/list/remove_member`: remove an account from a List (a write).

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. Weir does not have this endpoint: its compatible address answers HTTP 501 with a pointer.

## What to use instead

Weir is read-only: it never removes from or edits Lists. X's own API manages List members when the List's owner signs in with OAuth.

- [TwitterAPI.io alternatives](https://weirapp.io/compare/twitterapi-io-alternatives)

This page with more detail: [weirapp.io/migrate/twitterapi-io/list-remove-member](https://weirapp.io/migrate/twitterapi-io/list-remove-member). All endpoints: [docs](../README.md).
