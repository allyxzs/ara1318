from xml.sax.saxutils import escape
from .core import explore, DEMO

def grafico_svg():
    r = explore(DEMO, "en")
    items = sorted(r["items"], key=lambda x: -x["score"])
    W, row_h = 880, 44
    H = 96 + len(items) * row_h
    rows = []
    for i, it in enumerate(items):
        y = 76 + i * row_h
        w = round(460 * it["score"] / 100)
        color = "#e2603f" if it["degree"] == 0 else "#c4b5fd"
        rows.append(
            f'<text x="24" y="{y+17}" font-size="15" fill="#e8e2d4">{escape(it["title"])}</text>'
            f'<rect x="330" y="{y}" width="460" height="22" rx="11" fill="#ffffff22"/>'
            f'<rect x="330" y="{y}" width="{w}" height="22" rx="11" fill="{color}"/>'
            f'<text x="806" y="{y+17}" font-size="15" font-weight="700" fill="{color}">{it["score"]}</text>')
    return ("<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 %d %d\" font-family=\"sans-serif\" "
            "role=\"img\" aria-label=\"ARA 1318 connection scores\">\n"
            '<rect width="%d" height="%d" rx="24" fill="#120b24"/>\n'
            '<text x="24" y="42" font-size="22" font-weight="700" fill="#f4f1ea">'
            "ARA 1318 · Connection score by item</text>\n%s\n</svg>\n"
            % (W, H, W, H, "\n".join(rows)))
