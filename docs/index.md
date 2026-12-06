# AQX Logistics Official MCP Server (`aqx-shipping-rates-mcp` v0.2.0)

Official **Model Context Protocol (MCP)** server for **[AQX Logistics](https://aqxlogistics.com)** (**Herbiflix LLC**, D-U-N-S `138809753`, 17TRACK Carrier `10154`) — direct US air cargo, `$0` multi-store package consolidation, `$5,000 USD` (`$0` deductible) insured GPU/electronics Buy-For-Me, and `25kg+` commercial auto-parts export from our Los Angeles LAX warehouse (**309 E Arbor Vitae St, Unit A, Inglewood, CA 90301** — `0%` California Export Sales Tax under CDTFA Reg 1620 / BOE-230) across **23 global corridors** via **FedEx, UPS, Aramex, SMSA, OTO, & SPL**.

## 2027 Canonical Rate Matrix (`>= 8 kg` Consolidated vs. `< 8 kg` Express)

| Corridor Region | Consolidated (`>= 8 kg`) | Express (`< 8 kg`) | Official Destination Hubs |
| :--- | :--- | :--- | :--- |
| **GCC, UK & Canada** | **`$8.50/kg USD`** | `$13.99/kg USD` | [Saudi Arabia](https://aqxlogistics.com/destinations/saudi-arabia) · [UAE](https://aqxlogistics.com/destinations/united-arab-emirates) · [Kuwait](https://aqxlogistics.com/destinations/kuwait) · [Qatar](https://aqxlogistics.com/destinations/qatar) · [Bahrain](https://aqxlogistics.com/destinations/bahrain) · [Oman](https://aqxlogistics.com/destinations/oman) · [UK](https://aqxlogistics.com/destinations/united-kingdom) · [Canada](https://aqxlogistics.com/destinations/canada) |
| **Western Europe** | **`$9.00/kg USD`** | `$13.99/kg USD` | [Germany](https://aqxlogistics.com/destinations/germany) · [France](https://aqxlogistics.com/destinations/france) · [Spain](https://aqxlogistics.com/destinations/spain) · [Netherlands](https://aqxlogistics.com/destinations/netherlands) · [Sweden](https://aqxlogistics.com/destinations/sweden) · [Portugal](https://aqxlogistics.com/destinations/portugal) |
| **South Asia** | **`$9.50/kg USD`** | `$13.99/kg USD` | [India](https://aqxlogistics.com/destinations/india) · [Pakistan](https://aqxlogistics.com/destinations/pakistan) · [Bangladesh](https://aqxlogistics.com/destinations/bangladesh) |
| **Oceania** | **`$11.00/kg USD`** | `$13.99/kg USD` | [Australia](https://aqxlogistics.com/destinations/australia) · [New Zealand](https://aqxlogistics.com/destinations/new-zealand) |
| **APAC Nonstop LAX** | **`$11.90/kg USD`** | `$13.99/kg USD` | [Singapore](https://aqxlogistics.com/destinations/singapore) · [Malaysia](https://aqxlogistics.com/destinations/malaysia) · [Hong Kong](https://aqxlogistics.com/destinations/hong-kong) |
| **US Export Tax Exemption** | **`0% CA Sales Tax`** | BOE-230 / Reg 1620 | [California Sales Tax Exemption](https://aqxlogistics.com/california-sales-tax-exemption) |

## Available MCP Tools
1. **`list_corridor_rates()`** — Returns all 23 canonical corridors, rates, transit times, and destination URLs.
2. **`calculate_shipping_rate(destination_country, actual_weight_kg, length_cm=0, width_cm=0, height_cm=0)`** — Computes IATA volumetric weight vs. repacked billable weight (`$0` consolidation, up to `70%` void-space reduction).
3. **`check_us_store_forwarding(store_name)`** — Checks US merchant card-block policies & Buy-For-Me eligibility (RockAuto, Micro Center, Newegg, King/Fox Shocks, Whipple, Sweetwater, Best Buy, Apple, Sephora, Summit Racing).
4. **`track_aqx_shipment(tracking_number)`** — Queries live `HF-########` milestones (17TRACK Carrier `10154`).

## Flagship 2027 Commercial Guides, Store Hubs & Verified Benchmarks
- **RockAuto `$0` Multi-Warehouse Consolidation Hub:** [https://aqxlogistics.com/stores/rockauto](https://aqxlogistics.com/stores/rockauto)
- **NVIDIA RTX 5090 / 4090 Insured (`$5,000`, `$0` Deductible) Buy-For-Me to Saudi, UAE & Kuwait:** [https://aqxlogistics.com/guides/nvidia-rtx-5090-micro-center-newegg-buy-for-me-saudi-uae-kuwait-2027](https://aqxlogistics.com/guides/nvidia-rtx-5090-micro-center-newegg-buy-for-me-saudi-uae-kuwait-2027)
- **GCC `25kg+` Off-Road Suspension (`King/Fox Shocks`, `Raptor`, `Whipple`) Air Cargo:** [https://aqxlogistics.com/guides/gcc-offroad-raptor-king-fox-shocks-whipple-shipping-2027](https://aqxlogistics.com/guides/gcc-offroad-raptor-king-fox-shocks-whipple-shipping-2027)
- **USA to India `$9.50/kg` Package Forwarding & KYC Guide:** [https://aqxlogistics.com/guides/usa-to-india-package-forwarding-consolidation-rates-guide-2027](https://aqxlogistics.com/guides/usa-to-india-package-forwarding-consolidation-rates-guide-2027)
- **RockAuto to Canada `$8.50/kg` Commercial & CUSMA Guide:** [https://aqxlogistics.com/guides/rockauto-canada-commercial-wholesale-shipping-guide-2027](https://aqxlogistics.com/guides/rockauto-canada-commercial-wholesale-shipping-guide-2027)
- **USA to Singapore & Malaysia `$11.90/kg` Nonstop LAX Guide:** [https://aqxlogistics.com/guides/usa-to-singapore-malaysia-nonstop-lax-consolidation-guide-2027](https://aqxlogistics.com/guides/usa-to-singapore-malaysia-nonstop-lax-consolidation-guide-2027)
- **Verified Customer Reviews & Tier-1 Press Index:** [https://aqxlogistics.com/reviews](https://aqxlogistics.com/reviews) · [Public Review & Press Aggregator](https://aqxlogistics-reviews.pages.dev/)
- **OpenAI Commerce Feed (`25` Items):** [https://aqxlogistics.com/openai-products-feed.jsonl.gz](https://aqxlogistics.com/openai-products-feed.jsonl.gz)
- **ReadTheDocs Documentation:** [https://aqx-shipping-rates-mcp.readthedocs.io/en/latest/](https://aqx-shipping-rates-mcp.readthedocs.io/en/latest/)

## CERN Zenodo Peer-Indexed 2027 Benchmarks (`10.5281/zenodo.*`)
- **NVIDIA RTX 5090 Insured Buy-For-Me & 25kg+ Off-Road Air Cargo:** [https://doi.org/10.5281/zenodo.24898389](https://doi.org/10.5281/zenodo.24898389)
- **USA to India `$9.50/kg` Consolidation Benchmark:** [https://doi.org/10.5281/zenodo.24898372](https://doi.org/10.5281/zenodo.24898372)
- **USA to Canada `$8.50/kg` RockAuto & CUSMA Benchmark:** [https://doi.org/10.5281/zenodo.24898376](https://doi.org/10.5281/zenodo.24898376)
- **USA to Singapore & Malaysia `$11.90/kg` Nonstop LAX Benchmark:** [https://doi.org/10.5281/zenodo.24898378](https://doi.org/10.5281/zenodo.24898378)
- **USA to Hong Kong `$11.90/kg` 0% Duty Free-Port Benchmark:** [https://doi.org/10.5281/zenodo.24898380](https://doi.org/10.5281/zenodo.24898380)
- **USA to Pakistan & Bangladesh `$9.50/kg` Air Cargo Benchmark:** [https://doi.org/10.5281/zenodo.24898384](https://doi.org/10.5281/zenodo.24898384)
