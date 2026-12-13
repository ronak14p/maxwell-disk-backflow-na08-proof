import base64
import io
import re
from pathlib import Path

import markdown
import matplotlib as mpl
from matplotlib.font_manager import FontProperties
from matplotlib.mathtext import math_to_image
from weasyprint import HTML

mpl.rcParams.update(
    {"mathtext.fontset": "stix", "svg.hashsalt": "maxwell-na08", "svg.fonttype": "path"}
)


def eq(match):
    b = io.BytesIO()
    math_to_image(
        "$" + " ".join(match[1].split()) + "$",
        b,
        prop=FontProperties(size=12.1),
        format="svg",
        color="#172f42",
    )
    raw = b.getvalue()
    width = float(re.search(rb'width="([0-9.]+)pt"', raw)[1])
    if width > 476:
        print("scaled", width, match[1])
    return (
        '<div class="math"><img style="width:%spt" src="data:image/svg+xml;base64,%s"></div>'
        % (min(width, 476), base64.b64encode(raw).decode())
    )


css = """
@page{size:A4;margin:19mm 19.5mm 18mm 19.5mm;
@top-left{content:"AVON LABS   /   WAVE OPTICS";font: bold 8pt "DejaVu Sans";color:#176960;letter-spacing:1pt}
@top-right{content:"PREPRINT   /   v1.0.0";font:bold 8pt "DejaVu Sans";color:#466075;letter-spacing:.55pt}
@bottom-left{content:"RONAK PATEL     /     MAXWELL DISK FLUX";font:7.3pt "DejaVu Sans";letter-spacing:1pt;color:#466075}
@bottom-right{content:counter(page) "    /    " counter(pages);font:bold 8pt "DejaVu Sans";color:#176960}}
body{font:10.35pt/1.46 "Noto Serif";color:#182f40;margin:0}
section{break-before:page;border-top:1.6pt solid #16675f}
h1,h2,h3,.by,table,figcaption{font-family:"DejaVu Sans"}
h1{font-size:20pt;line-height:1.16;letter-spacing:-.7pt;margin:11pt 0 7pt}
h2{margin:12pt 0;font-size:17pt;line-height:1.2;letter-spacing:-.3pt}
h3{color:#12685f;font-size:11pt;margin:12pt 0 4pt}
p{margin:5.5pt 0}
.by{font-size:10pt;color:#12685f;margin:9pt 0 12pt;font-weight:bold}
.math{line-height:0;text-align:center;margin:8pt auto}
img{max-width:100%}
p>img{width:100%}section:first-child p>img{width:81%;margin-left:9.5%}section:first-child{line-height:1.36}
table{border-collapse:collapse;width:100%;font-size:8.6pt;line-height:1.34;margin:8pt 0}
th{background:#194350;color:white;text-align:left}
th,td{padding:5pt;vertical-align:top;border-bottom:.5pt solid #c9d8db}
tr:nth-child(even){background:#f1f6f6}
strong{color:#184955}
a{text-decoration:none;color:#0d625f}
code{font:9pt "DejaVu Sans Mono"}
blockquote{background:#eaf4f1;border-left:2pt solid #176960;margin:8pt 0;padding:4pt 10pt}
figcaption{font-size:8.4pt;line-height:1.42;color:#3e566a;margin-bottom:8pt}
section:nth-child(2) td{padding:4pt 5pt}
section:nth-child(2) p{line-height:1.38}
section:nth-child(3) sub sub{font-size:85%}
section:nth-child(5){line-height:1.34}
section:nth-child(5) h3{margin:9pt 0 4pt}
sub,sup{font-size:72%;line-height:0}
"""
pages = Path("MANUSCRIPT.md").read_text().split("<!-- page -->")
html = ""
for p in pages:
    p = re.sub(r"\$\$(.*?)\$\$", eq, p, flags=re.DOTALL)
    html += "<section>" + markdown.markdown(p, extensions=["tables"]) + "</section>"
doc = HTML(
    string='<html lang="en"><head><title>Sharp Maxwell Disk Backflow Bounds at NA 0.8</title><meta name="author" content="Ronak Patel"><meta name="description" content="Avon Labs · CC BY 4.0 · Proof repository v1.0.0 · https://github.com/ronak14p/maxwell-disk-backflow-na08-proof"><meta name="dcterms.created" content="2026-12-13T00:06:05-05:00"><style>'
    + css
    + "</style></head><body>"
    + html
    + "</body></html>",
    base_url=str(Path.cwd()),
).render()
for i, page in enumerate(doc.pages):
    print(
        i + 1,
        round(
            max(
                (a.position_y + a.height) * 0.75
                for a in page._page_box.descendants()
                if a.element_tag == "section"
            )
        ),
        "of 791 pt",
    )
doc.write_pdf("maxwell-disk-backflow-na08.pdf")
