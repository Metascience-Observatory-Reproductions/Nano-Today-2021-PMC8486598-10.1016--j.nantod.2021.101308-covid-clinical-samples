# Reproducing data in "Self-resetting molecular probes for nucleic acids detection enabled by fuel dissipative systems" with a random number generator

**Summary**

- 159 cells of Supplementary Table S4 ("Information of the clinical samples") equal values computed from MATLAB's default random stream (Mersenne Twister, seed 5489), drawn in one sequence: 104 of the 110 `Age` cells and all 55 `RT-qPCR Ct value (orf1ab)` cells.
- Ages are `floor(18 + 71u)` (whole years 18-88) for subjects 1-110 in row order, from draws 0-109. Ct values are `(1100 + floor(1901u))/100` (11.00-30.00, truncated to two decimals) for the 55 positive subjects, from the next draws, 110-164.
- The paper presents Table S4 as the patient information for its clinical samples: "Clinical nasopharyngeal and oropharyngeal swab samples from patients infected with SARS-CoV-2 (see Table S4 for patient information) were collected in universal transport medium (UTM) and transported to the clinical laboratory of hospitals" (Experimental section). It does not say the values were generated.
- The six ages that do not reproduce (subjects 20, 24, 44, 49, 61, 76) are all lower than the generated value, by 1 to 60 years. The `Sex` column is not reproduced by the recipes tested.

## Paper

