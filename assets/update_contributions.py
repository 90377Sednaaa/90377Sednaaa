#!/usr/bin/env python3
"""Fetch the public GitHub contribution calendar and render assets/contributions.svg.

Usage:
  python assets/update_contributions.py            # fetch live data and write assets/contributions.svg
  python assets/update_contributions.py --html f   # parse a saved contributions HTML file (offline)
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
import urllib.request
from pathlib import Path

from generate import (
    BG,
    BORDER,
    LIGHT,
    MID,
    MUTED,
    WHITE,
    card_shell,
    segments,
    text_path,
    text_width,
)

USER = "90377Sednaaa"
URL = f"https://github.com/users/{USER}/contributions"
OUT = Path(__file__).resolve().parent / "contributions.svg"

# monochrome levels 0..4 (empty -> busiest)
LEVELS = ["#181818", "#3E3E3E", "#6A6A6A", "#9E9E9E", "#D8D8D8"]


def fetch_html(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (profile-readme-updater)"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", errors="replace")


def parse(html: str) -> list[dict]:
    counts: dict[str, int] = {}
    for tip in re.findall(r"<tool-tip\b[^>]*>.*?</tool-tip>", html, flags=re.S):
        m = re.search(r'for="(contribution-day-component-\d+-\d+)"', tip)
        if not m:
            continue
        body = re.sub(r"<[^>]+>", "", tip)
        n = re.search(r"([\d,]+)\s+contribution", body)
        counts[m.group(1)] = int(n.group(1).replace(",", "")) if n else 0

    days: list[dict] = []
    for tag in re.findall(r"<td\b[^>]*>", html):
        m_date = re.search(r'data-date="([^"]+)"', tag)
        m_lvl = re.search(r'data-level="(\d)"', tag)
        m_id = re.search(r'id="(contribution-day-component-(\d+)-(\d+))"', tag)
        if not (m_date and m_lvl and m_id):
            continue
        days.append(
            {
                "date": m_date.group(1),
                "level": int(m_lvl.group(1)),
                # GitHub ids are component-<dayOfWeek>-<weekIndex>
                "week": int(m_id.group(3)),
                "day": int(m_id.group(2)),
                "count": counts.get(m_id.group(1), 0),
            }
        )
    return days


def stats(days: list[dict]) -> tuple[int, int, int, int]:
    ordered = sorted(days, key=lambda d: d["date"])
    total = sum(d["count"] for d in ordered)
    best = max((d["count"] for d in ordered), default=0)

    # longest streak
    longest = cur = 0
    prev: dt.date | None = None
    for d in ordered:
        day = dt.date.fromisoformat(d["date"])
        if d["count"] > 0:
            cur = cur + 1 if prev and (day - prev).days == 1 else 1
            longest = max(longest, cur)
            prev = day
        else:
            cur = 0
            prev = None

    # current streak (allow today to be empty so a streak ending yesterday still counts)
    streak = 0
    today = dt.date.today()
    for d in reversed(ordered):
        day = dt.date.fromisoformat(d["date"])
        if day == today and d["count"] == 0:
            continue
        if d["count"] > 0:
            streak += 1
        else:
            break
    return total, streak, longest, best


def build_svg(days: list[dict]) -> str:
    W = 850
    CELL, GAP = 10, 2
    PITCH = CELL + GAP
    weeks = max(d["week"] for d in days) + 1
    grid_w = weeks * PITCH - GAP
    x0 = (W - grid_w) // 2
    y0 = 26
    grid_h = 7 * PITCH - GAP
    footer_y = y0 + grid_h + 18
    H = footer_y + 14 + 24

    body: list[str] = []
    # contribution cells grouped by level
    by_level: dict[int, list[str]] = {}
    for d in days:
        x = x0 + d["week"] * PITCH
        y = y0 + d["day"] * PITCH
        lvl = max(0, min(4, d["level"]))
        by_level.setdefault(lvl, []).append(f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" fill="{LEVELS[lvl]}"/>')
    for lvl in sorted(by_level):
        body.extend(by_level[lvl])

    # footer: stats (left) + legend (right)
    total, streak, longest, best = stats(days)
    stat_parts = [
        ("TOTAL ", MUTED),
        (f"{total}", WHITE),
        ("   STREAK ", MUTED),
        (f"{streak}D", WHITE),
        ("   LONGEST ", MUTED),
        (f"{longest}D", WHITE),
        ("   BEST ", MUTED),
        (f"{best}", WHITE),
    ]
    segs, _ = segments(stat_parts, 26, footer_y, 2)
    footer_els = [f'<path d="{d}" fill="{color}"/>' for d, color in segs]

    more_w = text_width("MORE", 2)
    less_w = text_width("LESS", 2)
    sq, gap = 12, 4
    legend_w = less_w + 10 + (5 * sq + 4 * gap) + 10 + more_w
    lx = W - 26 - legend_w
    footer_els.append(f'<path d="{text_path("LESS", lx, footer_y, 2)}" fill="{MUTED}"/>')
    sx = lx + less_w + 10
    for i in range(5):
        footer_els.append(f'<rect x="{sx + i * (sq + gap)}" y="{footer_y + 1}" width="{sq}" height="{sq}" fill="{LEVELS[i]}"/>')
    footer_els.append(f'<path d="{text_path("MORE", sx + 5 * sq + 4 * gap + 10, footer_y, 2)}" fill="{MUTED}"/>')
    body.append('<g shape-rendering="crispEdges">' + "".join(footer_els) + "</g>")

    open_, close = card_shell(W, H)
    return (
        f'<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="GitHub contributions">\n'
        f"  {open_}\n  "
        + "\n  ".join(body)
        + f"\n  {close}\n</svg>\n"
    )


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--html", help="parse a saved contributions HTML file instead of fetching")
    ap.add_argument("--out", default=str(OUT))
    args = ap.parse_args()

    html = Path(args.html).read_text(encoding="utf-8", errors="replace") if args.html else fetch_html(URL)
    days = parse(html)
    if not days:
        sys.exit("error: no contribution cells found")
    svg = build_svg(days)
    Path(args.out).write_text(svg, encoding="utf-8")
    total, streak, longest, best = stats(days)
    print(f"wrote {args.out} ({len(svg) / 1024:.1f} KB) — {len(days)} days, total {total}, streak {streak}, longest {longest}, best {best}")


if __name__ == "__main__":
    main()
