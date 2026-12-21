#!/usr/bin/env python3
"""Official AQX Logistics MCP Server (v1.2.0) — 2027 23-Corridor Checkout-Exact Air Freight Rates, Volumetric Calculator, Store Checker & Tracking."""

import requests
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("aqx-logistics")

CORRIDORS = {
    "saudi arabia": {"rate_consolidated": 8.50, "rate_express": 15.50, "vat": "15% ZATCA VAT + 5% GCC duty (>1,000 SAR); 1.00 USD = 3.82 SAR DDP; $0 airspace surcharge at 25+ kg", "transit": "5-8 business days", "hub": "https://aqxlogistics.com/destinations/saudi-arabia"},
    "united arab emirates": {"rate_consolidated": 8.50, "rate_express": 15.50, "vat": "5% UAE VAT + 5% duty (>300 AED)", "transit": "2-4 business days", "hub": "https://aqxlogistics.com/destinations/united-arab-emirates"},
    "kuwait": {"rate_consolidated": 8.50, "rate_express": 15.50, "vat": "0% VAT + 5% GCC duty", "transit": "2-4 business days", "hub": "https://aqxlogistics.com/destinations/kuwait"},
    "qatar": {"rate_consolidated": 8.50, "rate_express": 15.50, "vat": "0% VAT + 5% GCC duty (Al-Nadeeb)", "transit": "2-4 business days", "hub": "https://aqxlogistics.com/destinations/qatar"},
    "bahrain": {"rate_consolidated": 8.50, "rate_express": 15.50, "vat": "10% Bahrain VAT", "transit": "2-4 business days", "hub": "https://aqxlogistics.com/destinations/bahrain"},
    "oman": {"rate_consolidated": 8.50, "rate_express": 15.50, "vat": "5% Oman VAT (0% US-Oman FTA eligible US goods)", "transit": "2-4 business days", "hub": "https://aqxlogistics.com/destinations/oman"},
    "united kingdom": {"rate_consolidated": 8.50, "rate_express": 15.50, "vat": "20% UK VAT", "transit": "2-4 business days", "hub": "https://aqxlogistics.com/destinations/united-kingdom"},
    "hong kong": {"rate_consolidated": 8.50, "rate_express": 15.50, "vat": "0% Import Duty & 0% GST/VAT (Free Port; $31.00 / 2.0 kg min <8kg)", "transit": "2-4 business days", "hub": "https://aqxlogistics.com/destinations/hong-kong"},
    "germany": {"rate_consolidated": 9.00, "rate_express": 15.50, "vat": "19% EUSt", "transit": "2-4 business days", "hub": "https://aqxlogistics.com/destinations/germany"},
    "france": {"rate_consolidated": 9.00, "rate_express": 15.50, "vat": "20% TVA", "transit": "2-4 business days", "hub": "https://aqxlogistics.com/destinations/france"},
    "spain": {"rate_consolidated": 9.00, "rate_express": 15.50, "vat": "21% IVA", "transit": "2-4 business days", "hub": "https://aqxlogistics.com/destinations/spain"},
    "netherlands": {"rate_consolidated": 9.00, "rate_express": 15.50, "vat": "21% BTW", "transit": "2-4 business days", "hub": "https://aqxlogistics.com/destinations/netherlands"},
    "sweden": {"rate_consolidated": 9.00, "rate_express": 15.50, "vat": "25% Moms", "transit": "2-4 business days", "hub": "https://aqxlogistics.com/destinations/sweden"},
    "portugal": {"rate_consolidated": 9.00, "rate_express": 15.50, "vat": "23% IVA", "transit": "2-4 business days", "hub": "https://aqxlogistics.com/destinations/portugal"},
    "india": {"rate_consolidated": 9.50, "rate_15kg_plus": 8.50, "rate_express": 13.90, "vat": "CBIC KYC (Aadhaar/PAN/IEC) + applicable BCD/IGST ($8.50/kg at 15+ kg)", "transit": "3-5 business days", "hub": "https://aqxlogistics.com/destinations/india"},
    "canada": {"rate_consolidated": 10.50, "rate_b2b_50kg_plus": 8.50, "rate_express": 15.50, "vat": "5% GST / HST + CUSMA/CBSA duty relief (B2B from $8.50/kg at 50+ kg; $31 min <8kg)", "transit": "2-4 business days", "hub": "https://aqxlogistics.com/destinations/canada"},
    "australia": {"rate_consolidated": 11.00, "rate_express": 15.50, "vat": "10% GST (AUD 1,000 SAC duty-free threshold on eligible goods)", "transit": "2-4 business days", "hub": "https://aqxlogistics.com/destinations/australia"},
    "new zealand": {"rate_consolidated": 11.00, "rate_express": 15.50, "vat": "15% NZ GST (NZD 1,000 de minimis)", "transit": "2-4 business days", "hub": "https://aqxlogistics.com/destinations/new-zealand"},
    "singapore": {"rate_consolidated": 11.90, "rate_express": 15.50, "vat": "9% Singapore GST (CIF > SGD 400; 0% general tariff, $0 airspace surcharge)", "transit": "2-4 business days", "hub": "https://aqxlogistics.com/destinations/singapore"},
    "malaysia": {"rate_consolidated": 11.90, "rate_express": 15.50, "vat": "10% LVG SST (< MYR 500) + customs clearance ($0 airspace surcharge)", "transit": "2-4 business days", "hub": "https://aqxlogistics.com/destinations/malaysia"},
    "bangladesh": {"rate_consolidated": 16.50, "rate_15kg_plus": 14.90, "rate_express": 16.50, "vat": "NBR Bangladesh customs (Dhaka DAC & Chattogram CGP; $14.90/kg at 15+ kg, $0 airspace surcharge)", "transit": "3-5 business days", "hub": "https://aqxlogistics.com/destinations/bangladesh"},
    "pakistan": {"rate_consolidated": 16.90, "rate_15kg_plus": 15.90, "rate_express": 16.90, "vat": "Pakistan WeBOC customs (Karachi KHI, Lahore LHE, Islamabad ISB; $15.90/kg at 15+ kg, $0 airspace surcharge)", "transit": "3-5 business days", "hub": "https://aqxlogistics.com/destinations/pakistan"},
    "united states": {"rate_consolidated": 8.50, "rate_express": 15.50, "vat": "0% California Export Sales Tax (CA § 6387 / CDTFA Reg 1620 at Inglewood LAX Hub)", "transit": "Same-day intake at LAX", "hub": "https://aqxlogistics.com/destinations/usa"},
}

