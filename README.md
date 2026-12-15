# Uncensored / Abliterated LLM API Price Comparison

[中文版](README.zh-CN.md) · [SillyTavern guide](docs/sillytavern.md) · [酒馆接入指南](docs/sillytavern.zh-CN.md)

**SillyTavern roleplay users: this page is the shortlist.** It compares
DeepSeek V4.1 Flash (abliterated / uncensored) API prices across 9 providers,
with payment methods, minimum top-ups, and a realistic monthly roleplay cost.

Prices were checked on **2026-12-15**. CNY figures use a fixed reference rate
of about CNY 7.2 per USD noted on that date; treat them as estimates.
Automation re-checks configured sources and re-renders this table; each row
shows its own last-checked date, and stale rows are never relabelled as fresh.

## Price table (DeepSeek V4.1 Flash, abliterated)

<!-- BEGIN:price-table-en -->
Sorted by **output price** (the main cost driver for roleplay). Refuseless is first on this basis and is also the cheapest card-payable option; the two crypto-only platforms are cheaper on monthly cost (see the SillyTavern guide).

| Platform | Input (USD / 1M) | Output (USD / 1M) | Input (CNY / 1M) | Output (CNY / 1M) | Payment | Min. top-up | Last checked | Status | Notes |
|---|---:|---:|---:|---:|---|---|---|---|---|
| [Refuseless (referral link)](https://refuseless.com/?ref=sn20itro) | 0.110 | 0.380 | 0.79 | 2.74 | Visa / Mastercard / crypto | About CNY 36 | 2026-12-15 | Auto-check configured | 1214 build. Lowest output price overall and the cheapest card-payable option in this table. Referral disclosure below. |
| [Dagon Inference](https://inference.dagon.so) | 0.099 | 0.396 | 0.71 | 2.85 | Crypto only | Unverified | 2026-12-15 | No auto price source configured | Cheapest monthly cost in the SillyTavern scenario, but crypto-only. |
| [Lutheos](https://lutheos.com) | 0.100 | 0.400 | 0.72 | 2.88 | Crypto only | Unverified | 2026-12-15 | No auto price source configured | Second cheapest monthly cost, but crypto-only. |
| Abliterator / OpenScale | 0.120 | 0.450 | 0.86 | 3.24 | Card (OpenScale adds a card fee) | Unverified | 2026-12-15 | No auto price source configured | Card fee on OpenScale is not included in the token price. |
| [CommentLLM](https://commentllm.com) | 0.150 | 0.580 | 1.08 | 4.18 | Unverified | Unverified | 2026-12-15 | No auto price source configured | Payment methods not verified; do not assume mainland-issued cards work. |
| Experiential Labs | 0.225 | 0.900 | 1.62 | 6.48 | Card, with card and IP checks | Unverified | 2026-12-15 | No auto price source configured | Expect extra card/IP screening before paying. |
| [OpenUncensored](https://openuncensored.com) | 0.330 | 1.320 | 2.38 | 9.50 | Card | Unverified | 2026-12-15 | No auto price source configured | 1214 build, router-style offering. Price corrected 2026-12-15 to the figure on its own docs (was 0.28 / 1.12 in the draft table). |
| Venice / NanoGPT | 0.330 | 1.320 | 2.38 | 9.50 | Card | Unverified | 2026-12-15 | No auto price source configured | Better-known brands, noticeably higher token price. |
| [Morse](https://trymorse.ai) | 0.500 | 1.500 | 3.60 | 10.80 | Card | Unverified | 2026-12-15 | No auto price source configured | No-retention positioning; highest price in this table. |
<!-- END:price-table-en -->

<!-- BEGIN:referral-en -->
> **Referral disclosure**: [Refuseless referral link](https://refuseless.com/?ref=sn20itro) is the maintainer's Refuseless referral link. If you sign up through it and reach the top-up threshold shown on the site, you receive bonus credit (on 2026-12-15 the signup popup showed about CNY 144 in total for about CNY 36 bonus, which differs from the about CNY 72 figure on the referral page; the popup at signup governs) and about CNY 36 in bonus credit and the maintainer earns about CNY 36. Prices are the same without it; you just miss the bonus.
<!-- END:referral-en -->

## Which one should you pick?

- **You can pay by card and want the lowest price:** Refuseless. Its output
  price (about CNY 2.74 per 1M tokens) is the lowest in the table, the
  minimum top-up is about CNY 36, and Visa/Mastercard are accepted. Caveats
  are in the Chinese README: small provider, mixed payment/support reports,
  so start with the minimum top-up.
- **You already hold crypto:** Dagon Inference and Lutheos are slightly
  cheaper on monthly cost (about CNY 8.55 and CNY 8.64 vs CNY 9.18 in the
  SillyTavern scenario). Buying crypto just for this usually eats the saving
  in fees and hassle.
- **You want a better-known brand:** Venice / NanoGPT cost roughly 3x the
  monthly roleplay bill. Morse adds a no-retention positioning at the
  highest price here.
- **CommentLLM:** payment methods are unverified; do not assume a
  mainland-China-issued card works until you have confirmed it yourself.

Reference point: the official (censored) DeepSeek Flash API is about
CNY 2.16 input / CNY 8.64 output per 1M tokens at peak, half off-peak —
the uncensored options above are cheaper than peak official pricing, which
is exactly why provider reliability, not just price, matters.

## SillyTavern

Step-by-step setup, monthly cost table, parameter suggestions and
troubleshooting: [docs/sillytavern.md](docs/sillytavern.md) ·
[中文酒馆指南](docs/sillytavern.zh-CN.md).

## FAQ

**What does "abliterated" mean?** The model's refusal behaviour has been
removed or greatly reduced by editing model weights (abliteration), so it
rarely refuses roleplay or fiction prompts. It does not make the model
smarter; quality still depends on the base model and the provider serving
the real thing.

**Are these prices guaranteed?** No. Small providers change prices, add
fees, or disappear. Every row carries its last-checked date. Only one
provider (Refuseless) currently has a configured public price source for
automatic checking; the other eight keep their 2026-12-15 prices until
their official URLs are added to `data/prices.json` — this gap is stated
openly rather than papered over with guessed URLs.

**How much should I top up first?** The minimum (about CNY 36 on
Refuseless). At the SillyTavern usage modelled here that lasts roughly
four months, and it caps your loss if a provider vanishes.

**Is the Refuseless link an ad?** It is a disclosed referral link (see the
disclosure under the table and at the end). Rankings are computed from
prices by script and are not adjusted for the referral: on monthly cost,
two crypto-only providers rank above Refuseless, and the table says so.

## Data and automation

- Single price source: [`data/prices.json`](data/prices.json)
- Single referral-link setting: [`config.json`](config.json)
- Rendering, price fetching, link checks, trial lifecycle: [`scripts/`](scripts/)
- Daily gate workflow (trial: daily updates for 7 days, then an Issue asks
  the owner whether to continue; formal: weekly; no reply in 7 days:
  automation disables itself): [`.github/workflows/`](.github/workflows/)

<!-- BEGIN:referral-en -->
> **Referral disclosure**: [Refuseless referral link](https://refuseless.com/?ref=sn20itro) is the maintainer's Refuseless referral link. If you sign up through it and reach the top-up threshold shown on the site, you receive bonus credit (on 2026-12-15 the signup popup showed about CNY 144 in total for about CNY 36 bonus, which differs from the about CNY 72 figure on the referral page; the popup at signup governs) and about CNY 36 in bonus credit and the maintainer earns about CNY 36. Prices are the same without it; you just miss the bonus.
<!-- END:referral-en -->
