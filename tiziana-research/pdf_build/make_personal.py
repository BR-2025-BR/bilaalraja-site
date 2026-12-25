"""Make Bilaal Raja's personal version of the TLSA note from the house version.

usage: python3 make_personal.py <report.md> <sellside.json> <out_report.md> <out_config.json>

Changes: first person singular throughout (quoted filing text and URLs untouched), byline,
disclosures, a corrected Form 4 sentence, and a new "Where I differ from the Street" section.
Every edit is asserted to apply exactly once, so a change to the source fails loudly.
"""
import json
import re
import sys
from pathlib import Path

AUTHOR = "Bilaal Raja"

# Text that must never change: quotes from filings, plus every URL.
PROTECT = [
    "curtail or discontinue one or more of our clinical programs or cease operations entirely",
]
URL = re.compile(r"\]\([^)]+\)|href=\"[^\"]+\"|https?://[^\s)\"<]+")
FIRST = {"We": "I", "we": "I", "Our": "My", "our": "my", "us": "me"}
FIRST_RE = re.compile(r"\b(We|we|Our|our|us)\b")


def first_person(text):
    keep = {}

    def stash(m):
        k = f"\x00{len(keep)}\x00"
        keep[k] = m.group(0)
        return k

    for q in PROTECT:
        text = text.replace(q, text_key(keep, q))
    text = URL.sub(stash, text)
    text = FIRST_RE.sub(lambda m: FIRST[m.group(1)], text)
    for k, v in keep.items():
        text = text.replace(k, v)
    return text


def text_key(keep, q):
    k = f"\x00{len(keep)}\x00"
    keep[k] = q
    return k


def once(text, old, new):
    n = text.count(old)
    if n != 1:
        raise SystemExit(f"expected exactly one match, found {n}: {old[:80]}")
    return text.replace(old, new)


# ---------------------------------------------------------------- links used below
H1 = "https://www.sec.gov/Archives/edgar/data/1723069/000121390026110270/ea030885001ex99-1.htm"
SELBORNE = "https://selborneresearch.com/guides/healthcare/clinical-trial-success-by-therapeutic-area/"
INV_BTIG = ("https://www.investing.com/news/analyst-ratings/"
            "tiziana-life-sciences-stock-price-target-raised-by-btig-on-msa-trial-data-93CH-5056550")
PRO_LUCID = ("https://www.proactiveinvestors.com/companies/news/1102852/"
             "tiziana-life-sciences-price-target-raised-by-lucid-following-clinical-progress-1102852.html")
REG_FD = "https://www.ecfr.gov/current/title-17/chapter-II/part-243/section-243.101"
FINRA = "https://www.finra.org/rules-guidance/rulebooks/finra-rules/2241"
EDGAR = "https://data.sec.gov/submissions/CIK0001723069.json"
BTIG_IR = "https://ir.tizianalifesciences.com/static-files/689e58d3-4b2c-4ece-8732-dfa54e578f91"
X_LUCID = "https://x.com/TizianaLS/status/1947645537949274591"
PRO_DISC = ("https://www.proactiveinvestors.com/companies/news/1014269/"
            "tiziana-life-sciences-expansion-into-new-clinical-indications-1014269.html")
TE_424 = "https://www.sec.gov/Archives/edgar/data/1723069/000121390025121308/ea0269465-424b5_tizianalife.htm"
BR_424 = "https://www.sec.gov/Archives/edgar/data/1723069/000121390023073332/ea184609-424b5_tizianalife.htm"
SIXK_DEC2 = "https://www.sec.gov/Archives/edgar/data/1723069/000121390026125731/ea031411701ex99-1.htm"
F4A = "https://www.sec.gov/Archives/edgar/data/1723069/000121390026126465/"
YAHOO = "https://query1.finance.yahoo.com/v8/finance/chart/TLSA?range=2y&interval=1d"

OLD_CONFLICTS = (
    "Conflicts deserve attention. We found no banking role for BTIG or Lucid, although we did not review their "
    "disclosure pages. Earlier brokers did have banking ties: ThinkEquity initiated coverage about 22 months after "
    "acting as agent on the 2020 placement and later ran the failed December 2025 offering, and B. Riley's paid ATM "
    "role followed its coverage. Proactive, which writes up most of these broker actions, does so under a paid "
    f"relationship with Tiziana ([Proactive disclosure, c. 2023]({PRO_DISC}))."
)

