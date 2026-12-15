"""Consistency checks on "S1 Raw measurement data" of Lin et al., PLoS ONE 11(8): e0161601 (2016).

Reads the transcription PMC5003338-raw-measurement-data.csv, and not_reproduced.csv written by
replay.py (run that first).  Needs numpy and scipy.  Prints numbered observations.
"""
import csv
import math
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy import stats

from replay import BLOCKS, NOT_CLAIMED, ROW_ORDER, cut, generate, matlab_randn

HERE = Path(__file__).resolve().parent
CLIN = "Raw Data---Clinical measurement.xlsx"
VOL = "Raw Data---volume measurement.xlsx"
VERT = "Raw Data---Vertical discrepancy.xlsx"
TRANS = "Raw Data---Transversal discrepancy.xlsx"

cells = list(csv.DictReader(open(HERE / "PMC5003338-raw-measurement-data.csv", encoding="utf-8")))
COLS = defaultdict(list)
HEAD = {}
for r in cells:
    COLS[(r["workbook"], r["sheet"], r["column"])].append(float(r["value"]))
    HEAD[(r["workbook"], r["sheet"], r["column"])] = r["header"].strip()


def col(wb, sheet, c):
    return np.array(COLS[(wb, sheet, c)])


def ms(x):
    return f"{x.mean():.1f}±{x.std(ddof=1):.1f}"


def ms2(x):
    return f"{x.mean():.3f}±{x.std(ddof=1):.3f}"


n_obs = 0


def obs(title):
    global n_obs
    n_obs += 1
    print(f"\n{n_obs}. {title}")


# --------------------------------------------------------------------------------------------
obs("Table 1 (volumes, mm3) recomputed from 'Raw Data---volume measurement.xlsx' (mean ± SD, n = 45)")
paper_t1 = {
    ("viutual Volume measurement", "C"): "3899.5±244.8", ("viutual Volume measurement", "E"): "12189.2±303.1",
    ("viutual Volume measurement", "G"): "2310.8±175.4", ("viutual Volume measurement", "B"): "3491.7±190.9",
    ("viutual Volume measurement", "D"): "10050.2±241.0", ("viutual Volume measurement", "F"): "1888.3±163.3",
    ("Postsurgical volume measurement", "C"): "3479.3±189.7", ("Postsurgical volume measurement", "E"): "10184.4±268.0",
    ("Postsurgical volume measurement", "G"): "1951.2±204.1", ("Postsurgical volume measurement", "B"): "3418.3±202.5",
    ("Postsurgical volume measurement", "D"): "10076.3±313.3", ("Postsurgical volume measurement", "F"): "1883.0±139.0",
}
n_match = 0
for (sheet, c), paper in paper_t1.items():
    got = ms(col(VOL, sheet, c))
    n_match += got == paper
    print(f"   {sheet[:31]:31} {HEAD[(VOL, sheet, c)]:30} file {got:16} paper {paper:16} {'same' if got == paper else 'DIFFERENT'}")
paper_diff = {"viutual Volume measurement": ["407.8±64.8", "2139.1±72.5", "422.5±36.9"],
              "Postsurgical volume measurement": ["61.0±247.5", "108.2±405.2", "68.2±231.5"]}
paper_p = ["0.106", "0.080", "0.054"]
for sheet, diffs in paper_diff.items():
    for (e, n), paper, pp in zip([("C", "B"), ("E", "D"), ("G", "F")], diffs, paper_p):
        d = col(VOL, sheet, e) - col(VOL, sheet, n)
        p = stats.ttest_rel(col(VOL, sheet, e), col(VOL, sheet, n)).pvalue
        got = ms(d)
        n_match += got == paper
        ptxt = f"paired t-test p = {p:.3f}" if p > 0.001 else f"paired t-test p = {p:.1e}"
        ptxt = ptxt + (f" (paper {pp})" if sheet.startswith("Post") else f" (paper <0.05)")
        print(f"   {sheet[:31]:31} {'difference ' + HEAD[(VOL, sheet, e)].split()[-1]:30} file {got:16} paper {paper:16} {'same' if got == paper else 'DIFFERENT'}; {ptxt}")
