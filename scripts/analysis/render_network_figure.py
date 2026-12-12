#!/usr/bin/env python3
"""Render the controlled network-sensitivity manuscript figure from derived data."""
from __future__ import annotations

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CAMPAIGN = "campaign-20261114T202013Z-44a824c91fb9"
SUMMARY = ROOT / "data" / "processed" / "network" / CAMPAIGN / "latency-summary.csv"
OUTPUT = ROOT / "manuscript" / "figures" / "figure-3-network-sensitivity.svg"
CASES = ("S0", "S2", "S3", "S4")
CONDITIONS = ("rtt-000ms", "rtt-001ms", "rtt-010ms", "rtt-050ms", "rtt-100ms")
LABELS = ("0", "1", "10", "50", "100")
COLORS = {"S0": "#1f2937", "S2": "#0072B2", "S3": "#D55E00", "S4": "#009E73"}


def legacy_absolute_duration_figure() -> None:
    with SUMMARY.open(newline="", encoding="utf-8") as handle:
        records = list(csv.DictReader(handle))
    lookup = {(item["condition"], item["case"]): item for item in records}
    if set(lookup) != {(condition, case) for condition in CONDITIONS for case in CASES}:
        raise SystemExit("Unexpected condition/case combinations in derived summary")
    width, height = 980, 495
    left, right, top, bottom = 100, 40, 85, 80
    plot_width, plot_height = width - left - right, height - top - bottom
    maximum = 220.0
    x = lambda index: left + index * plot_width / (len(CONDITIONS) - 1)
    y = lambda value: top + plot_height - value / maximum * plot_height
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        '<title id="title">TLS handshake duration across controlled added RTT conditions</title>',
        '<desc id="desc">Condition-specific medians and batch-aware 95 percent bootstrap confidence intervals for four TLS configurations across zero, one, ten, fifty, and one hundred milliseconds of added RTT.</desc>',
        '<rect width="100%" height="100%" fill="white"/>',
        '<style>text{font-family:Arial,sans-serif;fill:#111827}.small{font-size:13px}.label{font-size:16px}.title{font-size:20px;font-weight:600}.axis{stroke:#6b7280;stroke-width:1}.grid{stroke:#d1d5db;stroke-width:1}.ci{stroke-width:2}.line{fill:none;stroke-width:2.5}</style>',
        '<text x="100" y="31" class="title">Controlled network-sensitivity follow-up</text>',
        '<text x="100" y="53" class="small">Median and batch-aware 95% bootstrap interval; n = 150 per configuration and RTT condition</text>',
    ]
    for tick in range(0, 221, 25):
        yy = y(tick)
        lines += [f'<line x1="{left}" y1="{yy:.1f}" x2="{width-right}" y2="{yy:.1f}" class="grid"/>', f'<text x="{left-12}" y="{yy+5:.1f}" text-anchor="end" class="small">{tick}</text>']
    for index, label in enumerate(LABELS):
        xx = x(index)
        lines += [f'<line x1="{xx:.1f}" y1="{top}" x2="{xx:.1f}" y2="{height-bottom}" class="grid"/>', f'<text x="{xx:.1f}" y="{height-bottom+25}" text-anchor="middle" class="small">{label}</text>']
    lines += [f'<line x1="{left}" y1="{height-bottom}" x2="{width-right}" y2="{height-bottom}" class="axis"/>', f'<text x="{left-63}" y="{top + plot_height/2:.1f}" transform="rotate(-90 {left-63} {top + plot_height/2:.1f})" text-anchor="middle" class="label">Client SSL_connect duration (ms)</text>', f'<text x="{left+plot_width/2:.1f}" y="{height-20}" text-anchor="middle" class="label">Added RTT (ms)</text>']
    for case in CASES:
        points = []
        for index, condition in enumerate(CONDITIONS):
            item = lookup[condition, case]
            median, low, high = (float(item[field]) for field in ("median_ms", "median_ci_low_ms", "median_ci_high_ms"))
            xx = x(index)
            points.append(f'{xx:.1f},{y(median):.1f}')
            lines += [f'<line x1="{xx:.1f}" y1="{y(low):.1f}" x2="{xx:.1f}" y2="{y(high):.1f}" stroke="{COLORS[case]}" class="ci"/>', f'<line x1="{xx-5:.1f}" y1="{y(low):.1f}" x2="{xx+5:.1f}" y2="{y(low):.1f}" stroke="{COLORS[case]}" class="ci"/>', f'<line x1="{xx-5:.1f}" y1="{y(high):.1f}" x2="{xx+5:.1f}" y2="{y(high):.1f}" stroke="{COLORS[case]}" class="ci"/>']
        lines.append(f'<polyline points="{" ".join(points)}" stroke="{COLORS[case]}" class="line"/>')
        for index, condition in enumerate(CONDITIONS):
            median = float(lookup[condition, case]["median_ms"])
            lines.append(f'<circle cx="{x(index):.1f}" cy="{y(median):.1f}" r="4.5" fill="{COLORS[case]}"/>')
    for index, case in enumerate(CASES):
        xx = 560 + index * 90
        lines += [f'<line x1="{xx}" y1="70" x2="{xx+20}" y2="70" stroke="{COLORS[case]}" class="line"/>', f'<circle cx="{xx+10}" cy="70" r="4" fill="{COLORS[case]}"/>', f'<text x="{xx+27}" y="75" class="small">{case}</text>']
    lines.append('</svg>')
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT.relative_to(ROOT)}")


