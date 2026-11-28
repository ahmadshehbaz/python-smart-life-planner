"""Convert plain terminal text into a dark terminal-style SVG "screenshot".

Usage:
    python tools/text_to_svg.py input.txt output.svg --title "python main.py" [--animate]
"""
import argparse
import re
from html import escape

CHAR_W, LINE_H, PAD, TOP = 8.4, 20, 24, 46
COLORS = {"red": "#ff7b72", "green": "#7ee787", "cyan": "#79c0ff",
          "yellow": "#e3b341", "grey": "#6e7681", "white": "#e6edf3"}
TOKEN = re.compile(
    r"(?P<red>Over Budget|OVERSPENT|FAILED|ERROR|Traceback)"
    r"|(?P<green>Within Budget|Exact Budget|PASSED|\bOK\b|CONFIRMED|passed|^\$)"
    r"|(?P<cyan>\[[^\]]+\])"
    r"|(?P<yellow>PKR\s?-?[\d,\.]+)"
    r"|(?P<grey>[╔╗╚╝═║╠╣─]+|-{6,}|={6,})"
)


def line_to_tspans(line):
    out, pos = [], 0
    for m in TOKEN.finditer(line):
        if m.start() > pos:
            out.append(f'<tspan fill="{COLORS["white"]}">{escape(line[pos:m.start()])}</tspan>')
        out.append(f'<tspan fill="{COLORS[m.lastgroup]}">{escape(m.group())}</tspan>')
        pos = m.end()
    if pos < len(line):
        out.append(f'<tspan fill="{COLORS["white"]}">{escape(line[pos:])}</tspan>')
    return "".join(out)


def render(lines, title="terminal", animate=False):
    width = int(max(max((len(l) for l in lines), default=20) * CHAR_W + 2 * PAD, 480))
    height = TOP + len(lines) * LINE_H + PAD
    css = ("text{font-family:Consolas,'SF Mono',Menlo,'DejaVu Sans Mono',monospace;"
           "font-size:14px;white-space:pre}")
    if animate:
        css += (".l{opacity:0;animation:show .01s forwards}"
                "@keyframes show{to{opacity:1}}")
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
             f'viewBox="0 0 {width} {height}" role="img" aria-label="{escape(title)}">',
             f"<style>{css}</style>",
             f'<rect width="{width}" height="{height}" rx="10" fill="#0d1117" stroke="#30363d"/>',
             f'<rect width="{width}" height="32" rx="10" fill="#161b22"/>',
             f'<rect y="22" width="{width}" height="10" fill="#161b22"/>',
             '<circle cx="20" cy="16" r="6" fill="#ff5f56"/>',
             '<circle cx="40" cy="16" r="6" fill="#ffbd2e"/>',
             '<circle cx="60" cy="16" r="6" fill="#27c93f"/>',
             f'<text x="{width/2}" y="21" fill="#8b949e" text-anchor="middle" '
             f'style="font-size:12px">{escape(title)}</text>']
    for i, line in enumerate(lines):
        y = TOP + 14 + i * LINE_H
        style = f' style="animation-delay:{i*0.35:.2f}s"' if animate else ""
        cls = ' class="l"' if animate else ""
        parts.append(f'<text x="{PAD}" y="{y}" xml:space="preserve"{cls}{style}>'
                     f"{line_to_tspans(line)}</text>")
    parts.append("</svg>")
    return "\n".join(parts)


def convert(src, dst, title, animate=False):
    with open(src, encoding="utf-8") as f:
        lines = f.read().rstrip("\n").split("\n")
    with open(dst, "w", encoding="utf-8") as f:
        f.write(render(lines, title, animate))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--title", default="terminal")
    ap.add_argument("--animate", action="store_true")
    a = ap.parse_args()
    convert(a.src, a.dst, a.title, a.animate)
    print(f"[OK] {a.dst}")
