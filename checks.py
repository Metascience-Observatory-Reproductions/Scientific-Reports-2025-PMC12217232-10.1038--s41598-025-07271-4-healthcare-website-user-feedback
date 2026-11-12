"""Consistency checks on Tables 5, 6 and 10 of PMC12217232 that need no random-number generator.

Inputs (transcribed from the article's Europe PMC XML):
  table10.csv          Table 10, usability parameters, user feedback and adjusted scores (HW1-HW50)
  table6.csv           Table 6, A1-A5, usability score and entropy-weighted score (HW1-HW50)
  table5.csv           Table 5, the 18 sub-parameters A11-A52 (HW1-HW50)
  earlier_table2.csv   Table 2 of the authors' earlier paper, Kaur, Singh & Kaur, Sci Rep 15:14450
                       (2025), doi:10.1038/s41598-025-99449-z, PMC12032034 (HW1-HW100)
  earlier_websites.csv Appendix A of the earlier paper (codes and URLs) and Table 4 of this paper

Run:  python checks.py
"""

import csv
from decimal import Decimal as D
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
load = lambda f: list(csv.DictReader(open(HERE / f, encoding="utf-8")))
t10, t6, t5, e2 = load("table10.csv"), load("table6.csv"), load("table5.csv"), load("earlier_table2.csv")
web = load("earlier_websites.csv")
A = ["A1", "A2", "A3", "A4", "A5"]
n = len(t10)

print("1. Usability score = mean of A1-A5 (exact decimal arithmetic):",
      sum(sum(D(r[a]) for a in A) / 5 == D(r["Usability score"]) for r in t10), "of", n)

groups = {"A1": ["A11", "A12", "A13", "A14", "A15"], "A2": ["A21", "A22", "A23", "A24", "A25"],
          "A3": ["A31", "A32", "A33", "A34"], "A4": ["A41", "A42"], "A5": ["A51", "A52"]}
print("2. A1-A5 = mean of their Table 5 sub-parameters:",
      ", ".join(f"{a} {sum(sum(D(r5[k]) for k in ks) / len(ks) == D(r[a]) for r5, r in zip(t5, t10))}/{n}"
                for a, ks in groups.items()))

print("3. Table 6 A1-A5 and Usability score identical to Table 10:",
      sum(all(r6[k] == r[k] for k in A + ["Usability score"]) for r6, r in zip(t6, t10)), "of", n, "rows")

adj_printed = sum((D(r["Usability score"]) + D(r["User feedback"])) / 2 == D(r["Adjusted usability score"]) for r in t10)
print(f"4. Adjusted usability score = (Usability score + User feedback) / 2, exactly, with feedback as printed: "
      f"{adj_printed} of {n}")
np.random.seed(42)
raw = np.random.uniform(0.5, 1.0, 50)
dec = lambda s: len(s.split(".")[1]) if "." in s else 0
adj_raw = sum(round((float(r["Usability score"]) + raw[i]) / 2, dec(r["Adjusted usability score"]))
              == float(r["Adjusted usability score"]) for i, r in enumerate(t10))
print(f"   with the unrounded uniform draws instead, rounded to the printed decimals: {adj_raw} of {n}")

uf = np.array([float(r["User feedback"]) for r in t10])
us = np.array([float(r["Usability score"]) for r in t10])
print(f"5. User feedback: min {uf.min():.3f}, max {uf.max():.3f}, mean {uf.mean():.3f}; "
      f"values below 0.5: {(uf < 0.5).sum()}; printed with 3 decimals or fewer (trailing zero dropped): "
      f"{sum(dec(r['User feedback']) <= 3 for r in t10)} of {n}")
print(f"   printed with fewer than 3 decimals: {[r['User feedback'] for r in t10 if dec(r['User feedback']) < 3]}")
print(f"   values per 0.1-wide bin from 0.5 to 1.0: {np.histogram(uf, bins=[0.5, 0.6, 0.7, 0.8, 0.9, 1.0])[0].tolist()}")

X = np.array([[float(r[a]) for a in A] for r in t10])
rank = lambda v: np.argsort(np.argsort(v)).astype(float)   # no ties matter for this comparison
print("6. Correlation of each parameter with User feedback (Pearson r / Spearman rho on ranks):")
for j, a in enumerate(A):
    print(f"   {a}: r = {np.corrcoef(X[:, j], uf)[0, 1]:.3f}, rho = {np.corrcoef(rank(X[:, j]), rank(uf))[0, 1]:.3f}")
print(f"   Usability score: r = {np.corrcoef(us, uf)[0, 1]:.3f}")

d = np.abs(us - uf)
print("7. Websites whose |Usability score - User feedback| is at most t:",
      ", ".join(f"t = {t}: {(d <= t + 1e-12).sum()} of {n}" for t in (0.10, 0.15, 0.20, 0.25)))
hw12 = next(r for r in t10 if r["Code"] == "HW12")
print(f"   HW12: Usability score {hw12['Usability score']}, User feedback {hw12['User feedback']}")
named = ["HW53", "HW57", "HW95", "HW100"]
print(f"   Websites named in the Table 10 text but absent from Table 10 (rows HW1-HW{n}): "
      f"{[c for c in named if c not in {r['Code'] for r in t10}]}")

# --- the earlier paper ------------------------------------------------------------------------
same = sum(w["url_this_paper"] == w["url_earlier"] for w in web)
norm = lambda u: u.replace("https://", "").replace("http://", "").rstrip("/")
same_norm = sum(norm(w["url_this_paper"]) == norm(w["url_earlier"]) for w in web)
print(f"8. Earlier paper (PMC12032034): {len(e2)} websites in Table 2. HW1-HW{len(web)} of this paper's Table 4: "
      f"{same} identical URLs, {same_norm} identical after ignoring http(s):// and a trailing slash")
pairs = [("A1", "A11"), ("A2", "A12"), ("A3", "A13"), ("A4", "A14"), ("A5", "A21"), ("A6", "A22"),
         ("A7", "A23"), ("A8", "A31"), ("A10", "A32"), ("A11", "A24")]
for ea, ta in pairs:
    eq = [float(r[ea]) == float(r5[ta]) for r, r5 in zip(e2, t5)]
    miss = [r5["Code"] + f" ({r[ea]} vs {r5[ta]})" for r, r5, q in zip(e2, t5, eq) if not q]
    print(f"   earlier {ea:>3} = this paper's Table 5 {ta}: {sum(eq)} of {len(t5)}" + (f"; differs at {miss}" if miss else ""))
print(f"   earlier Table 2 columns: {list(e2[0])}; it has no user-feedback column")
