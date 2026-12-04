#!/usr/bin/env python3
"""Classic company-note layout of the research note. It follows the usual structure of a
sell-side company note and carries no firm's branding.

Page 1: name, date, company, headline, a serif summary and bullets, and a sidebar with the
rating, price target, scenarios, next catalysts and Street ratings. Page 2: price performance,
company data and key metrics on the left; the summary thesis and valuation, with a sensitivity
chart, on the right. Page 3: the remaining bullets and five charts. Then the report body (text
in an indented column; tables and charts as numbered figures), the investment thesis, valuation
and risks, a summary of reported financials, the source-link appendix and the disclosures.

usage: python3 build_classic.py <report.md> <shared.json> <classic.json> <out.html>
                                <tlsa_prices.csv> <xbi_prices.csv> [disclosures page]
"""
import html
import json
import math
import re
import sys
from pathlib import Path

import pandas as pd
from bs4 import BeautifulSoup

from build_note import AXIS, GRID, INK, INK2, NAVY, enhance, load_prices, md_to_html, price_chart_svg
from build_sellside import (BLUE, SURFACE, cover_ticks, diverging_bars_svg, dumbbell_svg, esc, grouped_bars_svg,
                            md_tables, num, rebased_svg, risk_reward_svg, runway_svg, svg_open, table_by_head, txt)


def inline(s):
    """**bold** and [text](url) in config strings to HTML; everything else is escaped."""
    s = html.escape(s, quote=False)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', s)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)


def badge_html(fragment):
    """badge(), but never inside an <svg>: a <span> in SVG text breaks the drawing."""
    soup = BeautifulSoup(fragment, "html.parser")
    for s in list(soup.find_all(string=re.compile(r"\bESTIMATES?\b"))):
        par = s.parent
        if par is None or par.find_parent("svg") is not None or par.name in ("svg", "text", "code", "pre") \
                or "est" in (par.get("class") or []):
            continue
        new = re.sub(r"\b(ESTIMATES?)\b", r'<span class="est">\1</span>', html.escape(str(s), quote=False))
        s.replace_with(BeautifulSoup(new, "html.parser"))
    return str(soup)


def heads_match(heads, key):
    keys = [k.strip().lower() for k in key.split("|")]
    return len(heads) >= len(keys) and all(h.startswith(k) for h, k in zip(heads, keys))


class Figures:
    def __init__(self):
        self.n, self.keys = 0, {}

    def make(self, title, inner, source="", sub="", cls="", key=None):
        self.n += 1
        if key:
            self.keys[key] = self.n
        return (f'<div class="fig {cls}"><div class="ft">Figure {self.n}: {title}</div>'
                + (f'<div class="fs">{sub}</div>' if sub else "") + inner
                + (f'<div class="fsrc">Source: {source}</div>' if source else "") + "</div>")


# ------------------------------------------------------------------ charts
def sensitivity_svg(a, b, mine, price, pmax, width=372, height=196):
    """Value = a + b * P(clean), drawn for P in [0, pmax], with my point and the price-implied point."""
    ml, mr, mt, mb = 40, 14, 12, 36
    pw, ph = width - ml - mr, height - mt - mb
    xmax = 0.6
    ticks = cover_ticks(a - 0.05, a + b * pmax + 0.05, 5)
    lo, hi = ticks[0], ticks[-1]
    fx = lambda p: ml + p / xmax * pw
    fy = lambda v: mt + ph - (v - lo) / (hi - lo) * ph
    out = svg_open(width, height, "Weighted value against the probability of a clean Alzheimer's result")
    for t in ticks:
        out.append(f'<line x1="{ml}" x2="{ml + pw}" y1="{fy(t):.1f}" y2="{fy(t):.1f}" stroke="{GRID}"/>')
        out.append(txt(ml - 5, fy(t) + 3, f"${t:.2f}", 7.5, INK2, "end", tab=True))
    out.append(f'<line x1="{ml}" x2="{ml + pw}" y1="{mt + ph}" y2="{mt + ph}" stroke="{AXIS}"/>')
    for i in range(0, 7):
        p = i / 10
        out.append(f'<line x1="{fx(p):.1f}" x2="{fx(p):.1f}" y1="{mt + ph}" y2="{mt + ph + 4}" stroke="{AXIS}"/>')
        out.append(txt(fx(p), mt + ph + 14, f"{i * 10}%", 7.5, INK2, "middle", tab=True))
    out.append(txt(ml + pw / 2, height - 4, "Probability of a clean Alzheimer's result (ESTIMATE)", 7.5, INK2, "middle"))
    yp = fy(price)
    out.append(f'<line x1="{ml}" x2="{ml + pw}" y1="{yp:.1f}" y2="{yp:.1f}" stroke="{NAVY}" stroke-width="1.2" '
               f'stroke-dasharray="4 3"/>')
    out.append(txt(ml + 4, yp - 5, f"${price:.2f} close, 2 Dec 2026", 7.5, INK, weight=600, halo=True))
    out.append(f'<line x1="{fx(0):.1f}" y1="{fy(a):.1f}" x2="{fx(pmax):.1f}" y2="{fy(a + b * pmax):.1f}" '
               f'stroke="{BLUE}" stroke-width="2" stroke-linecap="round"/>')
    vm, pi = a + b * mine, (price - a) / b
    for p, v in ((mine, vm), (pi, price)):
        out.append(f'<line x1="{fx(p):.1f}" x2="{fx(p):.1f}" y1="{fy(v):.1f}" y2="{mt + ph}" stroke="{INK2}" '
                   f'stroke-width="1" stroke-dasharray="1.5 2"/>')
    out.append(f'<circle cx="{fx(mine):.1f}" cy="{fy(vm):.1f}" r="4.2" fill="{BLUE}" stroke="{SURFACE}" stroke-width="2"/>')
    out.append(txt(fx(mine) + 7, fy(vm) + 13, f"My {mine:.0%}: ${vm:.2f}", 7.8, INK, weight=700, halo=True))
    out.append(f'<circle cx="{fx(pi):.1f}" cy="{yp:.1f}" r="4.2" fill="{NAVY}" stroke="{SURFACE}" stroke-width="2"/>')
    out.append(txt(fx(pi) + 7, yp + 13, f"Implied by ${price:.2f}: {pi:.0%}", 7.8, INK, weight=700, halo=True))
    out.append("</svg>")
    return "\n".join(out)