print(f"   {n_match} of 18 mean ± SD entries of Table 1 equal the file's values; the three post-surgical")
print("   p-values the paper prints (0.106, 0.080, 0.054) are the paired t-tests on the file's columns.")

# --------------------------------------------------------------------------------------------
obs("Tables 2 and 3 (mm) recomputed from the transversal and vertical workbooks (mean ± SD, n = 45)")
paper_t2 = {"B": "6.6±2.1", "D": "7.2±1.8", "F": "9.3±2.8", "C": "4.7±1.2", "E": "6.2±1.8", "G": "7.0±1.9",
            ("B", "C"): "1.9±1.2", ("D", "E"): "1.0±0.6", ("F", "G"): "2.2±1.1"}
paper_t3 = {"B": "79.4±3.8", "D": "77.6±2.7", "F": "72.8±2.4", "C": "78.2±3.5", "E": "75.4±2.7", "G": "70.8±2.8",
            ("B", "C"): "1.1±1.5", ("D", "E"): "2.2±2.6", ("F", "G"): "2.0±1.7"}
for wb, sheet, paper, name in [(TRANS, "Transversal Discrepancy", paper_t2, "Table 2"), (VERT, "Vertical discrepancy", paper_t3, "Table 3")]:
    same = 0
    for k, p in paper.items():
        if isinstance(k, tuple):
            x = col(wb, sheet, k[0]) - col(wb, sheet, k[1])
            label = f"{HEAD[(wb, sheet, k[0])]} - {HEAD[(wb, sheet, k[1])]}"
        else:
            x = col(wb, sheet, k)
            label = HEAD[(wb, sheet, k)]
        got = ms(x)
        same += got == p
        extra = ""
        if isinstance(k, tuple):
            extra = f"; paired t-test p = {stats.ttest_rel(col(wb, sheet, k[0]), col(wb, sheet, k[1])).pvalue:.1e} (paper <0.05)"
        print(f"   {name} {label:28} file {got:10} ({ms2(x)}) paper {p:9} {'same' if got == p else 'DIFFERENT'}{extra}")
    print(f"   {name}: {same} of {len(paper)} entries equal the file's values.")

# --------------------------------------------------------------------------------------------
obs("S1 Table and the Results text (clinical variables) recomputed from 'Raw Data---Clinical measurement.xlsx'")
s1 = [("Deviation of Me point", "B", "5.4±0.9"), ("Deviation of Me point", "C", "1.0±0.4"),
      ("Deviation of dental midline", "B", "2.9±0.6"), ("Deviation of dental midline", "C", "0.7±0.3"),
      ("ANB angle", "B", "-5.1±1.7"), ("ANB angle", "C", "2.7±1.0"),
      ("Inclination of occlusal plane ", "C", "1.0±0.4")]
for sheet, c, p in s1:
    x = col(CLIN, sheet, c)
    got = ms(x)
    print(f"   {sheet.strip():30} {HEAD[(CLIN, sheet, c)]:34} file {got:9} ({ms2(x)}) S1 Table {p:9} {'same' if got == p else 'DIFFERENT'}")
occ = col(CLIN, "Inclination of occlusal plane ", "B")
pos = occ[occ >= 4]
print(f"   Inclination of occlusal plane, virtual group: {len(pos)} of 45 values are >= 4 (the rest are <= {occ[occ < 4].max():g});"
      f" those {len(pos)} give {ms(pos)} ({ms2(pos)}); S1 Table: 6.1±1.3, 'Incidence ... 29.1 (n=16)'.")
print(f"   The Results say 'Among the 55 patients, 16 were positive ... indicating an incidence of 29.1%':"
      f" 16/55 = {16 / 55:.1%}, 16/45 = {16 / 45:.1%}; every sheet has 45 patients.")

