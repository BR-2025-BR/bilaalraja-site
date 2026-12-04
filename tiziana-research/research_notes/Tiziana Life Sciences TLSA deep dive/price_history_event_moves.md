# Tiziana Life Sciences (NASDAQ: TLSA): share-price history and moves on material news, 2018–2026

> **Data status: read this first.** No `prices.csv` exists under /root/Desktop/tiziana-research (I checked on 2026-12-02). I could not download a daily price series from any provider, because the session's network policy blocks every price host (details in section 1). So **`tlsa_daily_prices.csv` and `xbi_daily_prices.csv` were NOT created**, and **none of the day-0 close-to-close, volume vs 30-day average, 2-day, 5-day, 20-day or XBI-adjusted figures could be computed.** As the brief allows when no price source can be downloaded, every TLSA move below is a **dated, news-reported move**. Each one gives its publisher and its basis (close-to-close, intraday or pre-market). None is a computed move.
>
> Two further limits applied. The web-search budget for this turn (200 searches shared by all agents) ran out after 16 of my searches. WebFetch is also restricted to allowed domains, so I could not open any article or filing. All source content therefore comes from search-engine summaries of the pages cited. Treat it as one verification level below a fully read primary document.
>
> A ready-to-run script builds both CSVs and every computed column once a price host is allowed: `/tmp/claude-0/-home-user-bilaalraja-site/5d0f57f8-fa5b-53c9-87b4-536e6af2a562/scratchpad/tlsa_event_study.py`. It has only been tested offline on synthetic data.

## 1. Daily price dataset (TLSA and XBI): source, retrieval date, adjustments

### Takeaway
On 2026-12-02 I could not retrieve daily OHLCV for TLSA or XBI. Yahoo Finance, Stooq, Nasdaq.com and 12 other data hosts were refused by the session's egress policy, so no price file exists. TLSA's Nasdaq trading unit changed several times: 1 ADS = 10 ordinary shares at the November 2018 IPO, then 5 in late 2019, then 2 by August 2020, then 1 new share per ADS at the October 2021 scheme. Unless a provider already treats those ratio changes as splits, ADS prices from 2018 to October 2019 must be divided by 5, and prices from the 1:5 period by 2.5, to compare with today's shares.

### Cited Findings
**Retrieval attempts (first-hand session record, 2026-12-02; not a web source)**
- **Yahoo Finance:** yfinance 1.8.0 installed from PyPI. Its data host `query1.finance.yahoo.com` and `finance.yahoo.com` were refused by the egress proxy (CONNECT HTTP 403, "connect_rejected: the host is not allowed for this session").
- **Stooq CSV** (`https://stooq.com/q/d/l/?s=tlsa.us&i=d`): HTTP 403 from the shell. WebFetch returned "getaddrinfo ENOTFOUND … outside the session's allowed network domains". The tool's guidance was that stooq.com "has to be allowed in the session's network settings".
- **Nasdaq.com historical API** (`https://api.nasdaq.com/api/quote/TLSA/historical?...`): HTTP 403 from the shell. WebFetch returned the same "outside the session's allowed network domains" error.
- **Other hosts also refused (HTTP 403):**
  - Price and data sites: www.marketwatch.com, stockanalysis.com, www.investing.com, www.macrotrends.net, eodhd.com, financialmodelingprep.com, www.alphavantage.co, api.twelvedata.com, www.digrin.com.
  - SEC: www.sec.gov, data.sec.gov, efts.sec.gov.
  - Newswires and company: www.globenewswire.com, www.prnewswire.com, www.tizianalifesciences.com.
- **What was reachable:** only package registries and raw.githubusercontent.com. The session's cloud environment ("Default") has `network.type = limited` and an empty `allowed_hosts` list.
- **How to unblock:** allow `query1.finance.yahoo.com` or `stooq.com` (optionally also `api.nasdaq.com`) in the session's network settings, then run the script above.