Na Li, Yuee Zhao, Yu Liu, Zhe Yin, Rui Liu, Linghao Zhang, Liang Ma, Xiaochuan Dai, Dongsheng Zhou, Xin Su. "Self-resetting molecular probes for nucleic acids detection enabled by fuel dissipative systems." *Nano Today* 41, 2021, 101308. DOI: [10.1016/j.nantod.2021.101308](https://doi.org/10.1016/j.nantod.2021.101308). Europe PMC: [PMC8486598](https://europepmc.org/article/PMC/PMC8486598).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article's supplementary material, `mmc1.pdf` ([Europe PMC copy](https://europepmc.org/articles/PMC8486598/bin/mmc1.pdf); also linked from the article page at [doi.org/10.1016/j.nantod.2021.101308](https://doi.org/10.1016/j.nantod.2021.101308)). Table S4 "Information of the clinical samples" runs from PDF page 32 to PDF page 36 (printed page numbers 30-34), rows `No` 1-110. The reproduced cells are the `Age` column (rows 1-110, except rows 20, 24, 44, 49, 61 and 76) and the `RT-qPCR Ct value (orf1ab)` column (rows 1-55; rows 56-110 print `-`). `table_s4.csv` in this repository is a transcription of the whole table (all six columns, all 110 rows), so you can check it against the PDF.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Nano-Today-2021-PMC8486598-10.1016--j.nantod.2021.101308-covid-clinical-samples.git
   cd Nano-Today-2021-PMC8486598-10.1016--j.nantod.2021.101308-covid-clinical-samples
   ```
3. **Install.** Python 3 and NumPy:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState(5489)`, whose doubles are bit-identical to MATLAB's default `rand` stream and have not changed between NumPy versions. `replay.m` needs GNU Octave or MATLAB.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Seed 5489, draws 0-164 of one uniform stream
   Age (draws 0-109, floor(18 + 71u)): 104 of 110 published ages reproduced
     not reproduced: subjects 20, 24, 44, 49, 61, 76
   Ct value (draws 110-164, 11 + 19.01u truncated to 2 decimals): 55 of 55 published Ct values reproduced
   wrote compare.csv
   159 of 159 claimed cells reproduced (6 further published ages are not, listed in the README)
   ```
   Success is the last line `159 of 159 claimed cells reproduced` and exit status 0 (the script also fails if any age other than the six listed differs). It writes `compare.csv` with the published value, the generator's exact output and their difference for every Age and Ct cell.
5. **Check it by hand, without this repository's code.** In a plain Python session:
   ```python
   import numpy as np
   u = np.random.RandomState(5489).random_sample(165)
   print('Age, subjects 1-5:', np.floor(18 + 71 * u[0:5]))
   print('Ct, subjects 1-5: ', np.floor(100 * (11 + 19.01 * u[110:115])) / 100)
   ```
   prints
   ```
   Age, subjects 1-5: [75. 82. 27. 82. 62.]
   Ct, subjects 1-5:  [19.56 12.59 15.35 28.36 13.89]
   ```
   Table S4 (PDF page 32) prints, for subjects 1-5: Age 75, 82, 27, 82, 62 and RT-qPCR Ct value (orf1ab) 19.56, 12.59, 15.35, 28.36, 13.89.
6. **The other language.** `octave --no-gui replay.m` (or `replay.m` in MATLAB) ends with `159 of 159 claimed cells reproduced in MATLAB/Octave.`

## Table S4

Table S4 of the supplementary material, "Information of the clinical samples", has the columns `No`, `Specimen`, `Sex`, `Age`, `RT-qPCR Ct value (orf1ab)` and `Diagnostic results`. Rows 1-55 are `Positive` with a Ct value; rows 56-110 are `Negative` with `-`. Every specimen is listed as "Nasopharyngeal swab".

What the paper says about the samples:

- "Eventually, we proved the feasibility of the self-resetting probe for the detection of SARS-CoV-2 in clinical samples (nasopharyngeal swabs) obtained from patients with COVID-19 (see Table S4 for patient information) and healthy control individuals." (Results, "SARS-CoV-2 detection in clinical samples")
- "A total of 110 samples, 55 COVID-19 patients and 55 healthy controls, were used as a discovery cohort." (same section)
- "Negative nasopharyngeal swabs were acquired from healthy individuals with the approval of the Ethics Committee of Beijing University of Chemical Technology. Clinical nasopharyngeal and oropharyngeal swab samples from patients infected with SARS-CoV-2 (see Table S4 for patient information) were collected in universal transport medium (UTM) and transported to the clinical laboratory of hospitals." (Experimental section, "Human clinical sample collection, RNA extraction, and SARS-CoV-2 detection")
- The abstract: "It also correctly classified all the clinical samples from 55 COVID-19 patients and 55 controls."

The paper's simulations ("A set of simulation toolkits was utilized to design the probe", abstract; oxDNA parameters in Tables S2-S3) concern the probe design and reaction kinetics, not the samples. No statement was found saying Table S4 was generated, a placeholder or anonymised. The article has no data availability statement in its full text.

## Finding

The generating code, in MATLAB (the stream is MATLAB's default):

```matlab
% A fresh MATLAB session, or rng('default'): Mersenne Twister, seed 5489
rng('default');

n_subjects = 110;   % subjects 1-55 Positive, then subjects 56-110 Negative
n_positive = 55;    % subjects 1-55

% Age, subjects 1-110 (draws 0-109): whole years 18-88
age = floor(18 + 71 * rand(n_subjects, 1));

% RT-qPCR Ct value (orf1ab), subjects 1-55 (draws 110-164): 11.00-30.00, truncated to 2 decimals
ct = (1100 + floor(1901 * rand(n_positive, 1))) / 100;

% write the two columns in the table's row order
fid = fopen('table_s4_generated.csv', 'w');
fprintf(fid, 'No,Age,RT-qPCR Ct value (orf1ab)\n');
for k = 1:n_subjects
  if k <= n_positive
    fprintf(fid, '%d,%d,%.2f\n', k, age(k), ct(k));
  else
    fprintf(fid, '%d,%d,-\n', k, age(k));
  end
end
fclose(fid);
```

- **Age:** `floor(18 + 71u)`, whole numbers from 18 to 88, one draw per subject in row order (positives first, then negatives). The published ages span 18-86. 104 of 110 equal the generated value.
- **Ct value:** `(1100 + floor(1901u))/100`, that is `11 + 19.01u` truncated (not rounded) to two decimals, giving 11.00-30.00. The published values span 11.08-29.93. All 55 equal the generated value. Values ending in 0 are printed with one decimal (`12.6`, `26.2`).
- **Stream positions:** ages use draws 0-109 and Ct values draws 110-164, with no gap: one program drew all ages first and then the positive subjects' Ct values.
- No derived columns: the table has none.
- The paper does not say the values were simulated (see "Table S4").

See "How to reproduce" for running and checking it.

## Published vs generated values

From `compare.csv` (generated values shown as printed: floored age, truncated Ct). All 110 rows are in `compare.csv`.

<table>
<tr><th rowspan="2">No</th><th rowspan="2">Diagnostic results</th><th colspan="2">Age</th><th colspan="2">RT-qPCR Ct value (orf1ab)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>Positive</td><td>75</td><td>75</td><td>19.56</td><td>19.56</td></tr>
<tr><td>2</td><td>Positive</td><td>82</td><td>82</td><td>12.59</td><td>12.59</td></tr>
<tr><td>3</td><td>Positive</td><td>27</td><td>27</td><td>15.35</td><td>15.35</td></tr>
<tr><td>4</td><td>Positive</td><td>82</td><td>82</td><td>28.36</td><td>28.36</td></tr>
<tr><td>5</td><td>Positive</td><td>62</td><td>62</td><td>13.89</td><td>13.89</td></tr>
<tr><td colspan="6">(rows 6-19 in compare.csv)</td></tr>
<tr><td>20</td><td>Positive</td><td>28</td><td>86 (differs)</td><td>26.2</td><td>26.20</td></tr>
<tr><td colspan="6">(rows 21-23 in compare.csv)</td></tr>
<tr><td>24</td><td>Positive</td><td>24</td><td>84 (differs)</td><td>16.01</td><td>16.01</td></tr>
<tr><td colspan="6">(rows 25-52 in compare.csv)</td></tr>
<tr><td>53</td><td>Positive</td><td>64</td><td>64</td><td>15.59</td><td>15.59</td></tr>
<tr><td>54</td><td>Positive</td><td>29</td><td>29</td><td>18.67</td><td>18.67</td></tr>
<tr><td>55</td><td>Positive</td><td>26</td><td>26</td><td>12.83</td><td>12.83</td></tr>
<tr><td>56</td><td>Negative</td><td>53</td><td>53</td><td>-</td><td>-</td></tr>
<tr><td>57</td><td>Negative</td><td>86</td><td>86</td><td>-</td><td>-</td></tr>
<tr><td colspan="6">(rows 58-60 in compare.csv)</td></tr>
<tr><td>61</td><td>Negative</td><td>55</td><td>71 (differs)</td><td>-</td><td>-</td></tr>
<tr><td colspan="6">(rows 62-75 in compare.csv)</td></tr>
<tr><td>76</td><td>Negative</td><td>31</td><td>42 (differs)</td><td>-</td><td>-</td></tr>
<tr><td colspan="6">(rows 77-108 in compare.csv)</td></tr>
<tr><td>109</td><td>Negative</td><td>66</td><td>66</td><td>-</td><td>-</td></tr>
<tr><td>110</td><td>Negative</td><td>71</td><td>71</td><td>-</td><td>-</td></tr>
</table>

## Supporting observations

From `python checks.py`:

1. **Layout.** 110 rows, numbered 1-110; rows 1-55 `Positive`, rows 56-110 `Negative`, and every negative row prints Ct as `-`. This matches the paper's "55 COVID-19 patients and 55 healthy controls".
2. **Ranges.** Published ages are 18-86 and Ct values 11.08-29.93, inside the recipe ranges 18-88 and 11.00-30.00.
3. **Age is floored.** `floor(18 + 71u)` equals 104 of 110 ages; `round(18 + 71u)` equals 47 and `floor(18 + 70u)` 55.
4. **Ct is truncated, with range 19.01.** `floor(100(11 + 19.01u))/100` equals 55 of 55 Ct values; `round(11 + 19.01u, 2)` equals 30, `round(11 + 19u, 2)` 37 and `floor(100(11 + 19u))/100` 29. Every published Ct value lies between 0 and 0.0099 below `11 + 19.01u`, as truncation implies.
5. **The six ages that differ** are all lower than the generated age: subject 20 (28 vs 86), 24 (24 vs 84), 44 (40 vs 74), 49 (67 vs 68), 61 (55 vs 71) and 76 (31 vs 42). Four are positive subjects, two negative. The Ct values of subjects 20, 24, 44 and 49 do reproduce.
6. **Sex is not reproduced.** The column has 55 F and 55 M (27 F among the positives, 28 among the negatives). Of 3,000 tested recipes (`u < 0.5`, and MATLAB-style `randperm` of 55 F + 55 M and its inverse, each starting at draws 0-999, with either labelling), the best agrees with 72 of 110 cells; the best of 5,000 coin-flip columns agrees with 76, so 72 is at chance level.

The paper reports no summary of the ages or Ct values (no mean, range or test), so there is no statistic to recompute. No figure caption in the article or the supplementary material mentions ages or Ct values: Fig. 6 and Fig. S30 plot the probes' fluorescence for the same 110 samples, so there is no figure comparison.

## Not explained

- **Six ages** (subjects 20, 24, 44, 49, 61, 76) differ from the stream's value at the same position, each by being lower (by 58, 60, 34, 1, 16 and 11 years). Possible explanations include later edits to individual cells; nothing in the repository shows which.
- **The `Sex` column** is not reproduced by any recipe tested (observation 6). It may come from another source or another generator call that was not found.
- **`Specimen`** is the same text in every row, and **`Diagnostic results`** follows the row order (55 Positive, then 55 Negative); neither was tested.
- The text describes "nasopharyngeal and oropharyngeal swab samples" from patients, while Table S4 lists every specimen as a nasopharyngeal swab. Not investigated further.

## Open checks

- Whether MATLAB's own `randi([18 88])` and `randi([1100 3000])` consume one draw per value, so that a `randi` program gives the same table in MATLAB, was not checked (GNU Octave's `randi` returns the same integers from a given draw, but takes more draws than it returns; see Technical notes).
- No preprint, thesis or other earlier version of this work was looked for.
- Table S5 (coefficients of variation of the clinical sample detection) and the Fig. 6 heat map were not compared with Table S4.

## Technical notes

- MATLAB's default stream and NumPy's `RandomState(5489).random_sample()` both produce 53-bit doubles from MT19937 seeded with 5489 in the same way, so `replay.py` uses NumPy and `replay.m` uses MATLAB/Octave. GNU Octave loads the same generator state from `mt19937_seed5489_state.txt` (the 624 state words of `RandomState(5489)`, then `1`).
- `replay.m` also checks, in Octave, that `randi([18 88], 110, 1)` and `randi([1100 3000], 55, 1)/100` return the same values as the `floor` forms when started at draws 0 and 110. Octave's `randi` draws more uniforms than it returns (it oversamples for rejection), so in Octave the `randi` calls have to be restarted at those positions.
- **The kit's counts.** The `rngdetect` screen read each PDF page as a separate column and matched nine shorter blocks (Generator details below), so its kit lists 164 claimed values (blocks F1B1 and F1B3, and F2B1 and F2B2, cover the same draws) and fits each block separately. Its block F3B1 (ages, draws 44-59) uses fitted constants `17.21 + 71.04u` and counts 11 of 16; with `floor(18 + 71u)` those 16 ages reproduce except subject 49. The single-program replay in `replay.py` covers all 110 ages and 55 Ct values; its counts are the ones stated in this README.
- `compare.csv` lists, for each subject, the draw used for the age (`age_draw`) and the Ct value (`ct_draw`), the generator's exact output (`18 + 71u`, `11 + 19.01u`) before flooring, and published minus generated.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-file screen, 2026-12-22).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Related reproductions

- [Advanced-Science-2025-PMC11948007-10.1002--advs.202412680-sars-cov-2-swab-samples](https://github.com/Metascience-Observatory-Reproductions/Advanced-Science-2025-PMC11948007-10.1002--advs.202412680-sars-cov-2-swab-samples): Huixiao Yang, Linghao Zhang, Xinmiao Kang, Yunpei Si, Ping Song, Xin Su. "Reaction Pathway Differentiation Enabled Fingerprinting Signal for Single Nucleotide Variant Detection." *Advanced Science* 12(12), 2025, 2412680. Shared authors: Linghao Zhang and Xin Su (College of Life Science and Technology, Beijing University of Chemical Technology, is an affiliation in both papers). Its Supporting Information tables of SARS-CoV-2 swab samples have Age and RT-qPCR Ct columns reproduced by the same MATLAB default stream (seed 5489) with the same construction: ages `floor(19 + 60u)` and Ct values truncated to two decimals, `(1500 + floor(1701u))/100`; its sex column is also not reproduced.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | mmc1.pdf [page 32], column 'p32 col@x364 y | `np.random.seed(5489)`, then `11 + 19.01 * np.random.random_sample(128)` | `rng('default')`, then `11 + 19.01 * rand(128, 1)` | 110–127 | 18 of 18 |
| F1B2 | mmc1.pdf [page 32], column 'p32 col@x300 y | `np.random.seed(5489)`, then `18 + 71 * np.random.random_sample(17)` | `rng('default')`, then `18 + 71 * rand(17, 1)` | 0–16 | 17 of 17 |
| F1B3 | mmc1.pdf [page 32], column 'p32 col@x364 y | `np.random.seed(5489)`, then `11 + 19.01 * np.random.random_sample(126)` | `rng('default')`, then `11 + 19.01 * rand(126, 1)` | 110–125 | 16 of 16 |
| F2B1 | mmc1.pdf [page 33], column 'p33 col@x364 y | `np.random.seed(5489)`, then `11 + 19.01 * np.random.random_sample(151)` | `rng('default')`, then `11 + 19.01 * rand(151, 1)` | 128–150 | 23 of 23 |
| F2B2 | mmc1.pdf [page 33], column 'p33 col@x364 y | `np.random.seed(5489)`, then `11 + 19.01 * np.random.random_sample(151)` | `rng('default')`, then `11 + 19.01 * rand(151, 1)` | 131–150 | 20 of 20 |
| F2B3 | mmc1.pdf [page 33], column 'p33 col@x300 y | `np.random.seed(5489)`, then `18 + 71 * np.random.random_sample(41)` | `rng('default')`, then `18 + 71 * rand(41, 1)` | 24–40 | 17 of 17 |
| F3B1 | mmc1.pdf [page 34], column 'p34 col@x300 y | `np.random.seed(5489)`, then `17.2121896861659 + 71.04127746647904 * np.random.random_sample(60)` | `rng('default')`, then `17.2121896861659 + 71.04127746647904 * rand(60, 1)` | 44–59 | 11 of 16 |
| F3B2 | mmc1.pdf [page 34], column 'p34 col@x364 y | `np.random.seed(5489)`, then `10.99 + 19.01 * np.random.random_sample(165)` | `rng('default')`, then `10.99 + 19.01 * rand(165, 1)` | 151–164 | 14 of 14 |
| F4B1 | mmc1.pdf [page 36], column 'p36 col@x300 y | `np.random.seed(5489)`, then `18 + 71 * np.random.random_sample(110)` | `rng('default')`, then `18 + 71 * rand(110, 1)` | 87–109 | 23 of 23 |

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
| `table_s4.csv` | Table S4 of the supplementary material, transcribed (all 110 rows, all columns) |
| `replay.py` | regenerates Age and Ct with NumPy, compares every cell, writes `compare.csv` |
| `replay.m` | the same in MATLAB / GNU Octave |
| `mt19937_seed5489_state.txt` | MATLAB's default generator state, for Octave |
| `checks.py` | rounding, range and Sex-column checks |
| `compare.csv` | published, generated and difference for every Age and Ct cell |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgements). "This work was supported by State Key Research Development Program of China (2019YFC1200500, 2019YFC1200502), National Natural Science Foundation of China (31971361), the Natural Science Foundation of Beijing Municipality (5212013), the Fundamental Research Funds for the Central Universities and Research projects on biomedical transformation of China-Japan Friendship Hospital (XK-2020–08), and National Mega-project for Innovative Drugs (2019ZX09721001–007-002)."
