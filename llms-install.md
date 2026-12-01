# Installing Call402 (remote MCP server)

Call402 is hosted. Nothing to clone, build or run locally.

1. Add this server to your MCP client as a Streamable HTTP server:
   - Name: `call402`
   - URL: `https://api.call402.dev/mcp`
   - Headers: none needed to list tools. Listing tools (`tools/list`) is free.
2. Each `tools/call` is paid per call. Two ways to pay:
   - x402: the first call without payment returns the exact price and payment terms (USDC on Base or Solana). Use an x402-capable MCP client or wallet; send the payment in `params._meta["x402/payment"]`.
   - Prepaid key: `POST https://api.call402.dev/v1/prepaid/keys` returns a key. Send it as the `X-API-Key` header on the MCP connection. Prepaid balances do not expire and are non-refundable.
3. Calls that return nothing, fail or time out are never charged.

Tool list, prices and examples: https://call402.dev/tools and the README in this repository.
Terms: https://call402.dev/terms
