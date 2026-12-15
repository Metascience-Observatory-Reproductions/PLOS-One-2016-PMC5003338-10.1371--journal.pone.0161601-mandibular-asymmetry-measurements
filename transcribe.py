"""Rebuild PMC5003338-raw-measurement-data.csv from the four workbooks of "S1 Raw measurement data"
(pone.0161601.s004.zip), unzipped into sources/s004/.  Needs openpyxl (not in requirements.txt:
the CSV is committed, so this script is only needed to check the transcription).

One line per numeric cell: workbook, sheet, column letter, column header, sheet row, patient ID,
the value as stored in the workbook (repr of the double) and as Excel displays it (15 significant
digits).  Headers and sheet names are kept exactly, including their stray spaces.
"""
import csv
from pathlib import Path

import openpyxl

HERE = Path(__file__).resolve().parent
SRC = HERE / "sources" / "s004" / "Raw measurement data"
WORKBOOKS = [
    "Raw Data---Clinical measurement.xlsx",
    "Raw Data---volume measurement.xlsx",
    "Raw Data---Vertical discrepancy.xlsx",
    "Raw Data---Transversal discrepancy.xlsx",
]

out = []
for wbname in WORKBOOKS:
    wb = openpyxl.load_workbook(SRC / wbname, data_only=True)
    for ws in wb:
        rows = list(ws.iter_rows(values_only=True))
        header = rows[0]
        for r, row in enumerate(rows[1:], start=2):
            for c in range(1, len(row)):
                v = float(row[c])
                out.append({
                    "workbook": wbname, "sheet": ws.title,
                    "column": openpyxl.utils.get_column_letter(c + 1), "header": header[c],
                    "sheet_row": r, "patient_ID": int(row[0]),
                    "value": repr(v), "display": f"{v:.15g}",
                })
with open(HERE / "PMC5003338-raw-measurement-data.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)
print(f"{len(out)} cells written")
