"""A program written for TwitterAPI.io. Only BASE and the key are new."""
import json
import os
import urllib.parse
import urllib.request

# BASE = "https://api.twitterapi.io"                          # answers HTTP 410 since 19 December 2026
BASE = "https://api.weirapp.io/compat/twitterapi-io"
KEY = os.environ["WEIR_API_KEY"]


def get(path, **params):
    request = urllib.request.Request(f"{BASE}{path}?{urllib.parse.urlencode(params)}", headers={"X-API-Key": KEY})
    with urllib.request.urlopen(request, timeout=60) as answer:
        return json.load(answer)


if __name__ == "__main__":
    print(get("/twitter/user/info", userName="NASA")["data"]["followers"], "followers")
    for tweet in get("/twitter/tweets", tweet_ids="20")["tweets"]:
        print(tweet["author"]["userName"], tweet["likeCount"], tweet["text"])
