# Tiziana Life Sciences (NASDAQ: TLSA) — Pipeline, Clinical/Scientific/Regulatory Evidence, IP and Competitive Landscape (as of 2026-12-02)

**How these notes were built (read first).** Compiled on 2026-12-02. Version 2 replaces a draft built only from search summaries.
- **Primary-source verification.** Core facts were checked against primary documents read in full text:
  - Tiziana's SEC filings: every 6-K press-release exhibit from Jun 2024 to Dec 2026, the FY2025 20-F (filed 2026-05-01), and the slide deck from the 9 Nov 2026 KOL call (6-K Ex.99.2). These came from EDGAR via data.sec.gov.
  - ClinicalTrials.gov API v2 records for every foralumab, milciclib and Tiziana-sponsored study, pulled 2026-12-02.
- **Where search summaries are still used.** Trade-press commentary (Fierce Biotech, BioPharm International, Pharmacally, MS News Today) and a few non-SEC items still rest on search-engine summaries; these are marked "(search summary)".
- **What could not be retrieved:**
  - GlobeNewswire pages (they block bots).
  - ClinicalTrials.gov history-of-changes (internal API returned 403).
  - PubMed/E-utilities, so peer-reviewed papers were not read in full.
- **Tags used:**
  - UNVERIFIED-PRIOR: model background knowledge (training data to about mid-2026) that was not re-verified. These items appear only under Gaps.
  - ESTIMATE: any number or judgement I derived.

## 1. Pipeline inventory as of 2026-12-02: stage, indication, NCT, sponsor/site, design and endpoints

### Takeaway
Tiziana is in practice a single-asset company built on intranasal foralumab (TZLS-401, a fully human anti-CD3 mAb). It has four neurology programs:
- **na-SPMS:** INFORM-MS, a randomized Phase 2a (NCT06292923). It completed on 2026-09-17 and reported topline on 2026-11-02. An open-label extension and an expanded-access program continue.
- **Early Alzheimer's disease:** a 16-patient, single-site Phase 2 sponsored by Brigham and Women's Hospital (BWH) (NCT06489548). All patients have been dosed and topline is guided for Q1 2027.
- **MSA:** an open-label Phase 2a at BWH (NCT06868628) with only 5 patients planned. It began with a 6-month observational lead-in.
- **ALS:** BANYAN (NCT07688239), a 44-patient Phase 2a within the Healey MyMatch program, randomized 3:1. Dosing began in Sept 2026.

The other assets are inactive or being moved out:
- Oral foralumab: the NASH/T2D and Crohn's trials were withdrawn.
- The intranasal COVID-19 Phase 2 was withdrawn.
- Milciclib is dormant: 2025 R&D spend was about $0.
- TZLS-501 (anti-IL-6R) is slated for a spin-out into a separately listed company (announced 2025-12-02).

### Cited Findings

