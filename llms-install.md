# Installing Call402 in Cline

Call402 is a hosted (remote) MCP server — nothing to clone or run locally.

1. Optionally get a free prepaid API key (no card) at https://call402.dev/pricing, and add credit with a credit pack
2. Add this to your MCP settings (cline_mcp_settings.json):

{
  "mcpServers": {
    "call402": {
      "url": "https://api.call402.dev/mcp",
      "headers": { "Authorization": "Bearer YOUR_CALL402_KEY" },
      "disabled": false
    }
  }
}

The key is optional: without one, tool calls return x402 payment terms (pay per call in USDC on Base or Solana). OAuth is also available — point the client at https://api.call402.dev/mcp/connect instead.

3. Restart the client. 59 tools appear (catalogue: 59 tools + 3 plans; the 3 subscription plans are listed separately at https://api.call402.dev/v1/standing/plans): 49 data tools + 10 composite packs (company_profile, hiring_summary, seo_audit, website_clean_text, owner_email, watch tools, and more). Calls are pay-per-call from the prepaid balance; debits land only on successful calls, and every paid call returns a signed receipt.