def rating_history_svg(df, label, width=440, height=214):
    ml, mr, mt, mb = 40, 12, 30, 22
    pw, ph = width - ml - mr, height - mt - mb
    ticks = cover_ticks(0, df["close"].max(), 5)
    hi = ticks[-1]
    d0, d1 = df["date"].iloc[0], df["date"].iloc[-1]
    fx = lambda d: ml + (d - d0).days / max((d1 - d0).days, 1) * pw
    fy = lambda v: mt + ph - v / hi * ph
    out = svg_open(width, height, "TLSA daily close and rating history")
    for t in ticks:
        out.append(f'<line x1="{ml}" x2="{ml + pw}" y1="{fy(t):.1f}" y2="{fy(t):.1f}" stroke="{GRID}"/>')
        out.append(txt(ml - 5, fy(t) + 3, f"${t:.2f}", 7.5, INK2, "end", tab=True))
    out.append(f'<line x1="{ml}" x2="{ml + pw}" y1="{mt + ph}" y2="{mt + ph}" stroke="{AXIS}"/>')
    cur = pd.Timestamp(year=d0.year, month=1 if d0.month <= 1 else 7, day=1)
    while cur <= d1:
        if cur >= d0:
            out.append(f'<line x1="{fx(cur):.1f}" x2="{fx(cur):.1f}" y1="{mt + ph}" y2="{mt + ph + 4}" stroke="{AXIS}"/>')
            out.append(txt(fx(cur), mt + ph + 14, cur.strftime("%b %Y"), 7.5, INK2, "middle"))
        cur += pd.DateOffset(months=6)
    pts = " ".join(f"{fx(d):.1f},{fy(v):.1f}" for d, v in zip(df["date"], df["close"]))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="1.4" stroke-linejoin="round"/>')
    x, y = fx(d1), fy(df["close"].iloc[-1])
    bw, bh = 7 + 5.0 * len(label), 15
    out.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{mt - 8 + bh:.1f}" y2="{y:.1f}" stroke="{INK}" stroke-width="1"/>')
    out.append(f'<rect x="{x - bw:.1f}" y="{mt - 8}" width="{bw:.1f}" height="{bh}" fill="{SURFACE}" stroke="{INK}" stroke-width="0.8"/>')
    out.append(txt(x - bw / 2, mt - 8 + 10.5, label, 7.5, INK, "middle", 700))
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{INK}"/>')
    out.append("</svg>")
    return "\n".join(out)


# ------------------------------------------------------------------ number formats
def paren(x, dec=0, approx=False):
    if x is None:
        return "n/a"
    s = f"{abs(x):,.{dec}f}"
    if round(x, dec) < 0:
        s = f"({s})"
    return ("~" if approx else "") + s