**A. Intranasal foralumab: non-active SPMS (lead program)**
- **INFORM-MS (NCT06292923, TILS-021):** "A Phase 2a Randomized, Double-Blind, Placebo-Controlled, Multicenter Dose-Ranging Study of Nasal Foralumab in Non-Active Secondary Progressive Multiple Sclerosis Patients", sponsored by Tiziana.
  - **Registry status:** COMPLETED. Start 2023-11-15; actual primary completion and completion both 2026-09-17.
  - **Registry enrollment:** "54 ACTUAL".
  - **Masking:** triple (participant, care provider, investigator).
  - **Arms:** 50 µg per dosing day (25 µg per nostril); 100 µg per dosing day (50 µg per nostril); placebo (acetate buffer). The drug is delivered by Aptar Unidose nasal atomizer.
  - **Registry primary outcomes:** number of patients with AEs; change in Total Nasal Symptom Score (TNSS); change from baseline in [18F]PBR06 TSPO-PET at 12 weeks ("after Cycle 4 at the PET sub-study site").
  - **Registry secondary outcomes:** EDSS, MSFC-4 and MFIS.
  - **Eligibility:** ages 18–75, non-active SPMS for 2 years.
  - **Sites (8):** Yale (North Haven), Johns Hopkins, BWH, Neurology Center of New England (Foxborough), UMass (Worcester), University at Buffalo, Weill Cornell, and Thomas Jefferson.
  - Source: [ClinicalTrials.gov API v2, NCT06292923 (last update posted 2026-11-12; accessed 2026-12-02)](https://clinicaltrials.gov/study/NCT06292923).
- **Company-reported design and flow:**
  - Patients were randomized at 8 U.S. sites to placebo (n=18), 50 µg (n=19) or 100 µg (n=11).
  - Treatment was 12 weeks, given as four consecutive 3-week cycles.
  - The primary endpoints were safety/tolerability and change in microglial activation on [18F]PBR06 TSPO-PET. Secondary endpoints were MFIS and EDSS.
  - Sources: [SEC 6-K Ex.99.1, "Tiziana Announces Positive Topline Results from Phase 2a INFORM-MS Trial of Intranasal Foralumab in Non-Active Secondary Progressive Multiple Sclerosis", 2026-11-02](https://www.sec.gov/Archives/edgar/data/1723069/000121390026114650/ea031046501ex99-1.htm).
  - The KOL deck's participant flow shows **67 screened and 48 randomized**. Evaluable PET pairs were 15/18 (placebo), 15/19 (50 µg) and 10/11 (100 µg), 40 in total. MFIS pairs were 17/18/11 and EDSS 18/18/11. Source: [SEC 6-K Ex.99.2, "INFORM-MS … KOL Call November 9th 2026" (slide deck), 2026-11-09](https://www.sec.gov/Archives/edgar/data/1723069/000121390026117429/ea031145701ex99-2.htm).
- **The 100 µg arm was not given equal weight.**
  - The company calls 100 µg "exploratory" and says "fewer patients (n=11) were enrolled in this arm to meet study timelines".
  - It describes 50 µg as "the dose for which this arm was powered for statistical significance".
  - Source: [SEC 6-K Ex.99.1, "Tiziana KOL Call Highlights Consistency Between Positive Phase 2a INFORM-MS Topline Results and Longer-Term Clinical Benefits…", 2026-11-09](https://www.sec.gov/Archives/edgar/data/1723069/000121390026117429/ea031145701ex99-1.htm).
- **Site rollout and enrollment milestones (incidental timing):**
  - The Phase 2 was expanded with new sites in Dec 2024. Site dosing then started at Yale (2025-03-25), Johns Hopkins (2025-04-02), UMass (2025-04-23) and Weill Cornell (2025-06-13), per Tiziana 6-K titles. Source: [SEC EDGAR filing index for Tiziana (CIK 1723069), 6-Ks dated 2024-12-04 to 2025-06-13](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001723069&type=6-K).
  - Enrollment completed on 2026-05-21 (topline then guided to "late Q3 2026"). Source: [SEC 6-K Ex.99.1, "Tiziana Fully Enrolls its Phase 2 Placebo Controlled Multiple Sclerosis Trial", 2026-05-21](https://www.sec.gov/Archives/edgar/data/1723069/000121390026059919/ea029182901ex99-1.htm).
  - The last patient received a first dose on 2026-06-25. That release described "up to 48 patients" and planned a topline presentation at the October 2026 ACTRIMS-ECTRIMS meeting. Source: [SEC 6-K Ex.99.1, "Tiziana Announces Last Patient Successfully Dosed in its Phase 2 INFORM-MS trial", 2026-06-25](https://www.sec.gov/Archives/edgar/data/1723069/000121390026071738/ea029591501ex99-1.htm).
  - The H1 2026 interim report says the last patient's first dose was "in July 2026". Source: [SEC 6-K Ex.99.1, "Update and Interim Results for the Six Months Ended June 30, 2026", 2026-10-16](https://www.sec.gov/Archives/edgar/data/1723069/000121390026110270/ea030885001ex99-1.htm).
  - The last patient's last visit was announced on 2026-09-21 (48 patients). Source: [SEC 6-K Ex.99.1, "Tiziana Announces Last Patient Completes Last Visit in Phase 2a INFORM-MS Trial", 2026-09-21](https://www.sec.gov/Archives/edgar/data/1723069/000121390026101635/ea030608701ex99-1.htm).
- **Open-label extension NCT06890923** ("An Open Label, Multicenter Study of Nasal Foralumab in Non-Active SPMS Patients"; org ID "IND 134155"):
  - Start 2025-03-04, with an estimated 55 participants.
  - Dosing is 50 µg per dosing day (25 µg per nostril) on Monday, Wednesday and Friday for 2 weeks, then 1 week off.
  - Primary endpoints are safety/tolerability from Day 1 to Day 169. Secondary endpoints are PROMIS Fatigue, EDSS and MSFC-4.
  - The only listed site is BWH.
  - The status reads "RECRUITING", but the record has not been updated since 2025-06-06 and its estimated primary completion of 2026-04-30 has passed, so it is stale.
  - Sources: [ClinicalTrials.gov NCT06890923 (last update 2025-06-06)](https://clinicaltrials.gov/study/NCT06890923); [Yale Medicine TILS-022 listing](https://medicine.yale.edu/trial/tils-022/).
- **Intermediate-size expanded access NCT06802328** (org ID 161148):
  - Dose is 50 µg per dosing day, given on Days 1, 3 and 5 of weeks 1–2 of each 3-week cycle, with the Day 1 dose supervised.
  - Eligibility: ages 25–75; no relapses for 2 years; EDSS 2.5–7.5; failed standard of care with continued decline for at least 6 months.
  - The site is BWH and the status is "AVAILABLE".
  - Source: [ClinicalTrials.gov NCT06802328 (last update 2025-06-06)](https://clinicaltrials.gov/study/NCT06802328).
  - 14 patients had been dosed by Oct 2026. Source: [SEC 6-K Ex.99.1, "Tiziana Doses Last Patient in Phase 2 Trial of Intranasal Foralumab for Mild Alzheimer's Disease", 2026-10-16](https://www.sec.gov/Archives/edgar/data/1723069/000121390026110008/ea030884501ex99-1.htm).
- **PET imaging protocol behind the expanded-access data:** NCT02649985, a BWH study run by Tarun Singhal. It includes a "Multiple Sclerosis Foralumab" arm with [F-18]PBR06 PET at baseline, 3 months and 6 months, and targets an estimated 250 participants across MS, AD and controls. Source: [ClinicalTrials.gov NCT02649985 (last update 2026-01-28)](https://clinicaltrials.gov/study/NCT02649985).
- **Withdrawn:** NCT05029609 (TILS-015), a Phase 1b double-blind multiple-ascending-dose study of nasal foralumab in PPMS/SPMS. It planned 4 groups of 9 active plus 3 placebo patients for 14 days. It was withdrawn "due to business reasons", with the last update on 2022-03-03. Source: [ClinicalTrials.gov NCT05029609](https://clinicaltrials.gov/study/NCT05029609).

**B. Intranasal foralumab: early Alzheimer's disease**
- **Registry record NCT06489548:** "Assessment of Foralumab Safety and Modulation of Microglial Activation Evaluated by PET Imaging in Patients With Early Symptomatic Alzheimer's Disease".
  - **Sponsor:** Brigham and Women's Hospital, with Tiziana as collaborator. The responsible party is Gad A. Marshall, MD. The org ID is 2023P003329.
  - **Design:** randomized, parallel, double-blind, with an estimated enrollment of **16**.
  - **Arms:** Arm A is 100 µg per dosing day versus placebo, and Arm B is 50 µg versus placebo. Dosing is three times a week for 2 weeks, then a week off, repeated over 4 cycles, for 3 months of treatment.
  - **Primary outcomes:** AEs, drug versus placebo (to 20 weeks); [18F]PBR06 PET (to 20 weeks); and the blood CD4/CD8 memory/naive ratio (12 weeks).
  - **Eligibility:** ages 60–85; MMSE 20–30; CDR 0.5–1; an LM-IIa memory cutoff; and an amyloid-positive PET.
  - **Site:** a single site, the BWH Center for Alzheimer Research and Treatment.
  - **Dates:** start 2025-09-16 (actual); estimated primary completion 2026-06; estimated completion 2026-12.
  - **Missing from the record:** it does not mention lecanemab or donanemab.
  - Source: [ClinicalTrials.gov NCT06489548 (last update 2026-02-12)](https://clinicaltrials.gov/study/NCT06489548).
- **Company description:** a "Phase 2 randomized, placebo-controlled clinical trial in patients with early Alzheimer's disease" testing foralumab "both as monotherapy and in combination with FDA-approved anti-amyloid therapies, lecanemab (Leqembi®) or donanemab". The first patient was dosed on 2025-12-17. Source: [SEC 6-K Ex.99.1, "Tiziana Life Sciences Doses First Patient in Phase 2 Alzheimer's Clinical Trial", 2025-12-17](https://www.sec.gov/Archives/edgar/data/1723069/000121390025122553/ea027004801ex99-1_tiziana.htm).
- **Last patient dosed:** the last patient began dosing on 2026-10-16. The company calls this milestone "complet[ing] enrollment". Topline is "anticipated to be announced in Q1 2027". Key endpoints are TSPO-PET, cognitive function and fluid amyloid/tau biomarkers. Source: [SEC 6-K Ex.99.1, 2026-10-16](https://www.sec.gov/Archives/edgar/data/1723069/000121390026110008/ea030884501ex99-1.htm).
- **No other AD trial found:** a ClinicalTrials.gov search for "foralumab" (intervention and term), pulled 2026-12-02, returned no other foralumab AD trial. Source: [ClinicalTrials.gov API v2 search](https://clinicaltrials.gov/api/v2/studies?query.intr=foralumab).
- **NIH funding:** NIH/NIA awarded a $4M grant to Howard Weiner at BWH to study nasal anti-CD3 in AD, covering preclinical and ultimately clinical work. Source: [SEC 6-K Ex.99.1, "Tiziana Life Sciences Announces $4 Million Grant Awarded by National Institutes of Health to Study Anti-CD3 in Alzheimer's Disease", 2024-09-19](https://www.sec.gov/Archives/edgar/data/1723069/000121390024080025/ea021501101ex99-1_tiziana.htm).

**C. Intranasal foralumab: multiple system atrophy (MSA)**
- **Registry record NCT06868628 (TILS-025):** "A Phase 2a Study to Evaluate Microglial Activation, Safety, and Clinical Effects of Foralumab Nasal in Patients With MSA", sponsored by Tiziana.
  - **Design:** single-group and open-label, with an **estimated enrollment of 5**.
  - **Phases:** "a 6-month observational lead-in phase followed by a 6-month open-label treatment phase", with eight 3-week cycles (three times a week for 2 weeks, then a week off).
  - **Primary outcomes:** change from screening to Month 6 in total MDS-UMSARS, and change in [F-18]PBR06 TSPO retention (whole brain and regions of interest) at 6 months.
  - **Secondary outcomes:** MDS-UMSARS Part III; the proportion with ≥30% improvement; COMPASS-31; MSA-QoL; and whole-brain, putamen, cerebellar, pontine and midbrain volume changes.
  - **Eligibility:** clinically established or probable MSA (2022 MDS criteria), ages 30–85.
  - **Site:** a single site, BWH.
  - **Dates:** start 2025-05-19; estimated primary completion 2027-04-01.
  - Source: [ClinicalTrials.gov NCT06868628 (last update 2026-06-10)](https://clinicaltrials.gov/study/NCT06868628).
- **IND clearance** was announced on 2025-08-11. Source: [SEC 6-K Ex.99.1, "Tiziana Life Sciences Phase 2 IND for Multiple System Atrophy", 2025-08-11](https://www.sec.gov/Archives/edgar/data/1723069/000121390025073993/ea025261401ex99-1_tiziana.htm).
- **First participant** was dosed at BWH on 2025-08-14. The company said the FDA classifies MSA as an orphan disease affecting about 15,000–50,000 people in the U.S. Source: [SEC 6-K Ex.99.1, "Tiziana Life Sciences Doses First Patient in Phase 2a Trial of Intranasal Foralumab for Multiple System Atrophy", 2025-08-14](https://www.sec.gov/Archives/edgar/data/1723069/000121390025076077/ea025325501ex99-1_tiziana.htm).
- **Investigators:** the PI is Vikram Khurana, MD, PhD, and the study runs "within the MyTrial Program at Brigham and Women's Hospital". Source: [SEC 6-K Ex.99.1, "Tiziana Life Sciences Announces Positive Results from Phase 2 Study of Nasal Foralumab in Multiple System Atrophy (MSA)", 2026-11-30](https://www.sec.gov/Archives/edgar/data/1723069/000121390026124655/ea031386701ex99-1.htm).

**D. Intranasal foralumab: ALS**
- **Registry record NCT07688239 (TILS-ALS-01):** "A Phase 2a Randomized, Double-Blind Study to Evaluate the Safety, Biomarker Activity, and Microglial Activation of Nasal Foralumab in Patients With ALS".
  - **Status and dates:** ENROLLING_BY_INVITATION; start 2026-09-23; estimated primary completion 2027-07; estimated completion 2027-11.
  - **Design:** quadruple-masked, with an **estimated enrollment of 44**.
  - **Primary outcomes:** safety (treatment-emergent AEs at 12 and 24 weeks) and tolerability (percentage completing 12 or 24 weeks).
  - **Secondary outcomes (12 weeks):** blood Tregs and functional T-cell markers, single-cell RNA sequencing, and NfL.
  - **Sites:** MGH (Boston), Northwestern, the University of Minnesota and Nova Southeastern.
  - Source: [ClinicalTrials.gov NCT07688239 (last update 2026-10-28)](https://clinicaltrials.gov/study/NCT07688239).
- **Company description:**
  - Population: 44 participants with early ALS (≤24 months from symptom onset, SVC ≥65%, NfL ≥40 pg/mL).
  - Randomization 3:1; a 12-week randomized controlled period followed by a 12-week active extension.
  - Primary endpoint: safety and tolerability. Secondary and exploratory endpoints: immune measures (Tregs and T-cell subsets), NfL, and TSPO-PET/MRI.
  - Investigators: Suma Babu (PI of Healey ALS MyMatch) and James Berry.
  - Funding: co-funded by the ALS Association's Hoffman ALS Clinical Trial Awards Program.
  - The first three participants were dosed by 2026-09-28.
  - Source: [SEC 6-K Ex.99.1, "Tiziana Life Sciences Announces First Participants Dosed in ALS BANYAN Clinical Trial of Intranasal Foralumab", 2026-09-28](https://www.sec.gov/Archives/edgar/data/1723069/000121390026103735/ea030682901ex99-1.htm).
- **Earlier milestones:**
  - ALS Association grant: 2024-11-19. When announced, it was described as funding a 20-patient trial of two doses (search summary). Sources: [SEC 6-K title, 2024-11-19](https://www.sec.gov/Archives/edgar/data/1723069/000121390024099821/ea022176701ex99-1_tiziana.htm); [ALS News Today, Nov 2024](https://alsnewstoday.com/news/tiziana-wins-funding-small-clinical-trial-als-intranasal-foralumab/).
  - IND submitted: 2025-03-04. Source: [SEC 6-K Ex.99.1, "Tiziana Life Sciences Files Investigational New Drug Application with FDA for ALS Phase 2 Clinical Trial", 2025-03-04](https://www.sec.gov/Archives/edgar/data/1723069/000121390025019742/ea023301601ex99-1_tiziana.htm).
  - Accepted into Healey ALS MyMatch: 2025-11-25. Source: [SEC 6-K, 2025-11-25](https://www.sec.gov/Archives/edgar/data/1723069/000121390025114407/ea026711201ex99-1_tiziana.htm).

**E. Oral foralumab and other withdrawn foralumab studies**
- **NCT03291249 (TZLS-0401-001):** a randomized, placebo-controlled, triple-blind Phase 2a of oral foralumab (0.5, 2.5 or 5.0 mg daily for 30 days, with omeprazole) in NASH with T2DM. It was withdrawn "Due to MOH request", with 0 enrolled; last update 2019-09-12. Source: [ClinicalTrials.gov NCT03291249](https://clinicaltrials.gov/study/NCT03291249).
- **NCT05028946 (TILS-014):** a Phase 1b multiple-ascending-dose study of oral enteric-coated foralumab capsules (4 cohorts, 5 days a week for 2 weeks) in Crohn's disease (CDAI 220–450, SES-CD ≥3). It was withdrawn "For business reasons", with 0 enrolled; last update 2022-10-20. Source: [ClinicalTrials.gov NCT05028946](https://clinicaltrials.gov/study/NCT05028946).
- **Stale 20-F language on Crohn's:** the FY2025 20-F still says a Phase 1b in Crohn's was "initiated" with "completion targeted for the fourth quarter of 2022". It also says oral enteric-coated capsules were "well-tolerated at all doses tested … even at the highest dose of 5 mg" in healthy volunteers. Source: [SEC 20-F FY2025, 2026-05-01](https://www.sec.gov/Archives/edgar/data/1723069/000121390026051015/ea0287936-20f_tiziana.htm).
- **NCT04983446 (TILS-016):** a Phase 2 in hospitalized severe COVID-19 comparing intranasal foralumab 100 µg (50 µg per nostril) with placebo 1:1, quadruple-masked. It was withdrawn "due to business reasons", with 0 enrolled; last update 2022-10-19. Source: [ClinicalTrials.gov NCT04983446](https://clinicaltrials.gov/study/NCT04983446).
- **Aspirational indications in the 20-F:** intranasal foralumab for T1D, Long COVID and "rare Orphan pediatric diseases when funding becomes available". Source: [SEC 20-F FY2025](https://www.sec.gov/Archives/edgar/data/1723069/000121390026051015/ea0287936-20f_tiziana.htm).
- **Long COVID:**
  - A preclinical study was "nearing completion" in Feb 2025. Source: [SEC 6-K Ex.99.1, "Tiziana Life Sciences Announces Long Covid Study to Complete in Second Quarter", 2025-02-25](https://www.sec.gov/Archives/edgar/data/1723069/000121390025016791/ea023206601ex99-1_tiziana.htm).
  - In Apr 2026, independent academic collaborators posted bioRxiv data showing that intranasal anti-CD3 attenuated Long COVID neuroinflammation in a preclinical model. Source: [SEC 6-K, 2026-04-16](https://www.sec.gov/Archives/edgar/data/1723069/000121390026044318/ea028661701ex99-1.htm); [SEC 6-K Ex.99.1, H1 2026 interim, 2026-10-16](https://www.sec.gov/Archives/edgar/data/1723069/000121390026110270/ea030885001ex99-1.htm).
- **Other preclinical press releases:** spinal cord injury (2025-01-24 and 2025-09-15), aging-related cognition (2026-04-01), and Ozempic plus nasal anti-CD3 for obesity (2024-10-30). Source: [SEC EDGAR 6-K list for CIK 1723069](https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001723069&type=6-K).
- **Saudi MOU:** on 2026-09-17 Tiziana signed an MOU with the King Abdullah International Medical Research Center (Saudi Arabia) to collaborate on a clinical trial of a foralumab-based combination; the details were not fully read. Source: [SEC 6-K Ex.99.1, 2026-09-17](https://www.sec.gov/Archives/edgar/data/1723069/000121390026100742/ea030581601ex99-1.htm).

**F. TZLS-501 (fully human anti-IL-6R mAb)**
- **Sept 2025 decision to advance:** Tiziana said it would advance TZLS-501, a mAb that targets both membrane-bound and soluble IL-6R, citing Novartis's ~$1.4B acquisition of Tourmaline Bio. It plans to pursue non-dilutive funding while keeping foralumab as the lead. Source: [SEC 6-K Ex.99.1, "Tiziana to Advance TZLS-501 - Its Fully Human IL-6R Monoclonal Antibody", 2025-09-25](https://www.sec.gov/Archives/edgar/data/1723069/000121390025091383/ea025874101ex99-1_tiziana.htm).
- **Dec 2025 spin-out plan:** Tiziana "intends to develop … TZLS-501 … via a spinout into a separate publicly traded company". Shareholders would receive shares through a distribution in specie, with a record date "to be announced" and shareholder approval required. TZLS-501 remains a Tiziana asset until then. Source: [SEC 6-K Ex.99.1, "Tiziana Life Sciences Plans to Spinout IL-6 Asset into Separate Listed Company", 2025-12-02](https://www.sec.gov/Archives/edgar/data/1723069/000121390025116941/ea026808101ex99-1_tiziana.htm).
- **Development status in the 20-F:** cGMP drug substance and drug product for SSc-ILD are complete, and "an IND to conduct a Phase 1 clinical trial was submitted in December 2021". TZLS-501 direct R&D spend was $3.785M in 2022, $0.355M in 2023, −$0.176M in 2024 and $0.052M in 2025. Source: [SEC 20-F FY2025, 2026-05-01](https://www.sec.gov/Archives/edgar/data/1723069/000121390026051015/ea0287936-20f_tiziana.htm).

**G. Milciclib (pan-CDK inhibitor; formerly PHA-848125AC)**
- **HCC Phase 2a (NCT03109886):** single-arm, 31 enrolled, at 100 mg/day, 4 days on and 3 off, for 12 weeks. The primary endpoint was overall safety. Completed (primary completion 2019-05-16; completion 2019-06-20) at 14 sites in Greece, Israel and Italy. Source: [ClinicalTrials.gov NCT03109886](https://clinicaltrials.gov/study/NCT03109886).
- **Thymic tumour Phase 2s (originally Nerviano studies, now listed under Tiziana):** NCT01011439 (thymic carcinoma, n=72) and NCT01301391 (B3 thymoma/thymic carcinoma, n=30). Both are TERMINATED, with remaining patients moved to "nominal therapeutic use" at INT Milano, and results are posted. Sources: [ClinicalTrials.gov NCT01011439](https://clinicaltrials.gov/study/NCT01011439); [NCT01301391](https://clinicaltrials.gov/study/NCT01301391).
- **NSCLC Phase 2 (NCT05651269, TILS-020):** milciclib plus gemcitabine in non-G12C KRAS-mutant NSCLC, single-arm, 28 estimated. Status is "UNKNOWN": the record has not been updated since 2022-12-15, and the planned start was 2023-03-15. Source: [ClinicalTrials.gov NCT05651269](https://clinicaltrials.gov/study/NCT05651269).
- **Spend:** milciclib direct R&D was $111k in 2022, $80k in 2023, $197k in 2024 and −$15k in 2025. Source: [SEC 20-F FY2025](https://www.sec.gov/Archives/edgar/data/1723069/000121390026051015/ea0287936-20f_tiziana.htm).
- **HCC results:** 28 of 31 patients were evaluable, and the clinical benefit rate was 61% (ASCO 2020 abstract) (search summary). Source: [Targeted Oncology, "Milciclib shows early clinical benefit in previously treated HCC", 2020](https://www.targetedonc.com/view/milciclib-shows-early-clinical-benefit-in-previously-treated-hcc).

**H. Corporate context (incidental)**
- **R&D by program:** foralumab direct R&D was $10.235M in 2025, versus $5.163M in 2024. Source: [SEC 20-F FY2025](https://www.sec.gov/Archives/edgar/data/1723069/000121390026051015/ea0287936-20f_tiziana.htm).
- **Cash:** $4.0M at 2025-12-31, $3.2M at 2026-06-30 and $3.9M at 2026-10-16. Source: [SEC 6-K Ex.99.1, H1 2026 interim, 2026-10-16](https://www.sec.gov/Archives/edgar/data/1723069/000121390026110270/ea030885001ex99-1.htm).
- **Going concern:** the auditors (PKF Littlejohn LLP) included a going-concern emphasis of matter. Source: [SEC 20-F FY2025](https://www.sec.gov/Archives/edgar/data/1723069/000121390026051015/ea0287936-20f_tiziana.htm).
- **Related-party holdings:** Tiziana holds shares of Accustem Sciences Inc. and OKYO Pharma, both related parties. Source: [SEC 20-F FY2025](https://www.sec.gov/Archives/edgar/data/1723069/000121390026051015/ea0287936-20f_tiziana.htm).

### Inferences
- **Correlated risk.** All live clinical programs share one molecule, one route, one dose (50 µg is now the stated preferred dose) and the same BWH investigator and PET group. A safety finding or a failure to replicate the PET signal would therefore propagate across all of them.
- **Three of four programs are tiny or single-site:** AD has n=16 at one site, MSA has n=5 at one site, and the na-SPMS extension and expanded-access program run at one site.
- **ALS is the most robustly designed of the remaining trials** (n=44, 4 sites, quadruple-blind), but its primary endpoint is safety only.
- **Mismatches between company language and registry records** should be flagged to readers:
  - INFORM-MS: 54 "actual" in the registry versus 48 randomized per the company.
  - AD: Tiziana describes "its" placebo-controlled trial with lecanemab/donanemab combination arms, while the registry shows a BWH-sponsored 16-patient study with no anti-amyloid arms. ESTIMATE: "in combination" most likely means patients on background anti-amyloid therapy were allowed, rather than separately randomized combination arms.
  - Tiziana's "completes enrollment" wording for AD versus the registry's "RECRUITING" status as of the last update in Feb 2026.
- **INFORM-MS enrollment pace (ESTIMATE).** Start 2023-11-15 to enrollment completion 2026-05-21 is about 30 months for 48 randomized, or about 1.6 patients per month. Most sites were activated only in 2025, so the true rate per site-month was low but cannot be calculated precisely.
- **Non-core assets.** Milciclib and oral foralumab are effectively abandoned (R&D around zero; trials withdrawn or unknown). TZLS-501's patent family expires in 2029 (section 5), which caps its value unless the newer filings issue.

### Gaps
- What the 6-K/A filed alongside the topline on 2026-11-02 (acc. 0001213900-26-114712) changed; only the signature block was captured. [SEC 6-K/A](https://www.sec.gov/Archives/edgar/data/1723069/000121390026114712/ea0310476-6ka1_tiziana.htm).
- The reason INFORM-MS shows "54 ACTUAL" (possibly enrolled including run-in or screen failures); ClinicalTrials.gov history-of-changes was not accessible.
- The AD randomization ratio and the actual number enrolled; whether combination with anti-amyloid therapy is a randomized factor.
- Full terms of the Saudi KAIMRC MOU; whether the TZLS-501 spin-out record date or shareholder vote has occurred (nothing found in 2026 6-K titles).
- UNVERIFIED-PRIOR: foralumab was originally Novimmune's NI-0401, tested IV in Crohn's disease (Phase 1/2a; van der Woude et al., Inflamm Bowel Dis 2010).

## 2. Clinical data for foralumab to date (Phase 1, COVID-19, expanded access, randomized data incl. 2025–2026 readouts)

### Takeaway
The only randomized, placebo-controlled efficacy-type dataset is INFORM-MS: 48 randomized, 12 weeks, company-reported and not peer-reviewed. Its PET result at 50 µg versus placebo:
- Covariate-adjusted ANCOVA: white-matter SUVR difference −0.0231 (95% CI −0.0416 to −0.0046), p=0.0168.
- With fewer covariates: p=0.0394.
- In practical terms, n=15 versus 15 evaluable PET pairs.

The 100 µg arm (n=11) showed no PET effect, EDSS did not change, and the fatigue improvements are within-arm paired tests with "no treatment-versus-placebo comparison implied".

Everything else is small and open-label:
- 10–14 na-SPMS expanded-access patients, with one peer-reviewed paper; the company compares them with HERCULES arms in an external, unmatched comparison.
- One moderate-AD case report.
- 3 evaluable MSA patients.
- A 39-patient COVID-19 pilot.
- A 27-subject healthy-volunteer Phase 1.

Cumulative safety is 48.1 patient-years with no drug-related SAEs.

### Cited Findings

**Phase 1 nasal study in healthy volunteers: randomized, peer-reviewed**
- **Registry (NCT06879067; org ID "134155", the nasal foralumab IND number):**
  - Randomized, triple-blind, 27 enrolled.
  - Arms: 10, 50 or 250 µg daily for 5 days, or placebo (acetate buffer).
  - Primary outcomes: safety and "immune effect" from Day 1 to Day 30.
  - Site: Ann Romney Center for Neurologic Diseases, Boston.
  - Dates: start 2018-11-12; primary completion 2019-07-23.
  - Registered retrospectively: first posted 2025-03-17.
  - Source: [ClinicalTrials.gov NCT06879067](https://clinicaltrials.gov/study/NCT06879067).
- **Published results:** all doses were well tolerated with no cytokine release syndrome. Immune effects were seen mainly at 50 µg: fewer CD8+ effector memory cells and more naive T cells. The company proposed 50–150 µg for development (search summary). Sources: [Frontiers in Immunology (PMC9727230), Nov 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9727230); [MS News Today, 2021-06-01](https://multiplesclerosisnewstoday.com/news-posts/2021/06/01/nasal-foralumab-safe-produced-immune-modulating-effects-healthy-volunteers-phase-1-trial).

**Oral formulation in healthy volunteers**
- Enteric-coated capsules were "well-tolerated at all doses tested … even at the highest dose of 5 mg". This is a company statement, not peer-reviewed. Source: [SEC 20-F FY2025](https://www.sec.gov/Archives/edgar/data/1723069/000121390026051015/ea0287936-20f_tiziana.htm).

**COVID-19 pilot, Brazil: peer-reviewed, open-label**
- **Design:** 39 outpatients at Santa Casa de Misericordia de Santos in three groups: no foralumab, foralumab plus dexamethasone, or foralumab alone. Foralumab was 100 µg/day for 10 days.
- **Results:** IL-6 and CRP were lower with foralumab alone, chest-CT infiltrates cleared faster, and there were no severe AEs.
- **Sponsor role:** Tiziana supplied drug and funding but did not take part in the statistical analysis.
- (search summary) Sources: [Frontiers in Immunology, Moreira et al., 2021-08-12](https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2021.709861/full); [PMC8406802](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8406802/).

**na-SPMS expanded access (BWH): open-label**
- **Jun 2024:** a "Six-Month Qualitative Improvement in Neuroimaging in 80% of Multiple Sclerosis" expanded-access patients (company title). Source: [SEC 6-K, 2024-06-06](https://www.sec.gov/Archives/edgar/data/1723069/000121390024050211/ea020744501ex99-1_tiziana.htm).
- **Jan 2026 peer-reviewed paper:** Chitnis, Singhal et al., Neurol Neuroimmunol Neuroinflamm 2026;13:e200543 (doi 10.1212/NXI.0000000000200543).
  - Patients: 10 na-SPMS patients progressing on B-cell therapy, treated for at least 6 months.
  - PET: 5 of 6 (83%; 95% CI 44–97%) showed qualitative [18F]PBR06 reductions at 3 and 6 months (search summary).
  - Authors' caveat: "an unblinded open-label study".
  - Sources: [Neurology: N2 article](https://www.neurology.org/doi/10.1212/NXI.0000000000200543); [SEC 6-K, 2026-01-20](https://www.sec.gov/Archives/edgar/data/1723069/000121390026005487/ea027333401ex99-1_tiziana.htm).
- **KOL slide summarizing the same paper:**
  - No treatment-related toxicities and no anti-drug antibodies.
  - TSPO-PET: 8 of 10 reduced at 3 months.
  - Fatigue: 7 of 10 improved at 6 months.
  - EDSS: 10 of 10 stabilized at 6 months, and 3 of 4 improved at 12 months.
  - Source: [SEC 6-K Ex.99.2, 2026-11-09](https://www.sec.gov/Archives/edgar/data/1723069/000121390026117429/ea031145701ex99-2.htm).
- **CSF biomarker poster (late-breaking):**
  - 10 patients with 14 paired PET evaluations.
  - Nasal foralumab "downregulates CSF inflammation and upregulates CSF neuroprotective proteomic pathways", which correlated with PET.
  - Presented by BWH investigators.
  - Source: [SEC 6-K Ex.99.1, 2026-02-25](https://www.sec.gov/Archives/edgar/data/1723069/000121390026020114/ea027831601ex99-1.htm).
- **May 2026 update (14 patients, data to Mar 2026):**
  - No new safety signals.
  - A "favorable trend" toward reduced confirmed disability progression.
  - 9 of 14 (64%) improved MFIS by at least 4 points.
  - A figure plots cumulative disability-progression events against the **placebo and tolebrutinib arms of HERCULES** (NEJM, doi 10.1056/NEJMoa2415988), showing "only a single event" with foralumab.
  - Company caveat: the expanded-access data "are not statistically significant and represent a trend analysis only".
  - Source: [SEC 6-K Ex.99.1, "Tiziana Announces New Positive Clinical Data for Intranasal Foralumab in Non-Active Secondary Progressive Multiple Sclerosis", 2026-05-19](https://www.sec.gov/Archives/edgar/data/1723069/000121390026058715/ea029148001ex99-1.htm).
- **Longer-term follow-up (up to about 3 years):** one patient had sustained disability worsening, and 2 had clinically meaningful fatigue worsening (search summary). Source: [MS News Today, "Long-term data back safety of experimental nasal spray for MS", 2026-12-02](https://multiplesclerosisnewstoday.com/news-posts/2026/12/02/long-term-data-back-safety-experimental-nasal-spray-ms).

**INFORM-MS randomized Phase 2a topline (2026-11-02): company-reported, not peer-reviewed**
- **PET primary endpoint (from the 6-K text):**
  - Analysis: "In an ANCOVA, assessing all patients who had analyzable PET scans (n=40), adjusting for baseline white-matter/global-brain SUV ratio (SUVR), TSPO binding affinity, baseline [EDSS], timed 25-foot walk (T25FW), recruiting center, and scanner-pair category".
  - Result: "the globally normalized White Matter SUVR adjusted treatment difference was -0.0231 (-0.0416 to -0.0046 95% CI) … (p=0.0168)".
  - Sensitivity: "The 50 µg finding was also significant in the model without EDSS and T25FW adjustment (p = 0.0394)."
  - 100 µg: "no statistically significant difference in PET … (n=11)".
  - Source: [SEC 6-K Ex.99.1, 2026-11-02](https://www.sec.gov/Archives/edgar/data/1723069/000121390026114650/ea031046501ex99-1.htm).
- **Safety (co-primary):**
  - All 48 completed treatment, with no deaths, no discontinuations due to AEs and no study-drug-related SAEs.
  - TEAEs occurred in 15 of 18 (83.3%) on placebo versus 23 of 30 (76.7%) on foralumab.
  - The most common TEAEs (≥10%) were headache, fall, nasal congestion and rhinorrhea.
  - Source: [SEC 6-K Ex.99.1, 2026-11-02](https://www.sec.gov/Archives/edgar/data/1723069/000121390026114650/ea031046501ex99-1.htm).
- **MFIS fatigue (secondary):**
  - Mean change was −6.17 at 50 µg and −7.18 at 100 µg, versus −3.12 on placebo.
  - The p-values (0.035 and 0.040) are "compared with each treatment group's own baseline". The deck's footnote reads: "p < 0.05 is a within-arm paired t-test; no treatment-versus-placebo comparison is implied".
  - The company says the trial was "not powered to demonstrate definitive changes in clinical parameters such as fatigue".
  - Sources: [SEC 6-K Ex.99.1, 2026-11-02](https://www.sec.gov/Archives/edgar/data/1723069/000121390026114650/ea031046501ex99-1.htm); [SEC 6-K Ex.99.2, 2026-11-09](https://www.sec.gov/Archives/edgar/data/1723069/000121390026117429/ea031145701ex99-2.htm).
- **EDSS:** "We did not see any changes in the EDSS secondary endpoint over the 3-month treatment duration." Source: [SEC 6-K Ex.99.1, 2026-11-02](https://www.sec.gov/Archives/edgar/data/1723069/000121390026114650/ea031046501ex99-1.htm).
- **Not reported:** TNSS and MSFC-4, though both are pre-specified in the registry. Source: [ClinicalTrials.gov NCT06292923](https://clinicaltrials.gov/study/NCT06292923) compared with the 2026-11-02 6-K.
- **Investigators:** Tanuja Chitnis (BWH) is the INFORM-MS PI. Tiziana says nasal foralumab was developed "based on discoveries in the laboratory of Howard L. Weiner". Source: [SEC 6-K Ex.99.1, 2026-11-02](https://www.sec.gov/Archives/edgar/data/1723069/000121390026114650/ea031046501ex99-1.htm).
- **Market reaction:** the stock fell on the news (search summary). Source: [RTTNews, "Tiziana Eyes Next Foralumab Milestones After Positive Progressive MS Data; Stock Down", Nov 2026](https://www.rttnews.com/3707271/tiziana-eyes-next-foralumab-milestones-after-positive-progressive-ms-data-stock-down.aspx).

**Alzheimer's expanded access (single patient)**
- First moderate-AD patient dosed on 2024-12-17.
- PET showed reduced microglial activation (2025-05-09).
- Published in Clinical Nuclear Medicine (company 6-K, 2025-05-15).
- An immunologic analysis followed (2025-07-21).
- Sources: [SEC 6-K, 2024-12-17](https://www.sec.gov/Archives/edgar/data/1723069/000121390024109499/ea022503301ex99-1_tiziana.htm); [SEC 6-K, 2025-05-09](https://www.sec.gov/Archives/edgar/data/1723069/000121390025041210/ea024152401ex99-1_tiziana.htm); [SEC 6-K, 2025-05-15](https://www.sec.gov/Archives/edgar/data/1723069/000121390025043694/ea024234401ex99-1_tiziana.htm).
- The case-report authors call for "additional cases and PET analytical approaches" (search summary). Source: [Drug Development & Delivery, 2025-05-09](https://drug-dev.com/tiziana-life-sciences-announces-significant-reduction-in-microglia-activation-in-pet-scan-of-moderate-alzheimers-patient-treated-with-intranasal-foralumab/).

**MSA open-label Phase 2a: interim, company-reported**
- **PET (2026-05-14 and 2026-07-31):**
  - Initial results came from 2 patients.
  - The third patient showed "up to 34% reduction in [SUV] and 26% reduction in [SUVR]" in the basal ganglia and cerebellar white matter. The first two showed up to about 35% (SUV) and 24% (SUVR).
  - Sources: [SEC 6-K, 2026-05-14](https://www.sec.gov/Archives/edgar/data/1723069/000121390026056213/ea029079901ex99-1.htm); [SEC 6-K Ex.99.1, 2026-07-31](https://www.sec.gov/Archives/edgar/data/1723069/000121390026083604/ea030002401ex99-1.htm).
- **2026-11-30, three evaluable patients (F01, F02, F07) at 50 µg:**
  - **UMSARS:** annualized progression in treatment months 3–6 versus months 0–3 went from +44.52 to +5.03, +31.31 to +19.88, and +37.17 to +16.75 points/year. These were "benchmarked against observational natural history data from approximately 200 MSA patients".
  - **Regional SUVR change:**

    | Patient | Basal ganglia | Cerebellum |
    |---|---|---|
    | F01 | −22.1% | −20.2% |
    | F02 | −15.9% | −13.6% |
    | F07 | −20.2% | −26.0% |

  - **PET versus lead-in:** the company contrasts the treated PET with "rising inflammation signals seen during the pre-treatment observation period".
  - **Blood:** Tregs increased (p<0.05); the shift to activated HLA-DR+ Tregs was p=0.00014 at 6 months; cytotoxic CD8+ cells decreased (p=0.022 at 3 months; p=0.034 at 6 months). The Treg plot pooled F01 and F02.
  - **Safety:** no drug-related SAEs.
  - **Caveat from PI Khurana:** the findings are "preliminary and need to be confirmed in a larger patient population".
  - Source: [SEC 6-K Ex.99.1, 2026-11-30](https://www.sec.gov/Archives/edgar/data/1723069/000121390026124655/ea031386701ex99-1.htm).

**ALS:** no data yet.

**Cumulative safety (DSURs filed with the FDA)**
- **Dec 2025 (7th annual DSUR):** 37.4 patient-years of cumulative exposure, no drug-related SAEs (period 2024-09-21 to 2025-09-02). Source: [SEC 6-K Ex.99.1, "Tiziana Files Annual Safety Report for Intranasal Foralumab with FDA", 2025-12-29](https://www.sec.gov/Archives/edgar/data/1723069/000121390025125813/ea027109101ex99-1_tiziana.htm).
- **Nov 2026:** **48.1 patient-years**, no drug-related SAEs, across na-SPMS, AD, MSA and ALS. Source: [SEC 6-K Ex.99.1, 2026-11-27](https://www.sec.gov/Archives/edgar/data/1723069/000121390026124334/ea031370101ex99-1.htm).

### Inferences
- **Fragility of the PET result (ESTIMATE, calculation).**
  - The upper bound of the 95% CI (−0.0046) is close to zero.
  - p rises from 0.0168 to 0.0394 when the EDSS and T25FW covariates are dropped.
  - With two dose-versus-placebo comparisons and a Bonferroni threshold of 0.025, the full model passes but the reduced model does not. Multiplicity may be moot if 50 µg was the pre-specified primary comparison; the company says the trial was "powered" for 50 µg, but the SAP was not seen.
- **Size of the PET effect (ESTIMATE).** If the baseline globally normalized WM SUVR is about 0.9–1.1 (not disclosed), −0.0231 is about a 2–2.6% relative change.
- **Fatigue between-group differences (ESTIMATE, from reported means):** −3.05 at 50 µg and −4.06 at 100 µg. Neither was tested, and the 50 µg difference is below the company's own 4-point clinical threshold.
- **PET evaluability (calculation from the deck):** 40 of 48 patients (83%) had analyzable PET pairs, 15/15/10 by arm. The 50 µg-versus-placebo comparison therefore rests on 30 patients.
- **The expanded-access comparison with HERCULES is not methodologically valid.** It sets 14 self-selected, open-label patients against a large Phase 3's arms, with different populations, follow-up and EDSS rules.
- **The dose rationale changed after the data.** The company now cites decreasing Treg induction at higher doses (HV Phase 1: 250 µg less active than 50 µg) to explain the null 100 µg arm. This is biologically plausible, but it is a post-hoc rationale for a pre-specified dose-ranging arm.
- **MSA deceleration (ESTIMATE, calculation):**
  - Within-patient slowing was about 89%, 37% and 55%.
  - The raw 3-month changes behind the annualized numbers are only about +11.1, +7.8 and +9.3 points (months 0–3) and +1.3, +5.0 and +4.2 points (months 3–6). Changes this small are within plausible rater noise.
  - Both windows are on treatment. The registry's 6-month untreated lead-in comparison was not reported in progression terms.
- **Safety accrual (calculation):** cumulative exposure grew by about 10.7 patient-years between the two DSURs (37.4 to 48.1).

### Gaps
- The INFORM-MS SAP (hierarchy and multiplicity); per-arm PET means and SDs; the 100 µg point estimate; pooled-dose results; and TNSS and MSFC-4 results.
- The AD Clinical Nuclear Medicine citation details; a full read of the N2 paper (PubMed was not reachable).
- UNVERIFIED-PRIOR: a 2023 PNAS paper from the Brazil COVID-19 cohort reported that nasal foralumab downregulated NKG7 and increased TGFB1/GIMAP7 in T cells. Novimmune's IV NI-0401 data in Crohn's disease are also unverified here.

## 3. Mechanism, strength of evidence, and criticisms

### Takeaway
The claimed mechanism has three steps: mucosal (nasal) low-dose anti-CD3 induces regulatory T cells, those Tregs traffic to the CNS, and microglial activation is dampened. It originates in Howard Weiner's BWH laboratory.

The human evidence consists of:
- consistent peripheral immune shifts (more Tregs, fewer CD8+ effector or cytotoxic cells) in healthy volunteers, the MS expanded-access program and MSA;
- TSPO-PET reductions in four settings (MS expanded access, the INFORM-MS 50 µg arm, one AD case, three MSA patients);
- CSF proteomic shifts in MS expanded-access patients.

The weaknesses:
- only one randomized dataset, which is positive at one of two doses on a surrogate;
- no clinical separation;
- most data are unblinded and come from one institution whose investigators and licensor have financial ties to Tiziana.

### Cited Findings
- **Company framing of the mechanism:** "inducing regulatory T cells that traffic to the central nervous system" to modulate neuroinflammation. Source: [SEC 6-K Ex.99.1, 2026-09-28](https://www.sec.gov/Archives/edgar/data/1723069/000121390026103735/ea030682901ex99-1.htm).
- **Weiner's dose explanation:** "Our human and animal studies have shown that induction of Tregs by nasal foralumab diminishes at higher doses due to a decreased T-cell tolerogenic signal … we currently intend to use the 50 ug dose in continuing trials." Source: [SEC 6-K Ex.99.1, 2026-11-30](https://www.sec.gov/Archives/edgar/data/1723069/000121390026124655/ea031386701ex99-1.htm).
- **Immune effects in the MS expanded-access program (6 months):** Treg increase, cytotoxic T-cell decrease and reduced CSF inflammation (KOL deck). Source: [SEC 6-K Ex.99.2, 2026-11-09](https://www.sec.gov/Archives/edgar/data/1723069/000121390026117429/ea031145701ex99-2.htm).
- **Healthy-volunteer immune effects concentrated at 50 µg** (search summary). Source: [Frontiers in Immunology, Nov 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9727230).
- **Criticism: open-label design.** The authors of the expanded-access paper call it "an unblinded open-label study" and say efficacy needs placebo-controlled trials (search summary). Source: [Neurol Neuroimmunol Neuroinflamm, 2026](https://www.neurology.org/doi/10.1212/NXI.0000000000200543).
- **Criticism: within-group statistics.** Coverage notes that the fatigue p-values are within-group and that EDSS showed no benefit, and that only 50 µg hit the PET endpoint (search summary). Sources: [Pharmacally, Nov 2026](https://pharmacally.com/tiziana-foralumab-phase-2a-inform-ms-results/); [BioPharm International, 2026-11-03](https://www.biopharminternational.com/view/intranasal-anti-cd3-antibody-foralumab-reduces-brain-inflammation-at-low-dose-in-progressive-ms-but-higher-dose-misses); [Fierce Biotech, Nov 2026](https://www.fiercebiotech.com/biotech/tiziana-sees-lower-dose-intranasal-ms-drug-hit-neuroinflammation-goal-while-higher-dose).
- **Criticism: preliminary data.** The MSA PI and the AD case authors describe their data as preliminary. Sources: [SEC 6-K Ex.99.1, 2026-11-30](https://www.sec.gov/Archives/edgar/data/1723069/000121390026124655/ea031386701ex99-1.htm); [Drug Development & Delivery, 2025-05-09](https://drug-dev.com/tiziana-life-sciences-announces-significant-reduction-in-microglia-activation-in-pet-scan-of-moderate-alzheimers-patient-treated-with-intranasal-foralumab/).
- **Independent skeptical commentary exists; its content was not retrieved:** [BowTied Biotech Substack, "The Dose That Shouldn't Have Worked Better", Nov 2026](https://bowtiedbiotech.substack.com/p/the-dose-that-shouldnt-have-worked); [Substack, "A Nasal Spray Quieted Brain Inflammation. But Can It Stop Multiple Sclerosis From Stealing Independence?", Nov 2026](https://rahmeh1.substack.com/p/a-nasal-spray-quieted-brain-inflammation).
- **Conflicts of interest:**
  - Weiner chairs Tiziana's SAB. Source: [SEC 6-K, 2026-10-16](https://www.sec.gov/Archives/edgar/data/1723069/000121390026110008/ea030884501ex99-1.htm).
  - BWH is a licensor owed up to $5.4M in milestones (section 5). Source: [SEC 20-F FY2025](https://www.sec.gov/Archives/edgar/data/1723069/000121390026051015/ea0287936-20f_tiziana.htm).
  - The PET reads come from the BWH NeuroPET program led by Singhal. Source: [ClinicalTrials.gov NCT02649985](https://clinicaltrials.gov/study/NCT02649985).
- **Genotype was handled in INFORM-MS.** The primary ANCOVA adjusted for "TSPO binding affinity" and scanner pair, which partly addresses genotype (rs6971) and scanner variability. Source: [SEC 6-K Ex.99.1, 2026-11-02](https://www.sec.gov/Archives/edgar/data/1723069/000121390026114650/ea031046501ex99-1.htm).

### Inferences
- **Evidence grade (ESTIMATE, judgement):**
  - Pharmacodynamic and immunologic activity in humans: moderate. Signals are directionally consistent across cohorts, but small.
  - Target engagement in the CNS (TSPO-PET): low-to-moderate. One small RCT is significant at one dose and model-dependent; the rest is open-label from the same lab.
  - Clinical efficacy in any indication: low.
- **The PET endpoint is shared across all indications.** The same tracer ([18F]PBR06), lab and analysis pipeline (GALP) are used in MS, AD and MSA. Readouts therefore cannot independently corroborate each other with respect to measurement bias.

### Gaps
- **UNVERIFIED-PRIOR: preclinical literature**, not re-read here:
  - oral anti-CD3 induces LAP+ Tregs in EAE (Ochi et al., Nat Med 2006);
  - nasal anti-CD3 induces IL-10-secreting CD4+LAP+ T cells (Wu et al., J Immunol 2008);
  - a Feb 2025 Nature Neuroscience paper the company cites (only the 6-K title was seen; topic not verified): [SEC 6-K, 2025-02-27](https://www.sec.gov/Archives/edgar/data/1723069/000121390025017653/ea023236701ex99-1_tiziana.htm).
- **UNVERIFIED-PRIOR: TSPO-PET caveats:**
  - TSPO is expressed by microglia, astrocytes and endothelium;
  - in humans the signal may reflect cell density more than activation state (Owen et al., 2017);
  - test-retest variability is relevant at a 2–3% effect size;
  - TSPO-PET has no regulatory acceptance as a surrogate for disability.
- **UNVERIFIED-PRIOR:** placebo response on fatigue PROs is typically substantial. The MFIS 4-point MCID (Rooney et al., 2019) is cited by the company itself.

## 4. Regulatory status: INDs, designations, expanded access, FDA feedback, path to registration

### Takeaway
Regulatory status by item:
- **Fast Track (na-SPMS):** granted 2024-07-24.
- **Orphan Drug Designation:** requested for MSA on 2026-09-30, with no decision found. The 20-F does not mention any granted orphan designation.
- **INDs:**
  - nasal foralumab IND 134155 (the healthy-volunteer Phase 1 and the na-SPMS OLE carry this ID);
  - the na-SPMS Phase 2;
  - AD (a BWH-held study);
  - MSA (cleared 2025-08-11);
  - ALS (submitted 2025-03-04, dosing from Sept 2026);
  - an intermediate-size expanded-access protocol for na-SPMS.
- **FDA feedback:** no clinical hold on foralumab was identified. However, the 20-F's risk language refers to "issues raised by the FDA" and "additional clinical holds". Tiziana says it will discuss the path forward with the FDA after INFORM-MS.

### Cited Findings
- **Fast Track for na-SPMS:**
  - Granted: "the U.S. Food and Drug Administration (FDA) has granted Fast Track designation for its intranasal formulation of foralumab … for the treatment of non-active Secondary Progressive Multiple Sclerosis". Source: [SEC 6-K Ex.99.1, "Tiziana Life Sciences Granted FDA Fast Track Designation", 2024-07-24](https://www.sec.gov/Archives/edgar/data/1723069/000121390024063746/ea020994401ex99-1_tiziana.htm).
  - Submission accepted for review on 2024-06-11. Source: [SEC 6-K, 2024-06-11](https://www.sec.gov/Archives/edgar/data/1723069/000121390024051517/ea020763201ex99-1_tiziana.htm).
- **Orphan request for MSA:**
  - The request was submitted on 2026-09-30.
  - Company-cited epidemiology: U.S. incidence of about 0.6 per 100,000 person-years (about 3 per 100,000 at age ≥50); worldwide prevalence of 1.9–4.9 per 100,000; median survival 6–9 years.
  - Source: [SEC 6-K Ex.99.1, "Tiziana Life Sciences Files for Orphan Drug Designation with the FDA for Intranasal Foralumab for the Treatment of MSA", 2026-09-30](https://www.sec.gov/Archives/edgar/data/1723069/000121390026104868/ea030718801ex99-1.htm).
  - FDA aims to review within 90 days. If granted, orphan status gives 7-year U.S. exclusivity (search summary). Source: [Grafa, ~Oct 2026](https://grafa.com/en/news/united-states/tiziana-foralumab-fda-orphan-drug-designation-msa).
- **Orphan for na-SPMS:** a filing was reported around 2024, and no outcome was found. The FY2025 20-F contains no "Orphan Drug Designation" grant for foralumab. Sources: [MarketScreener (~2024)](https://ca.marketscreener.com/quote/stock/TIZIANA-LIFE-SCIENCES-LTD-128528512/news/Tiziana-Life-Sciences-Files-for-Orphan-Drug-Designation-for-Intranasal-Foralumab-46704799/); [SEC 20-F FY2025](https://www.sec.gov/Archives/edgar/data/1723069/000121390026051015/ea0287936-20f_tiziana.htm).
- **IND by indication:**
  - **na-SPMS:** a Type C meeting in Mar 2023 gave positive feedback (search summary); INFORM-MS started on 2023-11-15. Sources: [MS News Today, 2023-03-30](https://multiplesclerosisnewstoday.com/news-posts/2023/03/30/tiziana-launch-clinical-trial-ms-therapy-foralumab-late-2023/); [ClinicalTrials.gov NCT06292923](https://clinicaltrials.gov/study/NCT06292923).
  - **Nasal foralumab IND number:** 134155, per the registry org IDs of NCT06879067 and NCT06890923. Sources: [ClinicalTrials.gov NCT06890923](https://clinicaltrials.gov/study/NCT06890923); [NCT06879067](https://clinicaltrials.gov/study/NCT06879067).
  - **MSA:** IND cleared on 2025-08-11. Source: [SEC 6-K, 2025-08-11](https://www.sec.gov/Archives/edgar/data/1723069/000121390025073993/ea025261401ex99-1_tiziana.htm).
  - **ALS:** IND submitted on 2025-03-04. Source: [SEC 6-K, 2025-03-04](https://www.sec.gov/Archives/edgar/data/1723069/000121390025019742/ea023301601ex99-1_tiziana.htm).
  - **AD:** an IND clearance was reported in trade press; the date was not captured (search summary). Source: [NeurologyLive, "FDA Clears IND to Test Intranasal Foralumab in Alzheimer Disease"](https://www.neurologylive.com/view/fda-clears-ind-test-intranasal-foralumab-alzheimer-disease).
- **Risk-factor language in the 20-F:** "There can be no assurance that we will be able to resolve the issues raised by the FDA in a timely basis or that the FDA will not place future clinical trials of our product candidates on additional clinical holds in the future." Source: [SEC 20-F FY2025](https://www.sec.gov/Archives/edgar/data/1723069/000121390026051015/ea0287936-20f_tiziana.htm).
- **A non-U.S. regulator also intervened.** The oral NASH/T2D Phase 2a was withdrawn "Due to MOH request" (2019 record). Source: [ClinicalTrials.gov NCT03291249](https://clinicaltrials.gov/study/NCT03291249).
- **Next regulatory step:** after INFORM-MS, Tiziana will "engage with the U.S. FDA regarding the potential path forward" and says the safety data "support advancement toward registrational path" (deck). Sources: [SEC 6-K Ex.99.1, 2026-11-09](https://www.sec.gov/Archives/edgar/data/1723069/000121390026117429/ea031145701ex99-1.htm); [SEC 6-K Ex.99.2, 2026-11-09](https://www.sec.gov/Archives/edgar/data/1723069/000121390026117429/ea031145701ex99-2.htm).
- **Read-across from tolebrutinib:**
  - Sanofi disclosed an FDA complete response letter for tolebrutinib in nrSPMS on 2025-12-24. Source: [Sanofi press release, 2025-12-24](https://www.sanofi.com/en/media-room/press-releases/2025/2025-12-24-06-00-00-3210238).
  - Tiziana dates the CRL to 2025-12-23 and calls it "based on toxicity". Source: [SEC 6-K, 2025-12-29](https://www.sec.gov/Archives/edgar/data/1723069/000121390025125813/ea027109101ex99-1_tiziana.htm).
  - A 2026 journal commentary reports that the FDA's concerns were liver-injury risk outweighing benefit and "substantial uncertainty" about efficacy in subgroups, particularly non-active MS (search summary). Source: [Multiple Sclerosis and Related Disorders, "Tolebrutinib and the FDA", 2026](https://www.msard-journal.com/article/S2211-0348(26)00074-X/fulltext).

### Inferences
- **Registration path in na-SPMS (ESTIMATE, judgement).** A randomized Phase 2b/3 (or two) is needed, with a confirmed-disability-progression primary endpoint over roughly 2 years or more in many hundreds of patients. TSPO-PET is not a plausible accelerated-approval surrogate. Fast Track brings only process benefits.
- **The tolebrutinib CRL cuts both ways.** It raises the efficacy bar for a non-active-only label, though foralumab's clean safety profile is a relative positive.
- **Registration path in MSA (ESTIMATE).** A randomized, placebo-controlled trial on MDS-UMSARS over about 12 months is needed; the n=5 open-label study cannot be pivotal.
- **ODD prospects (ESTIMATE).** An orphan grant in MSA is likely, since the disease is clearly rare and FDA applies a scientific-plausibility standard to designation requests. A decision could come around early Jan 2027 (90 days from 2026-09-30).

### Gaps
- Exact IND clearance dates for na-SPMS (2023), AD and ALS.
- The FDA's Type C or End-of-Phase-2 minutes.
- What the "issues raised by the FDA" in the 20-F refer to; no specific hold on foralumab was identified.
- Any EMA or MHRA interactions.

## 5. IP and licensing: origin of foralumab, terms, patents, exclusivity

### Takeaway
Foralumab is Novimmune's NI-0401, which Novimmune itself licensed from BMS (Feb 2005 agreement). Tiziana in-licensed it in Dec 2014 under the Novimmune CD3 Agreement:
- **Payments:** $750k upfront (passed through to BMS), a further $500k upfront, and $250k installments at months 14, 26 and 38.
- **Royalties:** a **low-single-digit royalty** to Novimmune on net sales, plus amounts owed to BMS.
- **Other obligations:** further BMS milestones, and development-timeline obligations to keep the license.
- **BWH license (nasal IP):** up to **$5.4M** in milestones.

The latest *issued* foralumab patent family (formulations and dosing regimen, priority 2016) **expires in 2037**. The nasal-formulation (2043), microglia-suppression (2042) and CNS-use (2038) families are pending. The company's "2040" claim is not supported by the 20-F table.

### Cited Findings
- **Novimmune CD3 Agreement (20-F text):**
  - **Scope:** a worldwide exclusive license to Novimmune patents and a sublicense of BMS patent licenses, plus know-how, materials and clinical data. It rests on a Novimmune–BMS R&C agreement dated 2014-09-20 and a Feb 2005 exclusive commercial license for NI-0401.
  - **Control and diligence:** Tiziana has full control of development and commercialization, with a commercially-reasonable-efforts obligation.
  - **Upfront payments:** $750,000 (to be paid on to BMS) plus $500,000 to Novimmune.
  - **Installments:** $250,000 at the 14-, 26- and 38-month anniversaries.
  - **Royalty:** "a royalty of a low-single-digit percentage on net sales … together with any amounts owed to BMS".
  - **Termination:** Tiziana may terminate on 90 days' notice.
  - **Term:** runs until the later of the expiry of the last licensed patent claim, among other conditions.
  - Source: [SEC 20-F FY2025, 2026-05-01](https://www.sec.gov/Archives/edgar/data/1723069/000121390026051015/ea0287936-20f_tiziana.htm).
- **BMS and diligence obligations (20-F):** additional milestone payments are owed to BMS under the sublicense, and royalties owed to BMS come on top of Tiziana's licensor royalties. The Novimmune license "requires us to meet development thresholds to maintain the license, including establishing a set timeline". Source: [SEC 20-F FY2025](https://www.sec.gov/Archives/edgar/data/1723069/000121390026051015/ea0287936-20f_tiziana.htm).
- **BMS milestone amount:** earlier 20-Fs listed a $300,000 BMS milestone "currently being negotiated". Source: [SEC 20-F FY2023, 2024-05-10](https://www.sec.gov/Archives/edgar/data/1723069/000121390024041808/ea0203872-20f_tiziana.htm).
- **BWH license:** "we are obligated to make milestone payments of up to $5.4 million in the aggregate". Source: [SEC 20-F FY2025](https://www.sec.gov/Archives/edgar/data/1723069/000121390026051015/ea0287936-20f_tiziana.htm).
  - The FY2023 20-F listed $0.3M (Phase I), $0.3M (Phase II), $1.5M (Phase III) and $3.0M (first sale), and the FY2019 20-F says the April 2018 BWH license covers the nasal formulation (search summary). Sources: [SEC 20-F FY2023](https://www.sec.gov/Archives/edgar/data/1723069/000121390024041808/ea0203872-20f_tiziana.htm); [SEC 20-F FY2019](https://www.sec.gov/Archives/edgar/data/1723069/000121390020015211/f20f2019_tizianalife.htm).
- **IP table as of 2026-03-31 (20-F)** — foralumab families:

  | Family (subject) | Priority | Status | Expiry | Jurisdictions |
  |---|---|---|---|---|
  | Formulations and dosing regimen | 2016 | Issued/pending | **2037** | Issued: U.S., AU, CN, JP, IL, multiple EP states, HK |
  | Methods of use (CNS disorders) | 2017 | Pending | 2038 | Issued: Japan only |
  | Subcutaneous administration | 2021 | Pending | 2042 | — |
  | Methods of suppressing microglial activation | 2021 | Pending | 2042 | — |
  | **Nasal formulations of foralumab** | 2022 | Pending | **2043** | AU, CA, EP, JP, U.S. |
  | GLP-1/SGLT2 combinations for obesity | 2023 | Pending | 2044 | — |
  | GLP-1 combinations | 2024 | Pending | 2045 | — |
  | Intracerebral hemorrhage | 2024 | Pending | 2045 | — |
  | Spinal cord injury | 2024 | Pending | 2045 | — |
  | Anti-CD20 combination | 2024 | Provisional | — | — |
  | AD combinations | 2025 | Pending (PCT) | — | — |
  | Methods of treating MSA | 2025 | Provisional | — | — |
  | Biomarkers of response in progressive MS | 2025 | Pending | 2046 | — |

  Other assets:
  - **TZLS-501:** composition of matter and methods, priority 2009, issued, **expires 2029**. A coronavirus/dactinomycin combination family (priority 2020) is pending to 2041.
  - **Actinomycin D:** families issued to 2036–2037.

  Source: [SEC 20-F FY2025](https://www.sec.gov/Archives/edgar/data/1723069/000121390026051015/ea0287936-20f_tiziana.htm).
- **Earlier U.S. patents:** US 10,688,186 (oral delivery of anti-CD3; Jun 2020) and US 10,759,858 (Crohn's use; Aug 2020) (search summary). Sources: [Seeking Alpha, Jun 2020](https://seekingalpha.com/news/3584411-tiziana-nabs-new-u-s-patent-for-oral-delivery-of-anti-cd3-antibodies); [GlobeNewswire, 2020-08-18](https://www.globenewswire.com/news-release/2020/08/18/2079625/0/en/Tiziana-Granted-a-Patent-on-Methods-and-Use-of-Anti-CD3-Monoclonal-Antibodies-for-Treatment-of-Crohn-s-Disease.html).
- **Nasal formulations PCT:** WO2023218100A1, "Nasal formulations of foralumab", which matches the 2022-priority nasal family. Source: [Google Patents](https://patents.google.com/patent/WO2023218100A1/en).
- **Company website claim:** "patent protected until 2040" (undated page). Source: [Tiziana, foralumab pipeline page](http://www.tizianalifesciences.com/drug-pipeline/foralumab/).
- **Biosimilar exposure:** the 20-F's biosimilar risk factor notes that the abbreviated pathway allows reliance on reference-product data "after 12 years from the time of approval". Source: [SEC 20-F FY2025](https://www.sec.gov/Archives/edgar/data/1723069/000121390026051015/ea0287936-20f_tiziana.htm).

### Inferences
- **Where exclusivity actually comes from (ESTIMATE).**
  - No composition-of-matter family for foralumab appears in the 20-F table, so molecule-level protection has likely lapsed.
  - Commercial exclusivity would rest on: U.S. 12-year biologic exclusivity from approval; the 2037 formulation/dosing patents; the nasal-formulation family (2043) if it issues; and orphan exclusivity in MSA if granted.
  - With approval unlikely before the early-to-mid 2030s, the 12-year regulatory exclusivity is probably the dominant protection.
- **Royalty burden (ESTIMATE).** A low-single-digit royalty to Novimmune, plus a BMS pass-through, plus BWH obligations would be a modest but non-trivial stack for a partner.
- **TZLS-501.** The 2029 expiry of its core patents materially limits the value of the planned spin-out unless the pending families issue.

### Gaps
- The exact Novimmune royalty and remaining milestone schedules; BWH royalty rates; Novimmune's current successor entity.
- Specific U.S. patent numbers mapped to the table rows.
- Milciclib license terms; "Nerviano" does not appear in the FY2025 20-F.
- UNVERIFIED-PRIOR: EU data exclusivity of 8+2(+1) years; EU orphan exclusivity of 10 years.

## 6. Competitive landscape per indication (incl. other anti-CD3 agents)

### Takeaway
- **na-SPMS:** the space remains unserved in the U.S. after the tolebrutinib CRL. Better-funded BTK inhibitors and an anti-CD40L are far ahead of foralumab, which differentiates on safety and convenience rather than proven efficacy.
- **AD:** Tiziana positions foralumab as an add-on to lecanemab or donanemab.
- **MSA:** no disease-modifying therapy exists, and several Phase 2/3 assets are in the clinic.
- **ALS:** BANYAN is one of several Healey MyMatch biomarker trials.
- **Anti-CD3 agents:** no other intranasal anti-CD3 was identified in the clinic.

### Cited Findings
- **nrSPMS: tolebrutinib.**
  - Breakthrough Therapy designation on 2024-12-13; priority review accepted on 2025-03-25, with an action date of 2025-09-28 later extended; CRL disclosed on 2025-12-24.
  - Under EU review as of late 2025 (search summary).
  - Sources: [Sanofi, 2024-12-13](https://www.sanofi.com/en/media-room/press-releases/2024/2024-12-13-06-00-00-2996609); [Sanofi, 2025-03-25](https://www.sanofi.com/en/media-room/press-releases/2025/2025-03-25-06-00-00-3048411); [Sanofi, 2025-12-24](https://www.sanofi.com/en/media-room/press-releases/2025/2025-12-24-06-00-00-3210238); [MS News Today, 2025-12-29](https://multiplesclerosisnewstoday.com/news-posts/2025/12/29/fda-denies-tolebrutinib-approval-nonrelapsing-progressive-ms/).
- **HERCULES as the reference trial.** Tiziana itself uses HERCULES (NEJM, doi 10.1056/NEJMoa2415988) as the reference for nrSPMS disability outcomes. Source: [SEC 6-K, 2026-05-19](https://www.sec.gov/Archives/edgar/data/1723069/000121390026058715/ea029148001ex99-1.htm).
- **Company positioning claims (KOL deck):** "No FDA-approved therapies specifically indicated for non-active SPMS"; current treatments "primarily target active/relapsing disease (e.g., ocrelizumab)". Source: [SEC 6-K Ex.99.2, 2026-11-09](https://www.sec.gov/Archives/edgar/data/1723069/000121390026117429/ea031145701ex99-2.htm).
- **Possible MS combination strategy.** Tiziana is exploring foralumab as a "combination therapy for patients on anti-CD20" in MS, and has a provisional patent filing on anti-CD20 combinations. Sources: [SEC 6-K, 2026-11-27](https://www.sec.gov/Archives/edgar/data/1723069/000121390026124334/ea031370101ex99-1.htm); [SEC 20-F FY2025](https://www.sec.gov/Archives/edgar/data/1723069/000121390026051015/ea0287936-20f_tiziana.htm).
- **AD positioning.** The trial tests foralumab with lecanemab or donanemab, citing "persistent and widespread microglial activation … even after amyloid plaque reduction with lecanemab". Source: [SEC 6-K, 2025-12-17](https://www.sec.gov/Archives/edgar/data/1723069/000121390025122553/ea027004801ex99-1_tiziana.htm).
- **MSA: other active interventional programs:**
  - Teva TEV-56286: Phase 2 [NCT06568237](https://clinicaltrials.gov/study/NCT06568237) and extension [NCT07197866](https://clinicaltrials.gov/study/NCT07197866).
  - Lundbeck Lu AF82422: [NCT05104476](https://clinicaltrials.gov/study/NCT05104476).
  - Ono ONO-2808: Phase 2 [NCT05923866](https://clinicaltrials.gov/study/NCT05923866).
  - Registry pages indexed 2025–2026.

### Inferences
- **Value case in na-SPMS (ESTIMATE).** Foralumab's potential edge is a non-hepatotoxic, non-invasive add-on. But with no pivotal trial started and $3.9M in cash, it is years behind any competitor that reaches a nrSPMS label.
- **AD positioning.** As an add-on to anti-amyloid therapy, foralumab must show incremental benefit and no ARIA interaction. A 16-patient trial cannot address either.

### Gaps
None of the competitor details below were verified in this session; all are UNVERIFIED-PRIOR and must be checked before use.
- **Progressive MS:**
  - Siponimod: approved for *active* SPMS; EXPAND (n≈1,651) showed about a 21% reduction in 3-month CDP.
  - Ocrelizumab: approved for PPMS.
  - Tolebrutinib: HERCULES (n≈1,131) showed about a 31% reduction in 6-month CDP. PERSEUS (PPMS) missed, and GEMINI (RMS) did not beat teriflunomide.
  - Fenebrutinib: FENhance (RMS) and FENtrepid (PPMS) read out around late 2025.
  - Remibrutinib: REMODEL (RMS) in Phase 3.
  - Frexalimab: FREVIVA (nrSPMS) and FREXALT (RMS) in Phase 3.
  - Also in development: vidofludimus (CALLIPER) and masitinib.
- **ALS:**
  - Approved: riluzole, edaravone and tofersen (SOD1).
  - Relyvrio was withdrawn in 2024.
  - Treg-directed approaches: COYA 302, MIROCALS low-dose IL-2, and Treg cell therapies.
- **AD:**
  - Lecanemab (including a subcutaneous maintenance form) and donanemab are approved.
  - Trontinemab and remternetug are in late-stage development.
  - Semaglutide's EVOKE trials failed (2025).
  - Several neuroinflammation programs failed.
- **MSA:**
  - Amlenetug (Lu AF82422) is in Phase 3 MASCOT.
  - ATH434 reported Phase 2 data.
  - Ampreloxetine is in development for nOH.
- **Anti-CD3:**
  - Teplizumab (Tzield) was approved on 2022-11-17; Sanofi acquired Provention Bio in 2023 for about $2.9B.
  - Otelixizumab failed in DEFEND, visilizumab failed in ulcerative colitis, and muromonab (OKT3) was withdrawn.
  - There were small academic oral OKT3 studies.

## 7. For each ongoing trial: definitions of clear success / mixed / failure, and qualitative probability of success

### Takeaway
INFORM-MS has already produced a **mixed** result: one dose positive on a model-dependent surrogate, no clinical separation, and fatigue gains supported only by within-arm statistics. All remaining foralumab trials are small and powered, at most, for safety or biomarkers:
- AD: n=16;
- MSA: n=5, open-label;
- ALS: n=44, with a safety primary endpoint;
- na-SPMS OLE and expanded access: open-label.

Company-described "positive" readouts are therefore likely, while readouts that a regulator or pharma partner would treat as efficacy evidence are unlikely (ESTIMATE).

### Cited Findings (status recap)
- **INFORM-MS:** completed 2026-09-17; topline 2026-11-02; full data to come "at an upcoming relevant scientific congress", followed by FDA engagement. Sources: [ClinicalTrials.gov NCT06292923](https://clinicaltrials.gov/study/NCT06292923); [SEC 6-K Ex.99.1, 2026-11-09](https://www.sec.gov/Archives/edgar/data/1723069/000121390026117429/ea031145701ex99-1.htm).
- **AD (NCT06489548):** last patient dosed 2026-10-16; topline Q1 2027. Sources: [SEC 6-K, 2026-10-16](https://www.sec.gov/Archives/edgar/data/1723069/000121390026110008/ea030884501ex99-1.htm); [ClinicalTrials.gov NCT06489548](https://clinicaltrials.gov/study/NCT06489548).
- **MSA (NCT06868628):** n=5 estimated; estimated primary completion 2027-04-01. Source: [ClinicalTrials.gov NCT06868628](https://clinicaltrials.gov/study/NCT06868628).
- **ALS BANYAN (NCT07688239):** n=44, 3:1, 12-week controlled period; estimated primary completion 2027-07. Sources: [ClinicalTrials.gov NCT07688239](https://clinicaltrials.gov/study/NCT07688239); [SEC 6-K, 2026-09-28](https://www.sec.gov/Archives/edgar/data/1723069/000121390026103735/ea030682901ex99-1.htm).
- **Safety base:** 48.1 patient-years with no drug-related SAEs. Source: [SEC 6-K, 2026-11-27](https://www.sec.gov/Archives/edgar/data/1723069/000121390026124334/ea031370101ex99-1.htm).

### Inferences
All probabilities below are ESTIMATEs: qualitative judgements, not model outputs.

**INFORM-MS: full data, peer review and FDA feedback**
- **Clear success:** the full analysis and SAP confirm 50 µg as the pre-specified primary comparison; the effect is robust to model choice and missing-data handling; the paper is peer-reviewed; and the FDA agrees on a Phase 2b/3 design.
- **Mixed (the current state):** see the Takeaway above.
- **Failure:** the effect is fragile under the SAP or ITT analysis, or a safety issue emerges.
- **P(50 µg PET effect remains nominally significant in the published primary analysis) ≈ 65–75%.**
  - The effect is pre-specified per the company, and it is the same data.
  - But the p-value is model-dependent (0.0168 versus 0.0394), and the 95% CI upper bound is −0.0046.
- **P(a future adequately powered na-SPMS trial shows disability benefit) ≈ 5–10%.** Reasons:
  - an unvalidated surrogate;
  - no clinical separation at 12 weeks;
  - non-monotonic dose response;
  - FDA skepticism about non-active SPMS (tolebrutinib);
  - a funding gap.

**AD Phase 2 (n=16, single site, topline Q1 2027)**
- **Clear success:** a significant between-group PET reduction versus placebo, no safety or ARIA imbalance, and directionally supportive CD4/CD8 and fluid biomarkers.
- **Mixed:** only within-group or nominal PET effects, or an effect in one arm only. Cognition will almost certainly be flat.
- **Failure:** no PET difference, or a safety imbalance.
- **P(clear success) ≈ 15–25%.** About 8 patients per dose arm including placebo, and the INFORM-MS effect was small and seen at 50 µg only.
- **P(company headline "positive") ≈ 60–75%.** There are multiple endpoints, and the company has a precedent of presenting within-arm statistics.
- **P(cognitive benefit versus placebo) < 5%.**

**MSA Phase 2a (n=5, open-label with lead-in; primary completion about Apr 2027)**
- **Clear success, for this design:** in all 5 patients, on-treatment UMSARS slope is clearly below each patient's own lead-in slope; PET reductions are concordant; safety is clean. That would support a randomized trial and an orphan grant.
- **Mixed:** PET down but UMSARS not distinguishable from lead-in or natural history.
- **Failure:** no slope change, or a safety issue.
- **P(continued company-described positive signals) ≈ 70–80%.**
- **P(data treated as evidence of disease modification by regulators or partners) < 5–10%.**
- **P(orphan designation granted) ≈ 75–85%.**

**ALS BANYAN (n=44, 3:1)**
- **Clear success:** the safety and tolerability primary is met; Tregs increase and/or NfL falls versus placebo at 12 weeks; no signal of faster ALSFRS-R decline.
- **Mixed:** safe, but no biomarker separation.
- **Failure:** tolerability problems or faster decline.
- **Arm sizes (calculation):** about 33 on foralumab versus 11 on placebo.
- **P(primary safety endpoint met) ≈ 85–90%.**
- **P(Treg pharmacodynamic separation) ≈ 35–50%.** Consistent Treg increases with small p-values were seen in MSA and the MS expanded-access program, though the 11-patient placebo arm limits precision.
- **P(NfL reduction versus placebo) ≈ 10–15%.**
- **P(clinical efficacy) < 5%.**

**na-SPMS OLE and expanded access**
- **P(no new safety signal) ≈ 85–90%.**
- **Caveat on the safety database (rule-of-three calculation):** 0 events in 48.1 patient-years gives a 95% upper bound of about 6.2 events per 100 patient-years, so uncommon serious risks cannot yet be excluded.

### Gaps
- The INFORM-MS SAP, the AD randomization scheme, and the BANYAN dose level(s) were not disclosed in the documents read.
- UNVERIFIED-PRIOR: industry base rates for the Phase 2→3 transition in neurology (about 25–30%; BIO/Informa/QLS 2021).
