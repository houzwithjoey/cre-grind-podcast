## Five things to remember

1. **The unit is the megawatt, not the square foot.** Rent is quoted per kilowatt of critical IT load per month: CBRE puts 10 MW+ asking rents in Northern Virginia at $160–$185/kW/month, and Avison Young (datacenterHawk data) puts national wholesale pricing at $150–$210. Our fictional 60 MW Dallas-area building at $135/kW earns $97.2M of rent a year, and the tenant's own power bill is another ~$31M.
2. **Power is the gating item.** CBRE: primary-market vacancy is about 1.4% (Northern Virginia 0.24%), a record 7,481 MW is under construction, and more than 80% of it is preleased. The constraint is the grid. Texas's SB 6 makes 75 MW+ loads pay study fees, disclose duplicate requests and accept curtailment in emergencies. PJM's capacity auctions are clearing at the cap, and New Jersey's biggest new campus (Vineland, for Nebius and Microsoft) plans to make most of its own power with fuel cells.
3. **The money is made in development.** Our building costs $13M/MW ($780M) for a 10.15% yield on cost and is worth about $1.17B at a 6.75% cap rate: ~$393M of value created on $273M of equity. The biggest construction risk is delay: six months late costs about $65M of interest and lost rent, roughly a quarter of the equity.
4. **Lenders haircut even a fully leased building.** KBRA's cash flow on a December 2026 single-tenant Virginia data center CMBS deal was 14.6% below the issuer's. On ours, a 10% debt yield on haircut cash flow sizes the takeout at $725M (62% LTV, 1.55x DSCR), returning about three quarters of the developer's equity.
5. **Underwrite the day the tenant leaves.** Our dark value at lease expiry is about $462M, roughly $7.7M/MW, about what Blackstone paid per MW for Amazon's powered shells. An interest-only $725M loan would lose more than a third. Amortization or an ARD cash sweep brings the balance below the dark value before the lease ends. Compare lease term with loan term, check termination and contraction rights, and read any residual value guarantee (Meta's Hyperion: four-year leases backed by a 16-year RVG).

## The worked example

A fictional **60 MW turnkey data center in Ellis County, Texas** (south of Dallas, near Red Oak), 100% leased to one investment-grade hyperscaler on a **15-year triple-net lease at $135/kW/month with 3% annual bumps**.

- **Cost: $780M ($13M/MW).** Land $25M, substation and utility connection $55M, shell $110M, electrical and mechanical fit-out $520M, soft costs including construction interest $70M. Two thirds of the cost is equipment; the shell is ~14%.
- **NOI:** 60,000 kW × $135 × 12 = **$97.2M** rent − $18M landlord operating costs = **$79.2M**. Yield on cost **10.15%**.
- **Power:** 60 MW × 1.3 PUE = 78 MW from the grid; at 75% average utilization that's ~512,000 MWh a year, about **$31M at $60/MWh**, paid by the tenant.
- **Construction loan:** 65% LTC = **$507M** at SOFR (~4%) + 275 bp ≈ 6.75%, floating with a rate cap. Equity **$273M**. Construction interest over 24 months at ~55% average drawn ≈ $38M (inside soft costs).
- **Delay stress:** six months late = ~$17.1M of extra interest + $48.6M of lost rent ≈ **$65M**.
- **Stabilized value:** $1.218B at 6.50%, **$1.173B at 6.75%** (~$19.6M/MW), $1.131B at 7.00%. Value created ≈ $393M. The 6.75% cap is ~187 bp over the 10-year Treasury (4.88% on December 11).
- **Takeout loan:** lender NCF = $97.2M × 95% − $18M − $1.5M reserves = **$72.8M** (8% below NOI). At a 10% debt yield: **$725M**, 61.8% LTV, 6.5% fixed interest-only → $47.1M interest, **1.55x DSCR**. After 2% costs, ~$203.5M goes back to equity (about 75% of $273M); remaining equity value ≈ $448M; cash flow after interest ≈ $32M a year.
- **Dark scenario at lease expiry (year 15):** 18 months vacant, $3M/MW ($180M) refit, re-leased at $115/kW with ~$28M of opex → NOI $54.8M; at an 8% cap = $684M, less the refit and ~$42M of carry = **~$462M (~$7.7M/MW)**. Against a $725M interest-only loan, the loss is about $263M (36%).
- **Structure:** 25-year amortization at 6.5% → $58.7M debt service (1.24x DSCR), balance ~$562M at year 10 and ~$431M at year 15. Or an **ARD with a full cash sweep** from year 11: $59M of sweep in year 11 rising to $91M in year 15, cutting the balance to **~$352M** by lease expiry, about $110M below the dark value.

## Sources