STREET = f"""### Where I differ from the Street

My $0.80 and the Street's $9.00 mean (ESTIMATE) rest on the same public facts; the gap comes from three assumptions. The first is probability of success: both brokers now use 50%, against published likelihoods of approval from Phase II of 12.3% for neurology and 19.3% for autoimmune programmes ([Selborne Research, undated]({SELBORNE})). The second is funding. Lucid's earlier $9 target needs about $2B of peak na-SPMS sales, a 35% likelihood of approval, a 10% discount rate, full ownership of the economics and no dilution (ESTIMATE), while Tiziana held $3.18M of cash at 30 June and carries a going-concern warning ([H1 2026 interim, 16 Oct 2026]({H1})). The third is horizon: the targets value a long-dated option on foralumab, whereas the share price is being set by a raise and a 16-patient readout due within about four months.

I see no sign that either broker knows something the market does not. Both late-November raises cite public releases. BTIG's cites the three-patient MSA results and notes that the analysis has no concurrent placebo arm ([Investing.com, 30 Nov 2026]({INV_BTIG})); Lucid's cites the controlled INFORM-MS imaging data ([Proactive, c. 1–2 Dec 2026]({PRO_LUCID})). As a foreign private issuer, Tiziana falls outside Regulation FD ([17 CFR 243.101(b)]({REG_FD})), but insider-trading law still applies, and a broker holding material non-public information would normally stop publishing rather than raise its target. What the brokers do have is access to management and investigators, which can sharpen a view on timelines and FDA discussions but does not change the data.

| Broker action | Date | TLSA close that day | Day-0 move | Change to the $1.00 close on 2 Dec 2026 |
|---|---|---|---|---|
| Lucid initiates at Buy, $8 | 22 Jul 2025 | $1.62 | 0.0%; +9.9% the next session, with no filing | −38.3% |
| Lucid raises its target to $9 | 19 May 2026 | $1.38 | +2.2%, on the day of a company data release | −27.5% |
| BTIG initiates at Buy, $7 | 3 Sep 2026 | $0.97 | +4.3%, after opening 12.9% higher | +3.1% |
| BTIG reaffirms $7 | 22 Sep 2026 | $0.89 | −1.1% | +12.4% |
| BTIG raises its target to $8 | 30 Nov 2026 | $1.09 | +38.0%, on the day of the MSA data release | −8.3% |
| Lucid raises its target to $10 | c. 30 Nov – 2 Dec 2026 (ESTIMATE) | n/a | Not separable from the MSA move | n/a |

*Source: [Yahoo Finance daily closes, retrieved 2–3 Dec 2026]({YAHOO}), computed close to close; action dates as cited in the coverage table above. Tiziana posted the Lucid initiation at 09:10 New York time on 22 Jul 2025, before the open ([Tiziana on X, 22 Jul 2025]({X_LUCID})).*

The record supports reading the targets as long-dated values rather than 12-month forecasts. Broker calls have moved the stock only briefly. BTIG's initiation opened 12.9% higher but closed up 4.3%, and the stock is only 3.1% above that close today. Lucid's initiation left the stock flat on the day; it rose 9.9% the next session with no filing and peaked at $2.50 on 31 Jul 2025, but now sits 38.3% below the initiation-day close. No broker target set on TLSA since 2020 has been reached on a closing basis: the highest close after H.C. Wainwright's US$25-per-ADS target of mid-2020, about $10 per current share, was $6.99 on 31 Jul 2020, and the highest since Lucid's initiation was $2.50 (Yahoo, computed).

Incentives deserve attention too. Earlier covering brokers also earned fees from Tiziana: ThinkEquity initiated coverage about 22 months after acting as agent on the 2020 placement, and later ran the December 2025 offering that was withdrawn ([424B5, 12 Dec 2025]({TE_424})); B. Riley became Tiziana's paid ATM agent after covering the stock ([424B5, Sep 2023]({BR_424})). I found no paid role for BTIG or Lucid in any of Tiziana's 113 SEC filings from 1 Jan 2025 to 3 Dec 2026 ([EDGAR filing index for Tiziana]({EDGAR})), but I have not read either broker's own disclosures, which under FINRA Rule 2241 must state any investment-banking compensation from the company in the past 12 months or expected in the next three ([FINRA Rule 2241]({FINRA})). The company also uses the targets in its marketing: it hosts BTIG's report on its investor site ([BTIG initiation, Sep 2026]({BTIG_IR})) and announced Lucid's initiation on X ([Tiziana on X, 22 Jul 2025]({X_LUCID})), and Proactive, which writes up most of these broker actions, does so under a paid relationship with Tiziana ([Proactive disclosure, c. 2023]({PRO_DISC})). And Tiziana has a dated reason to want a higher price: 7.04M warrants struck at $1.50 expire on 16 Jan 2027 and would raise about $10.6M if exercised (ESTIMATE; [H1 2026 interim, note 12]({H1})).

Insiders know more than either broker, and they are buying, but at about $1. The CEO has bought 1,108,423 shares in the open market in 2026 for about $1.10M (ESTIMATE, from his Form 4s), most recently 120,000 at $0.96 on 30 Nov 2026 ([6-K, 2 Dec 2026]({SIXK_DEC2})). That signals a value above $1, not one near $9.

Two facts would tell me how much weight the targets deserve: the conflicts section of BTIG's report, and which bank runs the next raise. If either covering broker is the agent, I would treat its target as partly marketing. The terms of that raise and the Q1 2027 Alzheimer's readout will then test the valuation gap directly. An insider-led raise at a small discount, or a clean drug-versus-placebo PET result, would move me toward my $2.00 bull case; a deep discount with warrants attached, or a mixed or negative readout, would confirm my view."""

