# WeChat Official Account RSS snapshots · OneFeedAPI

## Moving several publishers into one feed reader

Run this offline in the repository root. Substitute a space-separated list of results.csv snapshots in chronological order. Each publisher gets a stable feed URL. A repeated link updates its title within that account, while two different links with the same headline remain separate.

```sh
python3 -m wechat_feed_reader.library wechat_feed_reader/expected.csv --base https://example.org/feeds/ --out public-feed
```

Replace the example base with a directory you control. Review IDs and links before hosting the XML files there, then import subscriptions.opml into your reader. For the next refresh, combine old and new snapshots in a fresh output directory and replace the hosted XML. No automatic fetching, upload or scheduling occurs.

[中文](README.md) · [API](https://onefeedapi.com/apis/wechat_mp/accounts/articles/list/?utm_source=github&utm_medium=readme&utm_campaign=wechat-feed-reader) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=readme&utm_campaign=wechat-feed-reader) · [API Key](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=readme&utm_campaign=wechat-feed-reader&capability=wechat_mp.accounts.articles.list)

Merge by article URL so two stories with the same headline survive. Open feed.xml locally. For a subscription, publish only reviewed XML to a stable address, keeping checkpoints private.

<!-- task-install -->

## Count distinct coverage in a feed

[Review instructions](https://github.com/onefeedapi/skills/tree/main/wechat-coverage-ledger)

```sh
npx skills add onefeedapi/skills --skill wechat-coverage-ledger
```

Two feed entries share a URL and a third uses the same title at a different URL. Keep two links and flag the original publisher for review.

<details>
<summary>Other tasks — choose one command</summary>

[wechat-trending-brief](https://github.com/onefeedapi/skills/tree/main/wechat-trending-brief)

`npx skills add onefeedapi/skills --skill wechat-trending-brief`

[wechat-index-spikes](https://github.com/onefeedapi/skills/tree/main/wechat-index-spikes)

`npx skills add onefeedapi/skills --skill wechat-index-spikes`

</details>

<!-- /task-install -->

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

## [Review engagement](skills/wechat-article-engagement/SKILL.md)

Keep the feed snapshot time separate from the metric observation time. A missing share count stays unknown. Live lookups require the OneFeedAPI MCP service and cost approval.

```sh
npx skills add onefeedapi/skills --skill wechat-article-engagement
```

[OneFeedAPI Skills](https://github.com/onefeedapi/skills/tree/main/wechat-article-engagement) · [MIT (wechat-article-engagement)](skills/wechat-article-engagement/LICENSE)
