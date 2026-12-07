"""Call402 + LlamaIndex: a small research agent that hires 4 Call402 tools on one company.

Tools hired (list prices from https://steadyscrape.dev/prices.json, one pass ~ $0.045):
  company_profile $0.01, hiring_summary $0.02, seo_audit $0.01, website_clean_text $0.005
Each Call402 tool is exposed as a LlamaIndex ``FunctionTool`` (so you can also hand the same
list to any LlamaIndex agent, e.g. ``FunctionAgent(tools=tools, llm=...)``). For each call the script
prints the tool's signed receipt (verified with POST /v1/receipts/verify) and the running spend against
prices.json, and it stops before going over --budget.

Setup:   pip install llama-index-core httpx "x402[evm]==2.29.0"
Pay:     export MY_BASE_WALLET_KEY=...   (your own Base wallet with a little USDC; this script never prints it)
   or:   export CALL402_API_KEY=ppk_...   (prepaid key)
Run:     python llamaindex_research_agent.py stripe.com            # one pass, ~$0.045
         python llamaindex_research_agent.py stripe.com --budget 0.20
With neither variable set it is a dry run: it shows each tool's 402 price quote and charges nothing.
"""

import argparse
import base64
import json
import os
import sys
from typing import Any, Callable, Dict, Optional

import httpx
from llama_index.core.tools import FunctionTool

API = "https://api.call402.dev"
PRICES_URL = "https://steadyscrape.dev/prices.json"
PLAN = ["company_profile", "hiring_summary", "seo_audit", "website_clean_text"]
ROUTES = {
    "company_profile": "/v1/company-profile",
    "hiring_summary": "/v1/hiring-summary",
    "seo_audit": "/v1/seo-audit",
    "website_clean_text": "/v1/website-clean-text",
}


class Call402Error(Exception):
    """Non-2xx answer from Call402 (status, body and whether you were charged are kept)."""

    def __init__(self, status: int, body: Any, payment_required: Optional[dict] = None):
        self.status, self.body, self.payment_required = (
            status,
            body if isinstance(body, dict) else {"raw": body},
            payment_required,
        )
        self.code, self.charged = self.body.get("code"), self.body.get("charged")
        super().__init__(f"Call402 HTTP {status} {self.code or ''} charged={self.charged}")


def make_signer() -> Optional[Callable[[dict], str]]:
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


def _decode_b64_json(value: Optional[str]) -> Optional[dict]:
    if not value:
        return None
    try:
        return json.loads(base64.b64decode(value + "=" * (-len(value) % 4)).decode("utf-8"))
    except Exception:
        return None


def call402(http: httpx.Client, route: str, args: Dict[str, Any], signer: Optional[Callable[[dict], str]]) -> dict:
    """POST a tool. Unpaid -> 402 + PAYMENT-REQUIRED -> (if a signer is set) retry with PAYMENT-SIGNATURE."""
    resp = http.post(f"{API}{route}", json=args)
    if resp.status_code == 402:
        pr = _decode_b64_json(resp.headers.get("payment-required"))
        if pr is None:
            try:
                pr = resp.json()
            except Exception:
                pr = None
        if signer and pr:
            resp = http.post(f"{API}{route}", json=args, headers={"payment-signature": signer(pr)})
    try:
        body = resp.json()
    except Exception:
        body = resp.text
    if resp.status_code >= 300:
        raise Call402Error(
            resp.status_code,
            body,
            _decode_b64_json(resp.headers.get("payment-required")) or (body if isinstance(body, dict) else None),
        )
    return body if isinstance(body, dict) else {"result": body}


