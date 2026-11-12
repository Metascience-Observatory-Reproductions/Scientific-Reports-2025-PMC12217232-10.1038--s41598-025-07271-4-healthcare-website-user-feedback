"""Regenerate the "User feedback" column of Table 10 of PMC12217232 from np.random.seed(42).

Paper: Kaur A., Singh J., Kaur S. "Automated framework for comprehensive usability analysis of
healthcare websites using web parsing", Scientific Reports 15 (2025).
https://doi.org/10.1038/s41598-025-07271-4

Table 10 ("Usability parameters, user feedback, and adjusted scores for healthcare websites",
transcribed in table10.csv) has 50 websites, HW1-HW50. This script:
  - regenerates the 50 "User feedback" values as np.random.uniform(0.5, 1.0, 50) after
    np.random.seed(42), printed to 3 decimals (stream positions 0-49);
  - recomputes the "Adjusted usability score" as (Usability score + User feedback) / 2, using the
    printed Usability score and the generated feedback rounded to 3 decimals.

Run:  python replay.py      (needs only numpy; writes compare.csv; exits non-zero on any mismatch)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# --- the generating recipe ---------------------------------------------------------------
np.random.seed(42)
feedback = np.random.uniform(0.5, 1.0, 50)          # = 0.5 + 0.5 * random_sample(50)


def half_step(text):
    """Half the rounding step of a printed number ('0.51' -> 0.005)."""
    d = len(text.split(".")[1]) if "." in text else 0
    return 0.5 * 10.0 ** -d


def diff(pub, gen):
    d = float(pub) - gen
    return "0" if d == 0 else f"{d:.2e}"


rows = list(csv.DictReader(open(HERE / "table10.csv", encoding="utf-8")))
assert len(rows) == 50, len(rows)

out, ok_fb, ok_adj = [], 0, 0
for i, r in enumerate(rows):
    g = float(feedback[i])
    fb_ok = abs(float(r["User feedback"]) - g) <= half_step(r["User feedback"])
    # derived column: the printed usability score and the feedback as printed (3 decimals)
    adj = (float(r["Usability score"]) + round(g, 3)) / 2
    adj_ok = abs(float(r["Adjusted usability score"]) - adj) <= half_step(r["Adjusted usability score"])
    ok_fb += fb_ok
    ok_adj += adj_ok
    out.append({
        "row": i + 1, "Code": r["Code"],
        "User feedback_published": r["User feedback"],
        "User feedback_generated": repr(g),
        "User feedback_diff": diff(r["User feedback"], g),
        "Adjusted usability score_published": r["Adjusted usability score"],
        "Adjusted usability score_generated": repr(adj),
        "Adjusted usability score_diff": diff(r["Adjusted usability score"], adj),
    })
    if not (fb_ok and adj_ok):
        print(f"MISMATCH {r['Code']}: feedback {r['User feedback']} vs {g!r}; adjusted {r['Adjusted usability score']} vs {adj!r}")

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

n = len(rows)
print(f"User feedback (np.random.seed(42); np.random.uniform(0.5, 1.0, 50), 3 decimals): {ok_fb} of {n} reproduced")
print(f"Adjusted usability score = (Usability score + User feedback) / 2: {ok_adj} of {n} reproduced")
print(f"\n{ok_fb + ok_adj} of {2 * n} Table 10 cells reproduced ({ok_fb} generated, {ok_adj} derived).")
sys.exit(0 if ok_fb == n and ok_adj == n else 1)
