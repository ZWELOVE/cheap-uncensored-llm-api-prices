# SillyTavern Uncensored API Setup Guide

[中文版](sillytavern.zh-CN.md) · [Back to price comparison](../README.md)

Setup steps, realistic monthly roleplay cost, parameter suggestions, model
choice, and troubleshooting for using an abliterated (uncensored) API in
SillyTavern.

## 1. Setup (Refuseless as the example)

Prerequisite: an account with a small balance (minimum top-up about CNY 36;
start small) and an API key created in the provider dashboard. The key goes
only into your own SillyTavern — never share it.

1. Open SillyTavern and click the plug icon (API Connections).
2. Set API type to **Chat Completion**, not Text Completion.
3. Choose the **Custom (OpenAI-compatible)** chat completion source
   (exact wording varies by SillyTavern version).
4. Custom endpoint / API URL: `https://api.refuseless.com/v1`
5. Paste your API key into the API key field.
6. Connect / refresh the model list and select
   `deepseek-v4.1-flash-abliterated`. If the list does not load, type the
   model name manually and connect again.
7. Send a test message. A normal reply without the official model's
   refusal phrasing means you are connected.
8. Chat a few turns with a throwaway character first; confirm billing in
   the provider dashboard and acceptable speed before importing your main
   character cards.

Other providers: nearly all of them expose an OpenAI-compatible endpoint,
so the steps are identical apart from the URL, key, and model name. This
repo does not list the other eight providers' URLs (not provided, never
guessed); find them under "API" / "Developers" in each dashboard after
signing up.

## 2. Monthly cost in a SillyTavern scenario

Assumptions: about 6,000 input tokens (character card + history) and 500
output tokens per turn, 50 turns/day, 30 days/month — 9M input and 0.75M
output tokens monthly. CNY at a fixed reference rate of about 7.2 per USD
(noted 2026-12-15). Sorted by monthly cost; ranks are not adjusted for the
referral link:

