"""Regenerate the cells of "S1 Raw measurement data" (Lin et al., PLoS ONE 11(8): e0161601, 2016,
https://doi.org/10.1371/journal.pone.0161601) that equal draws of MATLAB's default random stream.

The stream is z = randn(811, 1) after rng('default') (MATLAB's start-up state: the Mersenne Twister
seeded with 5489; rng(0) gives the same stream).  Every block below is 45 consecutive draws, one per
patient, mapped to value = a + b * z and cut to one decimal, then laid out in one of three ways:
    "order"   row k (k = 0..44) holds draw base + k;
    "sorted"  the 45 values sorted from largest to smallest, row k holds the k-th largest;
    "rows"    row k holds draw base + ROW_ORDER[k] (one row order shared by the four columns
              of the post-surgical volume sheet).
"Cut to one decimal" is floor(10 v) / 10 for the clinical workbook and MATLAB's round(10 v) / 10
for the others; the vertical "Normal SP" column is round(10 v) / 10 + 0.05.

A cell counts as reproduced when the published value equals the generated value cut as above
(to 1e-6; the workbook stores e.g. 3482.2 as 3482.2000000000003).  The cells of each block that
do not reproduce are listed in NOT_CLAIMED; the script fails if any other cell differs, or if a
listed cell turns out to reproduce.

MATLAB's randn has no published specification; matlab_randn() below rebuilds it on the raw 32-bit
words of the Mersenne Twister (NumPy's legacy RandomState(5489) supplies them).  Its first draws
are MATLAB's documented 0.5377, 1.8339, -2.2588, 0.8622.

Run:  python replay.py        (numpy only; writes compare.csv and not_reproduced.csv)
"""

import csv
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = HERE / "PMC5003338-raw-measurement-data.csv"
N_DRAWS = 811
TOL = 1e-6

R_TAIL = 3.6541528853610088        # start of the tail (Marsaglia & Tsang, 256 layers)


def _ziggurat_tables():
    M = 2.0 ** 52
    v = R_TAIL * math.exp(-R_TAIL ** 2 / 2) + math.sqrt(math.pi / 2) * math.erfc(R_TAIL / math.sqrt(2))
    w, k, f = [0.0] * 256, [0.0] * 256, [0.0] * 256
    x1 = R_TAIL
    w[255], f[255] = x1 / M, math.exp(-0.5 * x1 * x1)
    k[0], w[0], f[0] = int(x1 * f[255] / v * M), v / f[255] / M, 1.0
    for i in range(254, 0, -1):
        x = math.sqrt(-2 * math.log(v / x1 + f[i + 1]))
        k[i + 1], w[i], f[i] = int(x / x1 * M), x / M, math.exp(-0.5 * x * x)
        x1 = x
    k[1] = 0.0
    return w, k, f


def matlab_randn(n, seed=5489):
    """n draws of MATLAB's randn after rng('default') (seed 5489).  Per draw: two 32-bit words a, b;
    layer = (b >> 24) + 1 mod 256; mantissa = ((a >> 3) << 24 | b & 0xFFFFFF) - 2**52 (53 bits,
    signed); accepted when below the layer's bound, else a wedge test with one 53-bit uniform
    (two words) or, in the base layer, the tail algorithm (two uniforms per try)."""
    w, k, f = _ziggurat_tables()
    words = np.random.RandomState(seed).randint(0, 2 ** 32, size=int(n * 2.4) + 400, dtype=np.uint32)
    words = [int(x) for x in words]
    pos = 0

    def nxt():
        nonlocal pos
        pos += 1
        return words[pos - 1]

    def u53():
        a, b = nxt() >> 5, nxt() >> 6
        return (a * 67108864.0 + b) / 9007199254740992.0

    out = np.empty(n)
    for j in range(n):
        while True:
            a, b = nxt(), nxt()
            layer = ((b >> 24) + 1) & 255
            q = (((a >> 3) << 24) | (b & 0xFFFFFF)) - 2 ** 52
            x = q * w[layer]
            if abs(q) < k[layer]:
                break
            if layer == 0:                                   # tail
                while True:
                    xx, yy = -math.log(u53()) / R_TAIL, -math.log(u53())
                    if yy + yy >= xx * xx:
                        break
                x = (R_TAIL + xx) if q > 0 else -(R_TAIL + xx)
                break
            if f[layer] + u53() * (f[layer - 1] - f[layer]) < math.exp(-0.5 * x * x):
                break
        out[j] = x
    return out


CLIN = "Raw Data---Clinical measurement.xlsx"
VOL = "Raw Data---volume measurement.xlsx"
VERT = "Raw Data---Vertical discrepancy.xlsx"
TRANS = "Raw Data---Transversal discrepancy.xlsx"