def main() -> None:
    """Render contrasts from S0, with a second panel that resolves S2."""
    with SUMMARY.open(newline="", encoding="utf-8") as handle:
        records = list(csv.DictReader(handle))
    lookup = {(item["condition"], item["case"]): item for item in records}
    expected = {(condition, case) for condition in CONDITIONS for case in CASES}
    if set(lookup) != expected:
        raise SystemExit("Unexpected condition/case combinations in derived summary")

    width, height = 980, 600
    left, right = 105, 50
    panel_height, gap = 190, 75
    first_top, second_top = 92, 92 + panel_height + gap
    plot_width = width - left - right

    def x(index: int) -> float:
        return left + index * plot_width / (len(CONDITIONS) - 1)

    def y(value: float, top: float, maximum: float) -> float:
        return top + panel_height - value / maximum * panel_height

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        '<title id="title">TLS handshake-time contrasts from the S0 baseline across added RTT conditions</title>',
        '<desc id="desc">Upper panel: S2, S3, and S4 median latency contrasts from S0, with batch-aware 95 percent intervals and a dashed imposed-RTT reference. Lower panel enlarges the S2 contrast.</desc>',
        '<rect width="100%" height="100%" fill="white"/>',
        '<style>text{font-family:Arial,sans-serif;fill:#111827}.small{font-size:13px}.label{font-size:16px}.title{font-size:20px;font-weight:600}.axis{stroke:#6b7280;stroke-width:1}.grid{stroke:#d1d5db;stroke-width:1}.ci{stroke-width:2}.line{fill:none;stroke-width:2.5}.reference{fill:none;stroke:#6b7280;stroke-width:1.5;stroke-dasharray:6 5}</style>',
        '<text x="105" y="31" class="title">Network sensitivity: median difference from S0</text>',
        '<text x="105" y="53" class="small">Bars show batch-aware 95% bootstrap intervals; n = 150 per configuration and condition</text>',
    ]

    def panel(top: float, maximum: float, cases: tuple[str, ...], title: str, include_reference: bool) -> None:
        lines.append(f'<text x="{left}" y="{top-12}" class="label">{title}</text>')
        ticks = [0, 25, 50, 75, 100] if maximum == 105 else [0, 0.1, 0.2]
        for value in ticks:
            yy = y(value, top, maximum)
            lines.extend([
                f'<line x1="{left}" y1="{yy:.1f}" x2="{width-right}" y2="{yy:.1f}" class="grid"/>',
                f'<text x="{left-12}" y="{yy+5:.1f}" text-anchor="end" class="small">{value:g}</text>',
            ])
        for index, label in enumerate(LABELS):
            xx = x(index)
            lines.append(f'<line x1="{xx:.1f}" y1="{top}" x2="{xx:.1f}" y2="{top+panel_height}" class="grid"/>')
            if top == second_top:
                lines.append(f'<text x="{xx:.1f}" y="{top+panel_height+25}" text-anchor="middle" class="small">{label}</text>')
        lines.append(f'<line x1="{left}" y1="{top+panel_height}" x2="{width-right}" y2="{top+panel_height}" class="axis"/>')
        if include_reference:
            points = " ".join(f'{x(index):.1f},{y(float(label), top, maximum):.1f}' for index, label in enumerate(LABELS))
            lines.append(f'<polyline points="{points}" class="reference"/>')
        for case in cases:
            points = []
            for index, condition in enumerate(CONDITIONS):
                item = lookup[condition, case]
                median = float(item["contrast_vs_s0_ms"])
                low = float(item["contrast_ci_low_ms"])
                high = float(item["contrast_ci_high_ms"])
                xx = x(index)
                points.append(f'{xx:.1f},{y(median, top, maximum):.1f}')
                lines.extend([
                    f'<line x1="{xx:.1f}" y1="{y(low, top, maximum):.1f}" x2="{xx:.1f}" y2="{y(high, top, maximum):.1f}" stroke="{COLORS[case]}" class="ci"/>',
                    f'<line x1="{xx-5:.1f}" y1="{y(low, top, maximum):.1f}" x2="{xx+5:.1f}" y2="{y(low, top, maximum):.1f}" stroke="{COLORS[case]}" class="ci"/>',
                    f'<line x1="{xx-5:.1f}" y1="{y(high, top, maximum):.1f}" x2="{xx+5:.1f}" y2="{y(high, top, maximum):.1f}" stroke="{COLORS[case]}" class="ci"/>',
                ])
            lines.append(f'<polyline points="{" ".join(points)}" stroke="{COLORS[case]}" class="line"/>')
            for point in points:
                px, py = point.split(",")
                lines.append(f'<circle cx="{px}" cy="{py}" r="4.5" fill="{COLORS[case]}"/>')

    panel(first_top, 105, ("S2", "S3", "S4"), "(a) All non-classical configuration contrasts (ms)", True)
    panel(second_top, 0.22, ("S2",), "(b) Enlarged S2 contrast (ms)", False)
    lines.extend([
        f'<text x="{left-68}" y="{first_top + panel_height/2:.1f}" transform="rotate(-90 {left-68} {first_top + panel_height/2:.1f})" text-anchor="middle" class="label">Median difference from S0 (ms)</text>',
        f'<text x="{left-68}" y="{second_top + panel_height/2:.1f}" transform="rotate(-90 {left-68} {second_top + panel_height/2:.1f})" text-anchor="middle" class="label">Median difference from S0 (ms)</text>',
        f'<text x="{left + plot_width/2:.1f}" y="{height-18}" text-anchor="middle" class="label">Added RTT (ms)</text>',
        '<line x1="660" y1="72" x2="680" y2="72" stroke="#0072B2" class="line"/><text x="687" y="77" class="small">S2</text>',
        '<line x1="735" y1="72" x2="755" y2="72" stroke="#D55E00" class="line"/><text x="762" y="77" class="small">S3</text>',
        '<line x1="810" y1="72" x2="830" y2="72" stroke="#009E73" class="line"/><text x="837" y="77" class="small">S4</text>',
        '<line x1="870" y1="72" x2="890" y2="72" class="reference"/><text x="897" y="77" class="small">RTT</text>',
        '</svg>',
    ])
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