def build(report_md, shared_json, classic_json, out_html, tlsa_csv, xbi_csv, disc_page="?"):
    S = json.loads(Path(shared_json).read_text())
    C = json.loads(Path(classic_json).read_text())
    md = Path(report_md).read_text()
    tables = md_tables(md)
    end = pd.Timestamp(S["as_of"])
    figs = Figures()

    # ---- market data, checked against the note's own figures
    tl = load_prices(tlsa_csv, end=S["as_of"])
    xb = load_prices(xbi_csv, end=S["as_of"])
    periods = list(S["perf_bases"].items())

    def ret(df, base):
        b = df[df["date"] <= pd.Timestamp(base)]["close"].iloc[-1]
        return (df["close"].iloc[-1] / b - 1) * 100

    p_t = {k: ret(tl, d) for k, d in periods}
    p_x = {k: ret(xb, d) for k, d in periods}
    for name, got, checks in (("TLSA", p_t, S["check_returns"]), ("XBI", p_x, S["check_xbi"])):
        for k, want in checks.items():
            assert abs(got[k] - want) < 0.05, f"{name} {k} return {got[k]:.2f} differs from the note's {want}"
    raw = pd.read_csv(tlsa_csv)
    raw["Date"] = pd.to_datetime(raw["Date"])
    raw = raw[raw["Date"] <= end]
    t30 = raw.tail(30)
    vol30 = t30["Volume as traded (ADS/shares)"].mean()
    val30 = (t30["Close as traded (per ADS/share)"] * t30["Volume as traded (ADS/shares)"]).mean()
    vol252 = raw["Close"].pct_change().dropna().tail(252).std() * math.sqrt(252) * 100
    ck = C["checks"]
    assert abs(vol30 - ck["vol30"]) < 1 and abs(val30 - ck["val30"]) < 100 and round(vol252) == ck["vol252"], \
        (vol30, val30, vol252)
    market = {"vol30": f"{vol30:,.0f}", "val30": f"{val30 / 1e6:.2f}", "vol252": f"{vol252:.0f}%"}
    price = float(tl["close"].iloc[-1])

    # ---- financial data: derive 2H25 and check the identities the tables rely on
    fd = {k: dict(v) for k, v in C["fin_data"].items()}
    h2 = {k: fd["FY25A"][k] - fd["1H25A"][k] for k in ("rd", "ga", "oploss", "fv", "net", "ocf", "icf", "fcf")}
    h2.update(cash=fd["FY25A"]["cash"], shares=fd["FY25A"]["shares"], months=6)
    fd["2H25D"] = h2
    for k in ("FY25A", "1H25A", "1H26A", "2H25D"):
        assert fd[k]["oploss"] == -(fd[k]["rd"] + fd[k]["ga"]), k
    bsd = C["bs_data"]
    for k, v in bsd.items():
        assert v["pay"] == v["trade"] + v["accr"], k

    def other(d):
        return None if None in (d.get("net"), d.get("oploss"), d.get("fv")) else d["net"] - d["oploss"] - d["fv"]

    def burn(d):
        return -d["ocf"] / d["months"]

    # ================================================================ page 1
    side = C["side"]
    scen = sorted(S["scenarios"], key=lambda s: -s["value"])
    wv = sum(s["prob"] / 100 * s["value"] for s in scen)
    sig = lambda v: f"{v:+.0f}%".replace("-", "−")
    scen_rows = "".join(f'<tr><td>{s["name"]}</td><td class="n">${s["value"]:.2f}</td><td class="n">{s["prob"]}%</td>'
                        f'<td class="n">{sig((s["value"] / price - 1) * 100)}</td></tr>' for s in scen)
    scen_rows += (f'<tr class="tot"><td>Weighted</td><td class="n">${wv:.2f}</td><td class="n">100%</td>'
                  f'<td class="n">{sig((wv / price - 1) * 100)}</td></tr>')
    cat_rows = "".join(f"<tr><td>{inline(e)}</td><td class='n'>{inline(t)}</td></tr>" for e, t in side["catalysts"])
    st_rows = "".join("<tr>" + "".join(f"<td{' class=n' if i else ''}>{inline(c)}</td>" for i, c in enumerate(r)) + "</tr>"
                      for r in side["street"])
    pts = [num(r[2]) for r in side["street"]]
    st_rows += f'<tr class="tot"><td>Mean</td><td></td><td class="n">${sum(pts) / len(pts):.2f}</td><td></td></tr>'
    sidebar = f"""<aside class="p1-side" data-clip>
<div class="rt">{side['rating']}</div>
<div class="tk">{side['tickers']}</div>
<div>{side['price']}</div>
<div class="ptl">{side['pt']}</div>
<div class="rn">{inline(side['rnote'])}</div>
<div class="sec">{side['sector']}</div>
<div class="an"><b>{side['analyst'][0]}</b><span>{side['analyst'][1]}</span></div>
<div class="sbh">12-Month Scenarios (ESTIMATE)</div>
<table class="st"><thead><tr><th></th><th class="n">Value</th><th class="n">Weight</th><th class="n">vs ${price:.2f}</th></tr></thead>
<tbody>{scen_rows}</tbody></table>
<div class="sbh">Next Catalysts</div>
<table class="st"><thead><tr><th>Event</th><th class="n">Timing</th></tr></thead><tbody>{cat_rows}</tbody></table>
<div class="sn">{inline(side['catalyst_note'])}</div>
<div class="sbh">Street Ratings</div>
<table class="st"><thead><tr><th>Broker</th><th class="n">Rating</th><th class="n">Target</th><th class="n">Date</th></tr></thead>
<tbody>{st_rows}</tbody></table>
<div class="sn">{inline(side['street_note'])}</div>
</aside>"""
    bullets = lambda items: "".join(f"<li>{inline(b)}</li>" for b in items)
    main1 = f"""<section class="p1-main" data-clip>
<div class="co">{esc(C['company'])}</div>
<div class="hl">{esc(C['headline'])}</div>
<p class="summary">{inline(C['summary'])}</p>
<ul class="bul">{bullets(C['bullets_p1'])}</ul>
</section>"""
    page1 = f"""<section class="p1" id="p1" data-fixed="first">
<div class="p1-top"><div class="wm">{esc(C['author'])}</div>
<div class="dept"><b>{esc(C['dept'])}</b>{esc(C['date_long'])}</div></div>
<div class="p1-grid">{main1}{sidebar}</div>
<div class="p1-foot"><div class="srcs">{inline(C['p1_sources'])}</div>
<div class="see">{inline(C['p1_see'])}</div><div class="stmt">{inline(C['p1_statement'])}</div></div>
</section>"""

    # ================================================================ page 2
    start12 = pd.Timestamp(S["perf_bases"]["12m"])
    perf_svg = rebased_svg(tl[tl["date"] >= start12], xb[xb["date"] >= start12], width=270, height=128)
    s1 = lambda v: f"{v:+.1f}%".replace("-", "−")
    perf = (f'<table class="perf"><thead><tr><th></th>{"".join(f"<th>{k}</th>" for k, _ in periods)}</tr></thead><tbody>'
            f'<tr><td>Abs</td>{"".join(f"<td>{s1(p_t[k])}</td>" for k, _ in periods)}</tr>'
            f'<tr><td>XBI</td>{"".join(f"<td>{s1(p_x[k])}</td>" for k, _ in periods)}</tr>'
            f'<tr><td>Rel</td>{"".join(f"<td>{s1(p_t[k] - p_x[k])}</td>" for k, _ in periods)}</tr></tbody></table>')
    cd_rows = "".join(f'<tr><td>{esc(l)}</td><td class="v">{esc(v.format(**market))}</td>'
                      f'<td class="e">{"ESTIMATE" if e else ""}</td></tr>' for l, v, e in C["company_data"])
    km_cols = ["FY24A", "FY25A", "1H25A", "1H26A"]

    def bs_of(col, key):
        d = C["bs_for_period"].get(col)
        if d is None:
            return None
        v = bsd[d]
        return v["ta"] - v["tl"] if key == "eq" else v[key]

    m1 = lambda x: paren(None if x is None else x / 1000, 1)
    km_groups = [
        ("Income statement ($M)", [
            ("R&amp;D expense", lambda c: m1(fd[c]["rd"])),
            ("G&amp;A expense", lambda c: m1(fd[c]["ga"])),
            ("Operating loss", lambda c: m1(fd[c]["oploss"])),
            ("Net loss", lambda c: m1(fd[c]["net"]))]),
        ("Cash flow ($M)", [
            ("Operating cash flow", lambda c: m1(fd[c]["ocf"])),
            ("Financing cash flow", lambda c: m1(fd[c]["fcf"])),
            ("Period-end cash", lambda c: m1(fd[c]["cash"]))]),
        ("Balance sheet ($M)", [
            ("Total assets", lambda c: m1(bs_of(c, "ta"))),
            ("Total liabilities", lambda c: m1(bs_of(c, "tl"))),
            ("Equity", lambda c: m1(bs_of(c, "eq")))]),
        ("Ratios", [
            ("Burn per month ($M)", lambda c: paren(burn(fd[c]) / 1000, 2)),
            ("Months of cash", lambda c: paren(fd[c]["cash"] / burn(fd[c]), 1)),
            ("Shares outstanding (M)", lambda c: paren(None if fd[c]["shares"] is None else fd[c]["shares"] / 1000, 2))]),
    ]
    km = [f'<table class="km"><thead><tr><th>Year to Dec</th>{"".join(f"<th>{c}</th>" for c in km_cols)}</tr></thead><tbody>']
    for g, rows in km_groups:
        km.append(f'<tr class="grp"><td colspan="{len(km_cols) + 1}">{g}</td></tr>')
        for label, f in rows:
            km.append(f"<tr><td>{label}</td>{''.join(f'<td>{f(c)}</td>' for c in km_cols)}</tr>")
    km.append("</tbody></table>")
    sc = C["sens"]
    sens_fig = figs.make(esc(sc["title"]), sensitivity_svg(sc["a"], sc["b"], sc["mine"], sc["price"], sc["pmax"]),
                         inline(sc["source"]), esc(sc["sub"]), key="sens")
    page2 = f"""<section class="p2" id="p2" data-fixed="rest">
<div class="p2-grid">
<div class="p2-left" data-clip>
<div class="ph">Price Performance</div>{perf_svg}{perf}
<div class="ph">Company Data</div><table class="cd"><colgroup><col style="width:57%"><col style="width:25%"><col style="width:18%"></colgroup>{cd_rows}</table>
<div class="ph">Key Metrics (FYE Dec)</div>{''.join(km)}
</div>
<div class="p2-right" data-clip>
<div class="ph">Summary Investment Thesis and Valuation</div>
<div class="serif">{''.join(f'<p>{inline(p)}</p>' for p in C['p2_thesis'])}</div>
{sens_fig}
</div></div>
<div class="p2-src">{inline(C['p2_sources'])}</div>
</section>"""

    # ================================================================ page 3: bullets continued and five charts
    short = S["catalyst_labels"]
    cat = []
    for r in table_by_head(tables, "Catalyst")[1:]:
        k = next((k for k in short if r[0].startswith(k)), None)
        if k is None:
            raise SystemExit(f"no short label for catalyst row: {r[0][:60]}")
        if short[k]:
            cat.append((short[k], num(r[5])))
    ev_rows = [(f"{S['event_labels'].get(r[0], r[0])} ({r[1]})", num(r[2]), num(r[4]))
               for r in table_by_head(tables, "TLSA event type")[1:]]
    rw_rows = [(S["runway_labels"][i][0], S["runway_labels"][i][1].format(res=r[1]), num(r[2]), S["runway_labels"][i][2])
               for i, r in enumerate(table_by_head(tables, "Runway scenario")[1:])]
    dl_rows = []
    for r in table_by_head(tables, "Dilution scenario")[1:]:
        m = re.match(r"\$(\d+)M", r[0])
        dl_rows.append((f"${m.group(1)}M at {r[1]}", num(r[3]), num(r[4])))
    df24 = load_prices(tlsa_csv, start=S["chart_start"], end=S["as_of"])
    e = S["exhibits"]
    f_rr = figs.make(e["rr"]["title"], risk_reward_svg(df24, S["scenarios"], S["pt_value"]), e["rr"]["source"],
                     e["rr"]["sub"], key="rr")
    f_cat = figs.make(e["cat"]["title"], diverging_bars_svg(cat), e["cat"]["source"], e["cat"]["sub"], key="cat")
    f_ev = figs.make(e["ev"]["title"], dumbbell_svg(ev_rows), e["ev"]["source"], e["ev"]["sub"], key="ev")
    f_rw = figs.make(e["rw"]["title"], runway_svg(rw_rows, S["today_months"], S["today_label"]), e["rw"]["source"],
                     e["rw"]["sub"], key="rw")
    f_dil = figs.make(e["dil"]["title"], grouped_bars_svg(dl_rows, e["dil"]["names"]), e["dil"]["source"],
                      e["dil"]["sub"], key="dil")
    page3 = (f'<section class="p3"><ul class="bul ind">{bullets(C["bullets_p3"])}</ul>{f_rr}'
             f'<div class="g2">{f_cat}{f_ev}</div><div class="g2">{f_rw}{f_dil}</div></section>')

    # ================================================================ body
    body = enhance(md_to_html(md), [], S.get("col_widths"))
    bs = BeautifulSoup(body, "html.parser")
    first = bs.find("p")
    if first is not None and first.find("em") and first.get_text(strip=True) == first.find("em").get_text(strip=True):
        first.wrap(bs.new_tag("div", attrs={"class": "about"}))
    for h in bs.find_all(["h2", "h3"]):
        for t in list(h.find_all(string=re.compile(r"\d-[A-Za-z]"))):
            t.replace_with(re.sub(r"(\d)-(?=[A-Za-z])", "\\1\u2011", str(t)))
    for p in bs.find_all("p"):
        if any(p.get_text(strip=True).startswith(x) for x in C["drop_paragraph_prefixes"]):
            p.decompose()
    for node in bs.find_all("div", class_="tbl"):
        heads = [th.get_text(" ", strip=True).lower() for th in node.find_all("th")]
        if any(heads_match(heads, k) for k in C["drop_tables"]):
            nxt = node.find_next_sibling()
            if nxt is not None and nxt.name == "p" and nxt.get_text(strip=True).startswith("Source:"):
                nxt.decompose()
            node.decompose()
    for ch in S.get("body_charts", []):
        target = next((h for h in bs.find_all(["h2", "h3"])
                       if h.get_text(strip=True).lower().startswith(ch["after_heading"].lower())), None)
        if target is None:
            raise SystemExit("heading not found for body chart: " + ch["after_heading"])
        full = load_prices(tlsa_csv, ch.get("start"), S["as_of"])
        svg = price_chart_svg(full, ch["events"], log=ch.get("log", True), width=700, height=236)
        key = "".join(f'<div><b>{esc(x["n"])}</b> {x["label"]}</div>' for x in ch["events"])
        holder = bs.new_tag("div", attrs={"class": "chartx", "data-title": ch["title"], "data-source": ch["caption"]})
        holder.append(BeautifulSoup(svg + f'<div class="ev-key">{key}</div>', "html.parser"))
        target.insert_after(holder)
    for node in bs.find_all(lambda t: t.name == "div" and ({"tbl", "chartx"} & set(t.get("class") or []))):
        fkey = None
        if "chartx" in node["class"]:
            title, source = node["data-title"], node["data-source"]
            del node["data-title"], node["data-source"]
            cls = ""
        else:
            heads = [th.get_text(" ", strip=True).lower() for th in node.find_all("th")]
            match = next((x for x in S["table_exhibits"] if heads_match(heads, x["match"])), None)
            if match is None:
                raise SystemExit("no figure title for table with headers: " + " | ".join(heads[:3]))
            title, source = match["title"], match.get("source", "")
            fkey = next((v for k, v in C["table_keys"].items() if heads_match(heads, k)), None)
            cls = "tblx" + (" narrow" if len(heads) <= 4 else "")
        nxt = node.find_next_sibling()
        if nxt is not None and nxt.name == "p" and nxt.get_text(strip=True).startswith("Source:"):
            source = "".join(str(c) for c in (nxt.find("em") or nxt).contents).split("Source:", 1)[-1].strip()
            nxt.decompose()
        wrap = BeautifulSoup(figs.make(title, "", source, cls=cls, key=fkey), "html.parser").div
        node.insert_before(wrap)
        src = wrap.find("div", class_="fsrc")
        src.insert_before(node.extract()) if src else wrap.append(node.extract())
    body = badge_html(str(bs))  # figure sources added after enhance() get their badges here

    # ================================================================ thesis, valuation and risks
    it = C["itvr"]
    itvr = f"""<section class="itvr"><h2>{esc(it['heading'])}</h2>
<div class="itco">{esc(it['co'])} <i>{esc(it['tag'])}</i></div>
<h5>Investment Thesis</h5><p>{inline(it['thesis'])}</p>
<h5>Valuation</h5><p>{inline(it['valuation'])}</p>
<h5>Risks to Rating and Price Target</h5><p>{inline(it['risks'])}</p></section>"""

    # ================================================================ summary of financials (reported only)
    cols = ["FY24A", "FY25A", "1H25A", "2H25D", "1H26A"]
    neg = lambda x: None if x is None else -x

    def sf_table(title, cols_, rows):
        h = (f'<table class="sf"><thead><tr><th>{title}</th>' + "".join(f"<th>{c}</th>" for c in cols_)
             + "</tr></thead><tbody>")
        for label, f, cls in rows:
            h += f'<tr class="{cls}"><td>{label}</td>' + "".join(f"<td>{f(c)}</td>" for c in cols_) + "</tr>"
        return h + "</tbody></table>"

    ap = lambda c, k: k in fd[c].get("approx", [])
    is_rows = [
        ("Research and development", lambda c: paren(neg(fd[c]["rd"]), approx=ap(c, "rd")), ""),
        ("General and administrative", lambda c: paren(neg(fd[c]["ga"])), ""),
        ("Operating loss", lambda c: paren(fd[c]["oploss"]), "tot"),
        ("Fair-value gain/(loss) on investments", lambda c: paren(fd[c]["fv"], approx=ap(c, "fv")), ""),
        ("Other items, net", lambda c: paren(other(fd[c])), ""),
        ("Net loss", lambda c: paren(fd[c]["net"], approx=ap(c, "net")), "tot"),
    ]
    cf_rows = [
        ("Operating cash flow", lambda c: paren(fd[c]["ocf"]), ""),
        ("Investing cash flow", lambda c: paren(fd[c]["icf"]), ""),
        ("Financing cash flow", lambda c: paren(fd[c]["fcf"]), ""),
        ("Period-end cash", lambda c: paren(fd[c]["cash"]), "tot"),
    ]
    bcols = list(bsd)
    bv = lambda k: (lambda c: "—" if bsd[c][k] is None else paren(bsd[c][k]))
    bs_rows = [
        ("Cash and equivalents", bv("cash"), ""),
        ("Related-party receivables", bv("rpr"), ""),
        ("Prepayments and other receivables", bv("prep"), ""),
        ("Tax receivable", bv("tax"), ""),
        ("Total current assets", bv("tca"), "tot"),
        ("Investment in related parties", bv("inv"), ""),
        ("Total assets", bv("ta"), "tot"),
        ("Payables and accruals", bv("pay"), ""),
        ("of which trade payables", bv("trade"), "sub"),
        ("of which accruals", bv("accr"), "sub"),
        ("Total liabilities", bv("tl"), "tot"),
        ("Equity (assets less liabilities)", lambda c: paren(bsd[c]["ta"] - bsd[c]["tl"]), "tot"),
    ]
    tp = bsd["30 Jun 26"]["trade"] / bsd["30 Jun 25"]["trade"] - 1
    ra_rows = [
        ("Operating cash outflow per month ($000)", lambda c: paren(burn(fd[c])), ""),
        ("Months of cash at that rate", lambda c: paren(fd[c]["cash"] / burn(fd[c]), 1), ""),
        ("R&amp;D share of operating costs", lambda c: "n/a" if fd[c]["ga"] is None
         else f'{fd[c]["rd"] / (fd[c]["rd"] + fd[c]["ga"]) * 100:.1f}%', ""),
        ("Trade payables, change on a year earlier", lambda c: f"+{tp * 100:.0f}%" if c == "1H26A" else "n/a", ""),
        ("Shares outstanding, period end (M)",
         lambda c: paren(None if fd[c]["shares"] is None else fd[c]["shares"] / 1000, 2), ""),
    ]
    fins = f"""<section class="fins"><h2>{esc(C['company'])}: Summary of Financials</h2>
<div class="g2f">
{sf_table("Income Statement", cols, is_rows)}
{sf_table("Balance Sheet", bcols, bs_rows)}
{sf_table("Cash Flow Statement", cols, cf_rows)}
{sf_table("Ratio Analysis", cols, ra_rows)}
</div><div class="fsn">{inline(C['fin_source'])}</div></section>"""

    # ================================================================ disclosures
    dc = C["disclosures"]
    hist = load_prices(tlsa_csv, start=S["chart_start"], end=S["as_of"])
    hrows = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in dc["history_rows"])
    disc = f"""<section class="disc" id="disclosures"><p>{inline(dc['statement'])}</p>
<div class="dh">Important Disclosures</div>
<ul>{''.join(f'<li>{inline(x)}</li>' for x in dc['items'])}</ul>
<div class="rh"><div><div class="rht">{esc(dc['history_title'])}</div>{rating_history_svg(hist, dc['history_label'])}</div>
<table class="rt2"><thead><tr><th>Date</th><th>Rating</th><th>Price ($)</th><th>Price Target ($)</th></tr></thead>
<tbody>{hrows}</tbody></table></div>
<div class="rsrc">{inline(dc['history_source'])}</div>
<p>{inline(dc['ratings'])}</p></section>"""

    # ================================================================ appendix of links
    content = page1 + page2 + page3 + body + itvr + fins + disc
    seen, items = set(), []
    for a in BeautifulSoup(content, "html.parser").find_all("a", href=True):
        href = a["href"]
        if href.startswith("#") or href in seen:
            continue
        seen.add(href)
        items.append(f'<li>{esc(a.get_text(" ", strip=True))}: <a href="{esc(href)}">{esc(href)}</a></li>')
    appendix = (f'<section class="refs"><h2>Appendix: Source Links ({len(items)})</h2>'
                f'<p class="refs-note">Every distinct link cited in this note, in order of first citation. '
                f'Link text gives the source and date.</p><ol>{"".join(items)}</ol></section>')

    doc = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{esc(C["doc_title"])}</title>'
           f'<style>{CSS}</style></head><body>'
           + badge_html(page1) + badge_html(page2) + badge_html(page3) + f'<main class="body">{body}</main>'
           + badge_html(itvr) + badge_html(fins) + appendix + badge_html(disc) + "</body></html>")
    for k, v in figs.keys.items():
        doc = doc.replace("{fig:" + k + "}", str(v))
    doc = doc.replace("{disc_page}", str(disc_page))
    left = re.findall(r"\{(?:fig:\w+|disc_page|vol30|val30|vol252)\}", doc)
    assert not left, f"unresolved placeholders: {left}"
    Path(out_html).write_text(doc)
    print("wrote", out_html, "| figures:", figs.n, "| links:", len(items), "| keys:", figs.keys)


