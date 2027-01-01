# TwitterAPI.io list/add_member: what to use instead

`POST /twitter/list/add_member`: add an account to a List (a write).

TwitterAPI.io shut down on 19 December 2026 and answers HTTP 410. Weir does not have this endpoint: its compatible address answers HTTP 501 with a pointer.

## What to use instead

Weir is read-only: it never adds to or edits Lists. X's own API manages List members when the List's owner signs in with OAuth.

- [TwitterAPI.io alternatives](https://weirapp.io/compare/twitterapi-io-alternatives)

This page with more detail: [weirapp.io/migrate/twitterapi-io/list-add-member](https://weirapp.io/migrate/twitterapi-io/list-add-member). All endpoints: [docs](../README.md).
