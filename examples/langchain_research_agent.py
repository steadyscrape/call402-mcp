"""Call402 + LangChain: a small research agent that hires 5 Call402 tools on one company.

Tools hired (list prices from https://steadyscrape.dev/prices.json, one pass ~ $0.055):
  company_profile $0.01, hiring_summary $0.02, company_jobs $0.01, seo_audit $0.01, website_clean_text $0.005
For each call it prints the tool's signed receipt (verified with POST /v1/receipts/verify)
and the running spend against prices.json, and it stops before going over --budget.

Setup:   pip install langchain-call402 "x402[evm]==2.29.0"
Pay:     export MY_BASE_WALLET_KEY=...   (your own Base wallet with a little USDC; this script never prints it)
   or:   export CALL402_API_KEY=ppk_...   (prepaid key; company_jobs is pay-per-call only, so it needs the wallet)
Run:     python langchain_research_agent.py stripe.com            # one pass, ~$0.055
         python langchain_research_agent.py stripe.com --budget 0.40
With neither variable set it is a dry run: it shows each tool's 402 price quote and charges nothing.
"""
import argparse
import json
import os
import sys

import httpx
from langchain_call402 import Call402Client, Call402ToolException, get_call402_tools

API = "https://api.call402.dev"
PRICES_URL = "https://steadyscrape.dev/prices.json"
PLAN = ["company_profile", "hiring_summary", "company_jobs", "seo_audit", "website_clean_text"]


def make_signer():
    key = os.environ.get("MY_BASE_WALLET_KEY")
    if not key:
        return None
    from eth_account import Account
    from x402 import x402ClientSync
    from x402.http import x402HTTPClientSync
    from x402.mechanisms.evm.exact import register_exact_evm_client
    from x402.mechanisms.evm.signers import EthAccountSigner
    from x402.schemas import PaymentRequired

    http = x402HTTPClientSync(register_exact_evm_client(x402ClientSync(), EthAccountSigner(Account.from_key(key))))

    def pay(payment_required: dict) -> str:
        payload = http.create_payment_payload(PaymentRequired.model_validate(payment_required))
        return http.encode_payment_signature_header(payload)["PAYMENT-SIGNATURE"]

    return pay


def load_prices():
    items = httpx.get(PRICES_URL, timeout=30).raise_for_status().json()["items"]
    return {i["id"].split(":", 1)[1]: float(i["prices"][0]["amount_usd"]) for i in items if i["id"].startswith("call402:") and i["prices"][0]["amount_usd"]}


def tool_args(name, domain):
    return {
        "company_profile": {"domain": domain},
        "hiring_summary": {"company": domain},
        "company_jobs": {"companies": [domain], "limit": 5},
        "seo_audit": {"url": f"https://{domain}/"},
        "website_clean_text": {"url": f"https://{domain}/", "max_chars": 4000},
    }[name]


def verify_receipt(receipt):
    r = httpx.post(f"{API}/v1/receipts/verify", json=receipt, timeout=30)
    return r.status_code == 200 and bool(r.json().get("valid", r.json().get("ok")))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("domain", nargs="?", default="stripe.com")
    ap.add_argument("--budget", type=float, default=0.40, help="stop before spending more than this (USD)")
    a = ap.parse_args()

    signer = make_signer()
    api_key = os.environ.get("CALL402_API_KEY")
    headers = {"user-agent": "call402-example/1.0", **({"X-API-Key": api_key} if api_key else {})}
    client = Call402Client(payment_signer=signer, http_client=httpx.Client(timeout=120, headers=headers))
    tools = {t.name: t for t in get_call402_tools(include=PLAN, client=client)}
    prices = load_prices()
    live = bool(signer or api_key)
    print(f"Research target: {a.domain}  budget ${a.budget:.2f}  mode: {'LIVE (paying)' if live else 'DRY RUN (402 quotes only, nothing charged)'}")

    spent, notes = 0.0, {}
    for name in PLAN:
        price = prices[name]
        if spent + price > a.budget + 1e-9:
            print(f"- {name}: skipped, ${price:.3f} would pass the ${a.budget:.2f} budget")
            continue
        try:
            out = tools[name].invoke(tool_args(name, a.domain))
        except Call402ToolException as e:
            err = e.error
            if err.status == 402 and not live:
                quote = err.payment_required["accepts"][0]["amount"] if err.payment_required else "?"
                print(f"- {name}: 402 quote {int(quote)/1e6:.3f} USDC (prices.json ${price:.3f}), not charged")
            else:
                print(f"- {name}: error HTTP {err.status} {err.code}, charged={err.charged}")
            continue
        charged = bool(out.get("charged"))
        spent += price if charged else 0.0
        signed = out.get("receipt") or {}
        rc = signed.get("receipt", {})
        print(f"- {name}: ok  charged={charged}  receipt={rc.get('receipt_id')}  amount={rc.get('amount_usdc')}  "
              f"signature_valid={verify_receipt(signed) if signed else None}")
        print(f"  running spend ${spent:.3f} of ${a.budget:.2f} (prices.json: {name} ${price:.3f})")
        notes[name] = out.get("data")

    print("\n== Research brief ==")
    prof = (notes.get("company_profile") or {}).get("company", {})
    print("Company:", prof.get("companyName"), "|", prof.get("industry"), "|", prof.get("description"))
    print("Hiring summary:", json.dumps(notes.get("hiring_summary"), default=str)[:400])
    print("Open jobs returned:", (notes.get("company_jobs") or {}).get("count"))
    print("SEO audit:", json.dumps(notes.get("seo_audit"), default=str)[:300])
    print("Page text:", json.dumps(notes.get("website_clean_text"), default=str)[:300])
    print(f"\nTotal spent: ${spent:.3f}")


if __name__ == "__main__":
    sys.exit(main())
