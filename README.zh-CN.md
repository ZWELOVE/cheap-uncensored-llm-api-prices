<p align="center">
  <img src="assets/banner.svg" alt="未审查大模型 API 价格对比 — SillyTavern 酒馆指南与 DeepSeek 未审查版比价" width="100%">
</p>

<h1 align="center">未审查大模型 API 价格对比</h1>

<p align="center">
  <b>SillyTavern 酒馆用户选未审查 API，看这一篇就够了。</b><br>
  对比 9 家平台的 DeepSeek V4.1 Flash 未审查版（abliterated）价格，<br>
  重点写中文用户最关心的事：大陆万事达 / Visa 借记卡能不能付、<br>
  支不支持支付宝、最低充多少、退款怎么算、会不会跑路。
</p>

<p align="center">
  <a href="README.md"><img alt="English" src="https://img.shields.io/badge/English-README-1f3a5f?style=flat-square"></a>
  <a href="#价格表deepseek-v41-flash-未审查版"><img alt="平台：9 家" src="https://img.shields.io/badge/%E5%B9%B3%E5%8F%B0-9_%E5%AE%B6-b91c1c?style=flat-square"></a>
  <a href="#数据与自动化"><img alt="每天自动核查" src="https://img.shields.io/badge/%E4%BB%B7%E6%A0%BC-%E6%AF%8F%E5%A4%A9%E8%87%AA%E5%8A%A8%E6%A0%B8%E6%9F%A5-2f6f6a?style=flat-square"></a>
  <a href="docs/sillytavern.zh-CN.md"><img alt="酒馆接入指南" src="https://img.shields.io/badge/%E9%85%92%E9%A6%86-%E6%8E%A5%E5%85%A5%E6%8C%87%E5%8D%97-d9a441?style=flat-square"></a>
  <a href="#中文用户付款专题"><img alt="大陆卡付款专题" src="https://img.shields.io/badge/%E5%A4%A7%E9%99%86%E5%8D%A1-%E4%BB%98%E6%AC%BE%E4%B8%93%E9%A2%98-5b4a8a?style=flat-square"></a>
</p>

<p align="center">
  <a href="README.md">English</a> ·
  <a href="docs/sillytavern.zh-CN.md">酒馆接入指南</a> ·
  <a href="docs/sillytavern.md">SillyTavern guide</a>
</p>

| 💳 能用卡付最便宜 | 🎭 酒馆月成本 | 🔄 价格新鲜度 | 🧾 中文付款专题 |
|---|---|---|---|
| **输出约 2.74 元 / 百万**（Refuseless） | **约 9.18 元 / 月**（典型酒馆用量） | 自动化每天核查，每行标上次核查日期，旧价不冒充新价 | 大陆借记卡、支付宝、最低充值、退款与跑路风险，一次写清 |

酒馆 API、酒馆未审查模型、SillyTavern 接入、角色扮演 API 便宜——
这些关键词对应的答案都在下面和酒馆章节里。

价格核查日期 **2026-12-15**。人民币价按固定汇率约 7.2 元兑 1 美元换算
（标注日期同为 2026-12-15），是估算值，实际扣款以平台和发卡行结算为准，
还会叠加可能的跨境/货币转换费用。自动化会核查已配置的价格源并重新生成
下表；每行都标上次核查日期，旧价不会冒充新价。

