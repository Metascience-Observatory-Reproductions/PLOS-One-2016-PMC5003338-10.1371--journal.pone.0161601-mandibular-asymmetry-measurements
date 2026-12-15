"""Print the README's "Published vs generated values" table from compare.csv (run replay.py first):
one row per block, with its first and last reproduced cell, published and generated (cut as printed)."""
import csv
from pathlib import Path

from replay import BLOCKS, cut

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "compare.csv", encoding="utf-8")))
rule = {b[0]: b[7] for b in BLOCKS}
short = {"Raw Data---Clinical measurement.xlsx": "Clinical", "Raw Data---Vertical discrepancy.xlsx": "Vertical",
         "Raw Data---Transversal discrepancy.xlsx": "Transversal", "Raw Data---volume measurement.xlsx": "Volume"}

print("<table>")
print('<tr><th rowspan="2">block</th><th rowspan="2">workbook: sheet, column</th><th rowspan="2">cells reproduced</th>'
      '<th colspan="3">first reproduced cell</th><th colspan="3">last reproduced cell</th></tr>')
print("<tr><th>cell</th><th>published</th><th>generated</th><th>cell</th><th>published</th><th>generated</th></tr>")
for b in BLOCKS:
    bid = b[0]
    r = [x for x in rows if x["block"] == bid]
    f, l = r[0], r[-1]
    sheet = f["sheet"].strip()
    where = f"{short[f['workbook']]}: {sheet}, {f['header'].strip()}" if short[f["workbook"]] == "Clinical" else \
        f"{short[f['workbook']]}: {f['header'].strip()}"

    def g(x):
        return f"{cut(float(x['generated']), rule[bid]):.2f}".rstrip("0").rstrip(".")
    print(f"<tr><td>{bid}</td><td>{where}</td><td>{len(r)} of 45</td>"
          f"<td>{f['cell']}</td><td>{f['published']}</td><td>{g(f)}</td>"
          f"<td>{l['cell']}</td><td>{l['published']}</td><td>{g(l)}</td></tr>")
print("</table>")