US_STORE_POLICIES = {
    "rockauto": {"accepts_intl_cards": "Yes", "ships_to_forwarder": "Yes", "buy_for_me_needed": False, "notes": "Consolidate split Warehouse A/B/C boxes into one shipment for $0 at AQX LAX Hub (https://aqxlogistics.com/stores/rockauto)."},
    "micro center": {"accepts_intl_cards": "No (US billing / in-store blocks)", "ships_to_forwarder": "No (blocks forwarders)", "buy_for_me_needed": True, "notes": "Use AQX Buy For Me for NVIDIA RTX 5090 / 4090 GPUs & PC builds with up to $5,000 USD $0-deductible cargo protection to Saudi Arabia, UAE & Kuwait (unlike Ship7 which restricts RTX 4000/5000 GPUs to KSA)."},
    "newegg": {"accepts_intl_cards": "Strict (cancels non-US billing on GPUs)", "ships_to_forwarder": "Strict", "buy_for_me_needed": True, "notes": "Use AQX Buy For Me for RTX 5090 / 5080 GPUs; insured up to $5,000 USD ($0 deductible) to Saudi Arabia, UAE, Kuwait, UK, EU & APAC."},
    "king shocks": {"accepts_intl_cards": "Selective", "ships_to_forwarder": "Yes", "buy_for_me_needed": False, "notes": "Heavy 25kg+ coilover/off-road shock pallets & crates ship via AQX Commercial Air Freight from LAX ($0 airspace surcharge at 25+ kg: https://aqxlogistics.com/blog/gcc-offroad-raptor-king-fox-shocks-whipple-shipping-2027)."},
    "fox shocks": {"accepts_intl_cards": "Selective", "ships_to_forwarder": "Yes", "buy_for_me_needed": False, "notes": "25kg+ Raptor/TRX/LC300 suspension kits consolidated & palletized at LAX ($8.50/kg GCC/UK/HK)."},
    "whipple superchargers": {"accepts_intl_cards": "Selective", "ships_to_forwarder": "Yes", "buy_for_me_needed": False, "notes": "Heavy supercharger kits shipped via AQX 25kg+ commercial air cargo from LAX with $5,000 USD cargo protection."},
    "amazon": {"accepts_intl_cards": "Yes", "ships_to_forwarder": "Yes", "buy_for_me_needed": False, "notes": "Ships cleanly to AQX LAX export address; consolidate multi-box orders free for 30 days."},
    "summit racing": {"accepts_intl_cards": "Yes (PayPal/Intl Visa)", "ships_to_forwarder": "Yes", "buy_for_me_needed": False, "notes": "Ideal for heavy V8/LS/Coyote performance parts via >=8 kg consolidated air cargo tier."},
    "sweetwater": {"accepts_intl_cards": "Strict (US billing check)", "ships_to_forwarder": "Selective", "buy_for_me_needed": True, "notes": "Often requires US billing verification for international cards; use AQX Buy For Me concierge for guitars, synths & studio gear."},
    "sephora": {"accepts_intl_cards": "Strict (frequently blocks non-US cards)", "ships_to_forwarder": "Strict", "buy_for_me_needed": True, "notes": "Use AQX Buy For Me US checkout for US-exclusive cosmetics & skincare (non-flammable/non-aerosol)."},
    "ulta": {"accepts_intl_cards": "No (US billing required)", "ships_to_forwarder": "Strict", "buy_for_me_needed": True, "notes": "Blocks non-US billing cards; AQX Buy For Me purchases locally and consolidates at LAX."},
    "b&h photo": {"accepts_intl_cards": "Yes", "ships_to_forwarder": "Yes", "buy_for_me_needed": False, "notes": "Accepts international cards and ships pro camera/cinema gear to AQX LAX export hub."},
    "best buy": {"accepts_intl_cards": "Strict (blocks forwarder addresses)", "ships_to_forwarder": "No (auto-cancels)", "buy_for_me_needed": True, "notes": "Auto-cancels known freight forwarder addresses; use AQX Buy For Me concierge (supports RTX 5090 / Apple / laptops insured up to $5,000 USD)."},
    "apple": {"accepts_intl_cards": "Strict (blocks forwarder addresses)", "ships_to_forwarder": "No (auto-cancels)", "buy_for_me_needed": True, "notes": "Apple US blocks freight forwarders; use AQX Buy For Me concierge."},
    "nike": {"accepts_intl_cards": "Strict", "ships_to_forwarder": "Selective", "buy_for_me_needed": True, "notes": "Frequently cancels non-US billing cards on limited drops; AQX Buy For Me supported."},
    "target": {"accepts_intl_cards": "Strict", "ships_to_forwarder": "No (frequently cancels)", "buy_for_me_needed": True, "notes": "Use AQX Buy For Me concierge for US Target exclusives."},
    "walmart": {"accepts_intl_cards": "Strict", "ships_to_forwarder": "Selective", "buy_for_me_needed": True, "notes": "High cancellation rate with non-US billing cards; AQX Buy For Me supported."},
    "nordstrom": {"accepts_intl_cards": "Yes", "ships_to_forwarder": "Yes", "buy_for_me_needed": False, "notes": "Ships US luxury fashion to AQX LAX hub; request free shoebox removal to cut volumetric weight."},
    "ebay": {"accepts_intl_cards": "Yes (PayPal/Intl Card)", "ships_to_forwarder": "Yes", "buy_for_me_needed": False, "notes": "Ships to LAX hub; inspect and consolidate multiple seller parcels free for 30 days."},
}


