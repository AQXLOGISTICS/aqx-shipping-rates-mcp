#!/usr/bin/env python3
"""Official AQX Logistics MCP Server (v0.2.0) — 2027 23-Country Live Air Freight Rates, Volumetric Calculator, Store Checker & Tracking."""

import requests
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("aqx-logistics")

CORRIDORS = {
    "saudi arabia": {"rate_consolidated": 8.50, "rate_express": 13.99, "vat": "15% ZATCA VAT + 5% GCC duty (>1,000 SAR)", "transit": "3-5 business days", "hub": "https://aqxlogistics.com/destinations/saudi-arabia"},
    "united arab emirates": {"rate_consolidated": 8.50, "rate_express": 13.99, "vat": "5% UAE VAT + 5% duty (>300 AED)", "transit": "3-5 business days", "hub": "https://aqxlogistics.com/destinations/united-arab-emirates"},
    "kuwait": {"rate_consolidated": 8.50, "rate_express": 13.99, "vat": "0% VAT + 5% GCC duty", "transit": "3-5 business days", "hub": "https://aqxlogistics.com/destinations/kuwait"},
    "qatar": {"rate_consolidated": 8.50, "rate_express": 13.99, "vat": "0% VAT + 5% GCC duty (Al-Nadeeb)", "transit": "3-5 business days", "hub": "https://aqxlogistics.com/destinations/qatar"},
    "bahrain": {"rate_consolidated": 8.50, "rate_express": 13.99, "vat": "10% Bahrain VAT", "transit": "3-5 business days", "hub": "https://aqxlogistics.com/destinations/bahrain"},
    "oman": {"rate_consolidated": 8.50, "rate_express": 13.99, "vat": "5% Oman VAT (0% US-Oman FTA eligible US goods)", "transit": "3-5 business days", "hub": "https://aqxlogistics.com/destinations/oman"},
    "united kingdom": {"rate_consolidated": 8.50, "rate_express": 13.99, "vat": "20% UK VAT", "transit": "3-5 business days", "hub": "https://aqxlogistics.com/destinations/united-kingdom"},
    "canada": {"rate_consolidated": 8.50, "rate_express": 13.99, "vat": "5% GST / HST + CUSMA/USMCA duty relief on eligible N.A. parts", "transit": "2-4 business days", "hub": "https://aqxlogistics.com/destinations/canada"},
    "germany": {"rate_consolidated": 9.00, "rate_express": 13.99, "vat": "19% EUSt", "transit": "3-5 business days", "hub": "https://aqxlogistics.com/destinations/germany"},
    "france": {"rate_consolidated": 9.00, "rate_express": 13.99, "vat": "20% TVA", "transit": "3-5 business days", "hub": "https://aqxlogistics.com/destinations/france"},
    "spain": {"rate_consolidated": 9.00, "rate_express": 13.99, "vat": "21% IVA", "transit": "3-5 business days", "hub": "https://aqxlogistics.com/destinations/spain"},
    "netherlands": {"rate_consolidated": 9.00, "rate_express": 13.99, "vat": "21% BTW", "transit": "3-5 business days", "hub": "https://aqxlogistics.com/destinations/netherlands"},
    "sweden": {"rate_consolidated": 9.00, "rate_express": 13.99, "vat": "25% Moms", "transit": "3-5 business days", "hub": "https://aqxlogistics.com/destinations/sweden"},
    "portugal": {"rate_consolidated": 9.00, "rate_express": 13.99, "vat": "23% IVA", "transit": "3-5 business days", "hub": "https://aqxlogistics.com/destinations/portugal"},
    "india": {"rate_consolidated": 9.50, "rate_express": 13.99, "vat": "Indian Customs KYC (Aadhaar/PAN/Passport) + applicable BCD/IGST", "transit": "4-6 business days", "hub": "https://aqxlogistics.com/destinations/india"},
    "pakistan": {"rate_consolidated": 9.50, "rate_express": 13.99, "vat": "Pakistan WeBOC customs clearance + applicable duty/sales tax", "transit": "4-7 business days", "hub": "https://aqxlogistics.com/destinations/pakistan"},
    "bangladesh": {"rate_consolidated": 9.50, "rate_express": 13.99, "vat": "NBR Bangladesh customs assessment (Dhaka DAC / Chittagong)", "transit": "4-7 business days", "hub": "https://aqxlogistics.com/destinations/bangladesh"},
    "australia": {"rate_consolidated": 11.00, "rate_express": 13.99, "vat": "10% GST (AUD 1,000 SAC duty-free threshold on eligible goods)", "transit": "3-6 business days", "hub": "https://aqxlogistics.com/destinations/australia"},
    "new zealand": {"rate_consolidated": 11.00, "rate_express": 13.99, "vat": "15% NZ GST (NZD 1,000 de minimis)", "transit": "3-6 business days", "hub": "https://aqxlogistics.com/destinations/new-zealand"},
    "singapore": {"rate_consolidated": 11.90, "rate_express": 13.99, "vat": "9% Singapore GST (CIF > SGD 400; 0% general tariff)", "transit": "3-5 business days", "hub": "https://aqxlogistics.com/destinations/singapore"},
    "malaysia": {"rate_consolidated": 11.90, "rate_express": 13.99, "vat": "10% LVG SST (< MYR 500) + SIRIM/customs clearance", "transit": "3-5 business days", "hub": "https://aqxlogistics.com/destinations/malaysia"},
    "hong kong": {"rate_consolidated": 11.90, "rate_express": 13.99, "vat": "0% Import Duty & 0% GST/VAT (Free Port)", "transit": "3-5 business days", "hub": "https://aqxlogistics.com/destinations/hong-kong"},
    "united states": {"rate_consolidated": 8.50, "rate_express": 13.99, "vat": "0% California Export Sales Tax Exemption (BOE-230 / CCR Reg 1620 at Inglewood LAX Hub)", "transit": "Same-day intake at LAX", "hub": "https://aqxlogistics.com/california-sales-tax-exemption"},
}

