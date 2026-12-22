"""Replay Table S4 ("Information of the clinical samples") from one seeded uniform stream.

MATLAB's default stream (Mersenne Twister, seed 5489) gives the same doubles as
NumPy's legacy RandomState(5489).random_sample(), so this script uses NumPy only.

Recipe (one program, seeded once, draws taken in order):
  draws   0-109: Age of subjects 1-110          = floor(18 + 71 u)       (whole years 18-88)
  draws 110-164: Ct value of subjects 1-55      = floor(100 (11 + 19.01 u)) / 100
                 (positive patients only)          (truncated to 2 decimals, 11.00-30.00)

Writes compare.csv and exits non-zero if any claimed cell differs from the table.
"""
import csv
import sys

import numpy as np

SEED = 5489
N_SUBJECTS = 110
N_POSITIVE = 55
CT_COL = "RT-qPCR Ct value (orf1ab)"

# Published ages that the stream does not reproduce (see README, "Not explained").
# The script checks that these are exactly the rows that differ.
AGE_NOT_REPRODUCED = {20, 24, 44, 49, 61, 76}

rows = list(csv.DictReader(open("table_s4.csv", newline="")))
assert len(rows) == N_SUBJECTS

u = np.random.RandomState(SEED).random_sample(N_SUBJECTS + N_POSITIVE)
u_age = u[0:N_SUBJECTS]                          # draws 0-109
u_ct = u[N_SUBJECTS:N_SUBJECTS + N_POSITIVE]     # draws 110-164

age_raw = 18 + 71 * u_age
age_gen = np.floor(age_raw)
ct_raw = 11 + 19.01 * u_ct
ct_gen = np.floor(100 * ct_raw) / 100


def diff(pub, raw):
    d = pub - raw
    return "0" if d == 0 else f"{d:.2e}"


out = []
age_ok, age_bad, ct_ok, ct_bad = 0, [], 0, []
for i, r in enumerate(rows):
    no = int(r["No"])
    assert no == i + 1
    age_pub = int(r["Age"])
    rec = {
        "No": no,
        "Diagnostic results": r["Diagnostic results"],
        "age_draw": i,
        "ct_draw": "",
        "Age_published": age_pub,
        "Age_generated": repr(float(age_raw[i])),
        "Age_diff": diff(age_pub, float(age_raw[i])),
        "Ct_published": r[CT_COL],
        "Ct_generated": "",
        "Ct_diff": "",
    }
    if age_pub == age_gen[i]:
        age_ok += 1
    else:
        age_bad.append(no)
    if i < N_POSITIVE:
        ct_pub = float(r[CT_COL])
        rec["ct_draw"] = N_SUBJECTS + i
        rec["Ct_generated"] = repr(float(ct_raw[i]))
        rec["Ct_diff"] = diff(ct_pub, float(ct_raw[i]))
        if abs(ct_pub - ct_gen[i]) < 1e-9:
            ct_ok += 1
        else:
            ct_bad.append(no)
    else:
        assert r[CT_COL] == "-" and r["Diagnostic results"] == "Negative"
    out.append(rec)

with open("compare.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]))
    w.writeheader()
    w.writerows(out)

n_claimed = (N_SUBJECTS - len(AGE_NOT_REPRODUCED)) + N_POSITIVE
n_ok = age_ok + ct_ok
print(f"Seed {SEED}, draws 0-{N_SUBJECTS + N_POSITIVE - 1} of one uniform stream")
print(f"Age (draws 0-109, floor(18 + 71u)): {age_ok} of {N_SUBJECTS} published ages reproduced")
print(f"  not reproduced: subjects {', '.join(map(str, age_bad))}")
print(f"Ct value (draws 110-164, 11 + 19.01u truncated to 2 decimals): "
      f"{ct_ok} of {N_POSITIVE} published Ct values reproduced")
print("wrote compare.csv")
print(f"{n_ok} of {n_claimed} claimed cells reproduced "
      f"({len(AGE_NOT_REPRODUCED)} further published ages are not, listed in the README)")

if set(age_bad) != AGE_NOT_REPRODUCED or ct_bad or n_ok != n_claimed:
    print("MISMATCH", age_bad, ct_bad)
    sys.exit(1)
