// A program written for TwitterAPI.io. Only BASE and the key are new. Node.js 18 or newer.
// const BASE = "https://api.twitterapi.io";                  // answers HTTP 410 since 19 December 2026
const BASE = "https://api.weirapp.io/compat/twitterapi-io";
const KEY = process.env.WEIR_API_KEY;

async function get(path, params) {
  const answer = await fetch(`${BASE}${path}?${new URLSearchParams(params)}`, { headers: { "X-API-Key": KEY } });
  if (!answer.ok) throw new Error(`${answer.status} ${await answer.text()}`);
  return answer.json();
}

const user = await get("/twitter/user/info", { userName: "NASA" });
console.log(user.data.followers, "followers");
const { tweets } = await get("/twitter/tweets", { tweet_ids: "20" });
for (const tweet of tweets) console.log(tweet.author.userName, tweet.likeCount, tweet.text);
