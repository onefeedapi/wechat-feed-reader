# 微信公众号 RSS 订阅快照 · OneFeedAPI

## 多个公众号怎么一次导入 RSS 阅读器？

在仓库根目录运行下面的离线示例。实际使用时把示例 CSV 替换成多个账号的 results.csv，文件名之间留空格。按账号分组，同一个账号内按文章链接去重，重复链接用最后读入的标题。不同账号即使发了相同标题也会保留。

```sh
python3 -m wechat_feed_reader.library wechat_feed_reader/expected.csv --base https://example.org/feeds/ --out public-feed
```

将示例域名换成你控制的 HTTPS 目录。检查文章链接和账号 ID 后，只上传输出目录中的 XML，再把 subscriptions.opml 导入阅读器。账号对应的文件名固定，后续用新旧快照一起生成到新目录并替换托管文件。此命令不会自动采集、托管或定时刷新。

公众号文章同步按请求分别结算。失败的请求不扣费，已成功的页面仍独立计费。成功返回空列表可能产生费用。重试前先核对请求号和[价目表](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=wechat-feed-reader)。

Failed requests are free. Previously successful pages are billed individually, including empty pages where applicable. Check the request ID and [pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=wechat-feed-reader) before retrying.

[English](README.en.md) · [API](https://onefeedapi.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github&utm_medium=readme&utm_campaign=wechat-feed-reader) · [Pricing](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=readme&utm_campaign=wechat-feed-reader) · [API Key](https://onefeedapi.com/console/?utm_source=github&utm_medium=readme&utm_campaign=wechat-feed-reader&capability=wechat_mp.accounts.articles.list)

按原文 URL 合并多次快照。两篇同名文章仍是两个条目。用本地阅读器打开 feed.xml。订阅器需要稳定地址时，仅把审核后的 XML 放到你控制的静态地址，切勿上传整个运行目录。

<!-- task-install -->

## 区分转载和新增报道 · Count distinct coverage in a feed

[查看技能说明 · Review instructions](https://github.com/onefeedapi/skills/tree/main/wechat-coverage-ledger)

```sh
npx skills add onefeedapi/skills --skill wechat-coverage-ledger
```

只看订阅快照。同一链接两次出现，另有同标题不同链接一条。输出两个链接，把首发关系标为待核查。

Two feed entries share a URL and a third uses the same title at a different URL. Keep two links and flag the original publisher for review.

<details>
<summary>其他任务 · Choose one command</summary>

[公众号近三日热门文章选题 · wechat-trending-brief](https://github.com/onefeedapi/skills/tree/main/wechat-trending-brief)

`npx skills add onefeedapi/skills --skill wechat-trending-brief`

[微信指数热点异常日分析 · wechat-index-spikes](https://github.com/onefeedapi/skills/tree/main/wechat-index-spikes)

`npx skills add onefeedapi/skills --skill wechat-index-spikes`

</details>

<!-- /task-install -->

## 离线演示

需要 Python 3.9 或更高版本。安装后默认读取本地模拟数据。把同一份结果合并两次，new.csv 应只有表头。

```sh
python3 -m pip install git+https://github.com/onefeedapi/wechat-feed-reader.git
wechat-feed-reader
sample="$HOME/.onefeedapi-examples/wechat-feed-reader/demo/results.csv"
wechat-feed-reader --merge "$sample" "$sample" --out merged-demo
```

## 真实查询需要单独授权

把 gh_demo 替换为真实公开标识。通过环境变量 ONEFEED_API_KEY 提供密钥。以下命令最多请求一页，空页也可能计费。

```sh
echo '{"id":"gh_demo"}' > source.json
wechat-feed-reader --live --input source.json --steps 1 --budget 0.02 --run snapshot01
```

预算以美元计，涵盖同一运行累计预留。继续翻页时沿用原运行名并按需提高总预算。游标过期或费用不明时先检查账单。同一来源的新快照用新运行名，合并时先旧后新，输出到不存在的目录。缺失条目不会被推断为删除。只处理有权访问的公开数据。

## [公众号文章表现 · Review engagement](skills/wechat-article-engagement/SKILL.md)

分开记录订阅快照时间和阅读量采样时间，未返回的分享量留空。 实时查询需另行配置 OneFeedAPI MCP 并确认费用。

Keep the feed snapshot time separate from the metric observation time. A missing share count stays unknown. Live lookups require the OneFeedAPI MCP service and cost approval.

```sh
npx skills add onefeedapi/skills --skill wechat-article-engagement
```

[OneFeedAPI Skills](https://github.com/onefeedapi/skills/tree/main/wechat-article-engagement) · [MIT (wechat-article-engagement)](skills/wechat-article-engagement/LICENSE)