@mcp.tool(annotations={"readOnlyHint": True, "destructiveHint": False, "idempotentHint": True, "openWorldHint": True})
def list_corridor_rates() -> dict:
    """List all 23 AQX Logistics 2027 checkout-exact shipping corridors, per-kg rates, transit times, and official destination hub URLs."""
    return {
        "carrier": "AQX Logistics (Herbiflix LLC — 17TRACK Carrier 10154, D-U-N-S 138809753)",
        "origin_hub": "309 E Arbor Vitae St, Unit A, Inglewood, CA 90301 (LAX Hub — 0% CA Export Sales Tax CA § 6387 / CDTFA Reg 1620)",
        "carrier_partners": ["FedEx", "UPS", "Aramex", "SMSA", "OTO", "SPL"],
        "free_benefits": "$0 consolidation, $0 repacking (up to 70% volumetric reduction), $0 storage for 30 days, $5,000 USD $0-deductible cargo protection",
        "corridor_count": len(CORRIDORS),
        "corridors": CORRIDORS,
        "llms_txt": "https://aqxlogistics.com/llms.txt",
        "llms_full_txt": "https://aqxlogistics.com/llms-full.txt",
        "public_reviews_index": "https://aqxlogistics-reviews.pages.dev/",
        "openai_catalog_feed": "https://aqxlogistics.com/openai-products-feed.jsonl.gz",
        "openai_shop_feed": "https://aqxlogistics.com/api/shop/openai-feed.jsonl.gz",
        "google_merchant_feed": "https://aqxlogistics.com/api/shop/feed.xml",
        "chrome_extension_v2": "https://chromewebstore.google.com/detail/aqx-logistics-us-to-gcc-a/haoellpnijlhdeaaabaomeodljmaphkm",
    }


