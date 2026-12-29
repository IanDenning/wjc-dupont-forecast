"""Rerun dupont_article.ipynb and rebuild dupont_article.html and README.md.

    python3 export_article.py

After a score update: change the inputs cell, update the numbers in the text, save, run this.
Cells tagged "hide" are left out of both files. All the styling lives here, so never edit the HTML.
"""

import re
import sys
from pathlib import Path

import nbformat
from bs4 import BeautifulSoup
from nbclient import NotebookClient
from nbconvert import HTMLExporter, MarkdownExporter
from traitlets.config import Config

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "style"))
from retro_style import COLORS

NOTEBOOK = HERE / "dupont_article.ipynb"

CSS = """
:root { --cream: %(background)s; --line: %(grid)s; --teal: %(accent)s; --ink: %(text)s; --muted: %(muted)s; }
* { box-sizing: border-box; }
body { margin: 0; background: #fff; color: var(--ink); font: 17px/1.65 system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }
main { max-width: 848px; margin: 0 auto; padding: 48px 24px 72px; }
h1 { font-size: 2.1rem; line-height: 1.2; margin: 0 0 16px; }
h2 { font-size: 1.5rem; line-height: 1.3; margin: 48px 0 12px; }
p { margin: 0 0 18px; }
ul { margin: 0 0 18px; padding-left: 24px; }
li { margin-bottom: 6px; }
a { color: var(--teal); }
a:focus-visible, .scroll:focus-visible { outline: 3px solid var(--teal); outline-offset: 2px; }

figure { margin: 32px 0; }
.chart img { display: block; max-width: 100%%; height: auto; border-radius: 6px; }
.chart a { display: block; cursor: zoom-in; }
.chart figcaption, .note { margin: 8px 0 0; color: var(--muted); font-size: 0.82rem; line-height: 1.5; }

.table figcaption { margin-bottom: 10px; font-weight: 700; line-height: 1.4; }
.scroll { overflow-x: auto; border: 1px solid var(--line); border-radius: 6px; }
table { width: 100%%; border-collapse: collapse; font-size: 0.88rem; line-height: 1.4; font-variant-numeric: tabular-nums; }
th, td { padding: 10px 12px; white-space: nowrap; }
thead th { background: var(--teal); color: #fff; font-weight: 700; }
tbody td { border-top: 1px solid var(--line); }
tbody tr.stripe td { background-color: #fdf9f2; }
tbody tr.tint td { background-color: #d9ebed; }
tbody tr.group td { background-color: var(--cream); font-weight: 700; }
tbody tr.gray td { color: var(--muted); }
td.strong { font-weight: 700; }
td.bar { min-width: 150px; background-repeat: no-repeat;
         background-image: linear-gradient(rgba(0, 121, 140, .2), rgba(0, 121, 140, .2)); }

.card .scroll { border-left: 5px solid var(--teal); background: var(--cream); }
.card th, .card td { padding: 12px 16px; }
.card td { white-space: normal; vertical-align: top; }
.card td:first-child { width: 9.5em; font-weight: 700; }

@media (max-width: 600px) {
  body { font-size: 16px; }
  main { padding: 28px 16px 48px; }
  h1 { font-size: 1.6rem; }
  h2 { font-size: 1.3rem; margin-top: 36px; }
  th, td { padding: 8px 10px; }
  .card th, .card td { padding: 10px; }
  .card td:first-child { width: 7.2em; }
}
""" % COLORS

# browsers won't open an embedded image as a page, so turn each one into a local link
SCRIPT = """
document.querySelectorAll(".chart a").forEach(function (link) {
  var data = atob(link.querySelector("img").src.split(",")[1]);
  var bytes = Uint8Array.from(data, function (c) { return c.charCodeAt(0); });
  link.href = URL.createObjectURL(new Blob([bytes], { type: "image/png" }));
});
"""


def run_notebook():
    nb = nbformat.read(NOTEBOOK, 4)
    NotebookClient(nb, timeout=300, record_timing=False, resources={"metadata": {"path": str(HERE)}}).execute()
    for cell in nb.cells:
        for output in cell.get("outputs", []):
            if output.output_type == "error" or output.get("name") == "stderr":
                sys.exit(f"Stopped: error or warning in {cell.id}. Nothing was saved.")
    nbformat.write(nb, NOTEBOOK)
    return nb


def settings():
    c = Config()
    c.TemplateExporter.exclude_input = True
    c.TemplateExporter.exclude_input_prompt = True
    c.TemplateExporter.exclude_output_prompt = True
    c.TagRemovePreprocessor.enabled = True
    c.TagRemovePreprocessor.remove_cell_tags = {"hide"}
    c.HTMLExporter.template_name = "basic"
    c.HTMLExporter.embed_images = True
    c.HTMLExporter.exclude_anchor_links = True
    return c


def cells(row):
    return row.find_all(["td", "th"])


def add_class(tag, name):
    tag["class"] = tag.get("class", []) + [name]


