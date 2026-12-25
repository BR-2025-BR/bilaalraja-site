#!/usr/bin/env python3
"""Sell-side format of the research note.

Front page: masthead, headline, bold summary and lead-in paragraphs, and a sidebar with
the rating box, key data, reported financials and performance against XBI. Page 2: five
exhibits. Then the report body, with every table and chart numbered as an exhibit with a
source line, the source-link appendix and the disclaimer. Chart data is parsed from the
report's own tables and the price files, so the charts match the text.

usage: python3 build_sellside.py <report.md> <config.json> <out.html> <tlsa_prices.csv> <xbi_prices.csv>
"""
import html
import json
import re
import sys
from pathlib import Path

import pandas as pd
from bs4 import BeautifulSoup

from build_note import (AXIS, GRID, INK, INK2, NAVY, badge, enhance, load_prices, md_to_html,
                        nice_lin_ticks, price_chart_svg)

# dataviz reference palette: series blue + orange for two series; blue <-> red for polarity
BLUE, ORANGE, RED, NEUTRAL = "#257de0", "#f47230", "#ec4647", "#8a8a8a"
SURFACE = "#ffffff"


def esc(s):
    return html.escape(str(s))


# ------------------------------------------------------------------ report tables
def plain(cell):
    cell = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", cell)
    return cell.replace("**", "").strip()


def md_tables(md):
    """Every pipe table in the Markdown, as rows of plain-text cells (header row first)."""
    out, lines, i = [], md.splitlines(), 0
    while i < len(lines) - 1:
        if lines[i].startswith("|") and re.match(r"^\|[\s:]*-{3,}", lines[i + 1]):
            rows, j = [], i
            while j < len(lines) and lines[j].startswith("|"):
                if j != i + 1:
                    rows.append([plain(c) for c in lines[j].strip().strip("|").split("|")])
                j += 1
            out.append(rows)
            i = j
        else:
            i += 1
    return out


def table_by_head(tables, prefix):
    for t in tables:
        if t and t[0][0].lower().startswith(prefix.lower()):
            return t
    raise SystemExit(f"table not found in report: {prefix}")


def num(s):
    """First number in a cell, signed; None for a dash or blank."""
    m = re.search(r"([+\-−–]?)\s?(\d+(?:\.\d+)?)", s)
    if not m:
        return None
    v = float(m.group(2))
    return -v if m.group(1) and m.group(1) in "-−–" else v


# ------------------------------------------------------------------ svg helpers
def svg_open(w, h, label):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="Inter, sans-serif" role="img" aria-label="{esc(label)}">',
            f'<rect width="{w}" height="{h}" fill="{SURFACE}"/>']


def txt(x, y, s, size=8, fill=INK, anchor="start", weight=400, tab=False, halo=False):
    style = ' style="font-variant-numeric: tabular-nums"' if tab else ""
    ring = f' paint-order="stroke" stroke="{SURFACE}" stroke-width="3" stroke-linejoin="round"' if halo else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{weight}"{style}{ring}>{esc(s)}</text>')


def cover_ticks(lo, hi, n=5):
    """nice_lin_ticks, extended by whole steps until the ticks span [lo, hi]."""
    t = nice_lin_ticks(lo, hi, n)
    step = t[1] - t[0] if len(t) > 1 else max(hi - lo, 1)
    while t[0] > lo + 1e-9:
        t.insert(0, round(t[0] - step, 10))
    while t[-1] < hi - 1e-9:
        t.append(round(t[-1] + step, 10))
    return t


def hbar(x0, x1, y, t, fill, r=4):
    """Horizontal bar from baseline x0 to data end x1: rounded data end, square at the baseline."""
    if abs(x1 - x0) < 0.6:
        return ""
    r = min(r, abs(x1 - x0), t / 2)
    s = 1 if x1 >= x0 else -1
    d = (f"M{x0:.1f},{y:.1f} H{x1 - s * r:.1f} Q{x1:.1f},{y:.1f} {x1:.1f},{y + r:.1f} "
         f"V{y + t - r:.1f} Q{x1:.1f},{y + t:.1f} {x1 - s * r:.1f},{y + t:.1f} H{x0:.1f} Z")
    return f'<path d="{d}" fill="{fill}"/>'


def x_axis_pct(out, fx, ticks, y0, y1, fmt):
    for t in ticks:
        x = fx(t)
        out.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{y0:.1f}" y2="{y1:.1f}" '
                   f'stroke="{AXIS if t == 0 else GRID}" stroke-width="1"/>')
        out.append(txt(x, y1 + 11, fmt(t), 7.5, INK2, "middle", tab=True))


