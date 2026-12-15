"""Search every column of the four workbooks for a 45-draw window of MATLAB's default randn stream
(rng('default'), draws 0-3044), in the three layouts replay.py uses:
    order   row k = draw base + k
    sorted  rows hold the 45 draws sorted from largest to smallest
    rows    row k = draw base + ROW_ORDER[k] (the row order of the post-surgical volume sheet)

For every base 0-2999 and layout it fits value = a + b * draw through pairs of cells (60 random
pairs, fixed seed), refits on the cells within 0.3 of that line, and counts the cells within 0.06
of the refitted line (the values are printed to 0.1, so a cell built as a + b * draw and cut to one
decimal is always within 0.05 plus the fit error).  A changed cell (for example one shifted by a
whole unit) does not count.  For each column and layout it prints the best count and its base,
and, as the chance level, the median over all bases of the best count.

Usage: python window_search.py > screen/window_search.txt     (numpy only, a few minutes)
"""
import csv
from pathlib import Path

import numpy as np

from replay import ROW_ORDER, matlab_randn

HERE = Path(__file__).resolve().parent
NB = 3000
N_PAIRS = 60
TOL = 0.06


def best_counts(x, W, pairs):
    """for each window (row of W), the largest number of cells within TOL of a line a + b * W"""
    best = np.zeros(len(W), int)
    for i, j in pairs:
        den = W[:, i] - W[:, j]
        ok = np.abs(den) > 1e-9
        b = np.where(ok, (x[i] - x[j]) / np.where(ok, den, 1), 0.0)
        a = x[i] - b * W[:, i]
        res = np.abs(x[None, :] - a[:, None] - b[:, None] * W)
        m = res <= 0.3
        # least-squares refit on the cells near the pair's line
        n = m.sum(1)
        sw, sx = (W * m).sum(1), (x[None, :] * m).sum(1)
        sww, swx = (W * W * m).sum(1), (W * x[None, :] * m).sum(1)
        det = n * sww - sw * sw
        good = ok & (n >= 3) & (np.abs(det) > 1e-12)
        b2 = np.where(good, (n * swx - sw * sx) / np.where(good, det, 1), b)
        a2 = np.where(good, (sx - b2 * sw) / np.where(n > 0, n, 1), a)
        cnt = (np.abs(x[None, :] - a2[:, None] - b2[:, None] * W) <= TOL).sum(1)
        best = np.maximum(best, np.where(ok, cnt, 0))
    return best


def main():
    cols = {}
    for r in csv.DictReader(open(HERE / "PMC5003338-raw-measurement-data.csv", encoding="utf-8")):
        key = (r["workbook"].replace("Raw Data---", "").replace(".xlsx", ""), r["sheet"].strip(), r["column"], r["header"].strip())
        cols.setdefault(key, []).append(float(r["value"]))
    z = matlab_randn(NB + 45)
    order = np.array(ROW_ORDER)
    plain = np.array([z[b:b + 45] for b in range(NB)])
    layouts = {"order": plain, "sorted": -np.sort(-plain, axis=1), "rows": plain[:, order]}
    rs = np.random.RandomState(0)
    pairs = [tuple(rs.choice(45, 2, replace=False)) for _ in range(N_PAIRS)]
    print(f"cells (of 45) within {TOL} of value = a + b * draw, best window and median over windows")
    print(f"{'workbook':22} {'sheet':32} col {'header':34} " + "  ".join(f"{k:>18}" for k in layouts))
    for (wb, sheet, col, head), x in cols.items():
        x = np.array(x)
        out = []
        for name, W in layouts.items():
            c = best_counts(x, W, pairs)
            k = int(c.argmax())
            out.append(f"{c[k]:2d} @{k:<5d}(med {int(np.median(c)):2d})")
        print(f"{wb[:22]:22} {sheet[:32]:32} {col:3} {head[:34]:34} " + "  ".join(out), flush=True)


if __name__ == "__main__":
    main()