OLD_F4 = (", although the Form 4 codes that trade as a derivative conversion while the release describes a market "
          "purchase.")
NEW_F4 = (". The original Form 4 coded the trade M, an option exercise or conversion, and an amendment filed on "
          "3 Dec 2026 recoded it A, a grant or award, while calling it an open-market purchase, which takes code P "
          f"([Form 4/A, filed 3 Dec 2026]({F4A})).")

DISCLAIMER = (
    f"<b>Disclosures.</b> Independent research by {AUTHOR}, compiled on 3 December 2026 from public SEC filings, "
    "company releases, ClinicalTrials.gov records and Yahoo Finance prices. This note is not produced by, or "
    "affiliated with, any bank or broker; the rating and price target are my own view, not a broker rating. "
    "This is not investment advice. Every forward-looking figure is an estimate and is labelled ESTIMATE; computed "
    "price moves are close-to-close on Yahoo daily closes. Check figures against the cited primary sources before "
    "relying on them."
)


def main(md_in, cfg_in, md_out, cfg_out):
    md = Path(md_in).read_text(encoding="utf-8")
    # targeted edits first, on the original wording
    md = once(md, OLD_CONFLICTS, STREET)
    md = once(md, OLD_F4, NEW_F4)
    md = once(md, "not a British Virgin Islands company as some of our working sources stated",
              "not a British Virgin Islands company, as some secondary sources state")
    md = first_person(md)
    left = [m.group(0) for m in FIRST_RE.finditer(md)]
    assert left == ["our"], f"unexpected first-person plural left in the report: {left}"  # the 20-F quote only
    Path(md_out).write_text(md, encoding="utf-8")

    cfg = json.loads(Path(cfg_in).read_text(encoding="utf-8"))

    def walk(v):
        if isinstance(v, str):
            return first_person(v)
        if isinstance(v, list):
            return [walk(x) for x in v]
        if isinstance(v, dict):
            return {k: walk(x) for k, x in v.items()}
        return v

    cfg = walk(cfg)
    cfg["doc_title"] = f"Tiziana Life Sciences (TLSA): Sell, PT $0.80. Equity research note by {AUTHOR}, 3 December 2026"
    cfg["mast_right"] = f"<b>{AUTHOR}</b> · 3 December 2026 · Data as of 2 December 2026"
    cfg["rating_label"] = "Rating"
    cfg["extra_css"] = ".mast .r b { color: #0e3d7e; font-weight: 700; letter-spacing: 0.01em; }"
    cfg["disclaimer"] = DISCLAIMER
    cfg["table_exhibits"].append({
        "match": "Broker action|Date",
        "title": "Street calls on TLSA and what followed: brief moves, and no target reached",
        "source": "",
    })
    cfg.setdefault("col_widths", {})["Broker action|Date"] = [25, 15, 12, 27, 21]
    left = [m.group(0) for m in FIRST_RE.finditer(json.dumps(cfg, ensure_ascii=False))]
    assert not left, f"unexpected first-person plural left in the config: {left}"
    Path(cfg_out).write_text(json.dumps(cfg, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", md_out, "and", cfg_out)


if __name__ == "__main__":
    main(*sys.argv[1:])