def legend(out, x, y, items):
    """items: [(label, color, kind)] kind 'sq' swatch or 'ln' line key; text stays in ink."""
    for label, color, kind in items:
        if kind == "ln":
            out.append(f'<line x1="{x}" x2="{x + 12}" y1="{y - 3}" y2="{y - 3}" stroke="{color}" stroke-width="2"/>')
        else:
            out.append(f'<rect x="{x}" y="{y - 7}" width="8" height="8" rx="2" fill="{color}"/>')
        out.append(txt(x + 15, y, label, 7.5, INK2))
        x += 15 + 4.6 * len(label) + 14


# ------------------------------------------------------------------ exhibits
def risk_reward_svg(df, scen, pt, width=700, height=204):
    ml, mr, mt, mb = 44, 118, 20, 26
    pw, ph = width - ml - mr, height - mt - mb
    d0, dnow = df["date"].iloc[0], df["date"].iloc[-1]
    d1 = dnow + pd.DateOffset(months=12)
    pnow = float(df["close"].iloc[-1])
    ticks = cover_ticks(0, max(list(df["close"]) + [s["value"] for s in scen]), 6)
    yhi = ticks[-1]
    fy = lambda v: mt + ph - v / yhi * ph
    span = (d1 - d0).days
    fx = lambda d: ml + (d - d0).days / span * pw
    xn, x2 = fx(dnow), fx(d1)
    out = svg_open(width, height, "TLSA daily close and 12-month scenario values")
    out.append(f'<rect x="{xn:.1f}" y="{mt}" width="{x2 - xn:.1f}" height="{ph}" fill="#f3f5f8"/>')
    out.append(txt(xn + 6, mt + 10, "Next 12 months (ESTIMATE)", 7.5, INK2))
    for t in ticks:
        y = fy(t)
        out.append(f'<line x1="{ml}" x2="{x2:.1f}" y1="{y:.1f}" y2="{y:.1f}" stroke="{GRID}"/>')
        out.append(txt(ml - 6, y + 3, f"${t:.2f}", 7.5, INK2, "end", tab=True))
    out.append(f'<line x1="{ml}" x2="{x2:.1f}" y1="{mt + ph}" y2="{mt + ph}" stroke="{AXIS}"/>')
    cur = pd.Timestamp(year=d0.year, month=((d0.month - 1) // 3) * 3 + 1, day=1)
    while cur <= d1:
        if cur >= d0:
            x = fx(cur)
            out.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{mt + ph}" y2="{mt + ph + 4}" stroke="{AXIS}"/>')
            out.append(txt(x, mt + ph + 15, cur.strftime("%b %Y") if cur.month == 1 else cur.strftime("%b"),
                           7.5, INK2, "middle"))
        cur += pd.DateOffset(months=3)
    pts = " ".join(f"{fx(d):.1f},{fy(v):.1f}" for d, v in zip(df["date"], df["close"]))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="1.6" '
               f'stroke-linejoin="round" stroke-linecap="round"/>')
    ypt = fy(pt)
    out.append(f'<line x1="{xn:.1f}" x2="{x2:.1f}" y1="{ypt:.1f}" y2="{ypt:.1f}" stroke="{NAVY}" '
               f'stroke-width="1.4" stroke-dasharray="1 3" stroke-linecap="round"/>')
    color = {"bull": BLUE, "base": NEUTRAL, "bear": RED}
    labels = []
    for s in scen:
        y2 = fy(s["value"])
        out.append(f'<line x1="{xn:.1f}" y1="{fy(pnow):.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color[s["key"]]}" '
                   f'stroke-width="1.6" stroke-dasharray="4 3"/>')
        out.append(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="4" fill="{color[s["key"]]}" stroke="{SURFACE}" stroke-width="2"/>')
        labels.append([y2, f'{s["name"]} ${s["value"]:.2f} · {s["prob"]}%', 400])
    labels.append([ypt, f"Price target ${pt:.2f}", 700])
    labels.sort(key=lambda r: r[0])
    for i in range(1, len(labels)):  # keep right-hand labels at least 11px apart
        if labels[i][0] - labels[i - 1][0] < 11:
            shift = (11 - (labels[i][0] - labels[i - 1][0])) / 2
            labels[i - 1][0] -= shift
            labels[i][0] += shift
    for y, s, w in labels:
        out.append(txt(x2 + 8, y + 3, s, 7.8, INK, weight=w, halo=True))
    out.append(f'<circle cx="{xn:.1f}" cy="{fy(pnow):.1f}" r="4" fill="{BLUE}" stroke="{SURFACE}" stroke-width="2"/>')
    out.append(txt(xn - 7, fy(pnow) - 17, f"${pnow:.2f} on {dnow.strftime('%-d %b %Y')}", 7.8, INK, "end", 600, halo=True))
    out.append("</svg>")
    return "\n".join(out)


def diverging_bars_svg(rows, width=338, label_w=126, row_h=15, fmt=lambda v: f"{v:+.1f}%"):
    """rows: [(label, value)] -> horizontal bars from zero, blue up / red down, value at the tip."""
    vals = [v for _, v in rows]
    lo, hi = min(0, min(vals)), max(0, max(vals))
    ml, mr, mt, mb = label_w, 6, 4, 18
    pw = width - ml - mr
    k = 36 / pw  # share of the plot each side kept free for a value label
    span = (hi - lo) / (1 - 2 * k)
    dlo, dhi = lo - k * span, hi + k * span
    fx = lambda v: ml + (v - dlo) / (dhi - dlo) * pw
    height = mt + row_h * len(rows) + mb
    out = svg_open(width, height, "Weighted day-0 move by catalyst")
    ticks = [t for t in range(-30, 31, 5) if dlo <= t <= dhi]
    x_axis_pct(out, fx, ticks, mt, mt + row_h * len(rows), lambda t: f"{t:+d}%" if t else "0%")
    t = 8
    for i, (label, v) in enumerate(rows):
        y = mt + i * row_h + (row_h - t) / 2
        out.append(txt(ml - 6, y + t - 1.5, label, 7.6, INK, "end"))
        out.append(hbar(fx(0), fx(v), y, t, BLUE if v >= 0 else RED))
        tx = fx(v) + (4 if v >= 0 else -4)
        out.append(txt(tx, y + t - 1.5, fmt(v), 7.4, INK, "start" if v >= 0 else "end", 600, tab=True))
    out.append("</svg>")
    return "\n".join(out)


def dumbbell_svg(rows, width=338, label_w=112, row_h=15.5):
    """rows: [(label, day0, d20)] -> two dots per row joined by a hairline."""
    vals = [v for r in rows for v in r[1:]]
    lo, hi = min(vals + [0]), max(vals + [0])
    ml, mr, mt, mb = label_w, 10, 18, 18
    pw = width - ml - mr
    dlo, dhi = lo - 2, hi + 2
    fx = lambda v: ml + (v - dlo) / (dhi - dlo) * pw
    height = mt + row_h * len(rows) + mb
    out = svg_open(width, height, "Median day-0 and 20-day moves by event type")
    legend(out, ml, 10, [("Median day-0 move", BLUE, "sq"), ("Median 20-day move", ORANGE, "sq")])
    ticks = [t for t in range(-25, 16, 5) if dlo <= t <= dhi]
    x_axis_pct(out, fx, ticks, mt + 2, mt + row_h * len(rows), lambda t: f"{t:+d}%" if t else "0%")
    for i, (label, a, b) in enumerate(rows):
        y = mt + i * row_h + row_h / 2 + 2
        out.append(txt(ml - 6, y + 3, label, 7.6, INK, "end"))
        out.append(f'<line x1="{fx(a):.1f}" x2="{fx(b):.1f}" y1="{y:.1f}" y2="{y:.1f}" stroke="{AXIS}" stroke-width="2"/>')
        for v, c in ((a, BLUE), (b, ORANGE)):
            out.append(f'<circle cx="{fx(v):.1f}" cy="{y:.1f}" r="4.2" fill="{c}" stroke="{SURFACE}" stroke-width="2"/>')
    out.append("</svg>")
    return "\n".join(out)


def runway_svg(rows, today_months, today_label, width=338, label_w=118, row_h=26):
    """rows: [(label, sublabel, months, ends)] -> months-of-runway bars with a 'today' line."""
    ml, mr, mt, mb = label_w, 12, 16, 18
    pw = width - ml - mr
    dhi = 13.5
    fx = lambda v: ml + v / dhi * pw
    height = mt + row_h * len(rows) + mb
    out = svg_open(width, height, "Months of runway from 30 Jun 2026")
    ticks = list(range(0, 13, 3))
    x_axis_pct(out, fx, ticks, mt, mt + row_h * len(rows), lambda t: f"{t} mo")
    xt = fx(today_months)
    out.append(f'<line x1="{xt:.1f}" x2="{xt:.1f}" y1="{mt - 6}" y2="{mt + row_h * len(rows):.1f}" stroke="{INK}" '
               f'stroke-width="1.2" stroke-dasharray="3 2"/>')
    out.append(txt(xt + 4, mt - 6, today_label, 7.4, INK, weight=600, halo=True))
    t = 12
    for i, (label, sub, m, ends) in enumerate(rows):
        y = mt + i * row_h + (row_h - t) / 2
        out.append(txt(ml - 6, y + 5, label, 7.6, INK, "end"))
        out.append(txt(ml - 6, y + 14, sub, 7, INK2, "end"))
        out.append(hbar(fx(0), fx(m), y, t, BLUE))
        lab = f"{m:.1f} mo · {ends}"
        if fx(m) + 4 + 4.3 * len(lab) > width - 2:  # no room outside: inside the bar, white on blue
            out.append(txt(fx(m) - 5, y + t - 3, lab, 7.4, "#ffffff", "end", 600))
        else:
            out.append(txt(fx(m) + 4, y + t - 3, lab, 7.4, INK, weight=600, halo=True))
    out.append("</svg>")
    return "\n".join(out)


def grouped_bars_svg(rows, names, width=338, label_w=92, row_h=20):
    """rows: [(label, v1, v2 or None)] -> paired horizontal bars, value at each tip."""
    ml, mr, mt, mb = label_w, 30, 18, 18
    pw = width - ml - mr
    dhi = max(v for r in rows for v in r[1:] if v is not None) * 1.08
    fx = lambda v: ml + v / dhi * pw
    height = mt + row_h * len(rows) + mb
    out = svg_open(width, height, "Dilution by financing scenario")
    legend(out, ml, 10, [(names[0], BLUE, "sq"), (names[1], ORANGE, "sq")])
    ticks = [t for t in range(0, 61, 10) if t <= dhi]
    x_axis_pct(out, fx, ticks, mt + 2, mt + row_h * len(rows), lambda t: f"{t}%")
    t, gap = 7, 2
    for i, (label, a, b) in enumerate(rows):
        y = mt + i * row_h + (row_h - 2 * t - gap) / 2 + 2
        out.append(txt(ml - 6, y + t + 2, label, 7.6, INK, "end"))
        for j, (v, c) in enumerate(((a, BLUE), (b, ORANGE))):
            yy = y + j * (t + gap)
            if v is None:
                out.append(txt(fx(0) + 3, yy + t - 1, "n/a", 6.8, INK2))
                continue
            out.append(hbar(fx(0), fx(v), yy, t, c, r=3))
            out.append(txt(fx(v) + 3, yy + t - 1, f"{v:.1f}%", 6.8, INK, tab=True))
    out.append("</svg>")
    return "\n".join(out)


def rebased_svg(t_df, x_df, width=230, height=100):
    """TLSA vs XBI rebased to 100 over the same sessions; direct end labels plus a legend."""
    m = t_df.merge(x_df, on="date", suffixes=("_t", "_x"))
    m["t"] = m["close_t"] / m["close_t"].iloc[0] * 100
    m["x"] = m["close_x"] / m["close_x"].iloc[0] * 100
    ml, mr, mt, mb = 26, 46, 14, 16
    pw, ph = width - ml - mr, height - mt - mb
    ticks = cover_ticks(min(m["t"].min(), m["x"].min()), max(m["t"].max(), m["x"].max()), 4)
    lo, hi = ticks[0], ticks[-1]
    fy = lambda v: mt + ph - (v - lo) / (hi - lo) * ph
    d0, d1 = m["date"].iloc[0], m["date"].iloc[-1]
    fx = lambda d: ml + (d - d0).days / max((d1 - d0).days, 1) * pw
    out = svg_open(width, height, "TLSA and XBI rebased to 100")
    legend(out, ml, 8, [("TLSA", BLUE, "ln"), ("XBI", ORANGE, "ln")])
    for t in ticks:
        out.append(f'<line x1="{ml}" x2="{ml + pw}" y1="{fy(t):.1f}" y2="{fy(t):.1f}" stroke="{GRID}"/>')
        out.append(txt(ml - 4, fy(t) + 3, f"{t:.0f}", 6.8, INK2, "end", tab=True))
    for lab_d in (d0, d1):
        out.append(txt(fx(lab_d), height - 4, lab_d.strftime("%b %Y"), 6.8, INK2, "start" if lab_d == d0 else "end"))
    ends = []
    for col, c in (("x", ORANGE), ("t", BLUE)):
        pts = " ".join(f"{fx(d):.1f},{fy(v):.1f}" for d, v in zip(m["date"], m[col]))
        out.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="1.5" stroke-linejoin="round"/>')
        ends.append([fy(m[col].iloc[-1]), f'{"TLSA" if col == "t" else "XBI"} {m[col].iloc[-1]:.0f}'])
    ends.sort()
    if ends[1][0] - ends[0][0] < 10:
        ends[0][0] -= 5
        ends[1][0] += 5
    for y, s in ends:
        out.append(txt(ml + pw + 4, y + 3, s, 7, INK, weight=600))
    out.append("</svg>")
    return "\n".join(out)


def exhibit(n, title, inner, source, sub="", cls=""):
    return (f'<div class="exh {cls}"><div class="xt"><span class="xn">Exhibit {n}:</span> {title}</div>'
            + (f'<div class="xs">{sub}</div>' if sub else "") + inner
            + (f'<div class="xsrc">Source: {source}</div>' if source else "") + "</div>")


# ------------------------------------------------------------------ market data
def adtv(csv_path, end, sessions=63):
    raw = pd.read_csv(csv_path)
    raw["Date"] = pd.to_datetime(raw["Date"])
    raw = raw[raw["Date"] <= end].tail(sessions)
    c = "Close as traded (per ADS/share)" if "Close as traded (per ADS/share)" in raw.columns else "Close"
    v = "Volume as traded (ADS/shares)" if "Volume as traded (ADS/shares)" in raw.columns else "Volume"
    return (raw[c] * raw[v]).mean()


CSS = r"""
@page { size: Letter; }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: Inter, sans-serif; color: #191919; font-size: 8.4pt; line-height: 1.42; margin: 0; }
a { color: #1b64be; text-decoration: none; }
p { margin: 0 0 5.5pt; }
ul, ol { margin: 0 0 6pt; padding-left: 14pt; }
li { margin: 0 0 2.5pt; }
strong, b { font-weight: 650; }
.mast { border-top: 3.5pt solid #0e3d7e; padding-top: 5pt; display: flex; justify-content: space-between; align-items: baseline;
        font-size: 7.2pt; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: #0e3d7e; }
.mast .r { letter-spacing: 0; text-transform: none; font-weight: 500; color: #666; }
.co { font-size: 20pt; font-weight: 700; color: #0e3d7e; letter-spacing: -0.015em; margin: 9pt 0 1pt; line-height: 1.1; }
.hl { font-size: 12.6pt; font-weight: 650; line-height: 1.24; margin: 0 0 8pt; padding-bottom: 7pt; border-bottom: 0.75pt solid #c2c2c2; }
.front { display: grid; grid-template-columns: 1fr 2.6in; gap: 15pt; align-items: start; }
.front .main p { margin-bottom: 6.2pt; }
.front .lead { font-weight: 650; font-size: 8.8pt; line-height: 1.42; color: #191919; }
.side { font-size: 7.1pt; line-height: 1.3; }
.side .blk { border-top: 1.3pt solid #0e3d7e; padding-top: 3.5pt; margin-bottom: 7.5pt; }
.side h4 { margin: 0 0 3pt; font-size: 7pt; text-transform: uppercase; letter-spacing: 0.06em; color: #0e3d7e; font-weight: 700; }
.rbox { display: grid; grid-template-columns: 1fr 1fr; background: #f2f6fb; border: 0.75pt solid #c9d6ea; }
.rbox > div { padding: 4pt 6pt 3.5pt; }
.rbox > div:nth-child(-n+2) { border-bottom: 0.5pt solid #d6e0ee; }
.rbox > div:nth-child(odd) { border-right: 0.5pt solid #d6e0ee; }
.rbox .k { font-size: 6.4pt; color: #555; text-transform: uppercase; letter-spacing: 0.05em; }
.rbox .v { font-size: 13pt; font-weight: 700; line-height: 1.15; }
.rbox .sell { color: #b42318; }
.rnote { font-size: 6.5pt; color: #666; margin-top: 2.5pt; }
.scen { display: grid; grid-template-columns: repeat(3, 1fr); gap: 3pt; margin-top: 4pt; text-align: center; }
.scen div { border: 0.6pt solid #d6e0ee; padding: 2pt 0 1.5pt; }
.scen .k { font-size: 6.2pt; color: #555; text-transform: uppercase; letter-spacing: 0.05em; }
.scen .v { font-size: 9.5pt; font-weight: 700; }
.scen .p { font-size: 6.4pt; color: #666; }
.kd { width: 100%; border-collapse: collapse; font-size: 7.1pt; }
.kd td { padding: 1.6pt 0; border-bottom: 0.5pt solid #e3e8ef; vertical-align: top; background: none !important; }
.kd td.v { text-align: right; font-weight: 600; white-space: nowrap; padding-left: 6pt; font-variant-numeric: tabular-nums; }
.kd .src { display: block; color: #777; font-size: 6.2pt; }
.fin { width: 100%; border-collapse: collapse; font-size: 7pt; font-variant-numeric: tabular-nums; }
.fin th { background: none; color: #0e3d7e; font-weight: 700; text-align: right; padding: 1pt 0 2pt 4pt; border-bottom: 0.75pt solid #0e3d7e; }
.fin th:first-child, .fin td:first-child { text-align: left; padding-left: 0; }
.fin td { text-align: right; padding: 1.6pt 0 1.6pt 4pt; border-bottom: 0.5pt solid #e3e8ef; background: none !important; }
.side .src2 { font-size: 6.2pt; color: #777; margin-top: 2.5pt; line-height: 1.3; }
.side svg { display: block; margin-top: 3pt; }
.charts { break-before: page; }
.pghead { font-size: 13pt; font-weight: 700; color: #0e3d7e; margin: 0 0 2pt; }
.pgsub { font-size: 7.6pt; color: #666; margin-bottom: 4pt; }
.g2 { display: grid; grid-template-columns: 1fr 1fr; gap: 18pt; }
.exh { margin: 6pt 0 7pt; break-inside: avoid; }
.exh.tblx { break-inside: auto; }
.exh .xt { font-weight: 700; font-size: 8.2pt; line-height: 1.3; border-top: 1.3pt solid #0e3d7e; padding-top: 3pt; break-after: avoid; }
.exh .xn { color: #0e3d7e; }
.exh .xs { font-size: 7.1pt; color: #666; margin: 0.5pt 0 3pt; break-after: avoid; }
.exh .xsrc { font-size: 6.5pt; color: #666; margin-top: 2.5pt; line-height: 1.35; }
.exh svg { display: block; max-width: 100%; height: auto; margin-top: 3pt; }
.exh .ev-key { font-size: 6.7pt; color: #444; columns: 2; column-gap: 14pt; margin-top: 3pt; }
.exh .ev-key div { break-inside: avoid; }
.exh .ev-key b { color: #0e3d7e; }
.body { break-before: page; }
.about { font-size: 7.4pt; color: #444; background: #f4f6f9; border-left: 2pt solid #0e3d7e; padding: 5pt 8pt; margin-bottom: 8pt; }
.about p { margin: 0; }
.body h2 { font-size: 12.4pt; color: #0e3d7e; margin: 14pt 0 5pt; font-weight: 700; break-after: avoid; line-height: 1.25; }
.body h3 { font-size: 9.2pt; color: #191919; margin: 10pt 0 3pt; font-weight: 700; break-after: avoid; }
.tbl { margin: 3pt 0 0; }
table { width: 100%; border-collapse: collapse; font-size: 7.05pt; line-height: 1.32; }
thead { display: table-header-group; }
th { background: #e9eff7; color: #0e3d7e; font-weight: 700; text-align: left; padding: 3.5pt 4pt; vertical-align: bottom;
     border-bottom: 0.9pt solid #0e3d7e; }
td { padding: 3pt 4pt; border-bottom: 0.5pt solid #e3e3e3; vertical-align: top; overflow-wrap: break-word; }
tbody tr:nth-child(even) td { background: #fafbfd; }
tr { break-inside: avoid; }
td.num, th.num { text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }
table.fixed { table-layout: fixed; }
table.fixed th, table.fixed th.num { white-space: normal; }
.pos { color: #006c10; font-weight: 600; }
.neg { color: #b42318; font-weight: 600; }
.est { font-size: 0.82em; font-weight: 700; letter-spacing: 0.03em; color: #7a4b00; background: #fff1cc; padding: 0 2pt; border-radius: 2pt; }
blockquote { margin: 5pt 0; padding: 4pt 8pt; border-left: 2pt solid #0e3d7e; background: #f4f7fb; color: #333; }
.longurl { overflow-wrap: anywhere; word-break: break-all; }
.refs { margin-top: 16pt; border-top: 1.3pt solid #0e3d7e; padding-top: 4pt; }
.refs h2 { font-size: 12.4pt; color: #0e3d7e; margin: 0 0 4pt; break-after: avoid; }
.refs ol { columns: 2; column-gap: 12pt; font-size: 6.4pt; line-height: 1.24; padding-left: 0; color: #333; }
.refs li { break-inside: avoid; margin: 0 0 1.2pt 19pt; overflow-wrap: anywhere; }
.refs-note { font-size: 7pt; color: #666; }
.disclaimer { margin-top: 12pt; font-size: 6.6pt; color: #555; border-top: 0.75pt solid #0e3d7e; padding-top: 5pt; break-inside: avoid; }
.disclaimer b { color: #0e3d7e; }
"""


def build(report_md, cfg_json, out_html, tlsa_csv, xbi_csv):
    cfg = json.loads(Path(cfg_json).read_text())
    md = Path(report_md).read_text()
    tables = md_tables(md)
    end = pd.Timestamp(cfg["as_of"])

    # ---- market data (same session-count method as the report: 21/63/126/252 sessions)
    tl = load_prices(tlsa_csv, end=cfg["as_of"])
    xb = load_prices(xbi_csv, end=cfg["as_of"])
    periods = list(cfg["perf_bases"].items())  # [(label, base date)]: the report's own windows

    def ret(df, base):
        b = df[df["date"] <= pd.Timestamp(base)]["close"].iloc[-1]
        return (df["close"].iloc[-1] / b - 1) * 100

    p_t = {k: ret(tl, d) for k, d in periods}
    p_x = {k: ret(xb, d) for k, d in periods}
    for name, got, checks in (("TLSA", p_t, cfg.get("check_returns", {})), ("XBI", p_x, cfg.get("check_xbi", {}))):
        for k, want in checks.items():
            assert abs(got[k] - want) < 0.05, f"{name} {k} return {got[k]:.2f} differs from the report's {want}"
    adtv3 = adtv(tlsa_csv, end)

    # ---- front page
    sig = lambda v: f"{v:+.1f}".replace("-", "−")
    perf_rows = (f'<tr><td>Absolute</td>' + "".join(f"<td>{sig(p_t[k])}</td>" for k, _ in periods) + "</tr>"
                 f'<tr><td>XBI</td>' + "".join(f"<td>{sig(p_x[k])}</td>" for k, _ in periods) + "</tr>"
                 f'<tr><td>Relative (pp)</td>' + "".join(f"<td>{sig(p_t[k] - p_x[k])}</td>" for k, _ in periods) + "</tr>")
    kd_rows = "".join(
        f'<tr><td>{r[0]}' + (f'<span class="src">{r[2]}</span>' if len(r) > 2 and r[2] else "")
        + f'</td><td class="v">{r[1]}</td></tr>'
        for r in cfg["key_data"] + [["3-month ADTV", f"${adtv3 / 1e6:.2f}M", "Yahoo, 63 sessions to 2 Dec 2026"]])
    fin = cfg["financials"]
    fin_rows = "".join(f"<tr><td>{r[0]}</td>" + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in fin["rows"])
    s = cfg["scenarios"]
    scen_html = "".join(f'<div><div class="k">{x["name"]}</div><div class="v">${x["value"]:.2f}</div>'
                        f'<div class="p">{x["prob"]}% weight</div></div>' for x in s)
    rb = cfg["rating"]
    start12 = pd.Timestamp(cfg["perf_bases"]["12m"])
    mini = rebased_svg(tl[tl["date"] >= start12], xb[xb["date"] >= start12])
    side = f"""<aside class="side">
<div class="rbox"><div><div class="k">{cfg.get("rating_label", "Our rating")}</div><div class="v sell">{rb['rating']}</div></div>
<div><div class="k">12-month price target</div><div class="v">{rb['pt']}</div></div>
<div><div class="k">Price, 2 Dec 2026</div><div class="v">{rb['price']}</div></div>
<div><div class="k">Downside to target</div><div class="v">{rb['downside']}</div></div></div>
<div class="rnote">{rb['note']}</div>
{f'<div class="scen">{scen_html}</div>' if cfg.get("sidebar_scenarios") else ""}
<div class="blk" style="margin-top:7pt"><h4>Key data</h4><table class="kd">{kd_rows}</table></div>
<div class="blk"><h4>{fin['title']}</h4><table class="fin"><thead><tr>{''.join(f'<th>{h}</th>' for h in fin['head'])}</tr></thead>
<tbody>{fin_rows}</tbody></table><div class="src2">{fin['source']}</div></div>
<div class="blk"><h4>Share price performance (%)</h4><table class="fin"><thead><tr><th></th>{''.join(f'<th>{k}</th>' for k, _ in periods)}</tr></thead>
<tbody>{perf_rows}</tbody></table>{mini}
<div class="src2">{cfg['perf_source']}</div></div>
</aside>"""
    main = badge(f'<section class="main"><p class="lead">{cfg["lead"]}</p>'
                 + "".join(f"<p>{p}</p>" for p in cfg["paragraphs"]) + "</section>")

    # ---- page 2: five exhibits built from the report's tables
    scen_tab = table_by_head(tables, "Catalyst")
    short = cfg["catalyst_labels"]
    cat_rows = []
    for r in scen_tab[1:]:
        key = next((k for k in short if r[0].startswith(k)), None)
        if key is None:
            raise SystemExit(f"no short label for catalyst row: {r[0][:60]}")
        if short[key]:
            cat_rows.append((short[key], num(r[5])))
    ev = table_by_head(tables, "TLSA event type")
    ev_rows = [(f"{cfg['event_labels'].get(r[0], r[0])} ({r[1]})", num(r[2]), num(r[4])) for r in ev[1:]]
    rw = table_by_head(tables, "Runway scenario")
    rw_rows = [(cfg["runway_labels"][i][0], cfg["runway_labels"][i][1].format(res=r[1]), num(r[2]), cfg["runway_labels"][i][2])
               for i, r in enumerate(rw[1:])]
    dl = table_by_head(tables, "Dilution scenario")
    dl_rows = []
    for r in dl[1:]:
        m = re.match(r"\$(\d+)M", r[0])
        dl_rows.append((f"${m.group(1)}M at {r[1]}", num(r[3]), num(r[4])))
    df24 = load_prices(tlsa_csv, start=cfg["chart_start"], end=cfg["as_of"])
    e = cfg["exhibits"]
    n = iter(range(1, 100))
    page2 = (f'<section class="charts"><div class="pghead">{cfg["charts_title"]}</div>'
             f'<div class="pgsub">{cfg["charts_sub"]}</div>'
             + exhibit(next(n), e["rr"]["title"], risk_reward_svg(df24, s, cfg["pt_value"]), e["rr"]["source"], e["rr"]["sub"])
             + '<div class="g2">'
             + exhibit(next(n), e["cat"]["title"], diverging_bars_svg(cat_rows), e["cat"]["source"], e["cat"]["sub"])
             + exhibit(next(n), e["ev"]["title"], dumbbell_svg(ev_rows), e["ev"]["source"], e["ev"]["sub"])
             + '</div><div class="g2">'
             + exhibit(next(n), e["rw"]["title"], runway_svg(rw_rows, cfg["today_months"], cfg["today_label"]),
                       e["rw"]["source"], e["rw"]["sub"])
             + exhibit(next(n), e["dil"]["title"], grouped_bars_svg(dl_rows, e["dil"]["names"]), e["dil"]["source"], e["dil"]["sub"])
             + "</div></section>")

    # ---- body: number every table and chart as an exhibit, with a source line
    body = enhance(md_to_html(md), [], cfg.get("col_widths"))
    bs = BeautifulSoup(body, "html.parser")
    first = bs.find("p")
    if first is not None and first.find("em") and first.get_text(strip=True) == first.find("em").get_text(strip=True):
        first.wrap(bs.new_tag("div", attrs={"class": "about"}))
    for ch in cfg.get("body_charts", []):
        target = next((h for h in bs.find_all(["h2", "h3"])
                       if h.get_text(strip=True).lower().startswith(ch["after_heading"].lower())), None)
        if target is None:
            raise SystemExit("heading not found for body chart: " + ch["after_heading"])
        full = load_prices(tlsa_csv, ch.get("start"), cfg["as_of"])
        svg = price_chart_svg(full, ch["events"], log=ch.get("log", True), width=700, height=236)
        key = "".join(f'<div><b>{esc(x["n"])}</b> {x["label"]}</div>' for x in ch["events"])
        holder = bs.new_tag("div", attrs={"class": "chartx", "data-title": ch["title"], "data-source": ch["caption"]})
        holder.append(BeautifulSoup(svg + f'<div class="ev-key">{key}</div>', "html.parser"))
        target.insert_after(holder)
    for node in bs.find_all(lambda t: t.name == "div" and ("tbl" in (t.get("class") or []) or "chartx" in (t.get("class") or []))):
        if "chartx" in node["class"]:
            title, source = node["data-title"], node["data-source"]
            del node["data-title"], node["data-source"]
            cls = ""
        else:
            heads = [th.get_text(" ", strip=True).lower() for th in node.find_all("th")]
            match = next((x for x in cfg["table_exhibits"]
                          if all(h.startswith(k.strip().lower()) for h, k in zip(heads, x["match"].split("|")))), None)
            if match is None:
                raise SystemExit("no exhibit title for table with headers: " + " | ".join(heads[:3]))
            title, source, cls = match["title"], match.get("source", ""), "tblx"
        nxt = node.find_next_sibling()
        if nxt is not None and nxt.name == "p" and nxt.get_text(strip=True).startswith("Source:"):
            source = "".join(str(c) for c in (nxt.find("em") or nxt).contents).split("Source:", 1)[-1].strip()
            nxt.decompose()
        wrap = BeautifulSoup(exhibit(next(n), title, "", source, cls=cls), "html.parser").div
        node.insert_before(wrap)
        wrap.find("div", class_="xsrc").insert_before(node.extract()) if wrap.find("div", class_="xsrc") else wrap.append(node.extract())
    body = str(bs)

    # ---- appendix of every link cited, then the disclaimer
    seen, items = set(), []
    for a in BeautifulSoup(main + side + page2 + body, "html.parser").find_all("a", href=True):
        href = a["href"]
        if href.startswith("#") or href in seen:
            continue
        seen.add(href)
        items.append(f'<li>{esc(a.get_text(" ", strip=True))}: <a href="{esc(href)}">{esc(href)}</a></li>')
    appendix = (f'<section class="refs"><h2>Appendix: source links ({len(items)})</h2>'
                f'<p class="refs-note">Every distinct link cited in this note, in order of first citation. '
                f'Link text gives the source and date.</p><ol>{"".join(items)}</ol></section>')

    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>{esc(cfg['doc_title'])}</title><style>{CSS}{cfg.get('extra_css', '')}</style></head><body>
<div class="mast"><span>{cfg['kicker']}</span><span class="r">{cfg['mast_right']}</span></div>
<div class="co">{cfg['company']}</div>
<div class="hl">{cfg['headline']}</div>
<div class="front">{main}{side}</div>
{page2}
<main class="body">{body}</main>
{appendix}
<div class="disclaimer">{cfg['disclaimer']}</div>
</body></html>"""
    Path(out_html).write_text(page)
    print("wrote", out_html, "| exhibits:", next(n) - 1, "| links:", len(items))


if __name__ == "__main__":
    build(*sys.argv[1:])