def make_tools(http: httpx.Client, signer) -> Dict[str, FunctionTool]:
    """The four Call402 tools as LlamaIndex FunctionTools (each returns the Call402 JSON, receipt included)."""

    def company_profile(domain: str) -> dict:
        """Company profile for a website domain (name, industry, description). Use when you need who a company is."""
        return call402(http, ROUTES["company_profile"], {"domain": domain}, signer)

    def hiring_summary(company: str) -> dict:
        """Summary of a company's current hiring (open roles, teams, trends). Use for hiring signals."""
        return call402(http, ROUTES["hiring_summary"], {"company": company}, signer)

    def seo_audit(url: str) -> dict:
        """On-page SEO audit of one URL (title, meta, headings, issues)."""
        return call402(http, ROUTES["seo_audit"], {"url": url}, signer)

    def website_clean_text(url: str, max_chars: int = 4000) -> dict:
        """Clean readable text of a web page, boilerplate removed, capped at max_chars."""
        return call402(http, ROUTES["website_clean_text"], {"url": url, "max_chars": max_chars}, signer)

    fns = [company_profile, hiring_summary, seo_audit, website_clean_text]
    return {f.__name__: FunctionTool.from_defaults(fn=f, name=f.__name__) for f in fns}


def load_prices() -> Dict[str, float]:
    items = httpx.get(PRICES_URL, timeout=30).raise_for_status().json()["items"]
    return {
        i["id"].split(":", 1)[1]: float(i["prices"][0]["amount_usd"])
        for i in items
        if i["id"].startswith("call402:") and i["prices"][0]["amount_usd"]
    }


def tool_args(name: str, domain: str) -> dict:
    return {
        "company_profile": {"domain": domain},
        "hiring_summary": {"company": domain},
        "seo_audit": {"url": f"https://{domain}/"},
        "website_clean_text": {"url": f"https://{domain}/", "max_chars": 4000},
    }[name]


def verify_receipt(receipt: dict) -> bool:
    r = httpx.post(f"{API}/v1/receipts/verify", json=receipt, timeout=30)
    return r.status_code == 200 and bool(r.json().get("valid", r.json().get("ok")))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("domain", nargs="?", default="stripe.com")
    ap.add_argument("--budget", type=float, default=0.20, help="stop before spending more than this (USD)")
    a = ap.parse_args()

    signer = make_signer()
    api_key = os.environ.get("CALL402_API_KEY")
    headers = {"user-agent": "call402-example/1.0", **({"X-API-Key": api_key} if api_key else {})}
    http = httpx.Client(timeout=120, headers=headers)
    tools = make_tools(http, signer)
    prices = load_prices()
    live = bool(signer or api_key)
    mode = "LIVE (paying)" if live else "DRY RUN (402 quotes only, nothing charged)"
    print(f"Research target: {a.domain}  budget ${a.budget:.2f}  mode: {mode}")

    spent, notes = 0.0, {}
    for name in PLAN:
        price = prices[name]
        if spent + price > a.budget + 1e-9:
            print(f"- {name}: skipped, ${price:.3f} would pass the ${a.budget:.2f} budget")
            continue
        try:
            out = tools[name].call(**tool_args(name, a.domain)).raw_output
        except Call402Error as e:
            if e.status == 402 and not live:
                accepts = (e.payment_required or {}).get("accepts") or [{}]
                quote = accepts[0].get("amount")
                shown = f"{int(quote) / 1e6:.3f} USDC" if quote else "?"
                print(f"- {name}: 402 quote {shown} (prices.json ${price:.3f}), not charged")
            else:
                print(f"- {name}: error HTTP {e.status} {e.code}, charged={e.charged}")
            continue
        charged = bool(out.get("charged"))
        spent += price if charged else 0.0
        signed = out.get("receipt") or {}
        rc = signed.get("receipt", {})
        print(
            f"- {name}: ok  charged={charged}  receipt={rc.get('receipt_id')}  amount={rc.get('amount_usdc')}  "
            f"signature_valid={verify_receipt(signed) if signed else None}"
        )
        print(f"  running spend ${spent:.3f} of ${a.budget:.2f} (prices.json: {name} ${price:.3f})")
        notes[name] = out.get("data")

    print("\n== Research brief ==")
    prof = (notes.get("company_profile") or {}).get("company", {})
    print("Company:", prof.get("companyName"), "|", prof.get("industry"), "|", prof.get("description"))
    print("Hiring summary:", json.dumps(notes.get("hiring_summary"), default=str)[:400])
    print("SEO audit:", json.dumps(notes.get("seo_audit"), default=str)[:300])
    print("Page text:", json.dumps(notes.get("website_clean_text"), default=str)[:300])
    print(f"\nTotal spent: ${spent:.3f}")


if __name__ == "__main__":
    sys.exit(main())
