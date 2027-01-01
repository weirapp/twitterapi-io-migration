"""Hear the tweets of your rules over the WebSocket, as TwitterAPI.io's clients did.

    pip install websocket-client
    export WEIR_API_KEY=...            # https://weirapp.io/signup
    python websocket_client.py

Add the rules or accounts first: see "Filter rules, webhooks and the WebSocket" in the README.
"""
import json
import os

import websocket


def on_message(ws, message):
    event = json.loads(message)
    if event["event_type"] == "connected":
        print("connected")
    elif event["event_type"] == "tweet":
        for tweet in event["tweets"]:
            print(event["rule_tag"], "@" + tweet["author"]["userName"], tweet["text"], tweet["url"])


websocket.WebSocketApp(
    "wss://api.weirapp.io/compat/twitterapi-io/twitter/tweet/websocket",
    header={"x-api-key": os.environ["WEIR_API_KEY"]},
    on_message=on_message,
).run_forever(reconnect=5)