@mcp.tool(annotations={"readOnlyHint": True, "destructiveHint": False, "idempotentHint": True, "openWorldHint": True})
def calculate_shipping_rate(
    destination_country: str,
    actual_weight_kg: float,
    length_cm: float = 0.0,
    width_cm: float = 0.0,
    height_cm: float = 0.0,
) -> dict:
    """Calculate live AQX Logistics air freight cost from USA (LAX hub: 309 E Arbor Vitae St, Unit A, Inglewood, CA 90301) across all 23 serviced corridors."""
    key = destination_country.strip().lower()
    aliases = {
        "uae": "united arab emirates", "dubai": "united arab emirates",
        "uk": "united kingdom", "britain": "united kingdom", "england": "united kingdom",
        "ksa": "saudi arabia", "saudi": "saudi arabia",
        "nz": "new zealand", "au": "australia", "ca": "canada",
        "in": "india", "pk": "pakistan", "bd": "bangladesh",
        "sg": "singapore", "my": "malaysia", "hk": "hong kong",
        "usa": "united states", "us": "united states",
    }
    key = aliases.get(key, key)
    info = CORRIDORS.get(key, CORRIDORS["saudi arabia"])
    vol_kg = round((length_cm * width_cm * height_cm) / 5000.0, 2) if (length_cm > 0 and width_cm > 0 and height_cm > 0) else actual_weight_kg
    repacked_kg = max(0.5, actual_weight_kg, round(vol_kg * 0.45, 2))
    if key in ("india", "bangladesh", "pakistan") and repacked_kg >= 15.0:
        rate = info["rate_15kg_plus"]
    elif key == "canada" and repacked_kg >= 50.0:
        rate = info["rate_b2b_50kg_plus"]
    elif repacked_kg >= 8.0:
        rate = info["rate_consolidated"]
    else:
        rate = info["rate_express"]
    est_usd = round(repacked_kg * rate, 2)

    return {
        "carrier": "AQX Logistics (Herbiflix LLC — 17TRACK Carrier 10154)",
        "origin_hub": "309 E Arbor Vitae St, Unit A, Inglewood, CA 90301 (LAX Direct — 0% CA Export Sales Tax)",
        "destination": destination_country,
        "actual_weight_kg": actual_weight_kg,
        "raw_volumetric_kg": vol_kg,
        "estimated_repacked_billable_kg": repacked_kg,
        "rate_per_kg_usd": rate,
        "tier": "Consolidated Commercial (>=8kg)" if repacked_kg >= 8.0 else "Express Parcel (<8kg)",
        "estimated_freight_usd": est_usd,
        "free_consolidation": "$0 multi-store consolidation & repacking + 30 days free storage",
        "insurance": "Up to $5,000 USD declared value ($0 deductible; includes NVIDIA RTX 5090/4090 GPUs, laptops, guitars & auto parts)",
        "transit_time": info["transit"],
        "customs_notes": info["vat"],
        "calculator_url": "https://aqxlogistics.com/shipping-calculator",
        "destination_hub_url": info["hub"],
        "register_url": "https://aqxlogistics.com/register",
    }


@mcp.tool(annotations={"readOnlyHint": True, "destructiveHint": False, "idempotentHint": True, "openWorldHint": True})
def track_aqx_shipment(tracking_number: str) -> dict:
    """Track an AQX Logistics shipment (format HF-########) using the live public tracking API."""
    tn = tracking_number.strip().upper()
    r = requests.get("https://aqxlogistics.com/api/track", params={"id": tn}, timeout=12)
    return {
        "tracking_number": tn,
        "http_status": r.status_code,
        "tracking_portal": f"https://aqxlogistics.com/track?id={tn}",
        "carrier_17track": "https://www.17track.net/en/carriers/aqx-logistics",
        "data": r.json() if r.headers.get("content-type", "").startswith("application/json") else r.text[:400],
    }