# --------------------------------------------------------------------------------------------
obs("The cells of the reproduced blocks that differ from their draw (not_reproduced.csv)")
nr = list(csv.DictReader(open(HERE / "not_reproduced.csv", encoding="utf-8")))
by_wb = defaultdict(Counter)
for r in nr:
    d = float(r["published_minus_printed"])
    step = 100.0 if r["block"].startswith("P") else 1.0
    q = d / step
    kind = "whole" if abs(q - round(q)) < 1e-6 else "other"
    by_wb[r["workbook"].replace("Raw Data---", "")][kind] += 1
tot_w = sum(c["whole"] for c in by_wb.values())
for wb, c in by_wb.items():
    unit = "whole hundreds of mm3" if "volume" in wb else "whole units (mm or degrees)"
    print(f"   {wb:34} {c['whole'] + c['other']:3} cells differ; {c['whole']:3} of them by {unit}")
print(f"   In all, {tot_w} of {len(nr)} differing cells differ from the generated value, cut as printed,")
print("   by a nonzero whole number of units (whole hundreds in the volume sheet).")
dist = Counter(round(float(r["published_minus_printed"]) / (100.0 if r["block"].startswith("P") else 1.0))
               for r in nr if abs(float(r["published_minus_printed"]) / (100.0 if r["block"].startswith("P") else 1.0)
                                  - round(float(r["published_minus_printed"]) / (100.0 if r["block"].startswith("P") else 1.0))) < 1e-6)
print("   sizes of the whole-unit differences:", ", ".join(f"{k:+d}: {v}" for k, v in sorted(dist.items())))

# --------------------------------------------------------------------------------------------
obs("One row order for the post-surgical volume sheet")
z = matlab_randn(811)
in_place = sum(1 for k, j in enumerate(ROW_ORDER) if k == j)
print(f"   ROW_ORDER keeps {in_place} of 45 rows in place and moves {45 - in_place}. With that one order, columns")
for bid, wb, sheet, c, base, a, b, rule, layout in BLOCKS:
    if layout == "rows":
        print(f"     {c} ({HEAD[(wb, sheet, c)]}): {45 - len(NOT_CLAIMED.get(bid, []))} of 45 cells reproduced, draws {base}-{base + 44}")
x = col(VOL, "Postsurgical volume measurement", "E")
w = np.array([z[135 + j] for j in ROW_ORDER])
bb, aa = np.polyfit(w, x, 1)
res = x - aa - bb * w
print(f"   Column E (post surgical elongation MB) in the same order follows draws 135-179 as {aa:.2f} + {bb:.2f} z")
print(f"   (correlation {np.corrcoef(w, x)[0, 1]:.8f}); every cell is within {np.abs(res).max():.2f} of that line, but none is")
print("   reproduced at its printed two decimals, so the column is not claimed.")
x = col(VOL, "Postsurgical volume measurement", "D")
w = np.array([z[90 + j] for j in ROW_ORDER])
print(f"   Column D (post surgical normal MB) correlates {np.corrcoef(w, x)[0, 1]:.3f} with draws 90-134 in the same order,")
print(f"   with residuals up to {np.abs(x - np.polyval(np.polyfit(w, x, 1), w)).max():.0f} mm3; not reproduced.")

# --------------------------------------------------------------------------------------------
obs("The same draws appear in two workbooks")
c2 = col(CLIN, "Deviation of dental midline", "C")
v6 = col(VERT, "Vertical discrepancy", "G")
ok = [k for k in range(45) if k + 2 not in NOT_CLAIMED["V6"]]
print(f"   Draws 406-450 give 'Deviation of dental midline', Post-surgical group (C2: 0.7 + 0.3 z) and")
print(f"   'Vertical discrepancy', Normal MA (V6: 72.5 + 5 z), patient by patient. Over the {len(ok)} patients")
print(f"   where both cells reproduce, the two columns correlate {np.corrcoef(c2[ok], v6[ok])[0, 1]:.4f}.")
print("   Draws 0-44 and 45-89 give both the transversal 'Elongation MA' and 'Normal MA' columns (sorted)")
print("   and the post-surgical volume 'Normal SP' and 'Elongation SP' columns (row order ROW_ORDER).")
print("   Draws 360-404 give the clinical 'Deviation of dental midline' virtual group; draws 361-405 the")
print("   vertical 'Elongation MA' column, one position later.")