**Listing unit and ADS ratio history**
- **US IPO terms:** 442,910 ADSs at $9.90 per ADS, each ADS representing 10 ordinary shares. There was an over-allotment option of 66,437 ADSs, and Laidlaw & Company (UK) Ltd. was sole book-runner. The prospectus is dated 20 Nov 2018, and the ADSs were expected to begin trading on Nasdaq as "TLSA" on 20 Nov 2018. Source: [Tiziana Life Sciences plc, Form 424B4 prospectus, SEC EDGAR, dated 20 Nov 2018](https://www.sec.gov/Archives/edgar/data/0001723069/000121390018016357/f424b4112118_tizianalife.htm).
- **IPO proceeds:** gross proceeds from the offering alone were about £3.42m (about $4.39m) before discounts and expenses. The pricing release headline reads "raising in aggregate $5.79 million of new equity capital [including warrant conversion], approval to list on the Nasdaq Global Market and loan conversion extinguishing $1.78 million of debt" (≈£4.51m and £1.39m). Sources: [BioSpace (company release), "Tiziana Announces Pricing of Offering and Warrant Conversion Raising in Aggregate $5.79 Million…", c. 19–20 Nov 2018](https://www.biospace.com/tiziana-announces-pricing-of-offering-and-warrant-conversion-raising-in-aggregate-5-79-million-of-new-equity-capital-approval-to-list-on-the-nasdaq-global-market-and-loan-conversion-extinguishing-1-78-million-of-debt); [LSE.co.uk RNS, "Offer Pricing, Nasdaq Listing & Loan Conversion" (date not shown)](https://www.lse.co.uk/rns/TILS/offer-pricing-nasdaq-listing-loan-conversion-imtbxn6lxyv6age.html).
- **2019 ratio change:** 1 ADS went from 10 ordinary shares to 5. Sources: [LSE.co.uk RNS "Change to ADS Ratio", 30 Oct 2019, 10:31](https://www.lse.co.uk/rns/change-to-ads-ratio-zkk8w470i26w07z.html); [Tiziana Form 6-K, exhibit 99.1, SEC, filed 30 Oct 2019](https://www.sec.gov/Archives/edgar/data/1723069/000121390019021447/f6k103019ex99-1_tizianalife.htm); [Benzinga, "Tiziana Life Sciences plc Change to ADS Ratio – Updated" (date not shown)](https://www.benzinga.com/node/16633881).
- **2020 ratio change:** 1 ADS went from 5 ordinary shares to 2. This came from a search summary of the same filing set; the effective date was not retrieved. It is consistent with the August 2020 offering of 11,009,615 ADSs "representing 22,019,230 new ordinary shares", which is 2 shares per ADS. Source: [Tiziana Form 6-K, exhibit 99.1, SEC, Aug 2020](https://www.sec.gov/Archives/edgar/data/1723069/000121390020020175/ea124927ex99-1_tizianalife.htm).
- **October 2021 scheme of arrangement:**
  - The High Court approved it on 19 Oct 2021.
  - Holders received one New Tiziana share for every two Old Tiziana shares.
  - One TLSA ADS converted into one Tiziana Life Sciences Ltd common share, with an ADS cancellation fee of $0.05 per ADS.
  - The new shares were directly listed on Nasdaq on 21 Oct 2021, and the ticker stayed TLSA.
  - Sources: [Nasdaq Trader corporate-action notice ECA2021-231, 20 Oct 2021](https://www.nasdaqtrader.com/TraderNews.aspx?id=ECA2021-231); [Tiziana US filing hosted on ir.tizianalifesciences.com (date not shown)](https://ir.tizianalifesciences.com/static-files/f5e791ca-53f9-4285-8503-e7eb2e6c57e0).
- **Conflict on domicile:**
  - The 2021 scheme materials describe the new holding company as incorporated in **Bermuda**, with UK tax residence (same sources as above).
  - The brief describes Tiziana Life Sciences Ltd as a **British Virgin Islands** company.
  - I found no source on a later move to the BVI; I could not search for one because the budget was exhausted. The corporate-profile notes should settle this.

### Inferences
- **ESTIMATE: converting ADS prices to current-share equivalents.**
  - Inputs: an IPO-era ADS = 10 old shares; one current share = 2 old shares (the 2021 scheme).
  - Method: 1 ADS (1:10 period) = 10 ÷ 2 = 5 current shares. 1 ADS (1:5 period) = 2.5 current shares. 1 ADS (1:2 period) = 1 current share.
  - Result: the $9.90 IPO price ≈ **$1.98 per current share**. The August 2020 offering at $5.20 per ADS = **$5.20 per current share**.
- **ESTIMATE: checking a provider's adjustment.**
  - A series that is adjusted for the ratio changes should show a first close near $2 on 20 Nov 2018.
  - A first close near $10 means the series is unadjusted. It would then show artificial gaps of about −50% (2019 change) and −60% (2020 change) on the effective dates.
  - Volume before October 2021 is counted in ADSs and needs the inverse factor. The script prints this check.
- The October 2021 scheme was price-neutral per Nasdaq unit (1 ADS became 1 share), so no adjustment is needed on that date.
- No dividends surfaced in any result, so for TLSA adjusted close should equal split-adjusted close. This is an inference, not verified.

### Gaps
- **No price files.** No TLSA or XBI daily price file was created, and no `prices.csv` exists. As a result:
  - No computed move could be cross-checked against news.
  - The news-reported moves that should be used as cross-checks once the CSV exists are:
    - Aug 2023: +45% to +54.6%
    - 6 May 2025 (date ESTIMATE): more than +20%
    - 28 Oct 2026: +6.02%
    - 2 Nov 2026: −16.25%
    - About 30 Nov 2026: +38.0%
    - The second SPMS expanded-access patient: +11.95%
- I did not retrieve the effective dates of the 2019 and 2020 ADS ratio changes, or whether Yahoo or Stooq record them as splits.
- No other reverse split appeared in the results, but I could not run a dedicated search.
- Before October 2021, the ordinary shares also traded on AIM as TILS. Many UK reports from 2020–21 quote AIM moves in pence, not Nasdaq ADS moves.

## 2. Summary statistics as of the latest close (Tue 1 Dec 2026)

### Takeaway
Without a price file, none of the requested statistics can be computed. News-based anchors:
- **Price:** about **$0.95** at the 1 Dec 2026 close (ESTIMATE, implied by a +5.88% move to $1.01 on 2 Dec).
- **52 weeks:** about **44% lower** (GuruFocus).
- **One week:** about **47% higher** (GuruFocus).
- **Since IPO:** about **50% below** the IPO price on a current-share basis (ESTIMATE).
- **Market cap:** cannot be stated, because I did not retrieve a share count.

### Cited Findings
- **2 Dec 2026 (Wed):** CEO Ivor Elrifi bought 120,000 shares on Nasdaq at $0.96, raising his holding to about 5.96m shares. TLSA was trading at $1.01, **up 5.88%**, when the report was published. Sources: [RTTNews, "Tiziana Life Sciences (TLSA) CEO Purchases 120,000 Shares, Raises Ownership To 5.96 Mln", 2 Dec 2026](https://www.rttnews.com/3719864/tiziana-life-sciences-tlsa-ceo-purchases-120000-shares-raises-ownership-to-5-96-mln.aspx); [GlobeNewswire via Stockhouse, "Tiziana Life Sciences Announces Purchase of Shares by Chief Executive Officer", 2 Dec 2026](https://stockhouse.com/news/press-releases/2026/12/02/tiziana-life-sciences-announces-purchase-of-shares-by-chief-executive-officer).
- **Recent trend:** the stock rose about **47% over one week** while sitting roughly **44% lower over 52 weeks**. Source: [GuruFocus, "Tiziana Life Sciences CEO Ivor Elrifi Buys 120,000 TLSA Shares at $0.96", Dec 2026](https://www.gurufocus.com/news/9235148/tiziana-life-sciences-ceo-ivor-elrifi-buys-120000-tlsa-shares-at-096).
- **MSA data jump:** TLSA closed at **$1.09, up 38.0% from Friday's $0.79**, after open-label multiple system atrophy (MSA) data in three patients. Source: [Biotech Distilled (Substack), "UPDATE: Tiziana Life Sciences (TLSA) – Three Patients, Thirty-Eight Percent" (date not shown; late Nov 2026)](https://biotechdistilled.substack.com/p/update-tiziana-life-sciences-tlsa-460).
- **2 Nov 2026 (Mon):** TLSA closed near **$0.67, down about 16.25% from the previous close of $0.80**. Source: [RTTNews, "Tiziana Eyes Next Foralumab Milestones After Positive Progressive MS Data; Stock Down", 2 Nov 2026](https://www.rttnews.com/3707271/tiziana-eyes-next-foralumab-milestones-after-positive-progressive-ms-data-stock-down.aspx).
- **28 Oct 2026 (Wed):** **+6.02%** on the day, while "down 16.94%" month-to-date. Source: [AAII, "Why Tiziana Life Sciences Ltd's (TLSA) Stock Is Up 6.02%", 28 Oct 2026](https://www.aaii.com/investingideas/article/500627-why-tiziana-life-sciences-ltd8217s-tlsa-stock-is-up-602).
- **Bid-price compliance, March 2025:** TLSA met the $1.00 minimum bid with closing bids of at least $1.00 for 10 consecutive business days through **12 Mar 2025**. Nasdaq confirmed compliance, and the notice date differs between filings:
  - 14 Mar 2025 per the 6-K and the F-3.
  - 13 Mar 2025 per the 20-F/A.
  - Sources: [Tiziana Form 6-K, SEC, 2025](https://www.sec.gov/Archives/edgar/data/1723069/000101376225000330/ea0234437-6k_tiziana.htm); [Form F-3, SEC, 2025](https://www.sec.gov/Archives/edgar/data/1723069/000101376225001691/ea0234691-f3_tizianalife.htm); [Form 20-F/A FY2024, SEC, 2025](https://www.sec.gov/Archives/edgar/data/1723069/000121390025041113/ea0241424-20fa1_tiziana.htm).
- **January 2026 offering:** 6,400,000 shares at **$1.25**, each with a warrant exercisable at **$1.50**. Source: [BioSpace (company release), "Tiziana Life Sciences Announces Registered Direct Offering of up to approximately $17.6 Million", Jan 2026](https://www.biospace.com/press-releases/tiziana-life-sciences-announces-registered-direct-offering-of-up-to-approximately-17-6-million).

### Inferences
- **ESTIMATE: latest close (1 Dec 2026) ≈ $0.954.**
  - Method: $1.01 ÷ 1.0588.
  - Assumption: RTTNews's +5.88% is measured from the 1 Dec close.
- **ESTIMATE: 1-month return ≈ +19%.**
  - Method: $0.954 ÷ $0.80 − 1 = +19.2%.
  - The $0.80 is the 30 Oct 2026 (Fri) close, implied by RTTNews's "previous closing price" before the 2 Nov session.
- **12-month return ≈ −44%.** This is as reported by GuruFocus (window ending about 2 Dec 2026), not computed.
- **3-month and 6-month returns:** cannot be estimated from the news record.
- **ESTIMATE: return since listing ≈ −52%.**
  - Method: $0.954 ÷ $1.98 − 1 = −51.8%. Using the $1.01 intraday price on 2 Dec gives −49.0%.
  - Basis: the IPO price, not the first-day close, which was not retrieved.
- **ESTIMATE: maximum drawdown at least about −87% (a lower bound on its size).**
  - Method: $0.67 (2 Nov 2026 close) ÷ $5.20 (August 2020 offering price per current share) − 1 = −87.1%.
  - Assumption: TLSA traded at or above $5.20 around that offering; registered directs are usually priced at or slightly below market.
  - The true peak was probably higher. TipRanks described the stock as "up 250% YTD" during 2020 ([TipRanks, "Tiziana Kicks Off COVID-19 Treatment Trial in Brazil, Stock Up 250% YTD", 2020](https://www.tipranks.com/news/corona/tiziana-kicks-off-covid-19-treatment-trial-in-brazil-stock-up-250-ytd)).
- **ESTIMATE: low anchor in August 2023.** The close before the Alzheimer's IND news was about $0.61–0.66.
  - Method: $0.95 ÷ 1.546 (Proactive's +54.6%), or $0.95 ÷ 1.45 (the +45% headline).
- **Volatility (judgement, not computed):** clearly extreme. Within four weeks of Nov 2026 the stock had a −16% day and a +38% day, and it went through Nasdaq $1 bid-price deficiency cycles in 2022–2025 (section 3).
- **Market cap:** not computed, because shares outstanding were not retrieved. For scale only: the CEO holds about 5.96m shares, and the January 2026 offering issued 6.4m shares.

### Gaps
- Shares outstanding and market cap. The latest 20-F or 6-K share count should come from the capital-structure notes.
- 52-week high and low.
- Average daily volume and dollar volume.
- Annualised volatility.
- Exact maximum drawdown, with peak and trough dates.
- 3-month and 6-month returns.
- **Unattributed range:** one search summary mentioned a one-year trading range of "$0.63 to $2.60" from an undated report that I could not tie to a specific URL, so it is excluded.

## 3. Event table, 2018–2026 (material news with news-reported moves)

### Takeaway
I assembled 35 dated material events from 2018 to 2026, but only about 14 of them have any reported share move. None of the computed columns (day-0 close-to-close, volume vs 30-day average, 2-day, 5-day, XBI-adjusted) could be produced without a price file. The best-documented reactions:

| Event | Reported move |
|---|---|
| August 2023 Alzheimer's IND clearance | **+45% to +54.6%**, pre-market |
| 2 Nov 2026 INFORM-MS Phase 2a topline | **−16.25%**, close |
| About 30 Nov 2026 MSA three-patient data (date ESTIMATE) | **+38.0%**, close |
| May 2025 expanded-access PET data | **more than +20%**, intraday |
| Relapsing-remitting MS combination MoU (date uncertain) | about **+21%**, intraday |

### Cited Findings
**Table conventions:**
- Day 0 is the first Nasdaq session that could react. Where a release is known to be pre-market, day 0 is the release date.
- Moves are as reported, with their basis. "AIM" marks moves quoted for the London (TILS) line before October 2021.
- Computed columns (day-0 close-to-close, volume vs 30-day average, 2-day, 5-day, XBI-adjusted, 20-day) are **not available for any row**.

| # | Day 0 / release date | Timing | Type | Event | News-reported TLSA move (basis) | Source (publisher, title, pub. date) |
|---|---|---|---|---|---|---|
| 1 | Tue 20 Nov 2018 (first Nasdaq session) | — | Financing / listing | US IPO: 442,910 ADSs at $9.90 (1 ADS = 10 ord.). $5.79m new equity incl. warrant conversion; $1.78m debt converted | None reported (no prior Nasdaq close) | [SEC Form 424B4, 20 Nov 2018](https://www.sec.gov/Archives/edgar/data/0001723069/000121390018016357/f424b4112118_tizianalife.htm); [BioSpace release, Nov 2018](https://www.biospace.com/tiziana-announces-pricing-of-offering-and-warrant-conversion-raising-in-aggregate-5-79-million-of-new-equity-capital-approval-to-list-on-the-nasdaq-global-market-and-loan-conversion-extinguishing-1-78-million-of-debt) |
| 2 | Wed 30 Oct 2019, 10:31 London (06:31 ET) | Pre-market | Corporate | ADS ratio change announced (10 → 5 ord. per ADS) | None reported. Mechanical about −50% in an unadjusted ADS series on the effective date | [LSE.co.uk RNS "Change to ADS Ratio", 30 Oct 2019](https://www.lse.co.uk/rns/change-to-ads-ratio-zkk8w470i26w07z.html); [SEC 6-K, 30 Oct 2019](https://www.sec.gov/Archives/edgar/data/1723069/000121390019021447/f6k103019ex99-1_tizianalife.htm) |
| 3 | 2020 (day not retrieved) | ? | IP | Patent application covering nasal/oral foralumab for COVID-19 | No attributable figure (see Gaps) | [OneNewsPage, "Tiziana Life Sciences makes patent application covering nasally…" (date not shown)](https://m.onenewspage.com/n/Business/1zlssdxebe/Tiziana-Life-Sciences-makes-patent-application-covering-nasally.htm) |
| 4 | 2020 (day not shown) | ? | Analyst | H.C. Wainwright sees "meaningful upside to price target if foralumab COVID-19 trial is a success" | None reported | [Proactive Investors (AU), 2020](https://www.proactiveinvestors.com.au/companies/news/929555/tiziana-life-sciences-hc-wainwright-sees-meaningful-upside-to-price-target-if-foralumab-covid-19-trial-is-a-success-929555.html) |
| 5 | Aug 2020 (day not retrieved) | ? | Financing | Registered direct offering: 11,009,615 ADSs at $5.20, gross about $57.25m; ThinkEquity sole agent (5% fee) | None retrieved | [SEC 6-K ex. 99.1, Aug 2020](https://www.sec.gov/Archives/edgar/data/1723069/000121390020020175/ea124927ex99-1_tizianalife.htm) |
| 6 | Thu 17 Sep 2020 | ? | Trial start | Nasal foralumab COVID-19 human study announced | **+14.9%** "that day" (probably AIM, pence) | [AskTraders, "Tiziana shares surge 14.9% on COVID-19 human trials", 17 Sep 2020](https://www.asktraders.com/analysis/tiziana-shares-surge-14-9-on-covid-19-human-trials/) |
| 7 | 2020 (day not shown; may be the same event as #6) | ? | Trial start | COVID-19 treatment trial started in Brazil | Context only: "stock up 250% YTD" | [TipRanks, 2020](https://www.tipranks.com/news/corona/tiziana-kicks-off-covid-19-treatment-trial-in-brazil-stock-up-250-ytd) |
| 8 | Late Dec 2020; Mon 21 Dec 2020 is an ESTIMATE (dosing completed 21 Dec) | Pre-market | Trial completion | Brazil COVID-19 trial dosing completed | **+16% pre-market** (Monday) | [TipRanks, "Tiziana Completes COVID-19 Clinical Trial in Brazil; Shares Pop 16%" (date not shown)](https://www.tipranks.com/news/tiziana-completes-covid-19-clinical-trial-in-brazil-shares-pop-16) |
| 9 | Early 2021 (day not shown) | ? | Clinical data | Brazil COVID-19 results: nasal foralumab reported to suppress lung inflammation | Benzinga: "Shares Rally" (no %). AskTraders: **+22.82% to 183p** (AIM), but that article's headline describes a fall, so it is internally inconsistent | [Benzinga, "Tiziana Life Sciences' Shares Rally As Foralumab Shows Encouraging Action In COVID-19 Study In Brazil"](https://www.benzinga.com/node/19436537); [Zacks, "Tiziana (TLSA) Posts Positive Data on Nasal COVID-19 Antibody"](https://www.zacks.com/amp/stock/news/1256722/tiziana-tlsa-posts-positive-data-on-nasal-covid-19-antibody); [AskTraders](https://www.asktraders.com/?p=112713) (dates not shown) |
| 10 | Thu 21 Oct 2021 | Pre-open | Corporate | Scheme effective. New Tiziana shares direct-listed on Nasdaq; 1 ADS → 1 share | None retrieved | [Nasdaq Trader ECA2021-231, 20 Oct 2021](https://www.nasdaqtrader.com/TraderNews.aspx?id=ECA2021-231) |
| 11 | 30 Mar 2022 | — | Nasdaq notice | Nasdaq confirmed regained compliance. The search summary implies the bid-price rule; not verified | None reported | [SEC 6-K FY2022](https://www.sec.gov/Archives/edgar/data/1723069/000121390022016387/ea157707-6k_tizianalife.htm) (via search summary) |
| 12 | Mid-2022, effective 1 Aug 2022 | ? | Management | CEO/CSO Kunwar Shailubhai resigns (personal reasons, no disagreement). Executive Chairman Gabriele Cerrone becomes interim CEO; Dr Matthew Davis becomes CMO and acting CSO | None reported | [SEC 6-K (2022)](https://www.sec.gov/Archives/edgar/data/1723069/000121390022039654/ea162946-6k_tiziana.htm); [Tiziana IR release](https://ir.tizianalifesciences.com/news-releases/news-release-details/tiziana-life-sciences-announces-resignation-ceo); [Proactive Investors](https://www.proactiveinvestors.com/companies/news/987680) |
| 13 | A Wednesday; year not shown (price level suggests 2022–24) | Intraday report | Expanded-access data | Second SPMS expanded-access patient confirms first patient's data; FDA allowed 8 more SPMS patients | **+11.95% to $0.82** during the Wednesday session | [Investing.com UK (Benzinga), "Tiziana Life Sciences shares jump after multiple sclerosis data from second patient" (date not shown)](https://uk.investing.com/news/stock-market-news/tiziana-life-sciences-shares-jump-after-multiple-sclerosis-data-from-second-patient-2665173) |
| 14 | Mar 2023 | ? | Regulatory | FDA Type C / pre-IND feedback supports Phase 2 in non-active SPMS (na-SPMS) | None retrieved | [NeurologyLive, "Tiziana Announces Planned Phase 2 Study of Foralumab in Progressive Multiple Sclerosis", Mar 2023](https://neurologylive.com/view/tiziana-announces-planned-phase-2-study-foralumab-progressive-multiple-sclerosis) |
| 15 | 21 Apr 2023 | — | Nasdaq notice | Notice that the company regained compliance with the $1 bid rule | None reported | [SEC 6-K, Apr 2023](https://www.sec.gov/Archives/edgar/data/1723069/000121390023031791/ea177347-6k_tizianalife.htm) |
| 16 | Jul 2023 | — | Nasdaq notice | New bid-price deficiency. Later a 180-day extension to 15 Jul 2024 | None reported | [SEC 20-F FY2024 (2025)](https://www.sec.gov/Archives/edgar/data/1723069/000121390025040218/ea0239559-20f_tiziana.htm) (via search summary) |
| 17 | Aug 2023 (day not retrieved) | **Pre-market** | Regulatory (IND) | FDA clears IND for intranasal foralumab in Alzheimer's disease (Brigham and Women's) | **+54.6% to $0.95 before the open** (Proactive). **+45%** (TheFly/TipRanks headline) | [Proactive Investors, Aug 2023](https://www.proactiveinvestors.com/companies/news/1023539); [TipRanks, "Tiziana Life Sciences (NASDAQ:TLSA) Jumps 45% as FDA Greenlights Alzheimer Trial", Aug 2023](https://www.tipranks.com/news/tiziana-life-sciences-nasdaqtlsa-jumps-45-as-fda-greenlights-alzheimer-trial); [BioSpace release](https://www.biospace.com/tiziana-life-sciences-announces-fda-ind-clearance-of-intranasal-foralumab-for-the-treatment-of-alzheimer-s-disease) |
| 18 | Sep 2023 | ? | Trial start | Phase 2a na-SPMS site initiation; screening began Nov 2023 (NCT06292923) | None retrieved | [Drugs.com (company release), Sep 2023](https://www.drugs.com/clinical_trials/tiziana-sciences-initiates-multi-center-phase-2a-clinical-trial-intranasal-foralumab-non-active-21069.html); [Veeva CTV trial listing](https://ctv.veeva.com/study/nasal-foralumab-in-patients-with-non-active-secondary-progressive-multiple-sclerosis) |
| 19 | 2024 (day not retrieved) | — | Nasdaq notice | Nasdaq notice cancelling a scheduled Hearings Panel hearing; securities stay listed | None reported | [SEC 6-K, 2024](https://www.sec.gov/Archives/edgar/data/1723069/000121390024068555/ea0211382-6k_tiziana.htm) (via search summary) |
| 20 | About 1 Aug 2024 | ? | Regulatory (designation) | FDA Fast Track for intranasal foralumab in na-SPMS | None retrieved | [Multiple Sclerosis News Today, "Foralumab wins FDA fast track designation for nonactive SPMS", 1 Aug 2024](https://multiplesclerosisnewstoday.com/news-posts/2024/08/01/foralumab-fda-fast-track-designation-nonactive-spms/) |
| 21 | Mon 19 Aug 2024 | ? | Management | Ivor Elrifi (Cooley global head of patents, 2014–2024) named CEO; Cerrone stays Executive Chairman | None retrieved | [GlobeNewswire via FinancialContent, "Tiziana Life Sciences Appoints New Chief Executive Officer", 19 Aug 2024](https://markets.financialcontent.com/concordmonitor/article/gnwcq-2024-8-19-tiziana-life-sciences-appoints-new-chief-executive-officer); [RTTNews](https://www.rttnews.com/3469787/tiziana-life-appoints-ivor-elrifi-as-ceo.aspx) |
| 22 | Notice received 29 Jan 2025 | — | Nasdaq notice | $1 bid-price deficiency; deadline 28 Jul 2025 | None reported | [SEC 20-F FY2024 (2025)](https://www.sec.gov/Archives/edgar/data/1723069/000121390025040218/ea0239559-20f_tiziana.htm) |
| 23 | 13 or 14 Mar 2025 | — | Nasdaq notice | Compliance regained after 10 straight closing bids ≥ $1.00 through 12 Mar 2025 | None reported | [SEC 6-K, Mar 2025](https://www.sec.gov/Archives/edgar/data/1723069/000101376225000330/ea0234437-6k_tiziana.htm); [20-F/A (gives 13 Mar)](https://www.sec.gov/Archives/edgar/data/1723069/000121390025041113/ea0241424-20fa1_tiziana.htm) |
| 24 | Tue 6 May 2025 (ESTIMATE: "Tuesday" before MSNT's 7 May article) | Pre-market | Expanded-access data | Open-label expanded-access study in na-SPMS: stabilised disease and reduced brain inflammation on PET | **More than +20%** in Tuesday-morning trading | [Reuters BUZZ via iTiger, "BUZZ-Tiziana Life Sciences rises as nasal MS drug shows promise in early study", May 2025](https://www.itiger.com/news/2614084952); [Multiple Sclerosis News Today, 7 May 2025](https://multiplesclerosisnewstoday.com/news-posts/2025/05/07/foralumab-shows-promise-early-study-nonactive-spms/) |
| 25 | Mon 11 Aug 2025 | ? | Regulatory (IND) | FDA clears IND for Phase 2a of intranasal foralumab in MSA | None retrieved | [Seeking Alpha (company PR), "FDA Approves Tiziana Life Sciences Phase 2 IND for Multiple System Atrophy", 11 Aug 2025](https://seekingalpha.com/pr/20196114-fda-approves-tiziana-life-sciences-phase-2-ind-for-multiple-system-atrophy); [Seeking Alpha news](https://seekingalpha.com/news/4483198-tiziana-to-begin-testing-foralumab-in-multiple-system-atrophy) |
| 26 | A Thursday in Sep 2025 (per search summary) | ? | Pipeline | Advancing a second asset, TZLS-501 | **+2%** by Thursday afternoon | [Stocktwits, "Tiziana Life Sciences Stock Rises On Advancing Second Asset"](https://stocktwits.com/news-articles/markets/equity/tiziana-life-sciences-stock-rises-on-advancing-second-asset/chDl0MtR34z); [Asianet Newsable](https://newsable.asianetnews.com/markets/tiziana-life-sciences-shares-rise-on-advancing-second-asset-besides-foralumab-retail-thinks-stock-has-so-much-potential-articleshow-6oqblxu) |
| 27 | Date uncertain (search summary says late 2025) | Intraday | Business development | MoU to evaluate a combination therapy in relapsing-remitting MS | About **+21%, at $0.93** when published | [Benzinga (date not shown)](https://www.benzinga.com/node/61852755) |
| 28 | Date not shown | ? | Trial | Phase 2 placebo-controlled MS trial fully enrolled / enrolment update | **"Over 9%"** rise | [Stocktwits, "Tiziana Life Sciences Stock Rises Over 9% After Multiple Sclerosis Trial Enrollment Update"](https://stocktwits.com/news-articles/markets/equity/tiziana-life-sciences-stock-rises-ms-trial-enrollment-update/cZXCJm4Re87); [GlobeNewswire via Finviz, "Tiziana Fully Enrolls Its Phase 2 Placebo Controlled Multiple Sclerosis Trial"](https://finviz.com/news/356409/tiziana-fully-enrolls-its-phase-2-placebo-controlled-multiple-sclerosis-trial) |
| 29 | Jan 2026 (day not retrieved) | ? | Financing | Best-efforts registered direct offering, no underwriter or agent: 6.4m shares at $1.25 plus a $1.50 warrant per share. Buyers were senior management and existing holders. $8.0m upfront, up to $17.6m with warrants | None retrieved | [BioSpace release, Jan 2026](https://www.biospace.com/press-releases/tiziana-life-sciences-announces-registered-direct-offering-of-up-to-approximately-17-6-million); [Proactive Investors](https://www.proactiveinvestors.co.uk/companies/news/1085763/tiziana-life-sciences-unveils-registered-direct-offering-of-up-to-17-6m-1085763.html); [Orrick, Jan 2026](https://www.orrick.com/en/News/2026/01/Orrick-Advises-Tiziana-Life-Sciences-on-Nasdaq-Registered-Direct-Offering) |
| 30 | Mon 26 Jan 2026 | ? | Clinical (publication) | Peer-reviewed expanded-access data (Neurology: Neuroimmunology & Neuroinflammation): disability stable over 6 months in all 10 patients | None retrieved | [Multiple Sclerosis News Today, 26 Jan 2026](https://multiplesclerosisnewstoday.com/news-posts/2026/01/26/foralumab-stabilizes-disability-eases-fatigue-nonactive-spms/); [Nasdaq.com](https://www.nasdaq.com/articles/tizianas-intranasal-foralumab-study-results-published-peer-reviewed-journal) |
| 31 | 2026 (day not shown) | ? | Trial | Last patient completes last visit in Phase 2a INFORM-MS | None retrieved | [GlobeNewswire via Finviz](https://finviz.com/news/393733/tiziana-announces-last-patient-completes-last-visit-in-phase-2a-inform-ms-trial-of-intranasal-foralumab) |
| 32 | Wed 28 Oct 2026 | — | No catalyst identified | — | **+6.02%** (basis not stated); −16.94% month-to-date | [AAII, 28 Oct 2026](https://www.aaii.com/investingideas/article/500627-why-tiziana-life-sciences-ltd8217s-tlsa-stock-is-up-602) |
| 33 | **Mon 2 Nov 2026** | Pre-market (shares "initially advanced" then sold off) | Phase 2a topline | INFORM-MS. Met both primary endpoints (brain inflammation on PET; safety). 50 µg significant vs placebo; 100 µg no significant effect; disability scores (EDSS) unchanged over 3 months | **Close ≈ $0.67, −16.25% vs $0.80** (RTTNews). Another report: −15.08% at $0.67 | [RTTNews, 2 Nov 2026](https://www.rttnews.com/3707271/tiziana-eyes-next-foralumab-milestones-after-positive-progressive-ms-data-stock-down.aspx); [FierceBiotech, "Lower dose of Tiziana's MS drug reduces neuroinflammation, while higher dose struggles", Nov 2026](https://www.fiercebiotech.com/biotech/tiziana-sees-lower-dose-intranasal-ms-drug-hit-neuroinflammation-goal-while-higher-dose); [BioPharm International, 3 Nov 2026](https://www.biopharminternational.com/view/intranasal-anti-cd3-antibody-foralumab-reduces-brain-inflammation-at-low-dose-in-progressive-ms-but-higher-dose-misses); [GlobeNewswire via Finviz](https://finviz.com/news/413021/tiziana-announces-positive-topline-results-from-phase-2a-inform-ms-trial-of-intranasal-foralumab-in-non-active-secondary-progressive-multiple-sclerosis) |
| 34 | Mon 30 Nov 2026 (ESTIMATE; see Inferences) | ? | Open-label data | MSA: open-label data in three patients, no control arm | **Close $1.09, +38.0% vs Friday's $0.79** | [Biotech Distilled (Substack), late Nov 2026](https://biotechdistilled.substack.com/p/update-tiziana-life-sciences-tlsa-460) |
| 35 | Wed 2 Dec 2026 (after the latest close) | ? | Insider buying | CEO buys 120,000 shares at $0.96 | **+5.88% to $1.01** intraday | [RTTNews, 2 Dec 2026](https://www.rttnews.com/3719864/tiziana-life-sciences-tlsa-ceo-purchases-120000-shares-raises-ownership-to-5-96-mln.aspx); [Stockhouse/GlobeNewswire, 2 Dec 2026](https://stockhouse.com/news/press-releases/2026/12/02/tiziana-life-sciences-announces-purchase-of-shares-by-chief-executive-officer) |

**Additional cited context**
- **Analyst actions, dates not retrieved:** TipRanks lists a "Buy initiation at BTIG" and a "Buy Rating Reiterated on Foralumab Data Catalysts, $7 Price Target" (firm not shown). Stocktwits lists a "Wall Street Zen downgrade to Sell". Sources: [TipRanks TLSA news page, accessed 2 Dec 2026](https://www.tipranks.com/news/topic/tlsa); [Stocktwits TLSA news page, accessed 2 Dec 2026](https://stocktwits.com/symbol/TLSA/news).
- **Explanation offered for the 2 Nov 2026 fall:** one analysis attributed it to "clinical uncertainty and financing requirements", citing a **$3.9m cash balance**. This is one outlet's view, not a confirmed cause. Source: [Business News Today, "Tiziana Life Sciences' multiple sclerosis breakthrough faces commercial and regulatory hurdles", Nov 2026](https://business-news-today.com/tiziana-life-sciences-multiple-sclerosis-breakthrough-faces-commercial-and-regulatory-hurdles/).
- **AIM-only reports before October 2021 (London line, not Nasdaq):**
  - [LSE.co.uk, "Tiziana Life Sciences shares double on COVID-19 treatment news" (2020, date not shown)](https://www.lse.co.uk/news/TILS/tiziana-life-sciences-shares-double-on-covid-19-treatment-news-1djc1zlcfy2fr19.html?page=7)
  - [LSE.co.uk, "Tiziana surges as nasal therapy may be effective in new virus variants" (2021, date not shown)](https://www.lse.co.uk/news/tiziana-surges-as-nasal-therapy-may-be-effective-in-new-virus-variants-z6vxyqaux35hvy2.html)

### Inferences
- **Coverage:** about 60% of the 35 events (21 of 35) have no reported move. All financing, management-change, Nasdaq-notice and analyst events fall in that group. The news record is biased toward headline jumps.
- **Release timing:** where it is known, Tiziana's market-moving releases hit before the open (Aug 2023, Dec 2020, Nov 2026, May 2025), so day 0 is the release date itself.
- **ESTIMATE: the two 2 Nov 2026 figures.** −15.08% at $0.67 implies a reference price of $0.789 ($0.67 ÷ 0.8492), against RTTNews's $0.80 prior close. The gap is probably intraday vs close timing or a different reference price. Use −16.25% (close-to-close per RTTNews) until the CSV exists.
- **ESTIMATE: dating event #34 to Mon 30 Nov 2026.**
  - Inputs: "Friday's $0.79" to a Monday close of $1.09. GuruFocus reports +47% over one week, to about $1.01, around 2 Dec.
  - Method: 27 Nov 2026 is a Friday and 30 Nov is a Monday.
  - If the jump had been Monday 23 Nov, the price would have fallen from $1.09 to about $1.01 by 2 Dec. That contradicts GuruFocus's +47% one-week rise, so 30 Nov is the consistent date.

### Gaps
- **Computed columns:** every requested computed column, for every event, needs the price file and the script.
- **Exact dates not retrieved:**
  - Aug 2023 IND clearance (#17)
  - Aug 2020 offering (#5)
  - Jan 2026 offering (#29)
  - Second expanded-access patient (#13)
  - MoU (#27)
  - Enrolment completion (#28)
  - Last patient last visit (#31)
  - Mid-2022 CEO resignation announcement (#12)
  - Analyst actions
  - The 2020 ADS ratio change
- **Not retrieved at all:**
  - First SPMS expanded-access patient data (about 2021)
  - The StemPrinter / Accustem Sciences spin-off (about 2021)
  - A February 2020 Form 424B5 offering (EDGAR filename suggests about 14 Feb 2020; terms not seen)
  - Any litigation (none surfaced)
  - Analyst initiations or target changes with dates
- **Unattributed figures** that appeared in search summaries but could not be tied to a specific source:
  - +24% on the 2020 COVID patent filing
  - About +14.7% on the Brazil trial completion
  - +4.5% on an unidentified May 2026 update

## 4. The 15 largest single-day gains and 15 largest single-day losses since listing

### Takeaway
A true top-15 ranking needs the daily price file and cannot be produced from news. The largest single-session moves documented in the news are:
- **Gains:** +45% to +54.6% (Aug 2023 Alzheimer's IND, pre-market); +38.0% (MSA data, about 30 Nov 2026, close); about +21% (MS combination MoU, intraday); more than +20% (May 2025 expanded-access data, intraday); +16% (Dec 2020 Brazil trial completion, pre-market); +11.95% (second SPMS expanded-access patient, intraday).
- **Losses:** the only large documented loss is −16.25% (INFORM-MS topline, 2 Nov 2026, close).

### Cited Findings
**Gains documented in news, ranked by reported size.** The bases differ, so the ranking is not like-for-like.

| Rank | Reported move | Basis | Event |
|---|---|---|---|
| 1 | +54.6% to $0.95 (Proactive); +45% (TipRanks) | Pre-market | FDA IND clearance, Alzheimer's, Aug 2023 ([Proactive](https://www.proactiveinvestors.com/companies/news/1023539); [TipRanks](https://www.tipranks.com/news/tiziana-life-sciences-nasdaqtlsa-jumps-45-as-fda-greenlights-alzheimer-trial)) |
| 2 | +38.0% to $1.09 | Close | MSA three-patient data, about 30 Nov 2026 ([Biotech Distilled](https://biotechdistilled.substack.com/p/update-tiziana-life-sciences-tlsa-460)) |
| 3 | About +21% to $0.93 | Intraday | MS combination MoU, date uncertain ([Benzinga](https://www.benzinga.com/node/61852755)) |
| 4 | More than +20% | Intraday | Expanded-access PET data, about 6 May 2025 ([iTiger/Reuters BUZZ](https://www.itiger.com/news/2614084952)) |
| 5 | +16% | Pre-market | Brazil COVID-19 trial dosing complete, Dec 2020 ([TipRanks](https://www.tipranks.com/news/tiziana-completes-covid-19-clinical-trial-in-brazil-shares-pop-16)) |
| 6 | +14.9% | Probably AIM | COVID-19 study announced, 17 Sep 2020 ([AskTraders](https://www.asktraders.com/analysis/tiziana-shares-surge-14-9-on-covid-19-human-trials/)) |
| 7 | +11.95% to $0.82 | Intraday | Second SPMS expanded-access patient ([Investing.com/Benzinga](https://uk.investing.com/news/stock-market-news/tiziana-life-sciences-shares-jump-after-multiple-sclerosis-data-from-second-patient-2665173)) |
| 8 | "Over 9%" | Not stated | MS trial enrolment update ([Stocktwits](https://stocktwits.com/news-articles/markets/equity/tiziana-life-sciences-stock-rises-ms-trial-enrollment-update/cZXCJm4Re87)) |
| 9 | +6.02% | Not stated | No catalyst identified, 28 Oct 2026 ([AAII](https://www.aaii.com/investingideas/article/500627-why-tiziana-life-sciences-ltd8217s-tlsa-stock-is-up-602)) |
| 10 | +5.88% to $1.01 | Intraday, after the latest close | CEO purchase, 2 Dec 2026 ([RTTNews](https://www.rttnews.com/3719864/tiziana-life-sciences-tlsa-ceo-purchases-120000-shares-raises-ownership-to-5-96-mln.aspx)) |
| 11 | +2% | Intraday | TZLS-501 update, Sep 2025 ([Stocktwits](https://stocktwits.com/news-articles/markets/equity/tiziana-life-sciences-stock-rises-on-advancing-second-asset/chDl0MtR34z)) |

AIM-line moves are excluded: +22.82% to 183p (2021, internally inconsistent article) and "shares double" (2020).

**Losses documented in news:**
1. −16.25% to about $0.67 (close), INFORM-MS topline, 2 Nov 2026 ([RTTNews](https://www.rttnews.com/3707271/tiziana-eyes-next-foralumab-milestones-after-positive-progressive-ms-data-stock-down.aspx)).
2. Next-session giveback after the MSA jump: see the ESTIMATE in Inferences.

### Inferences
- **ESTIMATE: day+1 after the MSA jump ≈ −12.5%.** Method: implied 1 Dec close $0.954 ÷ $1.09 − 1 = −12.5%. This depends on the 30 Nov date ESTIMATE and on the implied 1 Dec close.
- **Reporting bias:** having only one sourced large down day is almost certainly a reporting bias, because outlets cover pops far more than declines. It is not evidence that TLSA had few large losses. The −80%+ decline from 2020 to 2023 (section 5) implies many large down days.
- **Likely missing big days (judgement):** a price-based top-15 would very likely include days that news coverage misses, especially from the 2020 COVID-era rally and its 2021–2022 unwind. Coverage of the Nasdaq line before October 2021 is also sparse, and UK outlets quote the AIM line instead.

### Gaps
- The actual top-15 gain and loss days, with day-0 relative volume and matched news, are not produced. The script does this automatically once the price file exists: it ranks the moves and tags any listed event within ±1 session.
- Dates for ranks 1, 3 and 8 are not confirmed to the day.

## 5. Patterns by news type, and how long gains persisted

### Takeaway
On this small, mixed-basis news sample, the biggest reported reactions came from:
- **Regulatory IND clearance:** one event, +45% to +55% pre-market.
- **Positive open-label / expanded-access data:** median about +16%, range +12% to +38%.

Financing, management, analyst and Nasdaq-notice events have no reported moves at all. The first randomised readout (INFORM-MS, 2 Nov 2026) fell −16% despite "meeting primary endpoints". Gains have generally not persisted. The August 2023 IND spike did not lift TLSA to ten consecutive closes of $1 or more over the following ~5 months. The 2020 COVID-era level ($5.20 per current share at the August 2020 offering) had fully unwound to below $1 by 2022–23.

### Cited Findings
**Reported moves, grouped by news type**
- **Clinical / expanded-access / open-label data (TLSA line):**
  - +11.95% intraday, second SPMS expanded-access patient ([Investing.com/Benzinga](https://uk.investing.com/news/stock-market-news/tiziana-life-sciences-shares-jump-after-multiple-sclerosis-data-from-second-patient-2665173)).
  - More than +20% intraday, May 2025 PET data ([iTiger/Reuters BUZZ](https://www.itiger.com/news/2614084952)).
  - +38.0% close, MSA data, late Nov 2026 ([Biotech Distilled](https://biotechdistilled.substack.com/p/update-tiziana-life-sciences-tlsa-460)).
  - −16.25% close, Phase 2a topline, 2 Nov 2026 ([RTTNews](https://www.rttnews.com/3707271/tiziana-eyes-next-foralumab-milestones-after-positive-progressive-ms-data-stock-down.aspx)).
- **Regulatory (IND / designations):**
  - +54.6% pre-market and +45% (headline), Aug 2023 Alzheimer's IND ([Proactive](https://www.proactiveinvestors.com/companies/news/1023539); [TipRanks](https://www.tipranks.com/news/tiziana-life-sciences-nasdaqtlsa-jumps-45-as-fda-greenlights-alzheimer-trial)).
  - No move retrieved for the Mar 2023 FDA feedback, Aug 2024 Fast Track or Aug 2025 MSA IND (sources in section 3).
- **Trial operations (start / completion / enrolment):**
  - +14.9% (probably AIM), Sep 2020 ([AskTraders](https://www.asktraders.com/analysis/tiziana-shares-surge-14-9-on-covid-19-human-trials/)).
  - +16% pre-market, Dec 2020 ([TipRanks](https://www.tipranks.com/news/tiziana-completes-covid-19-clinical-trial-in-brazil-shares-pop-16)).
  - "Over 9%", enrolment update ([Stocktwits](https://stocktwits.com/news-articles/markets/equity/tiziana-life-sciences-stock-rises-ms-trial-enrollment-update/cZXCJm4Re87)).
- **Pipeline / business development:**
  - +2% intraday, TZLS-501 ([Stocktwits](https://stocktwits.com/news-articles/markets/equity/tiziana-life-sciences-stock-rises-on-advancing-second-asset/chDl0MtR34z)).
  - About +21% intraday, combination MoU ([Benzinga](https://www.benzinga.com/node/61852755)).
- **Insider buying:** +5.88% intraday on the CEO purchase, 2 Dec 2026 ([RTTNews](https://www.rttnews.com/3719864/tiziana-life-sciences-tlsa-ceo-purchases-120000-shares-raises-ownership-to-5-96-mln.aspx)).
- **No reported moves retrieved:**
  - Financing: Nov 2018 IPO, Aug 2020 offering, Jan 2026 offering.
  - Management changes: 2022 resignation, 2024 CEO appointment.
  - Analyst actions.
  - Nasdaq notices from 2022 to 2025.

**Persistence evidence**
- **After the Aug 2023 IND spike:** the bid-price deficiency that began in July 2023 needed a 180-day extension to 15 Jul 2024, so compliance was not regained in the first 180 days ([SEC 20-F FY2024](https://www.sec.gov/Archives/edgar/data/1723069/000121390025040218/ea0239559-20f_tiziana.htm), via search summary). The spike was to about $0.95 pre-market ([Proactive](https://www.proactiveinvestors.com/companies/news/1023539)).
- **Bid-price cycles:** compliance was regained in Apr 2023 and again in Mar 2025, after closes of $1.00 or more for 10 sessions to 12 Mar 2025. A new deficiency was notified on 29 Jan 2025 (SEC filings in section 3).
- **Price path from Jan 2026:** $1.25 offering in Jan 2026 ([BioSpace](https://www.biospace.com/press-releases/tiziana-life-sciences-announces-registered-direct-offering-of-up-to-approximately-17-6-million)), then $0.80 on 30 Oct 2026, $0.67 on 2 Nov 2026 ([RTTNews](https://www.rttnews.com/3707271/tiziana-eyes-next-foralumab-milestones-after-positive-progressive-ms-data-stock-down.aspx)), $0.79 on 27 Nov and $1.09 on about 30 Nov ([Biotech Distilled](https://biotechdistilled.substack.com/p/update-tiziana-life-sciences-tlsa-460)), and $1.01 intraday on 2 Dec ([RTTNews](https://www.rttnews.com/3719864/tiziana-life-sciences-tlsa-ceo-purchases-120000-shares-raises-ownership-to-5-96-mln.aspx)).

### Inferences
- **ESTIMATE: medians of news-reported moves by type.** Bases are mixed (pre-market, intraday, close), so these are rough orders of magnitude, not event-study statistics.
  - **Clinical / expanded-access / open-label data:**
    - Inputs: −16.25, +11.95, +20, +38.0.
    - Median ≈ +16.0%. Range −16.25% to +38.0%. n = 4.
    - Excluding the only randomised readout, the three positive open-label reports range from +12% to +38%.
  - **Regulatory (IND):** n = 1 event, +45% to +54.6%.
  - **Trial operations:**
    - Inputs: +9, +14.9, +16. Median ≈ +14.9%, range +9% to +16%, n = 3.
    - Mixed markets: one figure is probably AIM.
  - **Pipeline / business development:** inputs +2 and +21. Median ≈ +11.5%, n = 2.
  - **Financing, management change, analyst action, Nasdaq notice:** n = 0 reported. No median is possible.
- **Persistence (judgement): pops have tended to fade.**
  - The Aug 2023 jump took the stock from an implied ~$0.61–0.66 to ~$0.95 pre-market (ESTIMATE), yet it did not hold $1 for 10 sessions in the next ~5 months.
  - The 2020 COVID-era level ($5.20 per current share at the Aug 2020 offering) had fallen below $1 by 2022–23. That is at least about −80%, and about −87% to the 2 Nov 2026 close (ESTIMATE, section 2).
  - The May 2025 gain came while the stock was around or above $1 after the March 2025 compliance. By late Oct 2026 the price was $0.80, below the $1.25 Jan 2026 offering price, though a 20-day follow-through cannot be measured.
- **ESTIMATE: November 2026 sequence.**
  - After the −16.25% INFORM-MS day ($0.67), the stock recovered to $0.79 by 27 Nov: +17.9%, which is $0.79 ÷ $0.67 − 1.
  - It then jumped +38.0% on the MSA data, and gave back about 12.5% the next session ($0.954 ÷ $1.09 − 1).
  - The two-day net from 27 Nov to 1 Dec ≈ +20.8% ($0.954 ÷ $0.79 − 1).
  - GuruFocus's +47% one-week figure implies about $0.687 a week before 2 Dec ($1.01 ÷ 1.47). That is consistent with the stock sitting near the post-readout low until the last week of November.
- **Reaction to readouts (judgement):** the market has rewarded small, open-label or expanded-access readouts and regulatory clearances with large one-day pops. It sold the first randomised, placebo-controlled readout despite "met primary endpoints", plausibly because of the dose-response problem (100 µg missed) and the financing overhang ($3.9m cash per Business News Today). Expect sell-the-news risk on future randomised data and offering-related pressure after pops.

### Gaps
- No 20-day follow-through, XBI-adjusted or volume-confirmed pattern statistics could be computed.
- All medians above are ESTIMATES from mixed-basis news figures, with n of 4 or fewer per type.
- With the price file, the script outputs, per news type: median, min and max of day-0, 5-day and 20-day moves, and the share of events with positive 20-day follow-through.
- **To complete this section:**
  - Allow `query1.finance.yahoo.com` or `stooq.com`.
  - Run `python3 -I /tmp/claude-0/-home-user-bilaalraja-site/5d0f57f8-fa5b-53c9-87b4-536e6af2a562/scratchpad/tlsa_event_study.py --outdir "/root/Desktop/tiziana-research/research_notes/Tiziana Life Sciences TLSA deep dive"`.
  - Fill in exact dates for the month-only events. The script flags its own day-0 guesses for those events as "CANDIDATE".