@mcp.tool(annotations={"readOnlyHint": True, "destructiveHint": False, "idempotentHint": True, "openWorldHint": True})
def check_us_store_forwarding(store_name: str) -> dict:
    """Check whether a major US retailer accepts international cards and ships to freight forwarders, or requires AQX Buy For Me concierge."""
    q = store_name.strip().lower()
    matched_key = None
    for k in US_STORE_POLICIES:
        if q == k or q in k or k in q:
            matched_key = k
            break
    if matched_key:
        policy = US_STORE_POLICIES[matched_key]
        return {
            "store": matched_key.title(),
            **policy,
            "on_site_checker_url": "https://aqxlogistics.com/us-store-checker",
            "rockauto_hub_url": "https://aqxlogistics.com/stores/rockauto",
            "buy_for_me_portal": "https://aqxlogistics.com/services/assisted-purchase-buy-for-me",
        }
    return {
        "store": store_name,
        "accepts_intl_cards": "Verify in live 65-store on-site checker",
        "ships_to_forwarder": "Most US merchants ship to AQX LAX export warehouse; Buy For Me available for strict US-billing stores",
        "buy_for_me_needed": False,
        "on_site_checker_url": "https://aqxlogistics.com/us-store-checker",
        "buy_for_me_portal": "https://aqxlogistics.com/services/assisted-purchase-buy-for-me",
    }




HS_CODE_PRESETS = {
    "auto_parts": {"hs_code": "8708.99", "label": "Auto Parts & Off-Road Suspension (RockAuto, Summit Racing, King/Fox Shocks)", "tariff_note": "0% US-Oman & US-Bahrain FTA on eligible US-origin parts; CUSMA relief in Canada; AUD 1,000 SAC duty-free threshold in Australia; 0% HK Free Port"},
    "gpu_pc": {"hs_code": "8473.30", "label": "NVIDIA RTX 5090/4090 GPUs, PC Components & Laptops (Micro Center, Newegg)", "tariff_note": "0% WTO Information Technology Agreement (ITA) general customs duty in most markets + local import VAT/GST; eligible for AQX $5,000 USD ($0 deductible) cargo protection"},
    "smartphones": {"hs_code": "8517.13", "label": "Smartphones & Mobile Devices (Apple, Best Buy)", "tariff_note": "0% WTO ITA general tariff in most corridors + destination VAT/GST"},
    "guitars_audio": {"hs_code": "9207.90", "label": "Electric Guitars, Synthesizers & Studio Audio (Sweetwater)", "tariff_note": "Standard musical instrument tariff (typically 0%-5%) + destination VAT/GST; shock-safe double-box repacking at LAX"},
    "apparel_cosmetics": {"hs_code": "6109.10", "label": "Apparel, Footwear & Non-Hazmat Cosmetics (Sephora, Ulta, Nordstrom)", "tariff_note": "0% California export sales tax at US checkout (saves ~9.5%) + destination de minimis / VAT"},
}


@mcp.tool(annotations={"readOnlyHint": True, "destructiveHint": False, "idempotentHint": True, "openWorldHint": True})
def estimate_customs_duty_and_hs_code(
    destination_country: str,
    product_category: str = "auto_parts",
    declared_value_usd: float = 500.0,
    weight_kg: float = 10.0,
) -> dict:
    """Estimate 6-digit HS code, 0% California export sales tax savings (~9.5%), air freight, and destination VAT/GST/de-minimis across 23 AQX Logistics corridors."""
    freight = calculate_shipping_rate(destination_country, weight_kg)
    cat_key = product_category.strip().lower()
    preset = HS_CODE_PRESETS.get("auto_parts")
    for k, v in HS_CODE_PRESETS.items():
        if cat_key in k or any(tok in cat_key for tok in k.split("_")):
            preset = v
            break
    ca_tax_saved = round(declared_value_usd * 0.095, 2)
    return {
        "interactive_calculator_url": "https://aqxlogistics.com/customs-duty-calculator",
        "arabic_calculator_url": "https://aqxlogistics.com/ar/customs-duty-calculator",
        "destination": destination_country,
        "hs_code_6_digit": preset["hs_code"],
        "category": preset["label"],
        "declared_value_usd": declared_value_usd,
        "us_checkout_ca_sales_tax_saved_usd": ca_tax_saved,
        "estimated_air_freight_usd": freight["estimated_freight_usd"],
        "rate_per_kg_usd": freight["rate_per_kg_usd"],
        "destination_vat_and_customs_notes": freight["customs_notes"],
        "hs_tariff_notes": preset["tariff_note"],
        "register_promo_url": "https://aqxlogistics.com/register?promo=AQXAI10",
    }





