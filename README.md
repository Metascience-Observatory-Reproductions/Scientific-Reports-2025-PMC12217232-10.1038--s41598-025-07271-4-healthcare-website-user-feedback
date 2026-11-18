# Reproducing data in "Automated framework for comprehensive usability analysis of healthcare websites using web parsing" with a random number generator

## Summary

- All 50 values of the **"User feedback"** column of **Table 10** (websites HW1–HW50) equal
  NumPy's legacy generator after `np.random.seed(42)`, drawn as `np.random.uniform(0.5, 1.0, 50)`
  and printed to 3 decimals. They are the first 50 draws of the stream, in table order.
- The **"Adjusted usability score"** column is exactly (Usability score + User feedback) / 2 in
  all 50 rows, using the feedback as printed, so it is reproduced too (50 of 50 derived cells).
- The paper presents the column as user feedback "gathered" with a questionnaire (Appendix A)
  and uses it to validate its usability scores. It does not say the values were simulated. Its
  Declarations state that it "does not contain any studies with human participants".
- Every other column of Table 10 follows from the paper's tool output (Tables 5 and 6). The same
  50 websites and nearly identical sub-parameter values appear in the authors' earlier paper
  (Sci Rep, April 2025), which has no user-feedback column.

## Paper

Amandeep Kaur, Jaswinder Singh, Satinder Kaur. "Automated framework for comprehensive usability
analysis of healthcare websites using web parsing." *Scientific Reports* 15 (2025), published
1 July 2025. [doi:10.1038/s41598-025-07271-4](https://doi.org/10.1038/s41598-025-07271-4) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12217232).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table 10

The paper describes WUAHP, a tool "created in Python utilizing BeautifulSoup for HTML parsing"
(Abstract), which scores healthcare websites on five parameters, A1–A5 (navigation, operational
efficiency, accessibility, responsiveness and compatibility, security). Table 5 lists 18
sub-parameters per website, and Table 6 gives A1–A5 and a usability score.

Table 10 is captioned "Usability parameters, user feedback, and adjusted scores for healthcare
websites." It repeats A1–A5 and the usability score and adds two columns, "User feedback" and
"Adjusted usability score". The section "Tool evaluation and enhancement through user-centered
feedback" introduces it:

> User feedback was also gathered, and an Adjusted Usability Score combined both objective and
> subjective data for a balanced metric The table 10 presents the usability parameter scores
> (A1–A5), user feedback, and adjusted usability scores for 100 healthcare websites. Appendix A
> contains the questionnaire used to collect user feedback.

Appendix A is a multiple-choice "Website usability feedback questionnaire". The paper does not
state how many people answered it, how answers were scored, or how they were combined into one
value per website. The Abstract says "Usability scores are subsequently confirmed via user
feedback", and the Conclusion says "These results were further validated using user feedback".

The Declarations ("Ethics and informed consent for data used") say: "This article does not
contain any studies with human participants or animals performed by any of the authors." The
Data availability statement reads: "Data will be available only on reasonable request by
corresponding Author."

`table10.csv` is Table 10 transcribed from the article's Europe PMC XML (50 rows, all 9 columns).

## Finding

```python
import numpy as np

# Table 10, column "Usability score", HW1-HW50 (the tool's output, Table 6; not random)
usability_score = np.array([
    0.7152, 0.7953, 0.8498, 0.8336, 0.858, 0.6103, 0.657, 0.8764, 0.9244, 0.8185,   # HW1-HW10
    0.7003, 0.9051, 0.895, 0.846, 0.611, 0.649, 0.6184, 0.8742, 0.5946, 0.8234,     # HW11-HW20
    0.9182, 0.8286, 0.8731, 0.7801, 0.8614, 0.8535, 0.8322, 0.7646, 0.8348, 0.6198,  # HW21-HW30
    0.7897, 0.7034, 0.75, 0.6762, 0.8856, 0.7207, 0.7656, 0.8615, 0.4444, 0.7047,   # HW31-HW40
    0.8175, 0.5771, 0.6045, 0.788, 0.7913, 0.8764, 0.5914, 0.6865, 0.6232, 0.8626,  # HW41-HW50
])

np.random.seed(42)                                                  # seed once
user_feedback = np.round(np.random.uniform(0.5, 1.0, 50), 3)       # Table 10 "User feedback", HW1-HW50
adjusted = (usability_score + user_feedback) / 2                    # Table 10 "Adjusted usability score"

print(user_feedback)
print(adjusted)
```

- **User feedback: 50 of 50 values reproduced** at the printed 3 decimals. The values are
  uniform on [0.5, 1): the published column runs from 0.510 to 0.985, with none below 0.5.
  Values whose third decimal is 0 are printed shorter (0.51, 0.57, 0.6, 0.72, 0.76), as Python
  prints a rounded float.
- **Stream positions 0–49**: the first 50 draws after seeding, one per website in table order.
  No draws are skipped.
- **Adjusted usability score: 50 of 50** equal (Usability score + User feedback) / 2 exactly,
  using the **rounded** feedback as printed. With the unrounded draws, only 10 of 50 round to the
  printed value (`checks.py`, item 4). So the column was computed after the feedback was rounded
  to 3 decimals.
- The paper does not say that the user-feedback values were simulated, randomly generated or
  illustrative. A search of the article for "simulat", "random", "synthetic", "seed",
  "hypothetical", "illustrat" and "example" finds no such statement about Table 10.

Run `python replay.py`. It regenerates both columns, writes `compare.csv` and exits non-zero on
any mismatch. It prints:

    User feedback (np.random.seed(42); np.random.uniform(0.5, 1.0, 50), 3 decimals): 50 of 50 reproduced
    Adjusted usability score = (Usability score + User feedback) / 2: 50 of 50 reproduced

    100 of 100 Table 10 cells reproduced (50 generated, 50 derived).

## Published vs generated values

First and last rows of Table 10; all 50 rows are in `compare.csv`. "Generated" is rounded to the
printed decimals.

<table>
<tr><th rowspan="2">Code</th><th rowspan="2">Usability score</th><th colspan="2">User feedback</th><th colspan="2">Adjusted usability score</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>HW1</td><td>0.7152</td><td>0.687</td><td>0.687</td><td>0.7011</td><td>0.7011</td></tr>
<tr><td>HW2</td><td>0.7953</td><td>0.975</td><td>0.975</td><td>0.88515</td><td>0.88515</td></tr>
<tr><td>HW3</td><td>0.8498</td><td>0.866</td><td>0.866</td><td>0.8579</td><td>0.8579</td></tr>
<tr><td>HW4</td><td>0.8336</td><td>0.799</td><td>0.799</td><td>0.8163</td><td>0.8163</td></tr>
<tr><td>HW5</td><td>0.858</td><td>0.578</td><td>0.578</td><td>0.718</td><td>0.718</td></tr>
<tr><td>…</td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>HW46</td><td>0.8764</td><td>0.831</td><td>0.831</td><td>0.8537</td><td>0.8537</td></tr>
<tr><td>HW47</td><td>0.5914</td><td>0.656</td><td>0.656</td><td>0.6237</td><td>0.6237</td></tr>
<tr><td>HW48</td><td>0.6865</td><td>0.76</td><td>0.760</td><td>0.72325</td><td>0.72325</td></tr>
<tr><td>HW49</td><td>0.6232</td><td>0.773</td><td>0.773</td><td>0.6981</td><td>0.6981</td></tr>
<tr><td>HW50</td><td>0.8626</td><td>0.592</td><td>0.592</td><td>0.7273</td><td>0.7273</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **The other Table 10 columns are the tool's output.** A1–A5 are the exact means of their
   Table 5 sub-parameters (50 of 50 for each), the Usability score is the exact mean of A1–A5
   (50 of 50), and A1–A5 and the Usability score are identical to Table 6 (50 of 50 rows). Only
   "User feedback" is new in Table 10, and only it is reproduced by the generator. The `rngdetect`
   screen of every column of Tables 5, 6 and 10 found no other match (`screen/`).
2. **The text's claims about the feedback, checked against the values.**
   - "Accessibility (A3) and Responsiveness (A4) correlated more strongly with user feedback than
     Security (A5)". Pearson r with User feedback: A3 0.367, A4 0.180, A5 0.200, A1 0.149,
     A2 0.082. A4's correlation is lower than A5's (Spearman: A4 0.144, A5 0.225).
   - "Approximately 70% of websites exhibited agreement between system and user evaluations".
     The paper does not define agreement. The share of websites with |Usability score − User
     feedback| ≤ 0.15 is 32 of 50 (64%); ≤ 0.20 is 39 of 50 (78%).
   - The Usability score and User feedback correlate at r = 0.289.
3. **The text describes rows that Table 10 does not have.** It says Table 10 covers "100
   healthcare websites" and discusses HW53, HW57, HW95 and HW100. Table 10, like Tables 4–6, has
   50 rows, HW1–HW50.

## Earlier paper by the same authors

Kaur A., Singh J., Kaur S. "Machine learning approach for optimizing usability of healthcare
websites." *Scientific Reports* 15, 14450 (2025), published 25 April 2025,
[doi:10.1038/s41598-025-99449-z](https://doi.org/10.1038/s41598-025-99449-z), PMC12032034. Same
authors, affiliations (Guru Nanak Dev University) and first-author ORCID.

- Its Table 2, "Testing of tool on 100 healthcare websites (HW1-HW100)", lists 11 sub-parameters
  per website (`earlier_table2.csv`). Its Appendix A lists the websites (`earlier_websites.csv`).
- HW1–HW50 are the same websites, in the same order, as this paper's Table 4 (50 of 50 URLs,
  ignoring `http(s)://` and a trailing slash).
- Ten of its 11 columns equal columns of this paper's Table 5: 499 of 500 values agree. The one
  difference is HW19's "No Broken Links", 0.9 earlier and 0.94 here.
- It has no user-feedback column. The 100-website list may be where the later paper's mentions
  of "100 healthcare websites" and HW53–HW100 come from; this has not been checked further.

## Not explained

- **How the questionnaire was turned into one value per website.** The paper gives no number of
  respondents and no scoring rule, so there is nothing to compare the reproduced values with.
- **Websites HW51–HW100.** The text discusses HW53, HW57, HW95 and HW100, which are not in
  Table 10. If the same program drew feedback for 100 websites, HW51–HW100 would be draws 50–99
  of the stream; no published values exist to test this.
- **The correlation and agreement statements** (Supporting observation 2) do not follow
  directly from the Table 10 values; the paper does not say which data or definitions they use.

## Open checks

- Whether the authors' data, available "on reasonable request", contain questionnaire responses.
- Whether Figure 4 or any other figure plots the user-feedback values. Not checked.
- The entropy-weighted usability score in Table 6 and the 12–97% range given in the Abstract have
  not been recomputed; they do not involve the user-feedback column.

## Technical notes

- `np.random.uniform(low, high, n)` with NumPy's legacy `RandomState` returns
  `low + (high − low) × random_sample(n)`. Each `random_sample` value uses two 32-bit Mersenne
  Twister outputs (53-bit double). `replay.py` uses `np.random.uniform` directly.
- The same doubles come from MATLAB after `rng(42); rand(50,1)`, which seeds the same Mersenne
  Twister the same way. The paper says the tool was written in Python, so the replay is in
  Python; `rngdetect_replay_kit/replay.m` replays the stream in MATLAB/Octave.
- The screen fits a general map `a + b × u`; the roundest map that reproduces every value is
  `0.5 + 0.5 × u`, i.e. `np.random.uniform(0.5, 1.0)`, which is what `replay.py` uses.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents as
data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used that
language), so you do not need to trust any detection tool: run them and compare the output with
the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and this
write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every cell
it reports as reproduced equals the published value, and any published cell that does not
reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's output.
It does not show how they got there. There can be innocent explanations, such as a placeholder
table left in by mistake, a disclosed simulation we missed, or undisclosed anonymisation. The
sections above state what the paper says about the values and what is still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 10, column 'User feedback' | `np.random.seed(42)`, then `0.5 + 0.5 * np.random.random_sample(50)` | `rng(42)`, then `0.5 + 0.5 * rand(50, 1)` | 0–49 | 50 of 50 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `table10.csv` | Table 10, transcribed from the article XML (50 websites, 9 columns) |
| `table5.csv`, `table6.csv` | Tables 5 and 6 (sub-parameters; A1–A5 and scores), transcribed |
| `earlier_table2.csv`, `earlier_websites.csv` | Table 2 and the website list of the earlier paper (PMC12032034), with this paper's Table 4 URLs |
| `replay.py` | regenerates User feedback with NumPy and recomputes the Adjusted usability score; writes `compare.csv`; exits non-zero on any mismatch |
| `compare.csv` | per website: published, generated (exact, unrounded) and diff for both columns |
| `checks.py` | checks that need no generator: derived columns, the text's claims, the earlier paper |
| `screen/` | `rngdetect screen` output for every column of Tables 5, 6 and 10 |
| `requirements.txt` | `numpy` |
| `sources/` | the two articles' XML, for local reference; not committed (see `.gitignore`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Ethics and informed consent for data used). "This research received no specific grant from any funding agency in the public, commercial, or not-for-profit sectors."
