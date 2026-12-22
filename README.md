# 微信公众号 RSS 订阅快照 · OneFeedAPI

[English](README.en.md) · [API](https://onefeedapi.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github&utm_medium=readme&utm_campaign=wechat-feed-reader) · [Pricing](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=readme&utm_campaign=wechat-feed-reader) · [API Key](https://onefeedapi.com/console/?utm_source=github&utm_medium=readme&utm_campaign=wechat-feed-reader)

按原文 URL 合并多次快照。两篇同名文章仍是两个条目。用本地阅读器打开 feed.xml。订阅器需要稳定地址时，仅把审核后的 XML 放到你控制的静态地址，切勿上传整个运行目录。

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
