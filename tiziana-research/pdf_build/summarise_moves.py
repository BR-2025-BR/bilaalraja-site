"""Append the 2 Dec 2026 bar and condense tlsa_event_moves.csv into a compact markdown summary."""
import sys, numpy as np, pandas as pd
from pathlib import Path
N = Path(sys.argv[1])
px = pd.read_csv(N / "tlsa_daily_prices.csv")
if px["Date"].iloc[-1] < "2026-12-02":
    px.loc[len(px)] = {"Date": "2026-12-02", "Open": 0.95, "High": 1.06, "Low": 0.95, "Close": 1.0, "Adj Close": 1.0,
                       "Volume": 268400, "Split factor to traded unit": 1.0, "Close as traded (per ADS/share)": 1.0,
                       "Volume as traded (ADS/shares)": 268400}
    px.to_csv(N / "tlsa_daily_prices.csv", index=False)
xb = pd.read_csv(N / "xbi_daily_prices.csv")
if xb["Date"].iloc[-1] < "2026-12-02":
    row = {c: np.nan for c in xb.columns}
    row.update({"Date": "2026-12-02", "Open": 160.74, "High": 165.02, "Low": 160.56, "Close": 164.29, "Adj Close": 164.29, "Volume": 7260300})
    xb.loc[len(xb)] = row
    xb.to_csv(N / "xbi_daily_prices.csv", index=False)

px["Date"] = pd.to_datetime(px["Date"]); px = px.set_index("Date")
c = px["Close"]; r = c.pct_change()
last = c.index[-1]
def ret(days):
    past = c[c.index <= last - pd.Timedelta(days=days)]
    return c.iloc[-1] / past.iloc[-1] - 1
yr = c[c.index > last - pd.Timedelta(days=365)]
dd = (c / c.cummax() - 1).min()
vol30 = px["Volume"].iloc[-30:].mean(); dv30 = (px["Volume"] * c).iloc[-30:].mean()
vol90 = px["Volume"].iloc[-90:].mean(); dv90 = (px["Volume"] * c).iloc[-90:].mean()
av = r.iloc[-252:].std() * np.sqrt(252)

ev = pd.read_csv(N / "tlsa_event_moves.csv")
ev = ev[ev["d0"].notna()].copy()
mat = ev[ev["material"].astype(str) == "True"].copy()
L = []
L.append("# Computed TLSA price moves (coordinator summary of the price files)\n")
L.append("Source and method: every number below is computed from `tlsa_daily_prices.csv` (Yahoo Finance chart API, daily bars, "
         "retrieved 2026-12-02 23:28 UTC; the 2026-12-02 bar was appended from the same API on 2026-12-03 04:30 UTC) and "
         "`tlsa_event_moves.csv` (event dates and acceptance times from SEC EDGAR filings, CIK 1723069; day 0 = first session "
         "able to react; moves are close-to-close; abn = minus the XBI move from `xbi_daily_prices.csv`). Pre-Oct-2021 prices are "
         "per ordinary-share equivalent: Yahoo treats the ADS-to-ordinary-share change as a 4.998:1 split. No `prices.csv` "
         "was supplied, so this Yahoo series is the single source for every TLSA price move.\n")
L.append("## Summary statistics as of the 2026-12-02 close\n")
L.append("| Metric | Value |\n|---|---|")
L += [f"| Last close (2026-12-02) | ${c.iloc[-1]:.2f} |",
      f"| 52-week high / low (closes) | ${yr.max():.2f} ({yr.idxmax().date()}) / ${yr.min():.2f} ({yr.idxmin().date()}) |",
      f"| Return 1m / 3m / 6m / 12m | {ret(30):+.1%} / {ret(91):+.1%} / {ret(182):+.1%} / {ret(365):+.1%} |",
      f"| Return since first close (2018-11-20, split-adjusted ${c.iloc[0]:.2f}) | {c.iloc[-1]/c.iloc[0]-1:+.1%} |",
      f"| All-time closing high | ${c.max():.2f} ({c.idxmax().date()}) |",
      f"| Max drawdown from a closing high | {dd:.1%} |",
      f"| Avg daily volume, 30d / 90d | {vol30:,.0f} / {vol90:,.0f} shares |",
      f"| Avg daily dollar volume, 30d / 90d | ${dv30:,.0f} / ${dv90:,.0f} |",
      f"| Annualised volatility (last 252 sessions) | {av:.0%} |"]
L.append("\n## Material events with |day-0 move| >= 8%, volume >= 3x average, or type financing/clinical-data/regulatory (from SEC filings)\n")
keep = mat[(mat["d0"].abs() >= 0.08) | (mat["relvol"] >= 3) | mat["type"].isin(["financing", "clinical-data", "regulatory", "data", "clinical"])]
keep = keep.sort_values("event_date")
L.append("| Date | Type | Headline (truncated) | Timing | Day 0 | Vol x30d | 2-day | 5-day | 20-day | Abn d0 vs XBI | Filing |\n|---|---|---|---|---|---|---|---|---|---|---|")
for _, e in keep.iterrows():
    h = str(e["headline"]).replace("|", "/").replace("\n", " ")
    h = h.split("Company”)")[-1].strip()[:110]
    f = lambda v: "" if pd.isna(v) else f"{v:+.1%}"
    L.append(f"| {e['day0']} | {e['type']} | {h} | {str(e['timing'])[:28]} | {f(e['d0'])} | "
             f"{'' if pd.isna(e['relvol']) else f'{e.relvol:.1f}'} | {f(e['d2'])} | {f(e['d5'])} | {f(e['d20'])} | {f(e['abn_d0'])} | [SEC]({e['sec_url']}) |")
L.append("\n## Reaction by event type (material events with a computed day-0 move)\n")
L.append("| Type | n | Median day 0 | Day 0 IQR | Median 20-day | Share of day-0 moves up |\n|---|---|---|---|---|---|")
for t, g in mat.groupby("type"):
    if len(g) < 3: continue
    L.append(f"| {t} | {len(g)} | {g.d0.median():+.1%} | {g.d0.quantile(.25):+.1%} to {g.d0.quantile(.75):+.1%} | "
             f"{g.d20.median():+.1%} | {(g.d0 > 0).mean():.0%} |")
L.append("\n## 15 largest one-day gains and losses since listing (close-to-close), with any SEC filing within the prior 2 days\n")
ev["day0"] = pd.to_datetime(ev["day0"])
def nearest(d):
    m = ev[(ev["day0"] <= d) & (ev["day0"] >= d - pd.Timedelta(days=2))]
    if m.empty: return "no SEC filing found"
    e = m.iloc[-1]; h = str(e["headline"]).replace("|", "/").split("Company”)")[-1].strip()[:90]
    return f"{e['form']} {e['day0'].date()}: {h}"
for title, s in (("Gains", r.nlargest(15)), ("Losses", r.nsmallest(15))):
    L.append(f"\n**{title}**\n\n| Date | Move | Close | Volume x30d | Nearest filing |\n|---|---|---|---|---|")
    for d, v in s.items():
        rv = px["Volume"].loc[d] / px["Volume"].loc[:d].iloc[-31:-1].mean()
        L.append(f"| {d.date()} | {v:+.1%} | ${c.loc[d]:.2f} | {rv:.1f} | {nearest(d)} |")
(N / "price_moves_computed.md").write_text("\n".join(L) + "\n")
print("events total", len(ev), "material", len(mat), "kept", len(keep))
print(mat["type"].value_counts().to_string())
