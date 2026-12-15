# 推广方案与可复制文案 / Promotion plan and copy-ready posts

原则：先给价值，链接放最后；只在相关话题下自然分享，不刷屏、不硬广、
不冒充路人。发帖前把文案里的 `[仓库地址]` 换成真实仓库地址。
邀请链接由 `config.json` 单点配置、脚本渲染，披露句不要删。

<!-- BEGIN:referral-zh -->
> **邀请链接披露**：[Refuseless 邀请链接 / referral link](https://refuseless.com/?ref=sn20itro) 是维护者的 Refuseless 邀请链接。通过它注册并累计充值达到官网提示的门槛，你可获赠送额度（2026-12-15 实测注册弹窗为累计约 144 元送约 36 元，与邀请页约 72 元的说法不一致，以注册时页面提示为准）；维护者可得约 36 元佣金。不通过邀请链接注册价格不变，只是没有赠送。
<!-- END:referral-zh -->

## 中文渠道

### linux.do（酒馆相关话题下）

标题：`整理了 9 家未审查 API 的价格对比 + 酒馆接入教程，含月成本测算`

正文要点：酒馆每月约 9 元量级；能用卡付的最便宜一家输出约 2.74 元/百万；
两家仅加密货币的月成本更低但付款麻烦；大陆借记卡、支付宝、退款、跑路
风险都写了未核实项。文末放仓库地址，并声明含邀请链接。

可复制文案：

> 用酒馆一直纠结买哪家未审查 API，索性把 9 家 DeepSeek 未审查版的
> 价格、付款方式、最低充值整理成了一个仓库，还按每天 50 轮算了月成本
> （最便宜约 8.55 元/月，能用卡付的最便宜约 9.18 元/月）。中文版专门
> 写了大陆万事达借记卡、支付宝未核实、退款和跑路风险，酒馆接入步骤
> 也手把手写了。仓库里含我的邀请链接，已声明，不走链接价格一样。
> [仓库地址]

### 知乎

标题：`SillyTavern 酒馆用什么 API 便宜？未审查模型价格对比（2026-12 核查）`

正文要点：先答问题再给表：月成本口径、卡付与加密货币的区别、
先充最低额约 36 元试水。避坑：知乎对营销敏感，披露必须放前面，
不要在多个回答下重复贴同一段。

### V2EX

标题：`[分享] 未审查 LLM API 价格对比仓库，中英双语，自动更新`

正文要点：技术向讲自动化（价格 JSON 单一数据源、GitHub Actions 每日
闸门、试运行一周到期建 Issue 询问），附价格表截图式摘要，链接最后。

### 即刻

短文案：

> 把 9 家未审查 API 价格整理成仓库了，酒馆一个月约 9 元。能用卡付的
> 最便宜那家输出约 2.74 元/百万。含我的邀请链接，已声明。[仓库地址]

### 贴吧 / B站酒馆教程评论区

只在有人问「酒馆 API 哪家便宜/怎么接」时回复，先直接回答问题
（接入填 Chat Completion、地址、模型名），再附仓库链接。
不要在无关帖子下刷，不要复制同一段到处贴。

可复制回复：

> 酒馆里选 Chat Completion，来源选自定义 OpenAI 兼容，地址填平台的
> /v1 接口，模型选未审查版那个名字就行。我把 9 家价格和月成本整理
> 在这了，含邀请链接已声明：[仓库地址]

## English channels

### Reddit r/SillyTavernAI / r/LocalLLaMA

Title: `I compared 9 abliterated DeepSeek API providers: prices, payment
methods, and SillyTavern monthly cost`

Body points: monthly scenario (9M input + 0.75M output tokens), crypto-only
providers cheapest on monthly cost, cheapest card-payable option and why,
risks stated plainly. Disclose the referral link in the post itself;
check each subreddit's self-promotion rules first and do not cross-post
the identical text everywhere.

Copy-ready post:

> I kept going back and forth on which uncensored API to use with
> SillyTavern, so I put 9 abliterated DeepSeek V4.1 Flash providers into
> one repo: input/output prices, payment methods, minimum top-ups, and a
> monthly cost model (50 turns/day ≈ CNY 8.55–40.50/month depending on
> provider). Two crypto-only providers are cheapest monthly; the cheapest
> card-payable one is about CNY 9.18/month. The repo contains my disclosed
> referral link for one provider — prices are identical without it, and
> rankings are computed from prices, not adjusted for the referral.
> [仓库地址]

### Hacker News

Title: `Uncensored LLM API price comparison with a self-maintaining repo`

Angle: the automation, not the referral — single-source price JSON,
daily-gate GitHub Actions, 7-day trial that opens an Issue asking the
owner whether to continue, stale prices never relabelled. Submit once,
answer comments honestly, disclose the referral link in the first comment.

### GitHub topics

`uncensored-llm` `abliterated` `llm-api` `price-comparison` `sillytavern`
`roleplay` `deepseek` `api-pricing`。仓库描述里带
"uncensored / abliterated LLM API price comparison" 与
"SillyTavern 酒馆未审查 API"，中英关键词都覆盖。
