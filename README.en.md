# WeChat Official Account RSS snapshots · OneFeedAPI

[中文](README.md) · [API](https://onefeedapi.com/apis/wechat_mp/accounts/articles/list/?utm_source=github&utm_medium=readme&utm_campaign=wechat-feed-reader) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=readme&utm_campaign=wechat-feed-reader) · [API Key](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=readme&utm_campaign=wechat-feed-reader&capability=wechat_mp.accounts.articles.list)

Merge by article URL so two stories with the same headline survive. Open feed.xml locally. For a subscription, publish only reviewed XML to a stable address, keeping checkpoints private.

## Offline trial

Use Python 3.9 or later. The default run uses bundled fixtures. Merging identical snapshots leaves only the header in new.csv.

```sh
python3 -m pip install git+https://github.com/onefeedapi/wechat-feed-reader.git
wechat-feed-reader
sample="$HOME/.onefeedapi-examples/wechat-feed-reader/demo/results.csv"
wechat-feed-reader --merge "$sample" "$sample" --out merged-demo
```

## Opt-in live query

Replace gh_demo with the public identifier. Set ONEFEED_API_KEY privately. This requests at most one page. An empty page may be billed.

```sh
echo '{"id":"gh_demo"}' > source.json
wechat-feed-reader --live --input source.json --steps 1 --budget 0.02 --run snapshot01
```

The USD budget covers the entire run. Resume with the same name and a higher total ceiling if needed. Check billing before retrying expired or uncertain requests. Use a new name for a fresh snapshot. Merge older then newer into a fresh folder. Missing rows are retained. Use authorized public data only.
