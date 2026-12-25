# Call402: pay-per-call business and web data for AI agents

<img src="https://call402.dev/icon-512.png" alt="Call402" width="96" height="96">

[![Call402 pay-per-call data tools — listed on Serverdex](https://serverdex.io/brand/badge.svg)](https://serverdex.io/server/dev-call402-call402?utm_source=badge) [![Call402 uptime on x402-list](https://x402-list.com/badge/call402-mx6e9jec-0.svg?data=uptime)](https://x402-list.com/services/call402-mx6e9jec-0?utm_source=badge&utm_medium=referral&utm_campaign=embed)

Call402 is a hosted MCP server and HTTP API with 59 tools + 3 plans. The 59 tools are 49 data tools + 10 composite packs, from $0.005 per call. The 49 data tools are 40 priced single data tools (including owner_email, B2B only), 6 watch tools, a free task planner (plan_task), a free usage check (my_usage) and the free starter-credit claim (claim_starter_credit). Agents pay for each call one at a time. No account is needed: pay with USDC over [x402](https://www.x402.org) (Base or Solana), or use an optional prepaid key. Empty, invalid, failed and timed-out calls are never charged.

- **MCP endpoint (Streamable HTTP):** `https://api.call402.dev/mcp`
- **HTTP API and OpenAPI:** `https://api.call402.dev/openapi.json`
- **Site, pricing and receipts:** https://call402.dev
- **Try it live (no key, no sign-up):** the Company Profile demo box on the [call402.dev homepage](https://call402.dev/), more demo boxes on [/tools](https://call402.dev/tools), and a real Company Deep Dive run at [call402.dev/demo](https://call402.dev/demo)
- **Terms:** https://call402.dev/terms · **Privacy:** https://call402.dev/privacy · **Support:** https://call402.dev/support (hello@call402.dev) · **Security:** [security.txt](https://call402.dev/.well-known/security.txt)

Operated by SteadyScrape S.R.L. (Costa Rica).

## Tools

The 40 priced single data tools and the 10 composite packs are read-only, as are `watch_get`, `watch_list`, `plan_task` and `my_usage`. The watch tools `watch_create`, `watch_alert_create`, `watch_check` and `watch_cancel`, and `claim_starter_credit`, change state, so the server as a whole is mixed read/write, and paid calls debit a prepaid balance or an x402 payment. Every tool carries MCP annotations (`title`, `readOnlyHint`, `destructiveHint`, `openWorldHint`); only `watch_cancel` is marked destructive. `initialize` and `tools/list` are free; each `tools/call` is priced as below. Each tool's description says when to use it, when not to, and shows an example input and output.

| Tool | What it does | Price per successful call |
|---|---|---|
| `company_jobs` | List the open jobs at one specific company, like "what is Acme hiring for right now". | $0.02 |
| `company_profile` | Look up who a company is from its own website, like "what does example.com do, where are they based, what tech do they use". | $0.01 |
| `hiring_summary` | Answer "is this company hiring, and for what" with numbers. | $0.02 |
| `uk_company` | Look up a UK company on the Companies House register, like "is company 00445790 still active and when was it incorporated". | $0.01 |
| `keyword_suggestions` | Get autocomplete keyword ideas for one seed keyword: the suggestions people see while typing in Google, YouTube, Google Shopping or Amazon. | $0.01 |
| `seo_audit` | Check one web page for technical SEO problems, like "audit this URL". | $0.01 |
| `domain_expiry` | Check whether a domain is registered and when it expires, like "when does example.com expire and who is the registrar". | $0.01 |
| `form_d_filings` | Find startup funding rounds reported to the SEC, like "which companies raised money recently" or "has this company filed a Form D". | $0.02 |
| `job_search` | Search open jobs by title across thousands of company career sites, like "senior data engineer in Canada". | $0.02 |
| `pdf_to_markdown` | Turn a text-based PDF into clean markdown or plain text, like "read this PDF link". | $0.02 |
| `patent_search` | Search patents or read one patent, like "patents about solar panel cleaning robots" or "details for US9876543B2". | $0.01 |
| `website_screenshot` | Take a screenshot of a public web page, like "show me what example.com looks like on a phone". | $0.01 |
| `product_price` | Check the current price and stock of one product page, like "how much is this and is it in stock". | $0.01 |
| `agent_readiness` | Check whether a website is ready for AI agents, like "can an agent reach and use example.com". | $0.005 |
| `geo_page_changes` | Turn AI-answer results into a page-fix list for a business website (generative engine optimization), like "ChatGPT never recommends my business, what should I change on my site". | $0.04 |
| `building_permits` | Find recently issued building permits in Canada, like "new roof permits in Toronto in the last 30 days" (leads for contractors, market research). | $0.01 |
| `public_tenders` | Find government contract and tender notices to bid on, like "cleaning services tenders in Canada this month". | $0.01 |
| `pdf_ocr` | Read a scanned or image-only PDF with OCR, like "get the text out of this scanned contract". | $0.025 |
| `bulk_file_download` | Download several public files at once and get one ZIP with proof, like "grab these 5 image and PDF links and give me the hashes". | $0.02 |
| `apify_store_tracker` | Look up how Actors are doing on the Apify Store, like "how many users does this Actor have and what does it charge". | $0.005 |
| `wcag_quick_check` | Run a quick accessibility check on one web page, like "does this page have obvious WCAG problems". | $0.02 |
| `str_profit_calculator` | Work out vacation-rental profit from your bookings and expenses, like "what was my net profit and occupancy per property this year". | $0.01 |
| `guest_message_script` | Get a ready-written message for a vacation-rental guest, like "write a check-out reminder" or "guest asks for early check-in". | $0.01 |
| `content_calendar` | Get a 90-day social media plan for a real-estate agent, like "give me a 90-day content calendar starting Jan 5 for Austin". | $0.02 |
| `welcome_book` | Get the text for a vacation-rental welcome book (cabin or lake house), like "fill in my welcome book for Pine Cabin". | $0.01 |
| `prediction_markets` | Check what prediction markets say about an event, like "what are the odds the Fed cuts rates in December". | $0.01 |
| `remote_jobs` | Find remote-only jobs a person can take from where they live, like "remote data engineer jobs open to Canada". | $0.03 |
| `tiktok_top_ads` | See which TikTok ads are performing best, like "top TikTok ads in fashion in the US over the last 30 days" (creative research for marketers). | $0.02 |
| `facebook_ads_library` | See the active ads a Facebook Page is running, or the active Meta ads matching a search term, in one country, from Meta's public Ad Library. | $0.02 |
| `website_clean_text` | Turn one public web page into clean, LLM-ready text, like "give me the article at this URL as markdown without the menus and ads". | $0.005 |
| `x402_check` | Check whether a paid API endpoint's x402 payment setup will actually work before you pay it, like "is the x402 paywall on this URL set up right?". | $0.005 |
| `citation_check` | Check that references are real and correct, like "do these 5 citations my agent wrote actually exist?". | $0.01 |
| `cloud_price_compare` | Compare the price of the same virtual machine on AWS and Azure, like "is m6i.large cheaper than the Azure equivalent in us-east-1?". | $0.03 |
| `us_sec_company` | Verify a US company that files with the SEC, like "is Apple Inc. a real SEC registrant and when did it last file a 10-K". | $0.01 |
| `eu_company_registry` | Verify a European company from the GLEIF LEI register or an EU VAT number via VIES, like "is IE6388047V a valid EU VAT number". | $0.01 |
| `ca_company` | Verify a Canadian federally incorporated company, like "is Shopify Inc. an active federal corporation". | $0.01 |
| `owner_email` | Find and verify the business email of a named owner or person at a company, like "what is the owner's email at this roofing company". B2B lookups only; charged only for a verified find. | $0.10 |
| `company_deep_dive` | One combined company report (profile, hiring, site text, optional backlinks). Prepaid key only. | $0.035 |
| `page_read_checked` | Read one public page as clean text and pay only if it is real content (not a captcha, login, paywall or empty shell). | $0.01 |
| `youtube_transcript` | Get the existing captions of one YouTube video as text plus timestamped segments. No captions, no charge. | $0.01 |

### Composite packs

Each composite pack runs several existing Call402 tools in one call and returns one merged result with each part's status plus a fixed-template summary note (no AI step). Packs are prepaid key only (no x402 pay-per-call). Unless noted, a pack costs the price shown when every requested part is delivered; if some parts fail, come back empty or time out, the rest is still delivered and only the delivered parts are charged.

| Pack | What it does | Price per successful call |
|---|---|---|
| `site_health_pack` | One URL in, one site health report out: technical SEO audit, agent readiness, WCAG quick check, a screenshot and the page's clean text. | $0.25 |
| `company_dossier_pack` | One company in, one dossier out: company profile, Company Deep Dive, open jobs and domain expiry. Optional `owner_email` add-on (+$0.10, charged only for a verified find). | $0.25 |
| `content_ingestion_pack` | A mixed list of web pages, PDFs (text or scanned) and YouTube videos in, clean text per source out. | $0.05 per delivered source |
| `entity_verification_pack` | One company name in, official-register matches out: UK Companies House, US SEC EDGAR, EU LEI register and Corporations Canada. | $0.15 |
| `funding_signals_pack` | Company name or website in: SEC Form D funding rounds, Google Patents results and the company profile. | $0.15 |
| `hiring_pack` | Open jobs at a company, job search across career sites and remote jobs by title/location, merged and de-duplicated. | $0.25 |
| `str_host_pack` | Property details in: STR profit calculator, guest message scripts, 90-day content calendar and welcome book sections. | $0.20 |
| `public_sector_pack` | Region and trade keywords in: Canadian building permits and public tender notices. | $0.10 |
| `prospect_pack` | One company in, one prospect record out: a growing-businesses check from public job postings, the Company Dossier and the owner's email (charged $0.10 only for a verified find). | $0.30 ($0.40 with a verified owner email) |
| `fact_check_pack` | Check a claim before repeating it: verify its citations, read the cited page with verification, and get the website as clean text. | $0.10 |

Watches (`watch_create`, `watch_check`, `watch_get`, `watch_list`, `watch_cancel`) monitor a tool daily or weekly and bill the watched tool's normal price per check.

Alerts: `watch_alert_create` sets up a ready-made alert that tells you when something changes (new public tenders, hiring changes, domain expiry, page changes, SEC Form D filings). Each kind has a page with the price per check, a sample fired alert and the exact call: [call402.dev/alerts](https://call402.dev/alerts) ([tenders](https://call402.dev/alerts/tenders), [hiring](https://call402.dev/alerts/hiring), [domain expiry](https://call402.dev/alerts/domain-expiry), [page change](https://call402.dev/alerts/page-change), [Form D](https://call402.dev/alerts/form-d)).

Free tools: `plan_task` takes a goal and returns the recommended Call402 tools in order, sample inputs and the estimated total cost at live list prices (free, no key needed). `my_usage` shows a prepaid key's own spend, balance and recent calls (free, needs your key). `claim_starter_credit` lets an agent claim free starter credit on its own (see below).

## How payment works

1. Call a tool without payment. You get an x402 v2 `PaymentRequired` response with the exact terms.
2. Pay with an x402 client and retry. Over MCP, send the payment in `params._meta["x402/payment"]`; over HTTP, in the `PAYMENT-SIGNATURE` header.
3. Successful paid calls return a signed receipt you can verify at `POST /v1/receipts/verify`.

Prefer not to sign each call? `POST /v1/prepaid/keys` issues a prepaid key (send it as `X-API-Key: ppk_...` or `Authorization: Bearer ppk_...`). Prepaid credit works for every tool except the 4 pay-per-call-only ones (`pdf_to_markdown`, `pdf_ocr`, `company_jobs` and `wcag_quick_check`). Prepaid balances do not expire and are non-refundable.

Retries are safe: add `"_meta": {"call402/idempotency_key": "<unique id>"}` to a `tools/call` (or send an `Idempotency-Key` header) and a retry within 24 hours returns the original result and receipt with no second charge. Resending the same x402 payment does the same.

## Limits, spend cap and retries (prepaid keys)

- **Automatic retry dedupe.** Use this when your agent may retry after a timeout without sending an idempotency key. If the same prepaid key sends the same tool with the same input within 60 seconds, you get the first call's result and receipt back (`idempotent_replay: true`, header `Idempotent-Replayed: true`; on MCP `_meta["gateway/idempotent_replay"]`) and no second debit. An identical call that is still running gets `409 duplicate_in_progress`, not charged. Not for deliberate repeats: send header `Call402-No-Dedupe: 1` (MCP: `"_meta": {"call402/no_dedupe": true}`) to run and pay for the call again.
- **Daily spend cap (kill switch).** Use this when an agent runs unattended or in loops. `POST https://api.call402.dev/v1/prepaid/daily-cap` with your key and `{"daily_cap_usd": 5}` sets the most the key can spend per UTC day (holds plus debits). `0` blocks all spending, `null` clears it, and the default is no cap. Over the cap a call returns `429 daily_spend_cap_reached` and is not charged. It resets at 00:00 UTC. Read it with `GET` on the same URL or in `POST /v1/calls/mine`. Example output: `{"ok":true,"daily_cap_usd":"5.000000","spent_today_usd":"0.120000","remaining_today_usd":"4.880000","cap_resets_at":"2026-12-07T00:00:00.000Z"}`. Free.
- **Rate limits.** Each prepaid key gets 60 paid requests per minute, over REST and MCP. Without a key, the limit is 30 per minute per IP on the REST paid routes and MCP `tools/call`. Over the limit you get HTTP 429 with `Retry-After: 60`, and nothing is charged. The limits are approximate because they're counted at each Cloudflare location.

## Mandates (scoped child keys)

A prepaid key can mint child keys that spend the parent's own balance within limits. The limits are AP2-style constraints applied to Call402 keys: a tool/pack allowlist, a per-call maximum, a total budget and an expiry. They are not AP2 payment mandates. Mandate management is REST only; there is no MCP tool for it, and the tool catalogue is unchanged.

**Mint a child key.** Send the parent key in `X-API-Key`:

```bash
curl -X POST https://api.call402.dev/v1/prepaid/mandates \
  -H "X-API-Key: ppk_YOUR_PARENT_KEY" \
  -H "Content-Type: application/json" \
  -d '{"allowlist": ["company_profile", "site_health_pack"], "per_call_max_usd": 0.05, "budget_usd": 1, "expires_at": "2027-01-31T00:00:00Z", "label": "research agent"}'
```

`label` is optional. The reply contains the child key (starts with `ppk_c_`), shown once; only its hash is stored.

**Use a child key** exactly like a prepaid key: `X-API-Key: ppk_c_...` or `Authorization: Bearer ppk_c_...`, over REST or MCP. It spends the parent's balance and holds no balance of its own.

**Enforced before any debit.** A call outside the mandate is refused with a distinct, machine-readable code and is never charged:

| Refusal | HTTP | Error code |
|---|---|---|
| Tool or pack not in the allowlist | 403 | `mandate_tool_not_allowed` |
| Price above the per-call maximum (whole call price for packs) | 403 | `mandate_per_call_cap_exceeded` |
| Spend that would pass the total budget (including calls in progress) | 403 | `mandate_budget_exceeded` |
| Past expiry | 403 | `mandate_expired` |
| Revoked | 401 | `mandate_revoked` |
| Child tries to mint children or manage the account (top-ups, keys, policies, approvals, balance log) | 403 | `mandate_child_cannot_manage` |

Watches created by a child key stay bound to its mandate: later scheduled checks are still held to the child's allowlist, caps, budget, expiry and revocation.

**List and revoke.** `GET https://api.call402.dev/v1/prepaid/mandates` lists the parent's children with spend, held amount, budget left, and charged and refused calls per child (`GET /v1/prepaid/mandates/{child_id}` shows one). `POST https://api.call402.dev/v1/prepaid/mandates/{child_id}/revoke` (or `DELETE` on the same URL) revokes a child instantly.

**Usage.** `my_usage` on the parent rolls child spend up into its totals and adds a per-child breakdown under `mandates`. A child key calling `my_usage` sees its own mandate.

Plain prepaid keys behave exactly as before: a plain key is an unconstrained mandate.

## Load fewer tools (tool groups)

The full `tools/list` has 59 tools, about 235 KB. Subscription plans are listed separately from the tools (catalogue: 59 tools + 3 plans): see https://api.call402.dev/v1/standing/plans. To list a subset, add `?groups=` or `?tools=` to the MCP URL, for example `https://api.call402.dev/mcp?groups=seo,company` or `https://api.call402.dev/mcp?tools=uk_company,company_profile`. This works on the OAuth URL (`/mcp/connect`) too. You can also send `"_meta": {"call402/groups": ["jobs"]}` on `tools/list`. With no filter you get the full list, and `tools/call` works for every tool either way. If no name in the filter matches, you get the full list and a note in `_meta["call402/filter"]`. `GET https://api.call402.dev/v1/tools` lists the groups.

| Group | Tools |
|---|---|
| `company` | company_profile, uk_company, us_sec_company, eu_company_registry, ca_company, company_deep_dive, hiring_summary, form_d_filings, patent_search |
| `jobs` | company_jobs, job_search, remote_jobs |
| `seo` | seo_audit, keyword_suggestions, agent_readiness, geo_page_changes, domain_expiry |
| `web` | website_clean_text, page_read_checked, website_screenshot, wcag_quick_check, product_price, x402_check |
| `documents` | pdf_to_markdown, pdf_ocr, bulk_file_download |
| `research` | citation_check, cloud_price_compare, youtube_transcript |
| `market` | prediction_markets, building_permits, public_tenders, tiktok_top_ads, facebook_ads_library, apify_store_tracker |
| `rentals` | str_profit_calculator, guest_message_script, welcome_book, content_calendar |
| `watch` | watch_create, watch_alert_create, watch_check, watch_get, watch_list, watch_cancel |
| `other` | owner_email, site_health_pack, company_dossier_pack, content_ingestion_pack, entity_verification_pack, funding_signals_pack, hiring_pack, str_host_pack, public_sector_pack, prospect_pack, fact_check_pack |

The free `plan_task` and `my_usage` tools are in no group. When you filter with `?groups=` or `?tools=`, the free `plan_task`, `my_usage` and `claim_starter_credit` tools are listed as well.

## Plans (3)

Subscription plans are listed separately from the tools and are not counted as tools. Catalogue: 59 tools + 3 plans. Plans list: https://api.call402.dev/v1/standing/plans.

- `weekly_hiring_digest`: Weekly Hiring Digest, $12.00/mo
- `monthly_site_health`: Monthly Site Health Report, $4.00/mo
- `weekly_reputation_check`: Weekly Reputation Check, $16.00/mo

## Free starter credit: how an agent claims it on its own

`claim_starter_credit` is a free tool in the public catalogue (`GET https://api.call402.dev/v1/tools`, MCP `tools/list`, and always listed when you filter with `?groups=`). Use it when a call returns payment-required and you have no key or no balance. No human, card or button is needed: the claim is a short proof of work. One starter per caller; it is $1 of credit.

1. **Get a challenge.** Call the tool with no arguments (REST: `GET https://api.call402.dev/v1/prepaid/starter/agent/challenge`). The reply has `challenge`, `difficulty_bits` and one-line Python and Node solvers.
2. **Solve it.** Find a decimal `nonce` so that `sha256(challenge + ":" + nonce)` starts with `difficulty_bits` zero bits (a few seconds of CPU). Claim from the same network that asked for the challenge; it expires after 15 minutes.
3. **Claim.** Call the tool again with `{"challenge": "...", "nonce": "..."}` (REST: `POST https://api.call402.dev/v1/prepaid/starter/agent` with the same JSON body). The reply contains `api_key` (shown once, store it now) and the balance. To credit a key you already have, send it as `X-API-Key` on this call.
4. **Use the key.** Send it as the `X-API-Key` header, or in `params._meta["call402/api_key"]` on each `tools/call`. Check the balance any time with `POST https://api.call402.dev/v1/calls/mine` and the same header.

Rules: spend up to $1 per day until your first paid top-up or pack; charged only on successful calls; not valid for the 4 pay-per-call-only tools. If a claim is refused (`starter_network_limit`, `starter_daily_limit`), pay per call with x402 instead.

## Client setup

Step-by-step setup for Cursor, Claude Code and Claude: https://call402.dev/mcp

**Claude (custom connector, OAuth sign-in):** add `https://api.call402.dev/mcp/connect`, then paste your funded Call402 prepaid key (`ppk_...`) on the sign-in page once. Claude holds a 1-hour access token and a 30-day refresh token instead of your key; calls debit the key's prepaid balance. The plain `/mcp` URL needs no sign-in.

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

### Goose (one-click install)

Goose Desktop installs remote extensions from a `goose://` link. Click to add Call402 (name `call402`, remote Streamable HTTP server `https://api.call402.dev/mcp`):

[Install Call402 in Goose](goose://extension?url=https%3A%2F%2Fapi.call402.dev%2Fmcp&type=streamable_http&id=call402&name=call402&description=Call402%20pay-per-call%20business%20and%20web%20data%20for%20AI%20agents&timeout=300)

```
goose://extension?url=https%3A%2F%2Fapi.call402.dev%2Fmcp&type=streamable_http&id=call402&name=call402&description=Call402%20pay-per-call%20business%20and%20web%20data%20for%20AI%20agents&timeout=300
```

The link carries no API key. Goose Desktop opens and adds the call402 extension, enabled for new sessions (start a new chat session to use it). Tools are listed without a key, and each tool call then returns x402 payment terms unless you add your key. To pay from your prepaid key, open the call402 extension in Goose, add a request header `Authorization` with the value `Bearer ppk_YOUR_KEY`, or put it in `~/.config/goose/config.yaml`:

```yaml
extensions:
  call402:
    name: call402
    type: streamable_http
    uri: https://api.call402.dev/mcp
    enabled: true
    timeout: 300
    headers:
      Authorization: "Bearer ppk_YOUR_KEY"
```

In the Goose CLI, run `goose configure`, choose **Add Extension**, then **Remote Extension (Streamable HTTP)**, and enter `https://api.call402.dev/mcp`.

### Windsurf

In Cascade's MCP menu choose **Open MCP config file** (`mcp_config.json`; on newer builds this is `~/.config/devin/mcp_config.json`, on older Windsurf builds `~/.codeium/windsurf/mcp_config.json`) and add:

```json
{
  "mcpServers": {
    "call402": {
      "serverUrl": "https://api.call402.dev/mcp",
      "headers": { "Authorization": "Bearer YOUR_CALL402_API_KEY" }
    }
  }
}
```

Replace `YOUR_CALL402_API_KEY` with your prepaid key (starts with `ppk_`), then press refresh in the MCP panel. Windsurf also accepts `${env:CALL402_KEY}` in `headers`, so the key can stay in your environment. Windsurf supports OAuth for remote servers: to sign in instead of pasting a key, use `"serverUrl": "https://api.call402.dev/mcp/connect"` with no `headers`.

## Cursor plugin

This repo is a Cursor plugin: `.cursor-plugin/plugin.json` and the root `mcp.json` register two entries for the hosted server. `call402` (`https://api.call402.dev/mcp`) works with x402 payment terms or a prepaid key; `call402-oauth` (`https://api.call402.dev/mcp/connect`) signs in with OAuth. Enable one.

## Listings

Official MCP Registry: `dev.call402/call402`. Also listed on Glama, mcp.so and other directories.

## License

The code in this repository (the MCP client config, Cursor plugin package and examples) is MIT licensed; see [LICENSE](LICENSE). The hosted Call402 service at api.call402.dev is proprietary and billed per call; it is governed by the [terms](https://call402.dev/terms).