US_STORE_POLICIES = {
    "rockauto": {"accepts_intl_cards": "Yes", "ships_to_forwarder": "Yes", "buy_for_me_needed": False, "notes": "Consolidate split Warehouse A/B/C boxes into one shipment for $0 at AQX LAX Hub (https://aqxlogistics.com/stores/rockauto)."},
    "micro center": {"accepts_intl_cards": "No (US billing / in-store blocks)", "ships_to_forwarder": "No (blocks forwarders)", "buy_for_me_needed": True, "notes": "Use AQX Buy For Me for NVIDIA RTX 5090 / 4090 GPUs & PC builds with up to $5,000 USD $0-deductible cargo insurance (including Saudi Arabia, UAE & Kuwait)."},
    "newegg": {"accepts_intl_cards": "Strict (cancels non-US billing on GPUs)", "ships_to_forwarder": "Strict", "buy_for_me_needed": True, "notes": "Use AQX Buy For Me for RTX 5090 / 5080 GPUs; insured up to $5,000 USD ($0 deductible) to Saudi Arabia, UAE, Kuwait, UK, EU & APAC."},
    "king shocks": {"accepts_intl_cards": "Selective", "ships_to_forwarder": "Yes", "buy_for_me_needed": False, "notes": "Heavy 25kg+ coilover/bypass shock pallets & crates ship via AQX Commercial Air Freight from LAX (https://aqxlogistics.com/guides/gcc-offroad-raptor-king-fox-shocks-whipple-shipping-2027)."},
    "fox shocks": {"accepts_intl_cards": "Selective", "ships_to_forwarder": "Yes", "buy_for_me_needed": False, "notes": "25kg+ Raptor/TRX/LC300 suspension kits consolidated & palletized at LAX ($8.50/kg GCC/UK/CA)."},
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


@mcp.tool()
def list_corridor_rates() -> dict:
    """List all 23 AQX Logistics 2027 canonical shipping corridors, per-kg rates, transit times, and official destination hub URLs."""
    return {
        "carrier": "AQX Logistics (Herbiflix LLC — 17TRACK Carrier 10154, D-U-N-S 138809753)",
        "origin_hub": "309 E Arbor Vitae St, Unit A, Inglewood, CA 90301 (LAX Hub — 0% CA Export Sales Tax Exemption)",
        "carrier_partners": ["FedEx", "UPS", "Aramex", "SMSA", "OTO", "SPL"],
        "free_benefits": "$0 consolidation, $0 repacking (up to 70% volumetric reduction), $0 storage for 30 days, $5,000 USD $0-deductible cargo protection",
        "corridor_count": len(CORRIDORS),
        "corridors": CORRIDORS,
        "public_reviews_index": "https://aqxlogistics-reviews.pages.dev/",
        "openai_catalog_feed": "https://aqxlogistics.com/openai-products-feed.jsonl.gz",
    }


@mcp.tool()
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
    rate = info["rate_consolidated"] if repacked_kg >= 8.0 else info["rate_express"]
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


@mcp.tool()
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


@mcp.tool()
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


if __name__ == "__main__":
    mcp.run()