# --------------------------------------------------------------------------------------------
obs("Rounding margins of the claimed cells")
worst = 1.0
for bid, wb, sheet, c, base, a, b, rule, layout in BLOCKS:
    gen, draws = generate(z, base, a, b, layout)
    for k, g in enumerate(gen):
        if k + 2 in NOT_CLAIMED.get(bid, []):
            continue
        t = g * 10
        m = abs(t - round(t)) if rule == "floor" else abs(abs(t) - math.floor(abs(t)) - 0.5)
        worst = min(worst, m / 10)
print(f"   No claimed generated value lies within {worst:.1e} of a rounding boundary, so floor/round in")
print("   double precision (NumPy, Octave, MATLAB) cannot flip a printed digit.")
n_same = n_all = 0
for bid, wb, sheet, c, base, a, b, rule, layout in BLOCKS:
    if rule != "floor":
        continue
    gen, draws = generate(z, base, a, b, layout)
    for k in range(45):
        if k + 2 in NOT_CLAIMED.get(bid, []):
            continue
        n_all += 1
        n_same += abs(cut(a + b * z[draws[k]], "floor") - cut(a - 0.05 + b * z[draws[k]], "round")) < 1e-9
print(f"   For the clinical blocks, floor(10 (a + b z))/10 and round(10 (a - 0.05 + b z))/10 give the same")
print(f"   printed value for {n_same} of {n_all} claimed cells (a = 3.1, 0.7, 4.6, 1.6, -5.2, 2.6;\n   a - 0.05 = 3.05, 0.65, 4.55, 1.55, -5.25, 2.55).")

# --------------------------------------------------------------------------------------------
obs("Form of the vertical 'Normal SP' column")
v2 = col(VERT, "Vertical discrepancy", "C")
ends5 = sum(1 for v in v2 if abs(round(v * 100) % 10 - 5) < 1e-9)
print(f"   {ends5} of 45 values have 5 as their second decimal (e.g. 78.25, 75.05); the other five columns of the")
print("   sheet have one decimal. The reproduced cells equal round(78.4 + 4 z, 1) + 0.05.")

# --------------------------------------------------------------------------------------------
obs("Inclusion criteria (Study design: ANB angle < 0, dental midline deviation >= 2 mm, Me deviation >= 4 mm)")
anb = col(CLIN, "ANB angle", "B")
mid = col(CLIN, "Deviation of dental midline", "B")
me = col(CLIN, "Deviation of Me point", "B")
print(f"   Virtual Me point correction group: ANB < 0 in {int((anb < 0).sum())} of 45; midline >= 2 in {int((mid >= 2).sum())} of 45;"
      f" Me >= 4 in {int((me >= 4).sum())} of 45 (minimum {me.min():g}).")

# --------------------------------------------------------------------------------------------
obs("The screen's replay kit reads the same values as this transcription")
kit = HERE / "rngdetect_replay_kit" / "published_values.csv"
if kit.exists():
    pv = list(csv.DictReader(open(kit, encoding="utf-8")))
    look = {(r["workbook"], r["sheet"], r["column"] + r["sheet_row"]): float(r["value"]) for r in cells}
    same = 0
    for r in pv:
        wbname, rest = r["location"].split(" [", 1)
        sheet, cell = rest.rsplit("] ", 1)
        same += abs(look[(wbname, sheet, cell)] - float(r["published"])) < 1e-9
    print(f"   {same} of {len(pv)} values in the kit's published_values.csv equal the transcription.")
else:
    print("   (rngdetect_replay_kit/ not present)")
