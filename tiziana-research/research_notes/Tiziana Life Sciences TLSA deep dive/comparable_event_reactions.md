# Comparable-event base rates and share-price reactions for TLSA-type catalysts

*Compiled 2026-12-02 for the Tiziana Life Sciences (NASDAQ: TLSA) deep dive. Covers base rates and NON-TLSA comparable events only; TLSA's own price history is covered by another researcher.*

**How to read these notes (access limits — important).**
1. **No self-computed price moves.** Yahoo Finance (yfinance 1.8.0 → query1.finance.yahoo.com) and Stooq CSV downloads were refused by this session's network proxy (HTTP 403 / empty response) on 2026-12-02. Every % move below is therefore *as reported by the cited outlet*. Arithmetic I did on reported figures (implied prior close, implied market cap, medians) is labelled **ESTIMATE** with method shown. To compute close-to-close moves later, `query1.finance.yahoo.com` (or stooq.com) must be allowed in the session's network settings.
2. **Extract-level sourcing.** Full-text fetches of ncbi.nlm.nih.gov and cphi-online.com failed (hosts not on the network allowlist), so academic/report numbers come from search-engine extracts of the cited pages, not from my reading the PDFs. Spot-check headline numbers against the primary documents before publication.
3. **Search budget exhausted.** The shared per-turn web-search budget (200 calls across all agents) ran out after 19 of my searches, before I could retrieve ALS, Alzheimer's, MSA and financing-event comparables. Those are listed in the Gaps of Q3/Q4 with what to verify. Anything tagged **UNVERIFIED recollection** is from model memory, is NOT used as a cited input, and must not be quoted as fact without checking.

---

## 1. Probability base rates: phase transitions (overall, neurology, autoimmune), small biomarker Phase 2a readouts, and replication of open-label / expanded-access signals

### Takeaway
Phase II is the main attrition point: only ~28–29% of programs advance to Phase III industry-wide (BIO/Informa/QLS 2011–2020; Citeline 2014–2023). Neurology is slightly worse (26.8%) and autoimmune slightly better (31.4%). Likelihood of approval (LOA) from Phase II is about 12% for neurology and 19% for autoimmune. Alzheimer's (0.4% success, 2002–2012) and ALS (three approvals from more than 60 compounds) have been far worse. Even positive *randomized* Phase IIs are followed by a successful Phase III only about half the time. Both progressive-MS early or open-label signals I could verify (ATA188, MIS416) failed in randomized trials.