<!-- BEGIN:cost-table-en -->
| Rank | Platform | Monthly cost (CNY) | Payment | Notes |
|---:|---|---:|---|---|
| 1 | Dagon Inference | 8.55 | 🪙 Crypto only ❌ No | Cheapest monthly cost in the SillyTavern scenario, but crypto-only. |
| 2 | Lutheos | 8.64 | 🪙 Crypto only ❌ No | Second cheapest monthly cost, but crypto-only. |
| 3 | Refuseless | 9.18 | 💳 🪙 Visa / Mastercard / Alipay / crypto ![Alipay](https://img.shields.io/badge/Alipay-1677FF?style=flat-square&logo=alipay&logoColor=white) | 1214 build. Lowest output price overall and the cheapest card-payable option in this table. Referral disclosure below. |
| 4 | Abliterator / OpenScale | 10.21 | 💳 Card (OpenScale adds a card fee) ⚠️ Unverified | Card fee on OpenScale is not included in the token price. |
| 5 | CommentLLM | 12.85 | Unverified ⚠️ Unverified | Payment methods not verified; do not assume mainland-issued cards work. |
| 6 | Experiential Labs | 19.44 | 💳 Card, with card and IP checks ⚠️ Unverified | Expect extra card/IP screening before paying. |
| 7 | OpenUncensored | 28.51 | 💳 Card ![Alipay](https://img.shields.io/badge/Alipay-1677FF?style=flat-square&logo=alipay&logoColor=white) ![WeChat Pay](https://img.shields.io/badge/WeChat_Pay-07C160?style=flat-square&logo=wechat&logoColor=white) | 1214 build, router-style offering. Price corrected 2026-12-15 to the figure on its own docs (was 0.28 / 1.12 in the draft table). |
| 8 | Venice / NanoGPT | 28.51 | 💳 Card ⚠️ Unverified | Better-known brands, noticeably higher token price. |
| 9 | Morse | 40.50 | 💳 Card ⚠️ Unverified | No-retention positioning; highest price in this table. |
<!-- END:cost-table-en -->

Reading it: Dagon Inference (about CNY 8.55/month) and Lutheos (about
CNY 8.64) are cheapest but crypto-only. Refuseless (about CNY 9.18) is
third and the cheapest card-payable option. A minimum top-up of about
CNY 36 lasts roughly 3.9 months at this usage; the referral bonus of about
CNY 36 adds roughly another 3.9 months. At 20 turns/day, scale costs to
about 40%. Long cards, lorebooks, and unpruned history inflate the input
side, which is where the bill grows.

<!-- BEGIN:referral-en -->
> **Referral disclosure**: [Refuseless referral link](https://refuseless.com/?ref=sn20itro) is the maintainer's Refuseless referral link. If you sign up through it and reach the top-up threshold shown on the site, you receive bonus credit (on 2026-12-15 the signup popup showed about CNY 144 in total for about CNY 36 bonus, which differs from the about CNY 72 figure on the referral page; the popup at signup governs) and about CNY 36 in bonus credit and the maintainer earns about CNY 36. Prices are the same without it; you just miss the bonus.
<!-- END:referral-en -->

## 3. Parameter suggestions

- **Temperature:** 0.8–1.0 for roleplay; start at 0.9. Too low reads stiff
  and repetitive, too high breaks character and logic.
- **Context length:** size it to your card + lorebook + history, not to the
  maximum. Every extra 1,000 context tokens at 50 turns/day adds 1.5M
  input tokens a month. Summarise/prune history regularly.
- **Max reply length:** 500–800 tokens covers most scenes; longer is both
  pricier and more prone to rambling and repetition.
- **Streaming:** on, for perceived speed; turn it off if a provider's
  stream is unstable.
- **Cache pricing:** some providers discount repeated prefixes (card,
  system prompt), but cache prices/rules for these 9 providers are
  **unverified** — do not budget assuming a cache discount. The confirmed
  levers are shorter context and pruned history.
- **Repetition penalties:** nudge up slightly when looping starts; change
  one parameter at a time and judge after a few turns.

## 4. Model choice: DeepSeek vs GLM vs Qwen (abliterated)

Data boundary first: this repo has verified prices only for DeepSeek V4.1
Flash abliterated. GLM and Qwen abliterated prices, refusal rates, and
Chinese roleplay quality on these providers are **unverified**; what
follows is selection logic, not benchmark results.

- **DeepSeek V4.1 Flash abliterated:** known-strong Chinese and long
  context; verified at about CNY 0.79 input / CNY 2.74 output per 1M on
  Refuseless, about CNY 9.18/month in the scenario above. Default choice
  absent a specific reason.
- **GLM abliterated:** if a provider you use sells it, test Chinese
  dialogue naturalness and persona retention over a long chat against
  DeepSeek on the same card before prepaying.
- **Qwen abliterated:** likewise, test Chinese feel and instruction
  following; small variants are cheap but break character sooner, large
  variant pricing is unverified here.
- Practical test: same card, same opener, 10 turns each; compare refusals,
  character breaks, looping, and style — then the bill. Among abliterated
  builds, style differences usually matter more than refusal differences.

## 5. Troubleshooting

- **Truncated replies:** check max reply length first, then balance and
  per-request limits in the dashboard; try 800–1,000 max tokens for long
  replies.
- **Breaking character:** shorten bloated history, keep core persona in
  the card's fixed fields rather than chat history, drop temperature to
  about 0.8, and remove contradictory lorebook entries.
- **Repetition / looping:** raise repetition penalty slightly, change the
  opener, delete the looping turns and continue; very low temperature
  makes looping worse.
- **Context overflow errors:** summarise history, lower the context
  setting, prune old messages, and switch always-on lorebook entries to
  keyword triggers.
- **Connection failures:** verify the endpoint ends in `/v1`, the key is
  pasted completely with no spaces, and the model name matches the
  dashboard exactly; then check the key is enabled and balance is non-zero.
- **Billing faster than expected:** reconcile in the dashboard — usually
  long context inflating input tokens. On providers with questioned token
  accounting (see the risk section in the Chinese README), verify with a
  minimum top-up before adding more.
