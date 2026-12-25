#!/usr/bin/env python3
"""Build an equity-research-note HTML (cover + price chart + report body) for PDF printing.

usage: python3 build_note.py <report.md> <cover.json> <out.html> [prices.csv]
"""
import html
import json
import math
import re
import subprocess
import sys
from datetime import date, datetime
from pathlib import Path

import pandas as pd
from bs4 import BeautifulSoup, NavigableString

INK = "#191919"
INK2 = "#666666"
GRID = "#e7e7e7"
AXIS = "#c2c2c2"
NAVY = "#0e3d7e"
SERIES = "#257de0"
MARK = "#0e3d7e"


# ----------------------------------------------------------------- chart
def nice_log_ticks(lo, hi):
    cands = []
    for e in range(-3, 4):
        for m in (1, 2, 5):
            cands.append(m * 10 ** e)
    return [t for t in cands if lo <= t <= hi]


def nice_lin_ticks(lo, hi, n=5):
    span = hi - lo
    raw = span / n
    mag = 10 ** math.floor(math.log10(raw))
    step = min((s * mag for s in (1, 2, 2.5, 5, 10) if s * mag >= raw), default=raw)
    start = math.ceil(lo / step) * step
    ticks, t = [], start
    while t <= hi + 1e-9:
        ticks.append(round(t, 10))
        t += step
    return ticks


def fmt_price(v):
    if v >= 10:
        return f"${v:,.0f}"
    return f"${v:.2f}"


def load_prices(csv_path, start=None, end=None):
    df = pd.read_csv(csv_path, comment="#")
    cols = {c.lower().replace(" ", "_"): c for c in df.columns}
    dcol = cols.get("date") or cols.get("datetime") or cols.get("timestamp") or df.columns[0]
    ccol = cols.get("close") or cols.get("adj_close") or cols.get("adjclose")
    df = df[[dcol, ccol]].rename(columns={dcol: "date", ccol: "close"})
    df["date"] = pd.to_datetime(df["date"], utc=True, errors="coerce").dt.tz_localize(None).dt.normalize()
    df["close"] = pd.to_numeric(df["close"], errors="coerce")
    df = df.dropna().sort_values("date").drop_duplicates("date")
    if start:
        df = df[df["date"] >= pd.Timestamp(start)]
    if end:
        df = df[df["date"] <= pd.Timestamp(end)]
    return df.reset_index(drop=True)