CSS = r"""
@page { size: Letter; }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
:root { --ind: 1.85in; --navy: #0e3d7e; --serif: Caladea, "Liberation Serif", serif; }
body { font-family: Inter, sans-serif; color: #191919; font-size: 8pt; line-height: 1.38; margin: 0; }
a { color: #1b64be; text-decoration: none; }
b, strong { font-weight: 700; }
p { margin: 0 0 6pt; }
.est { font-family: Inter, sans-serif; font-size: 0.74em; font-weight: 700; letter-spacing: 0.03em; color: #7a4b00;
       background: #fff1cc; padding: 0 2pt; border-radius: 2pt; white-space: nowrap; }

/* ---------- page 1 */
.p1 { height: 9.3in; display: flex; flex-direction: column; overflow: hidden; break-after: page; }
html.first .p1 { height: 10.1in; }
.p1-top { display: flex; justify-content: space-between; align-items: flex-end; padding-bottom: 6pt;
          border-bottom: 0.75pt solid var(--navy); margin-bottom: 10pt; }
.wm { font-size: 12.5pt; font-weight: 700; letter-spacing: 0.16em; text-transform: uppercase; color: var(--navy); line-height: 1; }
.dept { width: 2.2in; font-size: 8pt; line-height: 1.3; }
.dept b { display: block; color: var(--navy); }
.p1-grid { flex: 1; min-height: 0; display: grid; grid-template-columns: 1fr 2.2in; grid-template-rows: minmax(0, 1fr);
           column-gap: 0.25in; }
.p1-main, .p1-side { min-height: 0; overflow: hidden; }
.co { font-size: 22pt; font-weight: 700; color: var(--navy); letter-spacing: -0.01em; line-height: 1.08; margin: 0 0 5pt; }
.hl { font-size: 12.5pt; line-height: 1.25; margin: 0 0 10pt; text-wrap: balance; }
.summary, ul.bul li, .serif p, .body > p, .body li, .itvr p { font-family: var(--serif); font-size: 9.7pt; line-height: 1.36;
                                                              text-align: justify; }
.summary { margin: 0 0 8pt; }
ul.bul { list-style: none; padding: 0; margin: 0; }
ul.bul li { position: relative; padding-left: 12pt; margin: 0 0 7pt; }
ul.bul li::before { content: ""; position: absolute; left: 1.5pt; top: 0.52em; width: 4pt; height: 4pt; border-radius: 50%;
                    background: var(--navy); }
.p1-side { font-size: 7.5pt; line-height: 1.32; }
.rt { font-size: 18pt; font-weight: 700; line-height: 1.05; margin: 1pt 0 4pt; }
.tk { font-weight: 700; }
.ptl { font-weight: 700; }
.rn { font-size: 6.6pt; color: #666; margin-top: 2pt; }
.sec { background: #ececec; font-weight: 700; padding: 3pt 5pt; margin: 9pt 0 4pt; }
.an b { display: block; }
.an span { color: #666; }
.sbh { background: #ececec; font-weight: 700; padding: 2.5pt 5pt; margin: 10pt 0 3pt; }
table.st { width: 100%; border-collapse: collapse; font-size: 7pt; font-variant-numeric: tabular-nums; line-height: 1.28; }
table.st th { font-weight: 600; text-align: left; border-bottom: 0.6pt solid #191919; padding: 1pt 2pt 1.5pt; }
table.st td { padding: 1.6pt 2pt; border-bottom: 0.4pt solid #e2e2e2; vertical-align: top; }
table.st .n { text-align: right; white-space: nowrap; }
table.st tr.tot td { font-weight: 700; border-bottom: none; border-top: 0.6pt solid #191919; }
.sn { font-size: 6.3pt; color: #666; margin-top: 3pt; line-height: 1.3; }
.p1-foot { padding-top: 7pt; }
.p1-foot .srcs { font-size: 6.4pt; color: #555; margin-bottom: 8pt; }
.p1-foot .see { font-size: 9.5pt; font-weight: 700; margin-bottom: 2pt; }
.p1-foot .stmt { font-size: 8pt; line-height: 1.35; }

/* ---------- page 2 */
.p2 { height: 9.3in; display: flex; flex-direction: column; overflow: hidden; break-after: page; }
.p2-grid { flex: 1; min-height: 0; display: grid; grid-template-columns: 2.85in 1fr; grid-template-rows: minmax(0, 1fr);
           column-gap: 0.3in; }
.p2-left, .p2-right { min-height: 0; overflow: hidden; }
.ph { font-size: 9pt; font-weight: 700; border-bottom: 0.8pt solid #191919; padding-bottom: 1.5pt; margin: 0 0 4pt; }
.p2-left .ph ~ .ph { margin-top: 11pt; }
.p2-left svg { display: block; margin: 2pt 0 3pt; }
table.perf, table.cd, table.km { width: 100%; border-collapse: collapse; font-size: 7pt; font-variant-numeric: tabular-nums;
                                 line-height: 1.3; }
table.perf th { font-weight: 600; text-align: right; padding: 0 0 1pt; }
table.perf td { text-align: right; padding: 0.6pt 0; }
table.perf th:first-child, table.perf td:first-child { text-align: left; }
table.cd { table-layout: fixed; }
table.cd td { padding: 1pt 0; border-bottom: 0.4pt solid #eee; white-space: nowrap; }
table.cd td.v { text-align: right; white-space: nowrap; padding-left: 6pt; }
table.cd td.e { text-align: right; padding-left: 3pt; }
table.cd td.e .est { font-size: 5.9pt; }
table.km th { font-weight: 700; text-align: right; padding: 0 0 2pt 4pt; border-bottom: 0.6pt solid #191919; }
table.km td { text-align: right; padding: 1pt 0 1pt 4pt; white-space: nowrap; }
table.km th:first-child, table.km td:first-child { text-align: left; padding-left: 0; white-space: normal; }
table.km tr.grp td { font-weight: 700; padding-top: 5pt; }
table.km tr:not(.grp) td:first-child { padding-left: 6pt; }
.serif p { margin: 0 0 7pt; }
.p2-src { font-size: 6.3pt; color: #555; padding-top: 6pt; line-height: 1.32; }

/* ---------- figures */
.fig { margin: 7pt 0 11pt; break-inside: avoid; }
.fig.tblx { break-inside: auto; }
.fig .ft { font-size: 8.3pt; font-weight: 700; color: var(--navy); line-height: 1.3; margin-bottom: 1pt; break-after: avoid; }
.fig .fs { font-size: 7pt; color: #555; margin: 0 0 3pt; break-after: avoid; }
.fig .fsrc { font-size: 6.5pt; color: #555; margin-top: 2.5pt; line-height: 1.35; }
.fig svg { display: block; max-width: 100%; height: auto; }
.fig .ev-key { font-size: 6.7pt; color: #444; columns: 2; column-gap: 14pt; margin-top: 3pt; }
.fig .ev-key div { break-inside: avoid; }
.fig .ev-key b { color: var(--navy); }
.g2 { display: grid; grid-template-columns: 1fr 1fr; column-gap: 0.25in; }
.tbl { margin: 0; }
.fig table { width: 100%; border-collapse: collapse; font-size: 7pt; line-height: 1.32; border-top: 1pt solid #191919;
             border-bottom: 1pt solid #191919; }
thead { display: table-header-group; }
.fig th { font-weight: 700; text-align: left; padding: 3pt 4pt; vertical-align: bottom; border-bottom: 0.6pt solid #191919; }
.fig td { padding: 2.6pt 4pt; border-bottom: 0.4pt solid #e0e0e0; vertical-align: top; overflow-wrap: break-word; }
.fig tbody tr:last-child td { border-bottom: none; }
tr { break-inside: avoid; }
td.num, th.num { text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }
table.fixed { table-layout: fixed; }
table.fixed th, table.fixed th.num { white-space: normal; }
.pos { color: #006c10; font-weight: 600; }
.neg { color: #b42318; font-weight: 600; }
.longurl { overflow-wrap: anywhere; word-break: break-all; }

/* ---------- page 3 and body: text in an indented column, wide figures full width */
.p3 { padding-top: 2pt; }
ul.bul.ind { margin-left: var(--ind); }
.body { padding-top: 6pt; }
main.body > h2, main.body > h3, main.body > p, main.body > ul, main.body > ol, main.body > blockquote,
main.body > .about, main.body > .fig.narrow { margin-left: var(--ind); }
.body > p { margin: 0 0 6.5pt; }
.body > ul, .body > ol { padding-left: 13pt; margin-top: 0; margin-bottom: 6.5pt; }
.body li { margin: 0 0 3pt; }
.body h2 { font-size: 14pt; font-weight: 400; color: var(--navy); line-height: 1.22; margin: 16pt 0 6pt; break-after: avoid; }
.body > h2:first-child, .body > .about + h2 { margin-top: 0; }
.body h3 { font-size: 9.6pt; font-weight: 700; color: var(--navy); margin: 11pt 0 3pt; break-after: avoid; }
.about { font-size: 7.4pt; color: #555; border-left: 1.5pt solid var(--navy); padding: 3pt 7pt; margin-bottom: 12pt; }
.about p { margin: 0; }
blockquote { margin: 5pt 0; padding: 4pt 8pt; border-left: 2pt solid var(--navy); background: #f4f7fb; }

/* ---------- investment thesis, valuation and risks */
.itvr { break-before: page; margin-left: var(--ind); padding-top: 0.75in; }
.itvr h2 { font-size: 17pt; font-weight: 400; color: var(--navy); margin: 0 0 9pt; line-height: 1.2; }
.itco { font-size: 10pt; font-weight: 700; color: var(--navy); margin-bottom: 8pt; }
.itco i { font-weight: 400; }
.itvr h5 { font-family: var(--serif); font-size: 10pt; font-weight: 700; margin: 10pt 0 2pt; }
.itvr p { margin: 0 0 6pt; }

/* ---------- summary of financials */
.fins { break-before: page; }
.fins h2 { font-size: 15pt; font-weight: 700; margin: 0 0 8pt; color: #191919; }
.g2f { display: grid; grid-template-columns: 1fr 1fr; column-gap: 0.22in; row-gap: 12pt; align-items: start; }
table.sf { width: 100%; border-collapse: collapse; font-size: 6.9pt; font-variant-numeric: tabular-nums; line-height: 1.3; }
table.sf th { color: var(--navy); font-weight: 700; text-align: right; border-top: 0.9pt solid var(--navy);
              border-bottom: 0.6pt solid var(--navy); padding: 2pt 0 2pt 3pt; white-space: nowrap; }
table.sf th:first-child { text-align: left; padding-left: 0; }
table.sf td { text-align: right; padding: 1.3pt 0 1.3pt 3pt; border-bottom: 0.3pt solid #e9e9e9; white-space: nowrap; }
table.sf td:first-child { text-align: left; padding-left: 0; white-space: normal; }
table.sf tr.tot td { font-weight: 700; }
table.sf tr.sub td:first-child { padding-left: 8pt; color: #444; }
.fsn { font-size: 6.6pt; color: #555; margin-top: 10pt; line-height: 1.38; }

/* ---------- appendix and disclosures */
.refs { break-before: page; }
.refs h2 { font-size: 12pt; font-weight: 700; color: var(--navy); margin: 0 0 3pt; }
.refs-note { font-size: 7pt; color: #666; }
.refs ol { columns: 2; column-gap: 12pt; font-size: 6.4pt; line-height: 1.24; padding-left: 0; color: #333; }
.refs li { break-inside: avoid; margin: 0 0 1.2pt 19pt; overflow-wrap: anywhere; }
.disc { break-before: page; font-family: var(--serif); font-size: 8.8pt; line-height: 1.36; }
.disc .dh { font-weight: 700; font-size: 9.6pt; border-bottom: 0.8pt solid #191919; padding-bottom: 2pt; margin: 12pt 0 6pt; }
.disc ul { list-style: none; padding: 0; margin: 0 0 8pt; }
.disc li { position: relative; padding-left: 11pt; margin-bottom: 4pt; }
.disc li::before { content: ""; position: absolute; left: 1pt; top: 0.5em; width: 3.6pt; height: 3.6pt; border-radius: 50%;
                   background: #191919; }
.rh { display: grid; grid-template-columns: 4.7in 1fr; column-gap: 0.25in; margin-top: 14pt; font-family: Inter, sans-serif; }
.rht { font-size: 9pt; margin-bottom: 3pt; }
table.rt2 { border-collapse: collapse; font-size: 7.2pt; width: 100%; align-self: start; }
table.rt2 th { text-align: left; font-weight: 700; vertical-align: bottom; border-bottom: 0.6pt solid #191919; padding: 1pt 3pt; }
table.rt2 td { padding: 2pt 3pt; white-space: nowrap; }
.rsrc { font-family: Inter, sans-serif; font-size: 6.6pt; color: #555; margin: 3pt 0 10pt; }
"""


if __name__ == "__main__":
    build(*sys.argv[1:])