# Row order of the sheet "Postsurgical volume measurement": sheet row 2 + k holds draw base + ROW_ORDER[k].
ROW_ORDER = [42, 39, 3, 40, 5, 6, 37, 8, 33, 9, 11, 12, 13, 2, 0, 14, 4, 15, 16, 17, 18, 19, 10, 20,
             21, 22, 23, 24, 25, 26, 27, 28, 36, 1, 29, 30, 7, 31, 32, 34, 35, 38, 41, 43, 44]

# id, workbook, sheet, column, first draw (0-based), a, b, cut, layout
BLOCKS = [
    ("C1", CLIN, "Deviation of dental midline", "B", 360, 3.1, 1.0, "floor", "order"),
    ("C2", CLIN, "Deviation of dental midline", "C", 406, 0.7, 0.3, "floor", "order"),
    ("C3", CLIN, "Deviation of Me point", "B", 451, 4.6, 1.4, "floor", "order"),
    ("C4", CLIN, "Deviation of Me point", "C", 496, 1.6, 0.7, "floor", "order"),
    ("C5", CLIN, "ANB angle", "B", 541, -5.2, 1.9, "floor", "order"),
    ("C6", CLIN, "ANB angle", "C", 586, 2.6, 1.5, "floor", "order"),
    ("V1", VERT, "Vertical discrepancy", "B", 135, 80.0, 5.0, "round", "order"),
    ("V2", VERT, "Vertical discrepancy", "C", 181, 78.4, 4.0, "round+0.05", "order"),
    ("V3", VERT, "Vertical discrepancy", "D", 226, 77.0, 4.0, "round", "order"),
    ("V4", VERT, "Vertical discrepancy", "E", 271, 75.5, 4.0, "round", "order"),
    ("V5", VERT, "Vertical discrepancy", "F", 361, 73.5, 5.0, "round", "order"),
    ("V6", VERT, "Vertical discrepancy", "G", 406, 72.5, 5.0, "round", "order"),
    ("T1", TRANS, "Transversal Discrepancy", "B", 631, 7.1, 2.6, "round", "sorted"),
    ("T2", TRANS, "Transversal Discrepancy", "C", 676, 4.7, 1.8, "round", "sorted"),
    ("T3", TRANS, "Transversal Discrepancy", "D", 721, 7.15, 1.8, "round", "sorted"),
    ("T5", TRANS, "Transversal Discrepancy", "F", 0, 8.5, 2.4, "round", "sorted"),
    ("T6", TRANS, "Transversal Discrepancy", "G", 45, 6.5, 2.4, "round", "sorted"),
    ("P1", VOL, "Postsurgical volume measurement", "B", 0, 3365.0, 190.0, "round", "rows"),
    ("P2", VOL, "Postsurgical volume measurement", "C", 45, 3465.0, 200.0, "round", "rows"),
    ("P5", VOL, "Postsurgical volume measurement", "F", 180, 1890.0, 200.0, "round", "rows"),
    ("P6", VOL, "Postsurgical volume measurement", "G", 225, 1980.0, 200.0, "round", "rows"),
]

# Sheet rows of each block whose published value is not the generated one (see not_reproduced.csv).
NOT_CLAIMED = {
    "C1": [3, 9, 12, 20, 21, 22, 27, 38, 44],
    "C3": [2, 3, 6, 7, 9, 11, 12, 13, 15, 16, 17, 21, 23, 27, 29, 30, 32, 35, 38, 41, 46],
    "C4": [6, 13, 27, 31, 35, 37],
    "C5": [16, 37],
    "C6": [7, 8, 11, 15, 20, 25, 29, 31, 32, 35, 36],
    "V1": [8, 9, 11, 12, 13, 14, 15, 17, 18, 24, 26, 30, 32, 35, 36, 37, 38, 39, 40, 41, 42, 43],
    "V2": [2, 4, 6, 7, 10, 11, 13, 15, 16, 20, 21, 23, 26, 31, 32, 33, 34, 39, 45, 46],
    "V3": [2, 3, 8, 9, 13, 16, 17, 21, 33, 37, 39, 41, 43],
    "V4": [2, 6, 8, 9, 10, 11, 12, 13, 14, 16, 19, 22, 27, 29, 30, 32, 39, 41, 44, 45],
    "V5": [2, 3, 5, 7, 8, 10, 11, 12, 16, 18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 33, 35, 36, 37, 38, 40, 41, 42, 44],
    "V6": [2, 4, 6, 7, 8, 10, 11, 13, 15, 20, 22, 24, 26, 29, 30, 33, 34, 36, 37, 39, 41, 43, 45],
    "T1": [2, 3, 4, 5, 7, 11, 42, 43, 44, 45, 46],
    "T2": [34, 35, 36, 42, 43, 44, 45, 46],
    "T3": [2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 17, 32, 35, 40, 41, 42, 43, 44, 45, 46],
    "T5": [2, 44, 45, 46],
    "T6": [34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46],
    "P1": [2, 6, 7, 9, 11, 12, 14, 15, 16, 21, 24, 26, 28, 34, 38, 43, 45],
    "P2": [16, 35, 36, 44],
    "P5": [2, 4, 7, 15, 16, 27, 31, 39, 43, 45],
}