### Cited Findings
**Industry-wide phase transitions**
- BIO/Informa/QLS 2011–2020 covered 9,704 programs at 1,779 companies. LOA from Phase I was 7.9%, and Phase II was the biggest hurdle, with 28.9% advancing — [BIO/Informa Pharma Intelligence/QLS, "Clinical Development Success Rates and Contributing Factors 2011–2020" (Feb 2021)](https://go.bio.org/rs/490-EHZ-999/images/ClinicalDevelopmentSuccessRates2011_2020.pdf); [BIO report page (2021)](https://www.bio.org/clinical-development-success-rates-and-contributing-factors-2011-2020).
- In the same report, the Phase II→III row reads 4,933 transitions, 28.9% POS and 15.0% in the cumulative-LOA column (i.e., LOA from Phase II) — [BIO PDF (Feb 2021)](https://go.bio.org/rs/490-EHZ-999/images/ClinicalDevelopmentSuccessRates2011_2020.pdf).
- Conflict: one extract gives a 30.7% Phase II rate for a "related BIO/Biomedtracker report (2011–2020)". The source page was not pinned (possibly the [Vanderbilt-hosted Biomedtracker PDF (posted May 2025)](https://cdn.vanderbilt.edu/t2-main/medschool-prd/wp-content/uploads/sites/106/2025/05/BiomedtrackerPDF.pdf)). The BIO headline figure is 28.9%.
- Citeline/Biomedtracker, 2014–2023 data: LOA for a new Phase I asset is 6.7% and falling. Phase II success is 28%, Phase I 47% and Phase III 55%, and 92% of programs filed for approval eventually reach market. By disease area, LOA ranges from 19.1% (hematology) to 4.5% (respiratory) — [Citeline white paper, "Why Are Clinical Development Success Rates Falling?" (Apr 2024)](https://www.citeline.com/-/media/8f1a3eb60cde4827bb513ea6f78316e2); [Norstella summary (2024)](https://www.norstella.com/why-clinical-development-success-rates-falling/); [Citeline In Vivo (2024)](https://invivo.citeline.com/IV154612/Why-Are-Clinical-Development-Success-Rates-Falling). This is the most recent program-level LOA dataset found. No 2025/2026 Biomedtracker LOA update was found.
- Latest trial-level metric (a different definition from phase-transition POS): Trialtrove recorded 4,364 industry-sponsored Phase I–III/IV studies that completed or attained primary endpoints in 2025, down 11% y/y. Citeline's infographic gives an all-therapy-area "success rate" of 36% in 2025 vs 33% in 2024 — [Citeline, "2026 Completed Clinical Trials Report" (2026)](https://images.info.citeline.com/Web/Citeline/%7Bec575d64-69b0-4e10-bd49-3c2e6036d13b%7D_2026-completed-clinical-trials-report.pdf); [Citeline infographic (2026)](https://images.info.citeline.com/Web/Citeline/%7Be7d708a1-351c-47fe-92e1-4dd51fc4939f%7D_infographic_clinical_completed_clinical_trials.pdf).
- Wong, Siah & Lo (Biostatistics 20(2):273–286, 2019), using trial-level data for 2000–2015, give a Phase 2→3 POS of 58.3% across all indications. Because the methodology counts trial-level transitions, it runs higher than BIO's program-level rates, and the phases are estimated separately, so they should not be multiplied. Overall POS is 3.4% for oncology and ~15% for autoimmune and genitourinary — [Botminds summary (n.d.)](https://www.botminds.ai/solutions/bd-search-and-evaluation/clinical-trial-success-rates-by-phase); [Botminds summary (n.d.)](https://www.botminds.ai/solutions/drug-target-assessment/why-do-most-drugs-fail-clinical-trials). The authors' corrigendum flags errors in Table 1 (Phase 2→3 and Phase 3→approval) and Table 2 (Phase 2→3 columns) — [Biostatistics corrigendum, PMC6409416 (2019)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6409416/). I could not verify whether 58.3% is the corrected value.

**Neurology and autoimmune**
- Neurology has a 5.9% LOA from Phase I and takes about 11 years from Phase 1 to approval. Its Phase 2→3 transition rate is 26.8% — [C. Esham (BIO), testimony to House Energy & Commerce Health Subcommittee (29 Jul 2021)](https://docs.house.gov/meetings/IF/IF14/20210729/113983/HHRG-117-IF14-Wstate-EshamC-20210729.pdf); [same testimony, committee copy (29 Jul 2021)](https://democrats-energycommerce.house.gov/sites/evo-subsites/democrats-energycommerce.house.gov/files/documents/Witness%20Testimony_Esham_HE_2021.07.29.pdf).
- Neurology's Phase II rate (26.8%) ranks 11th of 16 disease categories. The report says neurology's Phase II rate is close to the industry average and that more of its risk falls in Phase III — [BIO PDF (Feb 2021)](https://go.bio.org/rs/490-EHZ-999/images/ClinicalDevelopmentSuccessRates2011_2020.pdf).
- Secondary tables reproducing the BIO report give:
  - Neurology: LOA 12.3% from Phase II and 46.0% from Phase III.
  - Autoimmune: LOA 10.7% from Phase I, 19.3% from Phase II and 61.4% from Phase III, with Phase II→III at 31.4% (n = 1,305).

  Sources: [Selborne Research (n.d.)](https://selborneresearch.com/guides/healthcare/clinical-trial-success-by-therapeutic-area/); [IB Interview Questions (n.d.)](https://ibinterviewquestions.com/guides/healthcare-investment-banking/probability-of-success-by-phase). Not cross-checked against the primary PDF.

**Alzheimer's disease and ALS**
- Alzheimer's 2002–2012: 413 trials and 244 compounds yielded one approval, a 0.4% success rate (99.6% failure) — [Cummings, Morstorf & Zhong, *Alzheimer's Research & Therapy* 6:37 (2014)](https://link.springer.com/article/10.1186/alzrt269); [BioMed Central press release (3 Jul 2014)](https://biomedcentral.com/about/press-centre/science-press-releases/3-jul-2014); [Fox News (2014)](https://www.foxnews.com/health/99-6-percent-of-alzheimers-disease-drug-trials-fail-experts-find.print).
  - A later Cummings review says the success rate "continues at the same low level" — [PMC5866992 (2017/2018)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5866992).
  - A 2026 paper (Guth) still cites 0.4% while noting that lecanemab and donanemab were approved on amyloid clearance — [ejournals.uni-muenster.de (2026)](https://ejournals.uni-muenster.de/fnp/article/download/9650/10113/27194).
  - *Flag: the 2002–2012 rate predates the anti-amyloid approvals and is partly superseded.*
- ALS:
  - The "20 Years of Failure" review tabulates compounds tested in ALS and marks most as failures (e.g., ceftriaxone, memantine, tirasemtiv) — [*Frontiers in Aging Neuroscience*, PMC5360725 (2017)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5360725).
  - More than 60 compounds have been tested in ALS trials and three approved (riluzole, edaravone, AMX0035). This comes from a review surfaced in search; the exact paper was not pinned, but [PMC9768794 (2022)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9768794) is the likeliest.
  - "Scores of clinical trials" had yielded only riluzole (1995) and edaravone (2017) — [Wobst et al., *Medicinal Research Reviews* (2020)](https://www.med.upenn.edu/shorterlab/Papers/MedResRev-2020-Wobst.pdf).
  - A *Brain Communications* systematic review counted 73 completed phase II/III ALS trials — [UCL Discovery (2021)](https://discovery.ucl.ac.uk/id/eprint/10141618/1/Clinical%20trials%20in%20amyotrophic%20lateral%20sclerosis%20a%20systematic%20review%20and%20perspective.pdf).

**Replication of positive and early signals**
- Oncology targeted agents: of 351 phase II studies, 47.6% of the subsequent phase III trials were positive. After a positive phase II, 50.8% of phase IIIs succeeded, vs 22.5% after a negative phase II (P = .003) — [Creighton University record, "Analysis of Phase II Studies on Targeted Agents and Subsequent Phase III Trials…" (journal year not in extract)](https://researchworks.creighton.edu/esploro/outputs/journalArticle/Analysis-of-Phase-II-Studies-on/991005969146102656); see also [PMC3967501](https://pmc.ncbi.nlm.nih.gov/articles/PMC3967501).
- FDA reviewed 22 cases where phase 3 did not confirm phase 2 findings: effectiveness in 14, safety in 1, and both in 7. It notes this happened even when phase 2 was relatively large and measured clinical outcomes — [FDA, "22 Case Studies Where Phase 2 and Phase 3 Trials Had Divergent Results" (date not in extract; believed Jan 2017)](https://www.fda.gov/aboutfda/reportsmanualsforms/reports/ucm535541.htm).
- Progressive MS, ATA188 (Atara): about 33% of patients improved in the Phase 1 study. In the randomized Phase 2 EMBOLD trial, 6% improved on ATA188 vs 16% on placebo (12-month confirmed EDSS disability improvement), so the primary endpoint was missed and placebo beat drug — [BioSpace (2023)](https://www.biospace.com/atara-biotherapeutics-stock-plunges-following-phase-ii-ms-trial-failure); [BioPharma Dive (2023)](https://www.biopharmadive.com/news/atara-multiple-sclerosis-ms-ata188-negative-study/699298).
- Progressive MS, MIS416 (Innate Immunotherapeutics): the company reported "positive interim data" from a Phase 1/2 in chronic progressive MS — [News-Medical (18 Jun 2012)](https://www.news-medical.net/news/20120618/Positive-interim-data-from-Innate-MIS416-Phase-12-clinical-trial-for-chronic-progressive-MS.aspx).
  - The Phase 2b in SPMS (93 patients, 52 weeks) then missed its primary endpoint and its secondary endpoints, including EDSS and MSIS-29 — [BioCentury (2017)](https://www.biocentury.com/article/287852); [LabOnline (2017)](https://www.labonline.com.au/content/life-scientist/news/innate-reveals-distressing-ms-trial-results-1265392076).
  - Innate also ran a compassionate-use program, which it said it would review after the failure — [LabOnline (2017)](https://www.labonline.com.au/content/life-scientist/news/innate-reveals-distressing-ms-trial-results-1265392076).
- Anti-CD3 class history: MacroGenics suspended teplizumab in 2010 after a trial with Eli Lilly failed to slow diabetes progression. A 76-patient prevention trial in high-risk people (NEJM, June 2019) then showed about a two-year delay in diagnosis — [CNBC (10 Jun 2019)](https://www.cnbc.com/2019/06/10/provention-bio-shares-more-than-triple-on-diabetes-prevention-study.html). FDA approved Tzield in November 2022 to delay stage 3 T1D in patients aged 8 and over with stage 2 T1D — [STAT (13 Mar 2023)](https://www.statnews.com/2023/03/13/french-pharma-sanofi-buys-maker-of-diabetes-treatment-for-2-9-billion/); [Sanofi press release (13 Mar 2023)](https://www.sanofi.com/en/media-room/press-releases/2023/2023-03-13-06-00-00-2625367).
- Randomized progressive-MS Phase 2 readouts verified:
  - **SPRINT-MS (ibudilast) met its primary endpoint**, with a 48% reduction in whole-brain atrophy progression — [MediciNova press release (26 Oct 2017)](https://investors.medicinova.com/news-releases/news-release-details/medicinova-announces-positive-top-line-results-sprint-ms-phase); [NeuroNEXT (2017)](https://neuronext.org/nn102-sprint-ms-top-line-results-achieve-primary-endpoints/).
  - **CALLIPER (vidofludimus calcium) missed its primary brain-volume endpoint** (about a 5% effect, not significant). It did show a 20% lower risk of 24-week confirmed disability worsening (CDW) across 467 patients: about 30% in PPMS and 15% in naSPMS — [BioSpace (2025)](https://www.biospace.com/drug-development/immunic-talks-up-disability-gains-as-phase-ii-ms-therapy-fails-on-primary-endpoint); [The Pharma Letter (2025)](https://www.thepharmaletter.com/pharmaceutical/ms-drug-shows-promise-in-progressive-cases-despite-missed-trial-goal); [Immunic press release via Seeking Alpha (2025)](https://seekingalpha.com/pr/20084475-immunic-announces-vidofludimus-calcium-reduced-risk-of-disability-worsening-by-30-percent-in).
  - **EMBOLD and MIS416 failed** (above).
- The Phase II→III rate (~28.9%) is also used in investor-facing explainers — [RTTNews (n.d.)](https://www.rttnews.com/3703683/phase-2-vs-phase-3-clinical-trials-why-the-difference-matters-enormously-for-investors.aspx). Bayesian end-of-Phase-2 PoS methods combine a sponsor's own Phase 2 data with industry base rates and expert opinion — [arXiv 2102.02752 (2021)](https://arxiv.org/abs/2102.02752v2).

### Inferences
- **ESTIMATE — internal-consistency check of the secondary BIO tables.**
  - Neurology implied Phase III→approval = 12.3% / 26.8% = 45.9% (stated: 46.0%).
  - Autoimmune = 19.3% / 31.4% = 61.5% (stated: 61.4%).
  - Implied neurology Phase I→II = 5.9% / 12.3% = 48.0%.
  - The secondary figures are internally consistent, which raises confidence in them.
- **ESTIMATE — Phase II→III anchor for foralumab-type programs (anti-CD3 immunomodulator in neurological indications): 27–31%.** Inputs: neurology 26.8%, autoimmune 31.4%, all indications 28–29% (BIO 2011–2020; Citeline 2014–2023).
- **ESTIMATE — outcome split for a small Phase 2a with a PET/biomarker primary endpoint:**
  - Clean positive (statistically significant primary plus supportive data): 25–35%.
  - Mixed/ambiguous (primary missed but trends, subgroup or secondary wins, or "positive" framing of a non-significant result): 30–40%.
  - Clearly negative: 30–40%.
  - Inputs:
    - BIO neurology Phase II→III 26.8% (program-level, so a stricter bar than "primary met").
    - Citeline trial-level success of 36% in 2025.
    - Wong et al. trial-level Phase 2→3 of 58.3%, used as a ceiling.
    - The four verified randomized Phase 2/2b progressive-MS readouts: 1 clean positive (SPRINT-MS), 1 mixed (CALLIPER), 2 negative (EMBOLD, MIS416), i.e. 25% / 25% / 50% (n = 4, illustrative only).
  - Judgement: biomarker endpoints are easier to move than clinical ones, but small n reduces power. I treat the two effects as roughly offsetting.
- **ESTIMATE — chance that an open-label, expanded-access or case-series signal replicates in an adequately powered randomized trial: 10–25%.** Inputs: even randomized positive phase IIs succeed in phase III only about 51% of the time (oncology). Open-label and expanded-access data are weaker evidence (no control arm, selection, placebo-like responses; EMBOLD's placebo arm improved 16%). Both verified progressive-MS early signals (ATA188, MIS416) failed. Teplizumab is a partial counter-example, but only after a *randomized* prevention trial in a different population.
- **ESTIMATE — LOA from TLSA-type current stages: nrSPMS Phase 2a 3–8%; Alzheimer's Phase 2a 1–3%; ALS/MSA expanded access only 1–3%.**
  - Method: start from neurology LOA from Phase II (12.3%) and autoimmune (19.3%).
  - Apply a ×0.4–0.7 haircut because a small Phase 2a must still pass a Phase 2b/3. BIO's "Phase II" also includes later Phase 2b programs. A novel intranasal route and the execution and financing risk of a single-asset micro-cap justify further discounting.
  - Alzheimer's is further anchored by its 0.4% historical success. ALS is anchored by roughly 5% compound-level approvals (3 of more than 60; ESTIMATE = 3/60); for expanded-access-only status, discount further.

### Gaps
- Not accessible this session:
  - The BIO PDF's sub-indication tables (MS, ALS, Alzheimer's).
  - BIO's biomarker vs no-biomarker LOA comparison.
  - Citeline's neurology and autoimmune bars for 2014–2023.
  - Any 2025–2026 Citeline/Norstella LOA update (none found).
- No published base rate was found for how often small Phase 2a trials with PET (e.g., TSPO microglial-activation) primary endpoints read out positive. The estimate above is judgement plus proxies.
- I could not open the Chan et al. oncology paper to confirm journal and year, or Wong et al. to confirm corrected CNS and autoimmune Phase 2→3 values.
- Possibly superseded facts, NOT verified this session (UNVERIFIED recollection):
  - AMX0035 (Relyvrio) was withdrawn from the US market in 2024.
  - Tofersen was approved for SOD1-ALS in 2023.
  - Siponimod was approved for active SPMS in 2019.
  - Tolebrutinib (Sanofi) reported a positive Phase 3 in nrSPMS (HERCULES) in 2024; its FDA outcome needs checking.

  These change the "approved therapies" landscape for MS and ALS.

---

## 2. Academic event studies of stock reactions to trial results and regulatory news (by phase, outcome, company size)

### Takeaway
Averaged across all listed biopharma firms, abnormal returns to product news are modest: up to −13% for negative trial/delay/discontinuation news and up to +6% for positive trial or fast-track news (Cho, Singh & Lo 2024). For large caps a negative readout moves the stock only about −2% (Hwang 2013). Biotech and early-stage sponsors move up to ~4× more than pharma within the same news category (Cho 2024; Singh et al. 2022), and there is measurable drift *before* announcements (Rothenstein 2011; Cho 2024). The single-asset micro/small caps in Q3 moved roughly an order of magnitude more than these averages.

### Cited Findings
- **Cho, Singh & Lo (PLOS ONE, 2024)**
  - Sample: 503,107 news releases from 1,012 biopharma companies.
  - These news types significantly move prices: acquisitions, product development, investment, regulation, earnings guidance and analyst ratings.
  - Negative clinical results, or a product delay or discontinuation, produce abnormal returns of up to −13%.
  - Positive product news, including positive trial results and **fast-track designations**, produces abnormal returns of up to **+6%**.
  - Abnormal returns are **up to 4× larger for biotech than pharma** within the same category.
  - Acquisition news yields the largest positive returns.
  - Acquisition and product-development news show abnormal returns *before* release.

  Sources: [PLOS ONE, "How does news affect biopharma stock prices?: An event study" (2024)](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0296927); [PubMed 38277362 (2024)](https://pubmed.ncbi.nlm.nih.gov/38277362/). A citing PLOS ONE paper (most likely this one) notes that smaller companies with few assets and no commercial products are disproportionately exposed to single-trial outcomes — [PLOS ONE (2024)](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0296927).
- **Singh, Rocafort, Cai, Siah & Lo (PLOS ONE 17(9): e0272851, 2 Sep 2022)**
  - Sample: 13,807 trials from 2000–2020 at 379 US companies.
  - Whether a sponsor is classed as "early biotechnology" or "big pharmaceutical" had the largest effect on abnormal returns; early biotechs moved more when results were announced.
  - Trial properties plus sponsor class did not fully explain the differences in excess returns.
  - The paper also identifies which trial-related dates carry the largest price impact.

  Sources: [PLOS ONE (2 Sep 2022)](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0272851); [MIT DSpace record (2022)](https://dspace.mit.edu/handle/1721.1/145513).
- **Hwang (PLOS ONE 8(8): e71966, 2013)**
  - Sample: announcements for 24 investigational compounds at *large* US-listed pharma and biotech firms, 16 positive (67%) and 8 negative (33%).
  - Negative announcements: median cumulative abnormal return of −1.7% on the day after, remaining significantly negative over the 2-day window.
  - No significant difference by indication, by phase, or between biotech and pharma (in this large-cap sample).

  Sources: [PLOS ONE via PMC3737210 (Aug 2013)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3737210); [RePEc/IDEAS (2013)](https://ideas.repec.org/a/plo/pone00/0071966.html).
- **Rothenstein, Tomlinson, Tannock & Detsky (JNCI 103(20):1507–1512, 2011; DOI 10.1093/jnci/djr338)**
  - Sample: oncology-drug announcements from Jan 2000 to Jan 2009, comprising 36 negative phase III trials and 41 positive and 9 negative FDA decisions (CRSP and Bloomberg prices).
  - Design: compares the price window 120–60 days before an announcement with the 60 days before it.
  - Press coverage reported prices **rose 13.7%** ahead of positive phase III results. The abstract reports a 4.5% figure for negative trials (P = .03); direction and window were not verified, though press headlines say prices "dip" before negative announcements.
  - Pre-decision price changes did **not** differ between positive and negative FDA decisions.
  - The authors raise insider trading or word of mouth as explanations; an accompanying commentary (Ratain et al.) points to company size.

  Sources: [ScienceDaily (26 Sep 2011)](https://www.sciencedaily.com/releases/2011/09/110926165902.htm); [EurekAlert (Sep 2011)](https://www.eurekalert.org/news-releases/917793); [IBTimes, "Before Negative Clinical Trial Announcements, Stock Prices Dip" (2011)](https://ibtimes.com/negative-clinical-trial-announcements-stock-prices-dip-319698); [Nature blog (2011)](https://blogs.nature.com/blog/experts_diverge_on_stock_price_1/).
- **Drug-valuation event-study working paper.** It separates large caps (at or above the 95th percentile of market cap) from small caps, arguing that for small caps the drug in question is usually the focal drug, so the event return identifies that drug's value — [arXiv 2212.07384 v5 (first posted Dec 2022)](https://arxiv.org/html/2212.07384v5).

### Inferences
- **ESTIMATE — crude upper-bound scaling to biotech.** Applying the "up to 4×" biotech multiplier to the category maxima gives roughly +24% for positive product news (6% × 4) and −52% for negative trial news (−13% × 4). This is crude: the two "up to" figures may come from different categories and windows. The verified micro-cap events in Q3 (−26% to −92% on negatives; +48% to +217% on positives) sit at or beyond these bounds, consistent with single-asset concentration (arXiv 2212.07384; Singh 2022).
- Pre-announcement drift (Rothenstein; Cho) means that for a *scheduled* readout, part of the information is priced before day 0. The day-0 move therefore understates the total information effect, and a run-up into a readout raises the downside on disappointment (inference).
- Old samples (Rothenstein: 2000–2009; Hwang: large caps around 2011–2012) may be **superseded** for today's micro-cap market structure (retail and options flow, fast registered-direct financings). The Singh (2000–2020) and Cho (2024) datasets are the most current academic anchors found.

### Gaps
- Not retrieved:
  - Singh 2022 and Cho 2024 tables by phase, outcome and market-cap bucket.
  - Hwang's day-0 medians for positive vs negative events.
  - Rothenstein's exact figures and windows.
- No study found that isolates micro-caps (under ~$300M) or single-asset firms, or that measures day-1 reversals for small biotechs. No SSRN papers were retrieved (search budget exhausted).

---

## 3. Specific comparable events (2015–2026): progressive MS, anti-CD3 (Provention/teplizumab), and ALS / Alzheimer's / MSA small caps

### Takeaway
Verified comparables show the following for single-asset small caps:

| Event type | Verified example | Reported move |
|---|---|---|
| Failed or "dud" Phase 2 readout | Atara (ATA188) | about −50% to −55% close |
| Failed Phase 2b, ASX micro-cap | Innate (MIS416) | −92% intraday, about −84% later |
| CMC-only CRL | Provention | about −26% |
| Positive biomarker interim | Immunic | about +48% after hours |
| Landmark positive clinical-outcome Phase 2 | Provention (company worth ~$200M) | +217% reported, +424% intraday high |

Provention was later approved and acquired at a 273% premium. ALS, Alzheimer's and MSA comparables could not be verified this session (see Gaps). Recollected magnitudes for the best-known cases, such as Amylyx and Cassava, fall within the same failure range.

### Cited Findings
| # | Company (ticker) — event | Date | Type / outcome | Reported move (as reported; not computed) | Market cap at time | Sources |
|---|---|---|---|---|---|---|
| 1 | Provention Bio (PRVB) — teplizumab prevention trial in at-risk relatives (76 pts; NEJM/ADA Sun 9 Jun 2019) | Mon 10 Jun 2019 | Phase 2, **positive**, clinical-outcome (about a 2-year delay in T1D diagnosis) | +217% to $13.79 (BioCentury). Up as much as +424% to an intraday high of $22.82, ~$15 by early afternoon (CNBC). More than +355% in the morning (BioSpace) | $687M at ~$15 (CNBC). Pre-event ≈ $0.2B (ESTIMATE E1) | [CNBC (10 Jun 2019)](https://www.cnbc.com/2019/06/10/provention-bio-shares-more-than-triple-on-diabetes-prevention-study.html); [BioCentury (10 Jun 2019)](https://www.biocentury.com/bc-extra/clinical-news/2019-06-10/provention-could-use-data-diabetes-consortia-bring-teplizumab-); [BioSpace (Jun 2019)](https://www.biospace.com/provention-s-teplizumab-can-delay-onset-of-type-1-diabetes-trial-results-show); [Scrip (Jun 2019)](https://scrip.citeline.com/SC125364/T1D-Silver-Bullet-Provention-Bio-Soars-On-Hopes-Teplizumab-Is-Type-1-Diabetes-Game-Changer) |
| 2 | Provention — FDA advisory committee (EMDAC) | May 2021 | Regulatory, **favourable** 10–7 vote that benefits outweigh risks | Not retrieved | n/a | [Managed Healthcare Executive (6 Jul 2021)](https://www.managedhealthcareexecutive.com/the-fda-issues-complete-response-letter-for-teplizumab) |
| 3 | Provention — complete response letter (CRL) | Dated 2 Jul 2021; disclosed 6 Jul 2021 | Regulatory, **negative, CMC/PK-only**: bridging study failed to show PK comparability, plus fill/finish site deficiencies; no efficacy or safety deficiencies cited | Closed down more than 26% at $6.11 (Pharma Letter). −25.2% at midday (Motley Fool). Opened about −23% (MedCity) | Pre-event price ≈ $8.26 (ESTIMATE E2) | [The Pharma Letter (Jul 2021)](https://thepharmaletter.com/article/provention-bio-gets-crl-on-diabetes-candidate-novel-bla); [Motley Fool (6 Jul 2021)](https://www.fool.com/investing/2021/07/06/heres-why-provention-bio-stock-is-diving-today); [MedCity News (Jul 2021)](https://medcitynews.com/2021/07/provention-bio-drug-for-delaying-type-1-diabetes-hit-with-fda-delay-of-its-own/); [AJMC (Jul 2021)](https://www.ajmc.com/view/crl-issued-for-provention-bio-s-t1d-drug-teplizumab); [Healio (6 Jul 2021)](https://cm.healio.com/news/endocrinology/20210706/fda-issues-complete-response-letter-for-teplizumab); [SEC 8-K (Jul 2021)](https://www.sec.gov/Archives/edgar/data/1695357/000149315221016153/form8-k.htm) |
| 4 | Provention — FDA approval of Tzield | Nov 2022 | Regulatory, **positive** | Not retrieved | n/a | [STAT (13 Mar 2023)](https://www.statnews.com/2023/03/13/french-pharma-sanofi-buys-maker-of-diabetes-treatment-for-2-9-billion/) |
| 5 | Provention — Sanofi acquisition | Mon 13 Mar 2023 | M&A at $25.00/share cash, total equity value about $2.9B; built on an existing Sanofi co-promotion arrangement | **273% premium** to the Friday close (STAT). +258% intraday to $23.98 (Benzinga) | Pre-deal ≈ $0.78B (ESTIMATE E3) | [Sanofi press release (13 Mar 2023)](https://www.sanofi.com/en/media-room/press-releases/2023/2023-03-13-06-00-00-2625367); [STAT (13 Mar 2023)](https://www.statnews.com/2023/03/13/french-pharma-sanofi-buys-maker-of-diabetes-treatment-for-2-9-billion/); [Benzinga (13 Mar 2023)](https://benzinga.com/z/31318877); [SEC 8-K Ex. 99.1 (Mar 2023)](https://www.sec.gov/Archives/edgar/data/1695357/000149315223007347/ex99-1.htm) |
| 6 | Atara Biotherapeutics (ATRA) — ATA188 EMBOLD Phase 2, final topline (progressive MS) | A Thursday; exact date not in extracts (believed 2 Nov 2023, UNVERIFIED) | Phase 2 RCT, **negative**: 6% vs 16% placebo on confirmed disability improvement; study to be stopped | "As much as" −45% (Synapse); "nearly 50%" (Endpoints); −75% "on Thursday" (BioPharma Dive). Outlets differ by timing | Not retrieved | [Endpoints (2023)](https://endpts.com/atara-biotherapeutics-stock-drops-nearly-50-after-phii-trial-fail-in-ms/); [BioPharma Dive (2023)](https://www.biopharmadive.com/news/atara-multiple-sclerosis-ms-ata188-negative-study/699298); [Fierce Biotech (2023)](https://www.fiercebiotech.com/biotech/atara-faceplants-reporting-midphase-multiple-sclerosis-cell-therapy-fail-and-sinking-stock); [BioSpace (2023)](https://www.biospace.com/atara-biotherapeutics-stock-plunges-following-phase-ii-ms-trial-failure); [Synapse (2023)](https://synapse.patsnap.com/news-detail/fae2c714-d723-33d9-8e14-58c254aa0dc5-atara%25E2%2580%2599s-allogeneic-t-cell-therapy-flunks-multiple-sclerosis-study); [Benzinga (2023)](https://benzinga.com/z/35694135) |
| 7 | Atara — EMBOLD interim analysis ("interim peek seen as dud") | Date not in extract (believed Oct 2022, UNVERIFIED) | Interim, **mixed/ambiguous** read as a disappointment | Closed at $3.89, down $4.77 (−55%) (BioWorld) | Prior close ≈ $8.66 (ESTIMATE E4) | [BioWorld (n.d.)](https://www.bioworld.com/articles/520492-future-tense-for-atara-phase-ii-ms-predictivity-fizzles-interim-peek-seen-as-dud) — *the extract does not make clear whether this refers to the interim or the final readout* |
| 8 | Innate Immunotherapeutics (ASX: IIL) — MIS416 Phase 2b in SPMS (93 pts, 52 wks) | 2017 (believed late Jun 2017, UNVERIFIED) | Phase 2b RCT, **negative** on primary and secondary endpoints | "Loss of 92.34% on the day" to a low of $0.031, later trading at $0.064 (LabOnline). The extract's quoted "high of $0.071" is inconsistent with a 92% fall | Not retrieved | [LabOnline (2017)](https://www.labonline.com.au/content/life-scientist/news/innate-reveals-distressing-ms-trial-results-1265392076); [BioPharma Dive (2017)](https://www.biopharmadive.com/news/innate-multiple-sclerosis-phase-2-failure/445952/); [BioCentury (2017)](https://www.biocentury.com/article/287852) |
| 9 | MediciNova (MNOV) — SPRINT-MS Phase 2b, ibudilast (progressive MS; NIH-funded) | Press release 26 Oct 2017; an analyst note dates it 30 Oct 2017 | Phase 2b RCT, **positive**: both primary endpoints met (−48% whole-brain atrophy rate; safety/tolerability) | Not retrieved | Not retrieved | [MediciNova press release (26 Oct 2017)](https://investors.medicinova.com/news-releases/news-release-details/medicinova-announces-positive-top-line-results-sprint-ms-phase); [Zacks SCR via Yahoo Finance (30 Oct 2017)](https://finance.yahoo.com/news/mnov-positive-results-phase-2b-210000580.html); [MS News Today (2 Feb 2018)](https://multiplesclerosisnewstoday.com/2018/02/02/actrims-2018-progressive-ms-phase-2-trial-medicinova-ibudilast-presents-positive-data-brain-atrophy) |
| 10 | Immunic (IMUX) — CALLIPER interim (progressive MS; biomarker interim) | Before 2025; exact date not in extract | Interim, **positive** | About +48% after hours, with the stock around $1.59 | Not retrieved | [Nasdaq.com (n.d.)](https://www.nasdaq.com/articles/immunic-announces-positive-interim-data-from-multiple-sclerosis-trial-stock-surges) |
| 11 | Immunic — CALLIPER Phase 2 topline (467 pts) | Spring 2025 | Phase 2 RCT, **mixed**: missed primary brain-volume endpoint; 20% lower CDW risk (30% PPMS, 15% naSPMS). Leerink called it "positive" and "competitive" | "Sharp decline" (not quantified in extract) | Not retrieved | [BioSpace (2025)](https://www.biospace.com/drug-development/immunic-talks-up-disability-gains-as-phase-ii-ms-therapy-fails-on-primary-endpoint); [The Pharma Letter (2025)](https://www.thepharmaletter.com/pharmaceutical/ms-drug-shows-promise-in-progressive-cases-despite-missed-trial-goal); [Investing.com (2025)](https://ng.investing.com/news/company-news/immunics-ms-drug-shows-promise-with-disability-improvement-data-93CH-2118848) |

Related facts:
- Immunic later reported statistically significant 24-week confirmed disability improvement (CDI) from CALLIPER at ECTRIMS 2025 — [Barchart, Immunic Q3 2025 release (Nov 2025)](https://www.barchart.com/story/news/36093796/immunic-inc-reports-third-quarter-2025-financial-results-and-provides-corporate-update).
- Immunic presented more CALLIPER data at CMSC 2026 — [Barchart (2026)](https://www.barchart.com/story/news/2171169/immunic-to-present-additional-phase-2-calliper-trial-data-for-vidofludimus-calcium-at-the-cmsc-annual-meeting-2026-reinforcing-its-potential-in-progressive-multiple-sclerosis).
- Immunic guided that ENSURE-1/-2 Phase 3 relapsing-MS topline data would come by end-2026 — [Barchart (Nov 2025)](https://www.barchart.com/story/news/36093796/immunic-inc-reports-third-quarter-2025-financial-results-and-provides-corporate-update). *Flag: this may already have read out by 2026-12-02; not verified.*
- Before the MIS416 readout, Innate's CEO said he was "confident that a successful trial result … will quickly translate into a major partnering transaction" — [LabOnline (2016/2017)](https://www.labonline.com.au/content/life-scientist/news/innate-exceeds-spms-trial-recruitment-target-982204639). The Phase 2b had been on schedule to complete by end-April 2017 — [MS News Today (6 Mar 2017)](https://multiplesclerosisnewstoday.com/2017/03/06/phase-2b-trial-of-mis416-in-patients-with-secondary-progressive-multiple-sclerosis-on-schedule-to-complete-by-end-of-april-2017/).
- Provention had IPO'd in July 2018, less than a year before the June 2019 readout — [CNBC (10 Jun 2019)](https://www.cnbc.com/2019/06/10/provention-bio-shares-more-than-triple-on-diabetes-prevention-study.html).
- A separate Motley Fool piece covers a Provention jump on 15 Jun 2020; the cause was not retrieved — [Motley Fool (15 Jun 2020)](https://www.fool.com/investing/2020/06/15/why-provention-bio-jumped-today.aspx).
- After the readout, ATRA slumped 57% over a month — [Zacks (2023)](https://www.zacks.com/amp/stock/news/2189268/atara-biotherapeutics-atra-slumps-57-in-a-month-heres-why).

### Inferences
- **ESTIMATE E1 — Provention pre-event price and market cap.**
  - Implied prior close: $13.79 / (1 + 2.17) = $4.35, and $22.82 / (1 + 4.24) = $4.35; the two sources agree.
  - Implied pre-event market cap ≈ $687M × ($4.35 / $15) ≈ **$199M**, assuming a constant share count and CNBC's $687M at about $15.
  - Intraday fade: $13.79 / $22.82 − 1 = **−40% from the intraday high**, assuming $13.79 is the closing print. A micro-cap's intraday extreme can overstate its close-to-close move by a wide margin.
- **ESTIMATE E2 — Provention pre-CRL price** ≈ $6.11 / (1 − 0.26) ≈ $8.26 (at most, because the decline was "more than 26%").
- **ESTIMATE E3 — Provention pre-deal value.**
  - Prior close ≈ $25 / 3.73 = $6.70; Benzinga's figures give the same: $23.98 / 3.58 = $6.70.
  - Shares ≈ $2.9B / $25 ≈ 116M, so pre-deal market cap ≈ $6.70 × 116M ≈ **$0.78B**.
  - Path: ~$0.2B before the readout → acquisition at ~$2.9B about 3.75 years later, via a CRL drawdown and approval.
- **ESTIMATE E4 — Atara interim:** prior close = $3.89 + $4.77 = $8.66, so the decline = 4.77 / 8.66 = −55.1%.
- **ESTIMATE E5 — Innate.**
  - If −92.34% is measured from the prior price to the $0.031 low, the implied prior price ≈ $0.031 / 0.0766 ≈ $0.405.
  - The later $0.064 quote then implies about **−84%**.
  - This is low confidence because the extract's price levels are internally inconsistent.
- **ESTIMATE E6 — central value for Atara's final readout:** median of the reported 45%, ~50% and 75% = **−50%**.
- **ESTIMATE E7 — verified efficacy-negative or "dud" readouts at single-asset small caps:** Atara final −50% (E6), Atara interim −55% (E4), Innate about −84% (E5). The median is **−55%** (n = 3, illustrative only).
- **ESTIMATE E8 — verified positives:**
  - Provention: +217% (clinical-outcome, NEJM-level result).
  - Immunic: +48% (biomarker interim, after-hours print).
  - With n = 2, no meaningful median is possible. I use Immunic as the anchor for a *biomarker* win and Provention as the right tail for an unexpected *clinical-outcome* win.
- Patterns relevant to TLSA (inference):
  - **Ambiguous results trade like failures.** Atara's interim (−55%) and Immunic's CALLIPER ("sharp decline" despite Leerink calling it "positive") show that missing the primary endpoint is punished even when secondary or disability signals look good.
  - **Progressive-MS disability endpoints are noisy.** EMBOLD's placebo arm improved 16%, so open-label improvement signals (33% in Phase 1) are unreliable predictors.
  - **Clinical-outcome wins re-rate more than biomarker wins.** Provention's +217% followed a clinical-outcome, peer-reviewed result. A small PET-biomarker Phase 2a is weaker evidence and would plausibly sit nearer the Immunic interim analogue.
  - **Use close-to-close moves for calibration.** Reported moves vary hugely with timing: Provention +217% to +424%; Atara −45% to −75%; Innate −92% intraday vs about −84% later.

### Gaps
- **Unverified comparables (search budget exhausted).** To compute day-0/day-1 close-to-close moves and pre-event market caps from Yahoo/Stooq once allowed, verify each event date from the company press release or 8-K. Magnitudes marked UNVERIFIED recollection are model memory and are *not* used as cited inputs.
  - **ALS**
    - Amylyx (AMLX): PHOENIX Phase 3 failure, Mar 2024 (UNVERIFIED recollection: roughly −80% day-0). Also the FDA advisory committees of Mar and Sep 2022, approval in Sep 2022, and market withdrawal in 2024.
    - Clene (CLNN): RESCUE-ALS and HEALEY platform results.
    - Coya (COYA): open-label Treg data, partnering deal, and offerings.
    - BrainStorm (BCLI): NurOwn Phase 3 miss (Nov 2020) and FDA advisory committee (Sep 2023).
    - Cytokinetics (CYTK): tirasemtiv VITALITY-ALS (Nov 2017) and reldesemtiv COURAGE-ALS futility (2023).
    - Orphazyme (ORPH): arimoclomol ORARIALS-01 (May 2021).
    - Seelos (SEEL): SLS-005 in the HEALEY platform.
    - NeuroSense (NRSN): PrimeC PARADIGM.
  - **Alzheimer's**
    - Cassava (SAVA): RETHINK-ALZ Phase 3 failure, Nov 2024 (UNVERIFIED recollection: roughly −80% to −85% day-0). Also its 2020–2021 open-label releases, a key test of whether open-label signals replicate.
    - Anavex (AVXL): ANAVEX 2-73 Phase 2b/3 topline (Dec 2022) and EMA review (2025–26).
    - Athira (ATHA): ACT-AD (Jun 2022) and LIFT-AD (Sep 2024; UNVERIFIED recollection: roughly −70%).
    - INmune Bio (INMB): MINDFuL (2025).
    - Annovis (ANVS), Cognition (CGTX; SHINE 2024), Alzamend (ALZN).
    - AC Immune (ACIU): crenezumab CREAD stop (Jan 2019) and semorinemab (2020).
    - Acumen (ABOS): INTERCEPT-AD (2023). ALTITUDE-AD was guided for around late 2026; check whether it has reported by 2026-12-02.
    - Cortexyme (CRTX): GAIN (Oct 2021) and FDA hold (Jan 2022).
    - Longeveron (LGVN): CLEAR MIND Phase 2a (2024).
    - BioVie (BIVI): Phase 3 (Nov 2023).
    - vTv (VTVT): STEADFAST (Apr 2018).
  - **MSA**
    - Alterity (ATHE): ATH434 Phase 2 (2025).
  - **MS (other)**
    - GeNeuro (Euronext): temelimab CHANGE-MS (2017) and ProTEct-MS.
    - MediciNova's SPRINT-MS reaction (late Oct 2017).
  - **Anti-CD3**
    - Provention's moves on its advisory-committee day (May 2021) and approval day (Nov 2022).
    - Whether Provention raised equity soon after the June 2019 data. This is the canonical "raise after good data" check; not retrieved.
- Market caps at the time of each event were not retrieved, except Provention's.
- No verified example of a dilutive raise following good data was retrieved (see Q4 Gaps).

---

## 4. Micro-cap reactions to non-data catalysts (IND clearance, Fast Track/Orphan, expanded access/case series, conferences, licensing, offerings, reverse splits, Nasdaq deficiency notices)

### Takeaway
Sourced evidence here is thin:
- **Designations:** fast-track designations are among the "positive product news" items with average abnormal returns of up to +6%, and biotech reactions are up to ~4× pharma's.
- **Acquisitions:** acquisition news carries the largest positive returns, with pre-announcement run-ups (Cho et al. 2024).
- **Regulatory:** a CMC-only CRL cost Provention about 26%, and FDA-decision outcomes were not predictable from pre-decision price drift (Rothenstein 2011).
- **Partnering:** partnering can precede M&A (Sanofi co-promotion → acquisition).

I retrieved **no** sources on registered-direct/ATM/underwritten offering discounts, reverse splits, Nasdaq deficiency notices, IND clearances or expanded-access case-series releases. The Q5 rows for these use explicitly *unsourced priors*.

### Cited Findings
- Positive product news, including **fast-track designations**, produces abnormal returns of up to +6%; biotech returns are up to 4× pharma's in the same category. Acquisition, investment and regulation news significantly move biopharma prices, with acquisitions the largest positive. Acquisition and product-development news show abnormal returns before release — [Cho, Singh & Lo, PLOS ONE (2024)](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0296927).
- **Regulatory setback without an efficacy issue:**
  - Provention's CRL (CMC/PK bridging and fill/finish) cost more than 26% at the close (to $6.11), −25.2% at midday, and about −23% at the open — [The Pharma Letter (Jul 2021)](https://thepharmaletter.com/article/provention-bio-gets-crl-on-diabetes-candidate-novel-bla); [Motley Fool (6 Jul 2021)](https://www.fool.com/investing/2021/07/06/heres-why-provention-bio-stock-is-diving-today); [MedCity News (Jul 2021)](https://medcitynews.com/2021/07/provention-bio-drug-for-delaying-type-1-diabetes-hit-with-fda-delay-of-its-own/).
  - The CRL cited no clinical efficacy or safety deficiencies — [Healio (16 Aug 2021)](https://www.healio.com/news/endocrinology/20210816/fda-issues-complete-response-letter-for-teplizumab).
- **Partnering → M&A pathway:** Sanofi's acquisition of Provention ($25/share, ~$2.9B, a 273% premium) "builds on" an existing co-promotion arrangement between the two companies — [Sanofi press release (13 Mar 2023)](https://www.sanofi.com/en/media-room/press-releases/2023/2023-03-13-06-00-00-2625367); [STAT (13 Mar 2023)](https://www.statnews.com/2023/03/13/french-pharma-sanofi-buys-maker-of-diabetes-treatment-for-2-9-billion/).
- **Partnering is contingent on data:** Innate's CEO tied a "major partnering transaction" to a successful Phase 2b result, which then failed — [LabOnline (2016/2017)](https://www.labonline.com.au/content/life-scientist/news/innate-exceeds-spms-trial-recruitment-target-982204639); [LabOnline (2017)](https://www.labonline.com.au/content/life-scientist/news/innate-reveals-distressing-ms-trial-results-1265392076).
- **Compassionate use as a continuing liability or option after failure:** Innate said it would review its compassionate-use program after the Phase 2b failure, while noting clinical advice that there was no immediate need to halt it — [LabOnline (2017)](https://www.labonline.com.au/content/life-scientist/news/innate-reveals-distressing-ms-trial-results-1265392076).
- **FDA decisions:** pre-decision price changes did not differ between positive and negative oncology FDA decisions in 2000–2009 — [ScienceDaily (26 Sep 2011)](https://www.sciencedaily.com/releases/2011/09/110926165902.htm).

### Inferences
- **ESTIMATE — designation, IND or conference news for a micro-cap:** median day-0 around +5%, interquartile range (IQR) 0% to +15%. Inputs: the Cho et al. "up to +6%" average for positive product news including fast track, scaled toward the biotech end ("up to 4×"). Judgement: these items rarely change probability of success, so moves are small and often fade.
- **ESTIMATE — expanded-access or case-series "favourable" updates:** median day-0 around +5%, IQR 0% to +20%. Unfavourable disclosures (e.g., deaths, discontinuations): median around −10%, IQR −5% to −30%. Inputs: Cho et al. averages, and evidence that open-label signals replicate poorly (Q1). Companies tend to publicize favourable cases, so the probability of a "favourable" release is high (70–90%, ESTIMATE, a selection-effect judgement).
- **ESTIMATE — licensing/partnering:** median day-0 around +25%, IQR +5% to +75%, scaling with the upfront payment relative to market cap; option or small regional deals are around 0–10%. Inputs: Cho et al. (investment and acquisition news among the significant movers; acquisitions largest); the Provention co-promotion → acquisition sequence. Low confidence.
- **ESTIMATE — offerings, reverse splits and deficiency notices:** see the Q5 table. These are *unsourced priors* (no retrieved inputs) and should be replaced with sourced figures before use.

### Gaps
- **Not retrieved (search budget exhausted):**
  - Typical discount and day-0 move for biotech registered directs, underwritten follow-ons, PIPEs and ATM programs.
  - Post-offering drift.
  - Reverse-split announcement and effective-date returns.
  - Nasdaq minimum-bid deficiency-notice reactions.
  - IND-clearance and Orphan-designation reactions.
  - Specific micro-cap examples of raises immediately after good data.
- **Literature to check** (UNVERIFIED pointers from model memory, not read this session):
  - Eckbo, Masulis & Norli (2007) handbook chapter on SEO announcement returns.
  - Billett, Floros & Garfinkel (2019, JFQA), "At-the-Market Offerings".
  - Chaplinsky & Haushalter (2010, RFS) on PIPEs and registered directs by distressed small firms.
  - Gustafson & Iliev (2017, JFE) on small-firm shelf offerings.
  - Kim, Klein & Rosenfeld (2008, *Financial Management*) on reverse-split returns.
- Nasdaq listing-rule mechanics (minimum-bid rule and cure period) were not retrieved this session.

---

## 5. Synthesis: calibration table by catalyst type (probabilities, day-0/day-1 moves, post-event drift and financing follow-through)

### Takeaway
For a single-asset, equity-funded micro-cap like TLSA, the calibration is strongly asymmetric:
- **Phase 2a readouts:** clean positives are roughly 25–35% likely (ESTIMATE) and plausibly worth about +30% (median) on day 0 for a biomarker win. Mixed results (around 30–40%) trade down about 25%, and clear failures (around 30–40%) take out roughly 55% or more.
- **Non-data catalysts:** designations, expanded-access anecdotes and conferences typically move the stock single digits to low double digits.
- **Financing:** offerings are near-certain over 12 months and are likely to cap the upside after good news.

Ultimate approval odds from TLSA's current stages are low single digits (ESTIMATE 1–8% depending on indication).

### Cited Findings
Inputs used in the table (full citations in Q1–Q4):
- **Phase transition rates:**
  - Phase II→III: 28.9% overall, 26.8% neurology, 31.4% autoimmune ([BIO 2011–2020, Feb 2021](https://go.bio.org/rs/490-EHZ-999/images/ClinicalDevelopmentSuccessRates2011_2020.pdf); [Esham testimony, 29 Jul 2021](https://docs.house.gov/meetings/IF/IF14/20210729/113983/HHRG-117-IF14-Wstate-EshamC-20210729.pdf)).
  - LOA from Phase II: neurology 12.3%, autoimmune 19.3% (secondary tables: [Selborne Research](https://selborneresearch.com/guides/healthcare/clinical-trial-success-by-therapeutic-area/)).
  - Phase II 28%, LOA 6.7% ([Citeline, Apr 2024](https://www.citeline.com/-/media/8f1a3eb60cde4827bb513ea6f78316e2)); 2025 trial-level success 36% ([Citeline 2026](https://images.info.citeline.com/Web/Citeline/%7Be7d708a1-351c-47fe-92e1-4dd51fc4939f%7D_infographic_clinical_completed_clinical_trials.pdf)).
- **Alzheimer's and ALS:** Alzheimer's 0.4% success, 2002–2012 ([Cummings 2014](https://link.springer.com/article/10.1186/alzrt269)); ALS 3 approvals from more than 60 compounds ([PMC9768794, likeliest source](https://pmc.ncbi.nlm.nih.gov/articles/PMC9768794)).
- **Replication:** positive phase II → 50.8% phase III success ([Creighton record](https://researchworks.creighton.edu/esploro/outputs/journalArticle/Analysis-of-Phase-II-Studies-on/991005969146102656)); 22 FDA divergence cases ([FDA](https://www.fda.gov/aboutfda/reportsmanualsforms/reports/ucm535541.htm)).
- **Event-study averages:**
  - Up to −13% / +6%, biotech up to 4× pharma, pre-release drift ([Cho et al. 2024](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0296927)).
  - Early biotechs move most ([Singh et al. 2022](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0272851)).
  - Large-cap negatives −1.7% ([Hwang 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3737210)).
  - Pre-announcement drift ([Rothenstein 2011 via ScienceDaily](https://www.sciencedaily.com/releases/2011/09/110926165902.htm)).
- **Verified comparables:**
  - Atara EMBOLD final −45% to −75% ([Endpoints](https://endpts.com/atara-biotherapeutics-stock-drops-nearly-50-after-phii-trial-fail-in-ms/); [BioPharma Dive](https://www.biopharmadive.com/news/atara-multiple-sclerosis-ms-ata188-negative-study/699298)).
  - Atara interim −55% ([BioWorld](https://www.bioworld.com/articles/520492-future-tense-for-atara-phase-ii-ms-predictivity-fizzles-interim-peek-seen-as-dud)).
  - Innate −92% intraday ([LabOnline](https://www.labonline.com.au/content/life-scientist/news/innate-reveals-distressing-ms-trial-results-1265392076)).
  - Immunic interim about +48% after hours ([Nasdaq.com](https://www.nasdaq.com/articles/immunic-announces-positive-interim-data-from-multiple-sclerosis-trial-stock-surges)); CALLIPER "sharp decline" ([BioSpace](https://www.biospace.com/drug-development/immunic-talks-up-disability-gains-as-phase-ii-ms-therapy-fails-on-primary-endpoint)).
  - Provention +217% (intraday +424%) ([BioCentury](https://www.biocentury.com/bc-extra/clinical-news/2019-06-10/provention-could-use-data-diabetes-consortia-bring-teplizumab-); [CNBC](https://www.cnbc.com/2019/06/10/provention-bio-shares-more-than-triple-on-diabetes-prevention-study.html)).
  - Provention CRL −26% ([The Pharma Letter](https://thepharmaletter.com/article/provention-bio-gets-crl-on-diabetes-candidate-novel-bla)).
  - Sanofi takeover +273% premium ([STAT](https://www.statnews.com/2023/03/13/french-pharma-sanofi-buys-maker-of-diabetes-treatment-for-2-9-billion/)).

### Inferences
**Calibration table.** Every probability, median and IQR below is an **ESTIMATE**. Rows marked "unsourced prior" have no retrieved inputs and must be replaced or confirmed before publication.

| Catalyst type (TLSA relevance) | Probability (ESTIMATE) | Day-0 on success / favourable: median [IQR] (ESTIMATE) | Day-0 on failure / unfavourable: median [IQR] (ESTIMATE) | Day-1 and post-event drift / financing follow-through (ESTIMATE) | Main inputs | Confidence |
|---|---|---|---|---|---|---|
| **A. Phase 2a readout, nrSPMS** (small RCT, PET/biomarker primary) | Clean positive 25–35%; mixed 30–40%; clear negative 30–40% | **+30%** [+10%, +75%]. Right tail above +150% only if clinical-outcome data are unexpectedly strong (Provention-type) | Mixed: **−25%** [−10%, −50%]. Negative: **−55%** [−45%, −80%], tail to about −90% | After a positive: day-1 give-back of 5–15% is typical. An equity raise within 0–4 weeks is likely (60–85%), often at a discount that caps the gain. After mixed or negative: little rebound; runway, reverse-split and listing risks rise | BIO 26.8%; Citeline 36%; progressive-MS comps 1/1/2; Immunic +48%; Provention +217%; Atara −50%/−55%; Innate ≈ −84% to −92%; Cho ±13%/+6%; Singh | Low–moderate |
| **B. Phase 2a readout, Alzheimer's** (small, PET/biomarker primary) | Clean positive 20–30%; mixed 35–45%; clear negative 30–40% | **+30%** [+10%, +80%] | Mixed: **−25%** [−10%, −50%]. Negative: **−55%** [−45%, −85%] | As for A. Alzheimer's retail attention likely widens both tails (inference) | Neurology 26.8%; Alzheimer's 0.4% (approval-level, directional only); Q2 averages; *no verified Alzheimer's small-cap moves* (Q3 Gaps) | Low |
| **C. Expanded-access / case-series update** (ALS, MSA) | Favourable company-reported update 70–90% (selection effect); later RCT replication 10–25% | **+5%** [0%, +20%] | Unfavourable (deaths, discontinuation, hold): **−10%** [−5%, −30%] | Gains usually fade within days to weeks; often paired with or followed by a raise (inference) | Cho +6% (fast-track/positive product news), biotech up to 4×; ATA188 33% → 6% vs 16% placebo; MIS416 interim → failure; Chan 50.8%; FDA 22 cases | Low |
| **D. Conference presentation or publication of already-disclosed data** | Scheduled (n/a) | **0%** [−10%, +10%] | Same distribution; "sell the news" after a run-up | Neutral to slightly negative drift | Rothenstein and Cho pre-release drift | Low |
| **E. IND clearance / Fast Track / Orphan / other designation** | High when applied for (no source; Gap) | **+5%** [0%, +15%]; intraday spikes larger | Refusal or clinical hold: about **−20%** [−10%, −40%] (unsourced prior) | Usually fades; may be used to time an ATM or registered direct (inference) | Cho: fast-track designations within "positive product news" up to +6%, biotech up to 4× | Low |
| **F. Licensing / partnering deal** | 5–20% within 12 months; higher after a clean positive readout | **+25%** [+5%, +75%], scaling with upfront vs market cap; option or small deals 0–10% | Deal failure or termination: about **−15%** [−5%, −30%] (unsourced prior) | Non-dilutive cash reduces the financing overhang, so drift is more durable than for designation news (inference) | Cho (investment/acquisition news significant); Provention co-promotion → acquisition; Innate CEO partnering expectation | Low |
| **G. Takeover** | 1–5% within 24 months (higher after positive data) | Premium **+80%** [+50%, +150%]; Provention's 273% is the post-approval upper tail | n/a | Pre-announcement run-up common | Provention/Sanofi 273% premium (STAT); Cho (acquisitions largest, pre-release drift). The median is an *unsourced prior* beyond Provention | Very low |
| **H. Priced equity raise** (registered direct, underwritten, PIPE) | 80–95% chance of at least one raise in 12 months (cash-dependent micro-cap; judgement) | n/a | **−15%** [−8%, −30%]; worse with warrants or deep discounts. ATM disclosure or usage about **−2%** [0%, −6%] | Negative 1–3-month drift typical; financings cluster after positive news (unsourced prior) | *No retrieved inputs — unsourced prior* (Q4 Gaps) | Very low |
| **I. Nasdaq minimum-bid deficiency notice / reverse split** | Conditional on share price (TLSA price is out of scope here) | n/a | Notice about **−3%** [0%, −8%]. Reverse-split effective date about **−8%** [−3%, −20%] | Continued negative drift after reverse splits is commonly cited, but not verified here | *No retrieved inputs — unsourced prior* | Very low |
| **J. Regulatory decision events** (adcom/CRL/approval; not near-term for TLSA) | n/a at Phase 2a | Approval or adcom moves not retrieved | CMC-only CRL **−26%** (Provention); efficacy-based CRL likely worse (inference) | Provention recovered via approval → acquisition | Provention events (Q3 rows 2–5) | Moderate for the CRL point |
| **K. Ultimate approval (LOA) from current stage** | nrSPMS 3–8%; Alzheimer's 1–3%; ALS/MSA (expanded access only) 1–3% | n/a | n/a | n/a | Neurology LOA from Phase II 12.3%; autoimmune 19.3%; ×0.4–0.7 Phase 2a haircut; Alzheimer's 0.4%; ALS 3 of more than 60 | Low–moderate |

**ESTIMATE — expected-value consistency check (row A).**
- Using the midpoints: 0.30 × (+30%) + 0.35 × (−25%) + 0.35 × (−55%) = **−19%** probability-weighted day-0.
- A market pricing these probabilities efficiently would need a mean positive move of about +93% to break even: 0.30 × X = 0.35 × 25 + 0.35 × 55 = 28, so X ≈ +93%.
- Implications:
  - (i) The *mean* positive move for micro-caps is far above the median because of right-tail outcomes (Provention +217%). Use median for the "typical" case but mean or upper IQR for expected value.
  - (ii) Pre-readout prices may embed a higher probability of success than base rates, which is consistent with run-up evidence (Rothenstein; Cho).
  - (iii) A financing overhang caps the upside.
- Valuation work should present scenario-weighted values rather than a single median.

**Method notes:**
- Medians and IQRs blend three layers: the academic averages (Q2) as a floor for magnitude, the verified single-asset small-cap events (Q3) as anchors, and judgement-based scaling to TLSA's catalyst type.
- Day-1 and drift columns rely on the Provention intraday fade (−40% from high), the Innate intraday rebound, and Hwang's finding that negative large-cap reactions persist into day 1; the rest is judgement.

### Gaps
- Rows H and I (offerings, reverse splits, deficiency notices) and parts of E–G rest on **unsourced priors**. These are the most important to source before publication, given TLSA's reliance on equity raises.
- Alzheimer's and ALS rows lack verified comparables. The failure ranges are consistent with my UNVERIFIED recollections (Cassava, Amylyx, Athira roughly −70% to −85%), but these need confirmation with dated sources and close-to-close computation.
- No dataset was found on post-readout financing frequency or timing for micro-caps, or on the size of the day-1 give-back.
- **Recommended next step:** allow `query1.finance.yahoo.com` (or stooq.com) in the session network settings. Then compute close-to-close day-0/day-1 moves and 20-day drift for the Q3 events and the Q3-Gap event list, and recompute row medians and IQRs from the larger sample (target n ≥ 30 neuro small-cap readouts).
