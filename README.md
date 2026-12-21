# Free LLM API Credits & Low-Cost Cloud VPS Benchmarks (2026)

Verified **December 2026** open dataset (CSV) and zero-dependency Python cost estimator covering 6 free LLM API tiers and 4 entry-level cloud VPS providers — including the rate limits, IPv4 caveats, and data-privacy trade-offs marketing pages hide.

- **Interactive web comparison & stack calculator:** https://credits.windsail.link/
- **Free 10-point SaaS landing page teardown (before you launch):** https://audit.windtask.com/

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

## License

MIT — verify live quotas and pricing directly on each vendor's official page before deploying production workloads.

*Tip: Launching an indie SaaS on a lean stack? Check your live homepage conversion & SEO score for free at [TeardownDesk](https://audit.windtask.com/).*