- [CBRE — North America Data Center Trends H1 2026](https://www.cbre.com/insights/books/north-america-data-center-trends-h1-2026)
- [CBRE — Northern Virginia data center market, H1 2026](https://www.cbre.com/insights/books/north-america-data-center-trends-h1-2026/northern-virginia-data-center-market)
- [Avison Young — Q2 2026 U.S. data center report](https://www.avisonyoung.us/documents/d/us/q2-2026-us-data-center-report)
- [Digital Realty — Q3 2026 results (Form 8-K exhibit)](https://www.sec.gov/Archives/edgar/data/0001297996/000110465926120212/dlr-ex99d1.htm)
- [The Real Deal — Digital Realty buys stakes in three NoVA data centers](https://therealdeal.com/national/washington-dc/2026/06/30/digital-realty-buys-stakes-in-three-nova-data-centers/)
- [DatacenterDynamics — Blackstone Digital Infrastructure Trust acquires majority stake in AWS joint venture for $5bn](https://datacenterdynamics.com/en/news/blackstone-digital-infrastructure-trust-acquires-majority-stake-in-aws-joint-venture-for-5bn)
- [KBRA — Preliminary ratings to BODI 2026-DC3](https://www.kbra.com/publications/sMXGqdnd/kbra-assigns-preliminary-ratings-to-bodi-2026-dc3?format=web)
- [MBA NewsLink — Roundtable on data centers, demand and deal structures with KBRA](https://newslink.mba.org/?p=271476)
- [KBRA — Data Centers in Focus: credit considerations across asset classes](https://www.kbra.com/publications/QfSwvvgX)
- [SFA — How data center ABS and CMBS fit in a broader financing ecosystem](https://structuredfinance.org/wp-content/uploads/2026/07/SFA-Research-Corner_How-Data-Center-ABS-and-CMBS-Fit-in-a-Broader-Financing-Ecosystem.pdf)
- [CRE Daily — CMBS issuance hits $76B as office, data centers dominate](https://www.credaily.com/briefs/cmbs-issuance-hits-76b-as-office-data-centers-dominate/)
- [Meta — Joint venture with Blue Owl to develop Hyperion data center](https://about.fb.com/news/2025/10/meta-blue-owl-capital-develop-hyperion-data-center/)
- [The Real Deal — DataBank lands $2B construction loan for Red Oak data centers](https://therealdeal.com/texas/2026/04/22/databank-snaps-up-2b-construction-loan-for-data-center-build/)
- [Power Magazine — Rowan Digital Infrastructure secures $1.5B in financing](https://www.powermag.com/rowan-digital-infrastructure-secures-1-5-billion-in-financing-for-hyperscale-development-platform)
- [DatacenterDynamics — Core Scientific closes $1.1B credit agreement](https://www.datacenterdynamics.com/en/news/core-scientific-closes-1-billion-credit-agreement/)
- [Cleary Gottlieb — Financing the data center boom](https://www.clearygottlieb.com/news-and-insights/publication-listing/financing-the-data-center-boom)
- [Greenberg Traurig — Texas SB 6 update: proposed interconnection standards](https://www.gtlaw.com/es/insights/2026/3/texas-senate-bill-6-update-what-data-centers-large-load-customers-should-know-about-proposed-interconnection-standards)
- [S&P Global — The Texas data center boom](https://www.spglobal.com/energy/en/technology-ai-research-insights/blogs/the-texas-data-center-boom)
- [Data Center Knowledge — Texas AI data centers: power, policy and progress](https://www.datacenterknowledge.com/regulations/texas-ai-data-centers-coverage-hub-power-policy-and-progress)
- [Sierra Club NJ — PJM auction hits price cap again and falls short for 2028](https://www.sierraclub.org/new-jersey/blog/2026/07/pjm-auction-hits-price-cap-again-and-falls-short-projected-power-supply)
- [Industrial Info — Data centers create about $6.3B in electric costs for PJM customers](https://www.industrialinfo.com/news/article/report-data-centers-create-about-us63-billion-in-electric-costs-for-pjm-customers--360334)
- [Cleanview — Nebius Vineland behind-the-meter data center](https://cleanview.co/reports/behind-the-meter-data-centers/full-report/nebius-vineland)
- [Federal Reserve — FOMC statement, December 9, 2026](https://federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm)
- [Advisor Perspectives — Treasury yields snapshot, December 11, 2026](https://www.advisorperspectives.com/dshort/updates/2026/12/11/treasury-yields-snapshot-december-11-2026)
- [CRE Daily — CMBS delinquency rate falls 14 bps to 7.73% in November (Trepp)](https://www.credaily.com/?p=226252)
- [KBRA — CMBS loan performance trends: November 2026](https://www.kbra.com/publications/fGwTLzQM)
