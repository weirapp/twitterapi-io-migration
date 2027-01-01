#!/usr/bin/env python3
"""Find every TwitterAPI.io call in a project and say which ones keep working on Weir.

    python scan.py            # the folder you are in
    python scan.py path/to/project

Reads files only. No network, no packages, changes nothing. Works with Python 3.8 and newer.
"""
import os
import re
import sys

OLD = "https://api.twitterapi.io"
NEW = "https://api.weirapp.io/compat/twitterapi-io"
OLD_STREAM = "wss://ws.twitterapi.io"
NEW_STREAM = "wss://api.weirapp.io/compat/twitterapi-io"

WORKS = """
/twitter/tweet/advanced_search /twitter/tweets /twitter/article /twitter/tweet/replies
/twitter/tweet/replies/v2 /twitter/tweet/thread_context /twitter/tweet/quotes /twitter/tweet/retweeters
/twitter/user/info /twitter/user_about /twitter/user/batch_info_by_ids /twitter/user/search
/twitter/user/last_tweets /twitter/user/tweet_timeline /twitter/user/mentions /twitter/user/subscriptions
/twitter/user/followers /twitter/user/followers_ids /twitter/user/followings /twitter/list/tweets
/twitter/list/tweets_timeline /twitter/list/members /twitter/spaces/detail /oapi/my/info
/oapi/tweet_filter/add_rule /oapi/tweet_filter/get_rules /oapi/tweet_filter/update_rule
/oapi/tweet_filter/delete_rule /oapi/x_user_stream/add_user_to_monitor_tweet
/oapi/x_user_stream/get_user_to_monitor_tweet /oapi/x_user_stream/remove_user_to_monitor_tweet
/twitter/tweet/websocket
""".split()

INSTEAD = {
    "/twitter/user/verifiedFollowers": "read /twitter/user/followers and keep those with isBlueVerified",
    "/twitter/user/check_follow_relationship": "read /twitter/user/followings and look for the account",
    "/twitter/list/followers": "no replacement",
    "/twitter/list/add_member": "no replacement: Weir only reads",
    "/twitter/list/remove_member": "no replacement: Weir only reads",
    "/twitter/trends": "no replacement",
    "/twitter/community/": "no replacement",
}

SKIP = {".git", "node_modules", ".venv", "venv", "dist", "build", ".next", "__pycache__", "target"}
TEXT = (".py .js .mjs .cjs .ts .tsx .jsx .json .go .rs .rb .php .java .kt .cs .sh .yml .yaml .toml .env "
        ".ini .cfg .md .mdx .ipynb .txt .sql .lua .dart .swift").split()
PATH = re.compile(r"/(?:twitter|oapi)/[A-Za-z_]+(?:/[A-Za-z0-9_]+)*")
HOST = re.compile(r"api\.twitterapi\.io|twitterapi\.io", re.I)


def verdict(path):
    path = path.rstrip("/")
    if path in WORKS:
        return True, "keeps working"
    for start, instead in INSTEAD.items():
        if path == start.rstrip("/") or path.startswith(start):
            return False, instead
    return None, "not an address of TwitterAPI.io that we know"


def files(top):
    if os.path.isfile(top):
        yield top
        return
    for folder, names, found in os.walk(top):
        names[:] = [n for n in names if n not in SKIP]
        for name in found:
            if os.path.splitext(name)[1].lower() in TEXT or name.startswith(".env"):
                yield os.path.join(folder, name)


def main(top):
    hosts, good, other = [], 0, 0
    lines = []
    for name in files(top):
        if os.path.abspath(name) == os.path.abspath(__file__):
            continue
        try:
            with open(name, encoding="utf-8", errors="ignore") as handle:
                text = handle.read()
        except OSError:
            continue
        if not HOST.search(text):
            continue
        for number, line in enumerate(text.splitlines(), 1):
            if HOST.search(line):
                hosts.append(f"{name}:{number}")
            for path in PATH.findall(line):
                works, note = verdict(path)
                if works is None:
                    continue
                good += works
                other += not works
                lines.append(f"  {'ok  ' if works else 'NO  '} {path:<44} {name}:{number}" + ("" if works else f"\n       instead: {note}"))
    if not hosts:
        print("No TwitterAPI.io address found.")
        return 0
    print(f"Address of TwitterAPI.io in {len(hosts)} line(s): {', '.join(hosts[:8])}{' ...' if len(hosts) > 8 else ''}\n")
    print("\n".join(lines) or "  No endpoint path found next to it.")
    print(f"\n{good} call(s) keep working, {other} need another way.")
    print(f"Change the base address:\n  {OLD}\n  {NEW}\nand put a Weir key where the TwitterAPI.io key was (header X-API-Key).")
    if any("/twitter/tweet/websocket" in line for line in lines):
        print(f"The WebSocket:\n  {OLD_STREAM}\n  {NEW_STREAM}")
    return 1 if other else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