def cut(v, rule):
    """the generated value as printed: floor or MATLAB round (half away from zero) to one decimal"""
    if rule == "floor":
        return math.floor(v * 10) / 10
    r = math.copysign(math.floor(abs(v) * 10 + 0.5), v) / 10
    return r + 0.05 if rule == "round+0.05" else r


def generate(z, base, a, b, layout):
    """the 45 generated values of a block in sheet-row order, and the draw behind each row"""
    if layout == "order":
        draws = [base + k for k in range(45)]
    elif layout == "rows":
        draws = [base + ROW_ORDER[k] for k in range(45)]
    else:                                         # sorted, largest first
        draws = sorted(range(base, base + 45), key=lambda j: -z[j])
    return [a + b * z[j] for j in draws], draws


def main():
    cells = {}
    for r in csv.DictReader(open(DATA, encoding="utf-8")):
        cells[(r["workbook"], r["sheet"], r["column"], int(r["sheet_row"]))] = r
    z = matlab_randn(N_DRAWS)
    print("first draws of randn after rng('default'):", " ".join(f"{v:.4f}" for v in z[:4]),
          "(MATLAB: 0.5377 1.8339 -2.2588 0.8622)")
    comp, notrep, bad = [], [], []
    per_block = []
    for bid, wb, sheet, col, base, a, b, rule, layout in BLOCKS:
        gen, draws = generate(z, base, a, b, layout)
        skip = set(NOT_CLAIMED.get(bid, []))
        n_ok = 0
        for k in range(45):
            row = 2 + k
            c = cells[(wb, sheet, col, row)]
            pub = float(c["value"])
            g = gen[k]
            ok = abs(pub - cut(g, rule)) <= TOL
            rec = {"block": bid, "workbook": wb, "sheet": sheet, "cell": f"{col}{row}",
                   "header": c["header"], "patient_ID": c["patient_ID"], "draw": draws[k],
                   "published": c["display"], "generated": repr(float(g))}
            d = pub - g
            rec["diff"] = "0" if d == 0 else f"{d:.2e}"
            if row in skip:
                if ok:
                    bad.append(f"{bid} {col}{row}: listed as not reproduced but reproduces")
                rec["printed_as"] = f"{cut(g, rule):.2f}".rstrip("0").rstrip(".")
                rec["published_minus_printed"] = f"{pub - cut(g, rule):+.2f}"
                notrep.append(rec)
            else:
                if not ok:
                    bad.append(f"{bid} {col}{row}: published {c['display']}, generated {cut(g, rule)}")
                n_ok += ok
                comp.append(rec)
        per_block.append((bid, sheet, col, cells[(wb, sheet, col, 2)]["header"].strip(), base, a, b, rule, layout, n_ok))
    with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(comp[0]))
        w.writeheader()
        w.writerows(comp)
    with open(HERE / "not_reproduced.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(notrep[0]) if notrep else ["block"])
        w.writeheader()
        w.writerows(notrep)
    print()
    print(f"{'block':5} {'sheet':32} {'col':3} {'header':35} {'draws':8} {'value':26} {'layout':6} reproduced")
    for bid, sheet, col, head, base, a, b, rule, layout, n_ok in per_block:
        recipe = f"{rule}({a:g} + {b:g} z)"
        print(f"{bid:5} {sheet[:32]:32} {col:3} {head[:35]:35} {base:3}-{base + 44:<4} {recipe:26} {layout:6} {n_ok} of 45")
    n_claim = len(comp)
    n_ok = sum(t[-1] for t in per_block)
    print()
    print(f"{len(notrep)} cells of these blocks differ from their draw (not_reproduced.csv).")
    for m in bad:
        print("MISMATCH", m)
    print(f"{n_ok} of {n_claim} claimed cells reproduced exactly at the printed precision.")
    sys.exit(1 if bad or n_ok != n_claim else 0)


if __name__ == "__main__":
    main()