def style_rows(number, table):
    """Stripes for every table, plus the few highlights each one needs."""
    header = [cell.get_text(strip=True) for cell in table.thead.find_all("th")]
    rows = table.tbody.find_all("tr")

    for i, row in enumerate(rows):
        row_cells = cells(row)
        text = [cell.get_text(strip=True) for cell in row_cells]

        if len(text) > 2 and not any(text[1:]):        # group label in a model table
            add_class(row, "group")
            for cell in row_cells[1:]:
                cell.decompose()
            row_cells[0]["colspan"] = len(header)
            continue
        if i % 2:
            add_class(row, "stripe")

        if number == 1:
            add_class(row_cells[header.index("Points")], "strong")
            if text[0] in ("Ryan Ellis", "Olli Juolevi"):
                add_class(row, "tint")
        if "95% interval" in header:
            add_class(row_cells[header.index("Multiplier")], "strong")
            low, high = map(float, text[header.index("95% interval")].split(" to "))
            if low <= 1 <= high:
                add_class(row, "gray")
        if "Full model" in header:
            pair = [header.index("Simple model"), header.index("Full model")]
            add_class(row_cells[min(pair, key=lambda j: float(text[j]))], "strong")
        if text[0].startswith("7+"):
            add_class(row, "tint")

    if "Points per game" in header:
        column = header.index("Points per game")
        rates = [float(cells(row)[column].get_text()) for row in rows]
        for row, rate in zip(rows, rates):
            cell = cells(row)[column]
            add_class(cell, "bar")
            cell["style"] = cell.get("style", "") + f"; background-size: {rate / max(rates):.0%} 100%"


def build_html(nb):
    body, _ = HTMLExporter(config=settings()).from_notebook_node(nb, {"metadata": {"path": str(HERE)}})
    soup = BeautifulSoup(body, "html.parser")

    for number, table in enumerate(soup.find_all("table"), start=1):
        title = table.find_previous_sibling("p")
        assert title.get_text().startswith(f"Table {number}."), f"Table {number} is out of order"
        note = table.find_next_sibling("p")

        figure = soup.new_tag("figure", attrs={"class": ["table"], "id": f"table-{number}"})
        if table.thead.get_text(" ", strip=True) == "Item Answer":
            add_class(figure, "card")
        scroll = soup.new_tag("div", attrs={"class": "scroll", "tabindex": "0", "role": "region",
                                            "aria-label": f"Table {number}"})
        caption = soup.new_tag("figcaption")
        caption.string = title.get_text()

        style_rows(number, table)
        title.replace_with(figure)
        figure.append(caption)
        figure.append(scroll)
        scroll.append(table.extract())
        if note:
            note.string = note.get_text()
            note["class"] = ["note"]
            figure.append(note.extract())

    for number, image in enumerate(soup.find_all("img"), start=1):
        holder = image.find_parent("p")
        note = holder.find_next_sibling("p")
        assert note.get_text().startswith(f"Figure {number}."), f"Figure {number} is out of order"

        figure = soup.new_tag("figure", attrs={"class": "chart", "id": f"figure-{number}"})
        link = soup.new_tag("a", href=CHART_FILES[image["alt"]], target="_blank", title="Open full size")
        caption = soup.new_tag("figcaption")
        caption.string = note.get_text() + " Click the chart to open it full size."
        image["width"], image["height"] = 1920, 1080
        holder.replace_with(figure)
        link.append(image.extract())
        figure.append(link)
        figure.append(caption)
        note.decompose()

    for link in soup.find_all("a", href=re.compile("^https?://")):
        link["target"] = "_blank"
        link["rel"] = "noopener"

    article = "\n".join(str(cell) for cell in soup.contents).strip()
    return (f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f"<title>{nb.metadata['title']}</title>\n<style>{CSS}</style>\n</head>\n"
            f"<body>\n<main>\n{article}\n</main>\n<script>{SCRIPT}</script>\n</body>\n</html>\n")


RUN_IT = """
## Run it yourself

The article above is built from [`dupont_article.ipynb`](dupont_article.ipynb), which has all the code.

1. Install Python 3.13 and the packages: `pip install -r requirements.txt`
2. Add the World Juniors CSV to `data/`. It isn't included here: [`data/README.md`](data/README.md) lists the sources, the file name and the columns it needs.
3. Rebuild everything: `python3 export_article.py`

That reruns the notebook, redraws the charts, and rebuilds this page and `dupont_article.html`.

The code is under the [MIT License](LICENSE). The QuantHockey and NHL data isn't covered by it.
"""

IMAGE = re.compile(r"!\[([^\]]*)\]\((charts/[^)]+)\)")
CHART_FILES = {}   # alt text -> file, filled from the notebook


def build_markdown(nb):
    text, _ = MarkdownExporter(config=settings()).from_notebook_node(nb)
    text = IMAGE.sub(r'<a href="\2"><img src="\2" alt="\1" width="750"></a>', text)
    text = "\n".join(line.rstrip() for line in text.splitlines())
    return re.sub(r"\n{3,}", "\n\n", text).strip() + "\n" + RUN_IT


def check(name, text):
    for bad in ["[link]", str(Path.home()), "Traceback", "Error:", "Warning:", "show_table", "import pandas"]:
        if bad in text:
            sys.exit(f"Stopped: found {bad!r} in {name}. Nothing was exported.")


if __name__ == "__main__":
    notebook = run_notebook()
    for cell in notebook.cells:
        if cell.cell_type == "markdown":
            CHART_FILES.update(dict(IMAGE.findall(cell.source)))

    pages = {"dupont_article.html": build_html(notebook), "README.md": build_markdown(notebook)}
    for name, text in pages.items():
        check(name, text)
    for name, text in pages.items():
        (HERE / name).write_text(text, encoding="utf-8")
        print(f"Wrote {name}")