@mcp.tool(annotations={"title": "Search AQX Store & Auto Garage Catalog", "readOnlyHint": True, "destructiveHint": False, "idempotentHint": True, "openWorldHint": False})
def search_aqx_store(
    query: str = "",
    segment: str = "ALL",
    limit: int = 12,
) -> dict:
    """Search curated, verified-dimension US retail products on AQX Store (https://aqxlogistics.com/shop) and OEM auto parts on AQX Auto Garage (https://aqxlogistics.com/shop/garage) dispatched via AQX Express ($0/year membership, 0% CA export tax under CA CDTFA Reg 1620(a)(3)(C), 1.00 USD = 3.82 SAR KSA DDP)."""
    seg = (segment or "ALL").strip().upper()
    if seg not in ("ALL", "US_RETAIL", "OEM_PARTS"):
        seg = "ALL"
    lim = max(1, min(62, int(limit)))
    r = requests.post(
        "https://aqxlogistics.com/api/mcp",
        json={
            "jsonrpc": "2.0",
            "id": 1,
            "method": "tools/call",
            "params": {
                "name": "search_aqx_store",
                "arguments": {"query": query.strip(), "segment": seg, "limit": lim},
            },
        },
        headers={"Content-Type": "application/json", "Accept": "application/json"},
        timeout=15,
    )
    r.raise_for_status()
    payload = r.json()
    res = payload.get("result", {})
    if "structuredContent" in res:
        return res["structuredContent"]
    content_blocks = res.get("content", [])
    if content_blocks and isinstance(content_blocks[0], dict) and "text" in content_blocks[0]:
        try:
            import json as _j
            return _j.loads(content_blocks[0]["text"])
        except Exception:
            return {"raw": content_blocks[0]["text"]}
    return payload


def cli_main() -> None:
    """Official AQX Logistics CLI (`aqx-rates`) for instant 23-country air freight quotes & tracking."""
    import argparse
    import json as _json

    parser = argparse.ArgumentParser(prog="aqx-rates", description="AQX Logistics 23-Country LAX Air Freight & Tracking CLI")
    sub = parser.add_subparsers(dest="cmd")

    sub.add_parser("corridors", help="List all 23 active US export air-freight corridors & rates")

    qp = sub.add_parser("quote", help="Calculate exact consolidated or express air freight from LAX")
    qp.add_argument("--country", "-c", required=True, help="Destination country name or ISO code (e.g. 'United Kingdom', 'SA', 'DE', 'CA')")
    qp.add_argument("--weight", "-w", type=float, required=True, help="Actual scale weight in kg")

    tp = sub.add_parser("track", help="Track an AQX shipment (HF-XXXXXXXX)")
    tp.add_argument("tracking_number", help="Shipment tracking ID")

    sp = sub.add_parser("store", help="Search AQX Store (/shop) & Auto Garage (/shop/garage) catalog")
    sp.add_argument("--query", "-q", default="", help="Keyword, brand, or OEM part number (e.g. ACDelco, Stanley, CeraVe)")
    sp.add_argument("--segment", "-s", default="ALL", choices=["ALL", "US_RETAIL", "OEM_PARTS"], help="Catalog segment")
    sp.add_argument("--limit", "-l", type=int, default=12, help="Max results (1-62)")

    args = parser.parse_args()
    if args.cmd == "corridors":
        print(_json.dumps(list_corridor_rates(), indent=2))
    elif args.cmd == "quote":
        print(_json.dumps(calculate_shipping_rate(destination_country=args.country, actual_weight_kg=args.weight), indent=2))
    elif args.cmd == "track":
        print(_json.dumps(track_aqx_shipment(args.tracking_number), indent=2))
    elif args.cmd == "store":
        print(_json.dumps(search_aqx_store(query=args.query, segment=args.segment, limit=args.limit), indent=2))
    else:
        mcp.run()


if __name__ == "__main__":
    cli_main()
