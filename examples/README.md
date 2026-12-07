# Call402 worked examples

Three runnable research agents that hire five Call402 tools on one company: `company_profile`, `hiring_summary`, `company_jobs`, `seo_audit` and `website_clean_text`. Each prints every tool's signed receipt (checked with `POST /v1/receipts/verify`) and the running spend against the [prices.json](https://steadyscrape.dev/prices.json) list price, and stops before passing `--budget` (default $0.40).

| Example | Wrapper | Install |
|---|---|---|
| [`langchain_research_agent.py`](langchain_research_agent.py) | [`langchain-call402`](https://github.com/steadyscrape/call402-wrappers/tree/main/langchain-call402) | `pip install langchain-call402 "x402[evm]==2.29.0"` |
| [`llamaindex_research_agent.py`](llamaindex_research_agent.py) | none (plain `httpx` + LlamaIndex `FunctionTool`); four tools, no `company_jobs` | `pip install llama-index-core httpx "x402[evm]==2.29.0"` |
| [`crewai_research_agent.py`](crewai_research_agent.py) | [`crewai-call402`](https://github.com/steadyscrape/call402-wrappers/tree/main/crewai-call402) | `pip install crewai-call402 "x402[evm]==2.29.0"` |

One pass on one company costs about $0.055 (0.01 + 0.02 + 0.01 + 0.01 + 0.005). Pass several domains' worth of budget by running it per company; the default $0.40 cap covers about seven companies.

```bash
python langchain_research_agent.py stripe.com                 # dry run: 402 price quotes, nothing charged
MY_BASE_WALLET_KEY=... python langchain_research_agent.py stripe.com   # pays per call in USDC on Base
CALL402_API_KEY=ppk_... python langchain_research_agent.py stripe.com  # prepaid key (company_jobs is wallet-only)
```

Without a wallet key or prepaid key it is a dry run. Keys are read from your environment only and never printed. Free $5 starter credit: https://call402.dev/pricing
