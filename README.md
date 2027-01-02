# Free LLM API Credits & Low-Cost Cloud VPS Benchmarks (2026)

Verified **December 2026** open dataset (CSV) and zero-dependency Python cost estimator covering 6 free LLM API tiers and 4 entry-level cloud VPS providers — including the rate limits, IPv4 caveats, and data-privacy trade-offs marketing pages hide.

- **Interactive web comparison & stack calculator:** https://credits.windsail.link/
- **Top 50 SaaS launch directories interactive filter:** https://audit.windtask.com/directories
- **Free 10-point teardown & $20 custom competitor pack:** https://audit.windtask.com/pricing-data
- **Companion benchmarks (MIT):** [2026 Indie SaaS Pricing & Need-Tag Data](https://github.com/WooodHead/indie-saas-pricing-benchmark-2026) · [2026 Stripe vs MoR Payment Fees CLI](https://github.com/WooodHead/saas-payment-stack-benchmark-2026)

## Free LLM API Tiers (2026)

| Provider | Price | Verified Quota / Limits | Main Catch |
| :--- | :--- | :--- | :--- |
| [Google AI Studio (Gemini)](https://ai.google.dev/gemini-api/docs/pricing) | `$0/mo` | Free Flash / Flash-Lite & Gemma tokens; dynamic per-project RPM/RPD | Free-tier prompts may be used to improve Google products |
| [Groq Cloud](https://console.groq.com/docs/rate-limits) | `$0/mo` | Fast Llama / Qwen open models (~1K req/day large, ~6K–8K TPM) | Tight TPM ceiling triggers 429 on long prompts |
| [OpenRouter (:free)](https://openrouter.ai/models) | `$0/mo` | 20+ rotating `:free` models · 20 RPM / 50 RPD (1K RPD after $10 credit) | Failed calls count toward daily cap |
| [Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/) | `$0/mo` | 10,000 Neurons/day resetting every 24h | Hard stop on free plan; big models burn Neurons fast |
| [Mistral AI Studio](https://docs.mistral.ai/) | `$0/mo` | Account-specific sandbox limits | Phone/account verification; free tier may aid training |
| [Cohere Trial Key](https://cohere.com/pricing) | `$0/mo` | ~20 chat req/min · ~1,000 calls/month | Prototyping & evaluation only |

## Entry-Level Cloud VPS Pricing (2026)

| Provider | Entry Price | Specs | Main Catch |
| :--- | :--- | :--- | :--- |
| [Hetzner Cloud (CX23 EU)](https://www.hetzner.com/cloud/) | `~$6.49/mo` | 2 vCPU · 4 GB RAM · 40 GB SSD · 20 TB | US regions start higher (`$20.49+/mo`) |
| [Vultr Cloud Compute](https://www.vultr.com/pricing/) | `$2.50–$5/mo` | 1 vCPU · 512 MB RAM · 10 GB SSD · 512 GB | `$2.50` is IPv6-only; IPv4 starts around `$3.50–$5` |
| [DigitalOcean Droplet](https://www.digitalocean.com/pricing/droplets) | `$4–$6/mo` | 1 vCPU · 512 MiB–1 GiB · 10–25 GiB · 500–1K GiB | `$4` is 512 MiB IPv6; standard 1 GiB IPv4 is `$6` |
| [Linode / Akamai Nanode](https://www.linode.com/pricing/) | `$5/mo` | 1 vCPU · 1 GB RAM · 25 GB SSD · 1 TB | Flat pricing, simpler for US/global IPv4 |

## Quick Usage (Python 3, Zero Dependencies)

```bash
python3 scripts/estimate_mvp_cost.py --list
python3 scripts/estimate_mvp_cost.py --preset lean-eu
python3 scripts/estimate_mvp_cost.py --include gemini-ai-studio groq-cloud linode
```

## Typical Monthly Deployment Scenarios (2026)

Full CSV: [`data/deployment_tco_scenarios.csv`](data/deployment_tco_scenarios.csv)

| Scenario | Est. Burn | LLM Tier | Hosting Tier | Main Trade-off |
| :--- | ---: | :--- | :--- | :--- |
| Zero-Dollar Prototype | `$0.00/mo` | Gemini / Groq free | Cloudflare Workers free | Rate limits & privacy terms |
| Global IPv4 Starter | `$5.00/mo` | OpenRouter / Gemini free | Linode or Vultr 1 GB IPv4 | Tight 1 GB RAM |
| Lean EU Docker | `$6.49/mo` | Workers AI + Groq free | Hetzner CX23 EU (4 GB) | EU-only low price |
| Growth Stack | `$32.48/mo` | Paid overflow as needed | Hetzner CX23 + Firecrawl + Mailcoach | Monthly spend starts |

## Companion Open Benchmarks (MIT)

- [`indie-saas-pricing-benchmark-2026`](https://github.com/WooodHead/indie-saas-pricing-benchmark-2026) — SaaS pricing percentiles & 12 functional need-tag groups
- [`saas-payment-stack-benchmark-2026`](https://github.com/WooodHead/saas-payment-stack-benchmark-2026) — Payment processor adoption & Stripe vs MoR fee calculator
- [`saas-growth-channels-2026-benchmark`](https://github.com/WooodHead/saas-growth-channels-2026-benchmark) — 9 distribution channels across 31,294 software products
- [`saas-free-tier-and-trial-benchmark-2026`](https://github.com/WooodHead/saas-free-tier-and-trial-benchmark-2026) — 24-category free-tier, free-trial & quote-only benchmarks
- [`chrome-extension-monetization-2026-benchmark`](https://github.com/WooodHead/chrome-extension-monetization-2026-benchmark) — 18-category Chrome extension IAP & 10k+ user rates (350,377 extensions)
- [`saas-launch-directories-and-backlinks-2026`](https://github.com/WooodHead/saas-launch-directories-and-backlinks-2026) — Top 50 launch directories & referring domains across 31,663 commercial products

## Companion Interactive Cost Calculators (2026)

> **Disclosure:** Some calculator and guide links below contain affiliate/partner links via `scrapemath.windseed.app` and `windseed.app`. If you sign up or subscribe through them, we may earn a referral fee or commission at no extra cost to you.

- **Firecrawl vs DIY Playwright VPS Calculator:** [scrapemath.windseed.app](https://scrapemath.windseed.app)
- **Email Sending Calculator (Mailcoach + AWS SES vs Resend vs Postmark):** [scrapemath.windseed.app/email-math](https://scrapemath.windseed.app/email-math)
- **AI Meeting Notes Calculator (Granola — 100% off 1st month):** [scrapemath.windseed.app/meeting-math](https://scrapemath.windseed.app/meeting-math)
- **AI Search Visibility Tracking Guide:** [Promptwatch vs Manual Audits (2026)](https://windseed.app/blog/promptwatch-pricing-vs-manual-ai-tracking-2026)
- **Google Sheets & Excel `=AI()` Guide:** [Numerous.ai vs DIY OpenAI Script (2026)](https://windseed.app/blog/numerous-ai-pricing-vs-openai-api-sheets-2026)

## Live Commercial Data APIs, Remote MCP & Verified Dev Partners

- **MarketScope Remote MCP (2 free calls/day, no API key):** Connect directly in Claude Code with `claude mcp add --transport http marketscope https://marketscope.windseed.app/mcp` to query 31.6k commercial SaaS pricing pages, 475k+ digital products (52 stores), 5.3M iOS apps, 2.57M Android apps, and 310k Chrome extensions ([docs & $19 credit pack / $19/mo](https://marketscope.windseed.app/#pricing)).
- **Pay-Per-Event Data APIs on Apify Store:** [SaaS Pricing & Traffic Intelligence ($4/1K)](https://apify.com/windseed/saas-pricing-traffic-intelligence) · [Digital Products Marketplace Intel ($2/1K)](https://apify.com/windseed/digital-products-marketplace-intel)
- **Instant Audit Pack & Custom Teardowns (Dodo Payments):** [Free SPF/DKIM/DMARC Check + 165-Check Audit Pack ($29)](https://audit.windtask.com/email-deliverability) · [2026 SaaS Pricing Benchmark & Custom Competitor Pack ($20)](https://audit.windtask.com/pricing-data)

> **Partner Disclosure:** Links below use tracked referral redirects on `windseed.app/go/`. We may earn a commission if you upgrade, at no extra cost to you.

- [Firecrawl — 10% off paid plans](https://windseed.app/go/firecrawl?from=free-llm-benchmark&surface=github&placement=readme) — turn docs, pricing pages, and changelogs into clean structured data.
- [Flare — 10-day free trial](https://windseed.app/go/flare?from=free-llm-benchmark&surface=github&placement=readme) — real-time error and exception monitoring for production apps.
- [Mailcoach — Pay per email sent](https://windseed.app/go/mailcoach?from=free-llm-benchmark&surface=github&placement=readme) — bring your own AWS SES or use hosted transactional and newsletter sending.

## License

MIT — verify live quotas and pricing directly on each vendor's official page before deploying production workloads.

*Tip: Launching an indie SaaS on a lean stack? Check your live homepage conversion & SEO score for free at [TeardownDesk](https://audit.windtask.com/), or compare live free AI credits at [FreeStack](https://credits.windsail.link).*
