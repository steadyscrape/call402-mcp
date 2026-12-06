# Call402: pay-per-call business and web data for AI agents

<img src="https://call402.dev/icon-512.png" alt="Call402" width="96" height="96">

Call402 is a hosted MCP server and HTTP API with 38 tools (32 pay-per-call data tools, 5 watch tools and 1 free-starter-credit tool) that agents pay for one call at a time. No account is needed: pay with USDC over [x402](https://www.x402.org) (Base or Solana), or use an optional prepaid key. Empty, invalid, failed and timed-out calls are never charged.

- **MCP endpoint (Streamable HTTP):** `https://api.call402.dev/mcp`
- **HTTP API and OpenAPI:** `https://api.call402.dev/openapi.json`
- **Site, pricing and receipts:** https://call402.dev
- **Terms:** https://call402.dev/terms · **Privacy:** https://call402.dev/privacy · **Support:** hello@call402.dev

Operated by SteadyScrape S.R.L. (Costa Rica).

## Tools

The 32 data tools are read-only. Every tool carries MCP annotations (`title`, `readOnlyHint`, `destructiveHint`, `openWorldHint`); only `watch_cancel` is marked destructive. `initialize` and `tools/list` are free; each `tools/call` is priced as below. Each tool's description says when to use it, when not to, and shows an example input and output.

| Tool | What it does | Price per successful call |
|---|---|---|
| `company_jobs` | List the open jobs at one specific company, like "what is Acme hiring for right now". | $0.01 |
| `company_profile` | Look up who a company is from its own website, like "what does example.com do, where are they based, what tech do they use". | $0.01 |
| `hiring_summary` | Answer "is this company hiring, and for what" with numbers. | $0.02 |
| `uk_company` | Look up a UK company on the Companies House register, like "is company 00445790 still active and when was it incorporated". | $0.01 |
| `keyword_suggestions` | Get autocomplete keyword ideas for one seed keyword: the suggestions people see while typing in Google, YouTube, Google Shopping or Amazon. | $0.01 |
| `seo_audit` | Check one web page for technical SEO problems, like "audit this URL". | $0.01 |
| `domain_expiry` | Check whether a domain is registered and when it expires, like "when does example.com expire and who is the registrar". | $0.01 |
| `form_d_filings` | Find startup funding rounds reported to the SEC, like "which companies raised money recently" or "has this company filed a Form D". | $0.02 |
| `job_search` | Search open jobs by title across thousands of company career sites, like "senior data engineer in Canada". | $0.02 |
| `pdf_to_markdown` | Turn a text-based PDF into clean markdown or plain text, like "read this PDF link". | $0.01 |
| `patent_search` | Search patents or read one patent, like "patents about solar panel cleaning robots" or "details for US9876543B2". | $0.01 |
| `website_screenshot` | Take a screenshot of a public web page, like "show me what example.com looks like on a phone". | $0.01 |
| `product_price` | Check the current price and stock of one product page, like "how much is this and is it in stock". | $0.01 |
| `agent_readiness` | Check whether a website is ready for AI agents, like "can an agent reach and use example.com". | $0.005 |
| `geo_page_changes` | Turn AI-answer results into a page-fix list for a business website (generative engine optimization), like "ChatGPT never recommends my business, what should I change on my site". | $0.04 |
| `building_permits` | Find recently issued building permits in Canada, like "new roof permits in Toronto in the last 30 days" (leads for contractors, market research). | $0.01 |
| `public_tenders` | Find government contract and tender notices to bid on, like "cleaning services tenders in Canada this month". | $0.01 |
| `pdf_ocr` | Read a scanned or image-only PDF with OCR, like "get the text out of this scanned contract". | $0.02 |
| `bulk_file_download` | Download several public files at once and get one ZIP with proof, like "grab these 5 image and PDF links and give me the hashes". | $0.02 |
| `apify_store_tracker` | Look up how Actors are doing on the Apify Store, like "how many users does this Actor have and what does it charge". | $0.005 |
| `wcag_quick_check` | Run a quick accessibility check on one web page, like "does this page have obvious WCAG problems". | $0.01 |
| `str_profit_calculator` | Work out vacation-rental profit from your bookings and expenses, like "what was my net profit and occupancy per property this year". | $0.01 |
| `guest_message_script` | Get a ready-written message for a vacation-rental guest, like "write a check-out reminder" or "guest asks for early check-in". | $0.01 |
| `content_calendar` | Get a 90-day social media plan for a real-estate agent, like "give me a 90-day content calendar starting Jan 5 for Austin". | $0.02 |
| `welcome_book` | Get the text for a vacation-rental welcome book (cabin or lake house), like "fill in my welcome book for Pine Cabin". | $0.01 |
| `prediction_markets` | Check what prediction markets say about an event, like "what are the odds the Fed cuts rates in December". | $0.01 |
| `remote_jobs` | Find remote-only jobs a person can take from where they live, like "remote data engineer jobs open to Canada". | $0.03 |
| `tiktok_top_ads` | See which TikTok ads are performing best, like "top TikTok ads in fashion in the US over the last 30 days" (creative research for marketers). | $0.02 |
| `website_clean_text` | Turn one public web page into clean, LLM-ready text, like "give me the article at this URL as markdown without the menus and ads". | $0.005 |
| `x402_check` | Check whether a paid API endpoint's x402 payment setup will actually work before you pay it, like "is the x402 paywall on this URL set up right?". | $0.005 |
| `citation_check` | Check that references are real and correct, like "do these 5 citations my agent wrote actually exist?". | $0.01 |
| `cloud_price_compare` | Compare the price of the same virtual machine on AWS and Azure, like "is m6i.large cheaper than the Azure equivalent in us-east-1?". | $0.03 |

Watches (`watch_create`, `watch_check`, `watch_get`, `watch_list`, `watch_cancel`) monitor a tool daily or weekly and bill the watched tool's normal price per check.

## How payment works

1. Call a tool without payment. You get an x402 v2 `PaymentRequired` response with the exact terms.
2. Pay with an x402 client and retry. Over MCP, send the payment in `params._meta["x402/payment"]`; over HTTP, in the `PAYMENT-SIGNATURE` header.
3. Successful paid calls return a signed receipt you can verify at `POST /v1/receipts/verify`.

Prefer not to sign each call? `POST /v1/prepaid/keys` issues a prepaid key (send it as `X-API-Key: ppk_...` or `Authorization: Bearer ppk_...`). Prepaid credit works for every tool except `pdf_to_markdown`, `pdf_ocr`, `company_jobs` and `wcag_quick_check`, which are pay-per-call only. Prepaid balances do not expire and are non-refundable.

Retries are safe: add `"_meta": {"call402/idempotency_key": "<unique id>"}` to a `tools/call` (or send an `Idempotency-Key` header) and a retry within 24 hours returns the original result and receipt with no second charge. Resending the same x402 payment does the same.

## Client setup

Step-by-step setup for Cursor, Claude Code and Claude: https://call402.dev/mcp

Cursor, Windsurf and other clients that use `mcpServers` (the header is optional; without a key, tool calls return x402 payment terms):

```json
{
  "mcpServers": {
    "call402": {
      "url": "https://api.call402.dev/mcp",
      "headers": { "Authorization": "Bearer ${env:CALL402_KEY}" }
    }
  }
}
```

Python wrappers: `pip install langchain-call402` or `pip install crewai-call402` ([source](https://github.com/steadyscrape/call402-wrappers)).

## Listings

Official MCP Registry: `dev.call402/call402`. Also listed on Glama, mcp.so and other directories.

## License

The files in this repository are MIT licensed. The hosted service is governed by the [terms](https://call402.dev/terms).