def price_chart_svg(df, events, log=True, width=700, height=236, title=None):
    ml, mr, mt, mb = 44, 62, 18, 26
    pw, ph = width - ml - mr, height - mt - mb
    d0, d1 = df["date"].iloc[0], df["date"].iloc[-1]
    lo, hi = df["close"].min(), df["close"].max()
    if log:
        ylo, yhi = math.log10(lo * 0.85), math.log10(hi * 1.12)
        ticks = nice_log_ticks(10 ** ylo, 10 ** yhi)
        fy = lambda v: mt + ph - (math.log10(v) - ylo) / (yhi - ylo) * ph
    else:
        pad = (hi - lo) * 0.08
        ylo, yhi = max(0, lo - pad), hi + pad
        ticks = nice_lin_ticks(ylo, yhi)
        fy = lambda v: mt + ph - (v - ylo) / (yhi - ylo) * ph
    span = (d1 - d0).days or 1
    fx = lambda d: ml + (d - d0).days / span * pw

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
           f'font-family="Inter, sans-serif" role="img" aria-label="{html.escape(title or "Share price chart")}">']
    out.append(f'<rect x="0" y="0" width="{width}" height="{height}" fill="#ffffff"/>')
    # y grid + ticks
    for t in ticks:
        y = fy(t)
        out.append(f'<line x1="{ml}" x2="{ml + pw}" y1="{y:.1f}" y2="{y:.1f}" stroke="{GRID}" stroke-width="1"/>')
        out.append(f'<text x="{ml - 6}" y="{y + 3:.1f}" font-size="8.5" fill="{INK2}" text-anchor="end" '
                   f'style="font-variant-numeric: tabular-nums">{fmt_price(t)}</text>')
    # baseline
    out.append(f'<line x1="{ml}" x2="{ml + pw}" y1="{mt + ph}" y2="{mt + ph}" stroke="{AXIS}" stroke-width="1"/>')
    # x ticks
    if (d1 - d0).days > 3 * 365:
        xt = [pd.Timestamp(year=y, month=1, day=1) for y in range(d0.year + 1, d1.year + 1)]
        lab = lambda d: str(d.year)
    else:
        xt = []
        cur = pd.Timestamp(year=d0.year, month=((d0.month - 1) // 3) * 3 + 1, day=1)
        while cur <= d1:
            if cur >= d0:
                xt.append(cur)
            cur = cur + pd.DateOffset(months=3)
        lab = lambda d: d.strftime("%b %Y") if d.month == 1 or d == xt[0] else d.strftime("%b")
    for d in xt:
        x = fx(d)
        out.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{mt + ph}" y2="{mt + ph + 4}" stroke="{AXIS}" stroke-width="1"/>')
        out.append(f'<text x="{x:.1f}" y="{mt + ph + 15}" font-size="8.5" fill="{INK2}" text-anchor="middle">{lab(d)}</text>')
    # line
    pts = " ".join(f"{fx(d):.1f},{fy(v):.1f}" for d, v in zip(df["date"], df["close"]))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{SERIES}" stroke-width="1.6" '
               f'stroke-linejoin="round" stroke-linecap="round"/>')
    # end label
    ex, ey = fx(d1), fy(df["close"].iloc[-1])
    out.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="4" fill="{SERIES}" stroke="#ffffff" stroke-width="2"/>')
    out.append(f'<text x="{ex + 8:.1f}" y="{ey + 1:.1f}" font-size="8.5" font-weight="600" fill="{INK}">'
               f'{fmt_price(df["close"].iloc[-1])}</text>')
    out.append(f'<text x="{ex + 8:.1f}" y="{ey + 11:.1f}" font-size="7.5" fill="{INK2}">{d1.strftime("%-d %b %Y")}</text>')
    # events
    placed = []
    for ev in events:
        ed = pd.Timestamp(ev["date"])
        row = df[df["date"] >= ed].head(1)
        if row.empty:
            continue
        d, v = row["date"].iloc[0], row["close"].iloc[0]
        x, y = fx(d), fy(v)
        above = ev.get("pos", "above") == "above"
        ly = y - 11 if above else y + 17
        # nudge labels that would collide
        for (px, py) in placed:
            if abs(px - x) < 12 and abs(py - ly) < 10:
                ly = ly - 11 if above else ly + 11
        placed.append((x, ly))
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{MARK}" stroke="#ffffff" stroke-width="2"/>')
        out.append(f'<text x="{x:.1f}" y="{ly:.1f}" font-size="8.5" font-weight="700" fill="{INK}" text-anchor="middle" '
                   f'paint-order="stroke" stroke="#ffffff" stroke-width="3">{html.escape(str(ev["n"]))}</text>')
    out.append("</svg>")
    return "\n".join(out)


# ----------------------------------------------------------------- body
SIGNED = re.compile(r"(?<![\w.$])([+\-−–]\s?\d[\d,]*(?:\.\d+)?\s?%)")
NUMERIC = re.compile(r"^[\s$~≈<>+\-−–(]*[\d.,]+\s*(%|x|m|M|bn|B|k|K|pp)?\)?[\s*†]*(\[E\]|\(E\)|E)?$")


def md_to_html(md_text):
    r = subprocess.run(["pandoc", "-f", "gfm-tex_math_dollars+footnotes", "-t", "html5", "--wrap=none"],
                       input=md_text, capture_output=True, text=True, check=True)
    return r.stdout


def enhance(body_html, drop_headings=(), col_widths=None):
    """col_widths: {"Header one|Header two": [pct, pct, ...]} fixes column widths on any table
    whose leading header cells start with those texts and whose column count matches."""
    soup = BeautifulSoup(body_html, "html.parser")
    # drop the report's own title H1 (the cover carries the title); if the report uses
    # further H1s as section heads, shift every heading down one level so they nest
    h1s = soup.find_all("h1")
    if h1s:
        h1s[0].decompose()
    if len(h1s) > 1:
        for lvl in (5, 4, 3, 2, 1):
            for h in soup.find_all(f"h{lvl}"):
                h.name = f"h{lvl + 1}"
    # drop any sections the cover already carries
    for title in drop_headings:
        for h in soup.find_all(["h2", "h3"]):
            if h.get_text(strip=True).lower().startswith(title.lower()):
                level = h.name
                node = h.next_sibling
                h.decompose()
                while node is not None:
                    nxt = node.next_sibling
                    if getattr(node, "name", None) in ("h1", "h2") or (getattr(node, "name", None) == level):
                        break
                    node.extract() if hasattr(node, "extract") else None
                    node = nxt
    # tables: wrap, numeric columns, signed percentages
    for t in soup.find_all("table"):
        wrap = soup.new_tag("div", attrs={"class": "tbl"})
        t.wrap(wrap)
        heads = [th.get_text(" ", strip=True).lower() for th in t.find_all("th")]
        for key, widths in (col_widths or {}).items():
            keys = [k.strip().lower() for k in key.split("|")]
            if len(widths) == len(heads) and all(h.startswith(k) for h, k in zip(heads, keys)):
                cg = soup.new_tag("colgroup")
                for w in widths:
                    cg.append(soup.new_tag("col", attrs={"style": f"width:{w}%"}))
                t.insert(0, cg)
                t["class"] = t.get("class", []) + ["fixed"]
        rows = t.find_all("tr")
        body_rows = [r for r in rows if r.find("td")]
        ncols = max((len(r.find_all(["td", "th"])) for r in rows), default=0)
        for ci in range(ncols):
            cells = [r.find_all(["td", "th"])[ci] for r in body_rows if len(r.find_all(["td", "th"])) > ci]
            vals = [c.get_text(" ", strip=True) for c in cells if c.get_text(strip=True)]
            if vals and sum(bool(NUMERIC.match(v)) for v in vals) / len(vals) >= 0.8:
                for r in rows:
                    cs = r.find_all(["td", "th"])
                    if len(cs) > ci:
                        cs[ci]["class"] = cs[ci].get("class", []) + ["num"]
        for td in t.find_all("td"):
            for s in list(td.find_all(string=True)):
                if not SIGNED.search(s):
                    continue
                parts, last = [], 0
                for m in SIGNED.finditer(s):
                    parts.append(NavigableString(s[last:m.start()]))
                    tok = m.group(1)
                    cls = "pos" if tok.lstrip()[0] == "+" else "neg"
                    sp = soup.new_tag("span", attrs={"class": cls})
                    sp.string = tok
                    parts.append(sp)
                    last = m.end()
                parts.append(NavigableString(s[last:]))
                for p in parts:
                    s.insert_before(p)
                s.extract()
    # estimate badges
    for s in list(soup.find_all(string=re.compile(r"\bESTIMATES?\b"))):
        if s.parent and s.parent.name in ("code", "pre"):
            continue
        new = html.escape(str(s))
        new = re.sub(r"\b(ESTIMATES?)\b", r'<span class="est">\1</span>', new)
        s.replace_with(BeautifulSoup(new, "html.parser"))
    # long links: show compact text
    for a in soup.find_all("a"):
        if a.get_text(strip=True).startswith("http") and len(a.get_text(strip=True)) > 70:
            a["class"] = a.get("class", []) + ["longurl"]
    return str(soup)


def badge(fragment):
    """Wrap ESTIMATE / ESTIMATES in text nodes (never attributes) in the .est badge, as the body does."""
    soup = BeautifulSoup(fragment, "html.parser")
    for s in list(soup.find_all(string=re.compile(r"\bESTIMATES?\b"))):
        if s.parent and (s.parent.name in ("code", "pre") or "est" in (s.parent.get("class") or [])):
            continue
        new = re.sub(r"\b(ESTIMATES?)\b", r'<span class="est">\1</span>', html.escape(str(s), quote=False))
        s.replace_with(BeautifulSoup(new, "html.parser"))
    return str(soup)


CSS = r"""
@page { size: Letter; }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: Inter, sans-serif; color: #191919; font-size: 8.6pt; line-height: 1.42; margin: 0; }
a { color: #1b64be; text-decoration: none; }
p { margin: 0 0 5.5pt; }
ul, ol { margin: 0 0 6pt; padding-left: 14pt; }
li { margin: 0 0 2.5pt; }
strong { font-weight: 650; }
.banner { background: #0e3d7e; color: #fff; padding: 9pt 12pt 8pt; display: flex; justify-content: space-between; align-items: flex-end; }
.banner .kicker { font-size: 7pt; letter-spacing: 0.08em; text-transform: uppercase; opacity: 0.85; }
.banner .co { font-size: 15pt; font-weight: 700; letter-spacing: -0.01em; margin-top: 2pt; }
.banner .co .tkr { font-weight: 500; font-size: 10pt; opacity: 0.9; margin-left: 6pt; }
.banner .right { text-align: right; font-size: 7.6pt; line-height: 1.35; opacity: 0.95; }
.headline { font-size: 15.5pt; line-height: 1.18; font-weight: 700; color: #0e3d7e; margin: 10pt 0 3pt; letter-spacing: -0.01em; }
.dek { font-size: 9.2pt; color: #444; margin: 0 0 8pt; }
.cover-grid { display: grid; grid-template-columns: 1fr 2.45in; gap: 12pt; align-items: start; }
.thesis h2, .sidebar h3 { margin-top: 0; }
.thesis ul { padding-left: 11pt; }
.thesis li { margin-bottom: 4pt; }
.sidebar { font-size: 7.3pt; line-height: 1.32; }
.sidebar .box { border: 0.6pt solid #c9d6ea; background: #f4f7fb; padding: 6pt 7pt; margin-bottom: 7pt; }
.sidebar .box h3 { font-size: 7.4pt; letter-spacing: 0.06em; text-transform: uppercase; color: #0e3d7e; margin: 0 0 4pt; font-weight: 700; }
.stance { font-size: 10pt; font-weight: 700; color: #0e3d7e; }
.stance-note { color: #555; font-size: 7.2pt; margin-top: 2pt; }
.ptrow { display: grid; grid-template-columns: repeat(3, 1fr); gap: 3pt; text-align: center; margin: 2pt 0 3pt; }
.ptrow div { background: #fff; border: 0.6pt solid #d8e1ee; padding: 3pt 0 2pt; }
.ptrow .lbl { font-size: 6.6pt; color: #666; text-transform: uppercase; letter-spacing: 0.05em; }
.ptrow .val { font-size: 11pt; font-weight: 700; color: #191919; }
.ptrow .base { border-color: #0e3d7e; }
.kd { width: 100%; border-collapse: collapse; }
.kd td { padding: 2pt 0; border-bottom: 0.5pt solid #e1e7f0; vertical-align: top; }
.kd td.v { text-align: right; font-weight: 600; font-variant-numeric: tabular-nums; padding-left: 6pt; white-space: nowrap; }
.kd .src { color: #777; font-size: 6.4pt; font-weight: 400; display: block; }
.next li { margin-bottom: 2.5pt; }
.next .when { font-weight: 650; color: #0e3d7e; }
figure.chart { margin: 10pt 0 10pt; break-inside: avoid; }
figure.chart svg { max-width: 100%; height: auto; }
.cats { margin-top: 2pt; break-inside: avoid; }
.cats h2 { margin-top: 3pt; }
.cats .tbl { margin: 3pt 0 3pt; }
.cats td.mv { text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }
.cats th.mv { text-align: right; }
.cats .cap { font-size: 6.8pt; color: #666; line-height: 1.35; margin: 0; }
table.fixed { table-layout: fixed; }
table.fixed th, table.fixed th.num { white-space: normal; }
figure.chart .ct { font-size: 8.6pt; font-weight: 650; color: #191919; margin-bottom: 2pt; }
figure.chart figcaption { font-size: 6.8pt; color: #666; margin-top: 2pt; line-height: 1.35; }
.ev-key { font-size: 6.8pt; color: #444; columns: 2; column-gap: 14pt; margin-top: 3pt; }
.ev-key div { break-inside: avoid; }
.ev-key b { color: #0e3d7e; }
.body { break-before: page; }
h2 { font-size: 11.5pt; color: #0e3d7e; margin: 13pt 0 5pt; padding-bottom: 2pt; border-bottom: 1pt solid #0e3d7e; break-after: avoid; font-weight: 700; }
h3 { font-size: 9.4pt; color: #191919; margin: 9pt 0 3.5pt; break-after: avoid; font-weight: 700; }
h4 { font-size: 8.6pt; margin: 7pt 0 3pt; break-after: avoid; }
.tbl { margin: 4pt 0 9pt; }
table { width: 100%; border-collapse: collapse; font-size: 7.15pt; line-height: 1.32; }
thead { display: table-header-group; }
th { background: #0e3d7e; color: #fff; font-weight: 600; text-align: left; padding: 3.5pt 4pt; vertical-align: bottom; }
td { padding: 3pt 4pt; border-bottom: 0.5pt solid #e3e3e3; vertical-align: top; overflow-wrap: break-word; }
tbody tr:nth-child(even) td { background: #f6f8fb; }
tr { break-inside: avoid; }
td.num, th.num { text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }
.pos { color: #006c10; font-weight: 600; }
.neg { color: #b42318; font-weight: 600; }
.est { font-size: 0.82em; font-weight: 700; letter-spacing: 0.03em; color: #7a4b00; background: #fff1cc; padding: 0 2pt; border-radius: 2pt; }
blockquote { margin: 5pt 0; padding: 4pt 8pt; border-left: 2pt solid #0e3d7e; background: #f4f7fb; color: #333; }
code { font-family: "DejaVu Sans Mono", monospace; font-size: 0.9em; }
hr { border: 0; border-top: 0.5pt solid #c2c2c2; margin: 9pt 0; }
.longurl { overflow-wrap: anywhere; word-break: break-all; }
section.footnotes, .footnotes { font-size: 6.8pt; color: #444; }
.sources li, .refs li { font-size: 6.9pt; overflow-wrap: anywhere; }
th .est { background: rgba(255,255,255,0.18); color: #fff; }
.refs { break-before: page; }
.refs ol { columns: 2; column-gap: 12pt; font-size: 6.4pt; line-height: 1.24; padding-left: 0; color: #333; }
.refs li { break-inside: avoid; margin: 0 0 1.2pt 19pt; overflow-wrap: anywhere; }
.refs-note { font-size: 7pt; color: #666; }
.thesis li a, .kd a { color: #1b64be; }
.disclaimer { margin-top: 12pt; font-size: 6.6pt; color: #666; border-top: 0.5pt solid #c2c2c2; padding-top: 5pt; break-inside: avoid; }
"""


def build(report_md, cover_json, out_html, prices_csv=None):
    cover = json.loads(Path(cover_json).read_text())
    md = Path(report_md).read_text()
    body = enhance(md_to_html(md), cover.get("drop_headings", []), cover.get("col_widths"))

    def figure(ch, svg_name):
        df = load_prices(prices_csv, ch.get("start"), ch.get("end"))
        svg = price_chart_svg(df, ch.get("events", []), log=ch.get("log", True), title=ch.get("title"),
                              width=ch.get("width", 700), height=ch.get("height", 236))
        Path(out_html).with_name(svg_name).write_text(svg)
        key = "".join(f'<div><b>{html.escape(str(e["n"]))}</b> {e["label"]}</div>' for e in ch.get("events", []))
        return (f'<figure class="chart"><div class="ct">{ch.get("title", "")}</div>{svg}'
                f'<div class="ev-key">{key}</div><figcaption>{ch.get("caption", "")}</figcaption></figure>')

    have_prices = prices_csv and Path(prices_csv).exists()
    # the lead price chart opens the body (page 2), right after the report's first paragraph
    if have_prices and cover.get("chart"):
        bsoup = BeautifulSoup(body, "html.parser")
        chart_soup = BeautifulSoup(figure(cover["chart"], "price_chart.svg"), "html.parser")
        first_p = bsoup.find("p")
        if first_p is not None:
            first_p.insert_after(chart_soup)
        else:
            bsoup.insert(0, chart_soup)
        body = str(bsoup)
    # extra charts placed inside the body, right after the first heading whose text starts with `after_heading`
    if have_prices and cover.get("body_charts"):
        bsoup = BeautifulSoup(body, "html.parser")
        for i, ch in enumerate(cover["body_charts"], 1):
            target = next((h for h in bsoup.find_all(["h2", "h3"])
                           if h.get_text(strip=True).lower().startswith(ch["after_heading"].lower())), None)
            if target is None:
                print("WARN: heading not found for body chart:", ch["after_heading"])
                continue
            target.insert_after(BeautifulSoup(figure(ch, f"price_chart_{i}.svg"), "html.parser"))
        body = str(bsoup)

    # appendix: every distinct link cited in the cover and body, so citations survive printing
    seen, items = set(), []
    for a in BeautifulSoup(" ".join(cover["thesis"]) + cover.get("next_caption", "") + body,
                           "html.parser").find_all("a", href=True):
        href = a["href"]
        if href.startswith("#") or href in seen:
            continue
        seen.add(href)
        items.append(f'<li>{html.escape(a.get_text(" ", strip=True))}: <a href="{html.escape(href)}">{html.escape(href)}</a></li>')
    appendix = (f'<section class="refs"><h2>Appendix: source links ({len(items)})</h2>'
                f'<p class="refs-note">Every distinct link cited in this note, in order of first citation. Link text gives the source and date.</p>'
                f'<ol>{"".join(items)}</ol></section>') if items else ""
    kd_rows = "".join(
        f'<tr><td>{r[0]}' + (f'<span class="src">{r[2]}</span>' if len(r) > 2 and r[2] else "") + f'</td><td class="v">{r[1]}</td></tr>'
        for r in cover["key_data"])
    pt = cover["pt_range"]
    thesis = badge("".join(f"<li>{b}</li>" for b in cover["thesis"]))

    # next-catalysts table across the foot of the cover: timing, event, our odds, weighted day-0 move
    cats = ""
    if cover.get("next_catalysts"):
        def mv_cls(v):
            v = v.strip()
            return "pos" if v.startswith("+") else "neg" if v[:1] in ("−", "-") else ""
        hdr = cover.get("next_headers", ["Timing", "Catalyst", "Our probability (ESTIMATE)", "Weighted day-0 move (ESTIMATE)"])
        widths = cover.get("next_widths", [20, 36, 30, 14])
        cols = "".join(f'<col style="width:{w}%">' for w in widths)
        rows = "".join(
            f'<tr><td>{c["when"]}</td><td>{c["what"]}</td><td>{c["odds"]}</td>'
            f'<td class="mv"><span class="{mv_cls(c["move"])}">{c["move"]}</span></td></tr>'
            for c in cover["next_catalysts"])
        cats = badge(
            f'<section class="cats"><h2>{cover.get("next_title", "Next catalysts")}</h2>'
            f'<div class="tbl"><table class="fixed"><colgroup>{cols}</colgroup><thead><tr>'
            + "".join(f'<th class="mv">{h}</th>' if i == len(hdr) - 1 else f"<th>{h}</th>" for i, h in enumerate(hdr))
            + f'</tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p class="cap">{cover.get("next_caption", "")}</p></section>')

    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>{html.escape(cover['doc_title'])}</title><style>{CSS}</style></head><body>
<header class="banner"><div><div class="kicker">{cover['kicker']}</div>
<div class="co">{cover['company']}<span class="tkr">{cover['ticker']}</span></div></div>
<div class="right">{cover['banner_right']}</div></header>
<h1 class="headline">{cover['headline']}</h1>
<p class="dek">{cover['dek']}</p>
<div class="cover-grid">
<section class="thesis"><h2>Investment thesis</h2><ul>{thesis}</ul></section>
<aside class="sidebar">
<div class="box"><h3>Our stance</h3><div class="stance">{cover['stance']}</div><div class="stance-note">{cover.get('stance_note', '')}</div></div>
<div class="box"><h3>12-month value range (ESTIMATE)</h3>
<div class="ptrow"><div><div class="lbl">Bear</div><div class="val">{pt['bear']}</div></div>
<div class="base"><div class="lbl">Base</div><div class="val">{pt['base']}</div></div>
<div><div class="lbl">Bull</div><div class="val">{pt['bull']}</div></div></div>
<div class="stance-note">{pt.get('note', '')}</div></div>
<div class="box"><h3>Key data</h3><table class="kd">{kd_rows}</table></div>
</aside></div>
{cats}
<main class="body">{body}
{appendix}
<div class="disclaimer">{cover.get('disclaimer', '')}</div></main>
</body></html>"""
    page = re.sub(r"\bESTIMATE\)", 'ESTIMATE)', page)
    Path(out_html).write_text(page)
    print("wrote", out_html)


if __name__ == "__main__":
    build(*sys.argv[1:])
