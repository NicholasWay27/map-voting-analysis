"""Write a self-contained figure from the rebuilt analysis."""
from html import escape

INK, TEAL, RUST, GRAY = "#162f46", "#006e69", "#b04c19", "#486175"


def figure(data):
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="940" height="470" '
           'viewBox="0 0 940 470" role="img" aria-labelledby="title">',
           '<rect width="940" height="470" rx="14" fill="#f5f8fa"/>']

    def label(x, y, text, size=18, color=INK, weight=400, anchor="start"):
        svg.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="Arial,sans-serif" '
                   f'font-size="{size}" fill="{color}" font-weight="{weight}" '
                   f'text-anchor="{anchor}">{escape(text)}</text>')

    def line(x, y, x2, y2, color="#cedae2", width=1):
        svg.append(f'<line x1="{x:.1f}" x2="{x2:.1f}" y1="{y:.1f}" y2="{y2:.1f}" '
                   f'stroke="{color}" stroke-width="{width}"/>')

    def dot(x, y, color):
        svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="{color}" '
                   'stroke="#fff" stroke-width="2"/>')

    svg.append('<title id="title">Log A selection rates with 95% Wilson intervals</title>')
    label(34, 46, "The leading maps have overlapping intervals", 29, INK, 700)
    label(34, 79, "Log A   /   Six highest selection rates among maps with at least 20 offers", 19, GRAY)
    for value in range(0, 101, 20):
        x = 260 + value*5.1
        line(x, 144, x, 402)
        label(x, 128, f"{value}%", 17, GRAY, 400, "middle")
    label(902, 128, "Picks / offers", 16, GRAY, 700, "end")
    for i, row in enumerate(data[:6]):
        y = 162 + i * 44
        color = TEAL if i == 0 else INK
        label(34, y+6, row["map"].title(), 19, color, 700)
        lo, hi = [260 + v*510 for v in row["wilson95"]]
        line(lo, y, hi, y, color, 3)
        for x in (lo, hi):
            line(x, y-6, x, y+6, color, 2)
        dot(260 + row["rate"]*510, y, color)
        label(892, y+6, f"{row['selected']} / {row['offered']}", 19, color, 700, "end")
    label(34, 444, "Points show observed selection rates. Lines show descriptive 95% Wilson intervals.", 18, GRAY)
    svg.append("</svg>")
    return "\n".join(svg) + "\n"