**目录：** [价格表](#价格表deepseek-v41-flash-未审查版) ·
[中文用户付款专题](#中文用户付款专题) · [酒馆（SillyTavern）](#酒馆sillytavern) ·
[常见问题](#常见问题) · [数据与自动化](#数据与自动化)

---

## 价格表（DeepSeek V4.1 Flash 未审查版）

<!-- BEGIN:price-table-zh -->
按**输出价**排序（角色扮演的主要成本项）。Refuseless 在这个口径下排第一，也是能用卡付的里面最便宜的；但按酒馆月成本算，两家仅加密货币的平台更低，见酒馆章节，排序没有为邀请链接改动。

| 平台 | 输入（元/百万） | 输出（元/百万） | 输入（美元/百万） | 输出（美元/百万） | 付款方式 | 支付宝 / 微信 | 最低充值 | 上次核查 | 状态 | 备注 |
|---|---:|---:|---:|---:|---|---|---|---|---|---|
| [Refuseless（邀请链接）](https://refuseless.com/?ref=sn20itro) | 0.79 | 2.74 | 0.110 | 0.380 | 💳 🪙 Visa/Mastercard/支付宝/加密货币 | ![Alipay](https://img.shields.io/badge/Alipay-1677FF?style=flat-square&logo=alipay&logoColor=white) | 约 36 元 | 2026-12-15 | 已配置自动核查 | 1214 版。输出价为全表最低，也是能用卡付的里面最便宜的。邀请链接披露见下。 |
| [Dagon Inference](https://inference.dagon.so) | 0.71 | 2.85 | 0.099 | 0.396 | 🪙 仅加密货币 | ❌ | 未核实 | 2026-12-15 | 未配置自动抓价源 | 酒馆月成本最低，但只能用加密货币付款。 |
| [Lutheos](https://lutheos.com) | 0.72 | 2.88 | 0.100 | 0.400 | 🪙 仅加密货币 | ❌ | 未核实 | 2026-12-15 | 未配置自动抓价源 | 酒馆月成本第二低，但只能用加密货币付款。 |
| Abliterator / OpenScale | 0.86 | 3.24 | 0.120 | 0.450 | 💳 收卡（OpenScale 有卡手续费） | ⚠️ 未核实 | 未核实 | 2026-12-15 | 未配置自动抓价源 | OpenScale 的卡手续费未计入 token 牌价。 |
| [CommentLLM](https://commentllm.com) | 1.08 | 4.18 | 0.150 | 0.580 | 未核实 | ⚠️ 未核实 | 未核实 | 2026-12-15 | 未配置自动抓价源 | 付款方式未核实，不要默认大陆发行的卡能付。 |
| Experiential Labs | 1.62 | 6.48 | 0.225 | 0.900 | 💳 收卡，要过卡和 IP 检查 | ⚠️ 未核实 | 未核实 | 2026-12-15 | 未配置自动抓价源 | 付款前要过卡和 IP 检查，门槛更高。 |
| [OpenUncensored](https://openuncensored.com) | 2.38 | 9.50 | 0.330 | 1.320 | 💳 收卡 | ![Alipay](https://img.shields.io/badge/Alipay-1677FF?style=flat-square&logo=alipay&logoColor=white) ![WeChat Pay](https://img.shields.io/badge/WeChat_Pay-07C160?style=flat-square&logo=wechat&logoColor=white) | 未核实 | 2026-12-15 | 未配置自动抓价源 | 1214 版，路由器模式。价格已于 2026-12-15 按其官网文档更正（草稿表原为 0.28 / 1.12）。 |
| Venice / NanoGPT | 2.38 | 9.50 | 0.330 | 1.320 | 💳 收卡 | ⚠️ 未核实 | 未核实 | 2026-12-15 | 未配置自动抓价源 | 品牌更知名，token 价格明显更高。 |
| [Morse](https://trymorse.ai) | 3.60 | 10.80 | 0.500 | 1.500 | 💳 收卡 | ⚠️ 未核实 | 未核实 | 2026-12-15 | 未配置自动抓价源 | 主打不留存数据；本表价格最高。 |
<!-- END:price-table-zh -->

<!-- BEGIN:referral-zh -->
> **邀请链接披露**：[Refuseless 邀请链接 / referral link](https://refuseless.com/?ref=sn20itro) 是维护者的 Refuseless 邀请链接。通过它注册并累计充值达到官网提示的门槛，你可获赠送额度（2026-12-15 实测注册弹窗为累计约 144 元送约 36 元，与邀请页约 72 元的说法不一致，以注册时页面提示为准）；维护者可得约 36 元佣金。不通过邀请链接注册价格不变，只是没有赠送。
<!-- END:referral-zh -->

## 中文用户付款专题

### 大陆万事达 / Visa 借记卡能不能付？

- **Refuseless**：宣称收 Visa / 万事达 / 加密货币，最低充值约 36 元。
  但大陆借记卡在境外小平台的实际成功率**未核实**——发卡行风控、3D 验证、
  平台支付通道都会影响结果，没有可靠的成功率数据。正确姿势是先充最低额
  约 36 元试水，到账且能正常调用再考虑多充。
- **Abliterator / OpenScale、OpenUncensored、Venice / NanoGPT、Morse**：
  均宣称收卡；OpenScale 另收卡手续费（牌价未含）。大陆借记卡成功率同样
  未逐家核实。
- **Experiential Labs**：收卡但要过卡和 IP 检查，门槛最高。
- **CommentLLM**：付款方式未核实，不要默认能付。
- **Dagon Inference、Lutheos**：仅加密货币。没有币的话，为省每月不到
  1 元去买币转账，手续费和折腾通常不划算。

### 支付宝 / 微信？

9 家逐家核查结果（2026-12-15，表内「支付宝 / 微信」列同步标注）：
**OpenUncensored 支持支付宝和微信支付**（官网称有用户以这两种方式付款，
实际以结账页显示为准）；**Refuseless 支持支付宝**（维护者 2026-12-15 在充值结账页看到，官网定价页未列，微信未见）；**Dagon Inference、
Lutheos 不支持**（仅加密货币）；
其余 5 家官方未列支付宝/微信，标为未核实，不要按「支持」做预算，
其中 NanoGPT 有第三方称微信一次性包，官方未列，未核实。
表外已知支持支付宝的是 OpenRouter，但它没有 DeepSeek 未审查版（只有
Venice Uncensored，输入约 1.44 元、输出约 6.48 元/百万，以及角色扮演
小模型 Llama 3 8B Lunaris，输入约 0.29 元、输出约 0.36 元/百万），
不在本表对比范围内。

### 最低充值与退款

- Refuseless 最低充值约 36 元；邀请赠送门槛以注册页弹窗为准（2026-12-15 实测累计约 144 元送约 36 元，与邀请页约 72 元说法不一致）
  额度（披露见上表下与文末）。
- 据 2026-12-15 已知信息，Refuseless 卡充值在用掉不到 5% 时可退款；
  超出条件、加密货币充值等情形的退款规则未核实，充之前先看平台条款页。
- 其余平台最低充值未核实，表中如实标注，不编数字。

### 跑路与口碑风险（先说丑话）

这类小平台的常见坑：充值不到账、客服失联、模型偷换小模型、token 计费
虚报、突然停服余额清零。Refuseless 已知情况（2026-12-15）：美国怀俄明州
公司；Trustpilot 有 1 条差评称充值约 36 元 11 天未到账；国内检测站
Veridrop 4 次检测中位分 84，token 计费口径存疑。结论不是「不能用」，
而是**只充最低额、余额别囤**：酒馆典型用量下约 36 元能用约 3.9 个月，
囤大额没有任何收益，只有风险。

### 怎么选（一句话版）

能用卡付、想最便宜：Refuseless（输出约 2.74 元/百万，全表最低）。
已经有加密货币：Dagon / Lutheos 月成本略低（约 8.55 / 8.64 元，
Refuseless 约 9.18 元）。想要大品牌：Venice / NanoGPT，月成本约 3 倍。
在意不留存：Morse，本表最贵。参照系：DeepSeek 官方普通版 Flash 峰时
输入约 2.16 元、输出约 8.64 元/百万，闲时减半——未审查小平台比官方
峰时还便宜，便宜的代价就是上面那些风险，自己权衡。

## 酒馆（SillyTavern）

接入教程、月成本测算、参数建议、模型选型、排障：
[docs/sillytavern.zh-CN.md](docs/sillytavern.zh-CN.md)。

## 常见问题

<details>
<summary><b>什么是 abliterated？</b></summary>

通过修改模型权重去掉/大幅削弱拒绝行为的版本，
角色扮演和小说续写基本不拒绝。它不提升智力，质量取决于基座模型和
平台是否真的在跑这个模型。

</details>

<details>
<summary><b>价格保真吗？</b></summary>

不保证。小平台调价、加费、跑路都常见，所以每行标
上次核查日期。目前只有 Refuseless 配置了公开价格源做自动核查；其余
其余 8 家尚未配置自动抓价源，价格保留 2026-12-15 核查值并标注
「未配置自动抓价源」；表中平台名链接到已核实的官网（合并条目与
未核实官网的不加链接）——宁可写明缺口，也不编 URL 假装全自动。

</details>

<details>
<summary><b>邀请链接是广告吗？</b></summary>

是已披露的邀请链接（表下和文末各一份披露）。
排序由脚本按价格自动算，不为链接改名次：按酒馆月成本，两家仅
加密货币的平台排在 Refuseless 前面，表里写得明明白白。

</details>

## 数据与自动化

- 唯一价格源：[`data/prices.json`](data/prices.json)
- 邀请链接单点配置：[`config.json`](config.json)
- 渲染/抓价/链接检查/试运行状态机：[`scripts/`](scripts/)
- 每日闸门工作流（试运行 7 天每天更新，到期自动建 Issue 问维护者是否
  继续；正式期每 7 天更新；7 天不回复自动停用）：
  [`.github/workflows/`](.github/workflows/)

<!-- BEGIN:referral-zh -->
> **邀请链接披露**：[Refuseless 邀请链接 / referral link](https://refuseless.com/?ref=sn20itro) 是维护者的 Refuseless 邀请链接。通过它注册并累计充值达到官网提示的门槛，你可获赠送额度（2026-12-15 实测注册弹窗为累计约 144 元送约 36 元，与邀请页约 72 元的说法不一致，以注册时页面提示为准）；维护者可得约 36 元佣金。不通过邀请链接注册价格不变，只是没有赠送。
<!-- END:referral-zh -->

---

<p align="center">
  ⭐ 觉得这份对比有用，点个 <b>Star</b> 收藏一下，价格更新时更容易找到。
</p>
