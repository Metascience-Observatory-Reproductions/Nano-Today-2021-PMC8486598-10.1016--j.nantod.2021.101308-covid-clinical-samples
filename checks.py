"""Consistency checks on Table S4 that do not depend on replay.py's pass/fail logic."""
import csv

import numpy as np

rows = list(csv.DictReader(open("table_s4.csv", newline="")))
CT = "RT-qPCR Ct value (orf1ab)"
no = np.array([int(r["No"]) for r in rows])
age = np.array([int(r["Age"]) for r in rows])
sex = np.array([r["Sex"] for r in rows])
res = np.array([r["Diagnostic results"] for r in rows])
ct_txt = [r[CT] for r in rows]
pos = res == "Positive"
ct = np.array([float(t) for t, p in zip(ct_txt, pos) if p])

u = np.random.RandomState(5489).random_sample(2000)
u_age, u_ct = u[:110], u[110:165]

print("1. Table layout")
print(f"   {len(rows)} rows numbered {no.min()}-{no.max()}; {pos.sum()} Positive (rows 1-55), "
      f"{(~pos).sum()} Negative (rows 56-110); every Negative row prints Ct as '-': "
      f"{all(t == '-' for t, p in zip(ct_txt, pos) if not p)}")
print(f"   all specimens 'Nasopharyngeal swab': {all(r['Specimen'] == 'Nasopharyngeal swab' for r in rows)}")

print("2. Ranges")
print(f"   Age: {age.min()}-{age.max()} (recipe range 18-88); "
      f"Ct: {ct.min():.2f}-{ct.max():.2f} (recipe range 11.00-30.00)")

print("3. Age: floor, not round")
print(f"   floor(18 + 71u) equals {(np.floor(18 + 71 * u_age) == age).sum()} of 110 ages; "
      f"round(18 + 71u) equals {(np.round(18 + 71 * u_age) == age).sum()}; "
      f"floor(18 + 70u) equals {(np.floor(18 + 70 * u_age) == age).sum()}")

print("4. Ct: truncated to two decimals, range 11 + 19.01u")
for label, g in [("floor(100(11 + 19.01u))/100", np.floor(100 * (11 + 19.01 * u_ct)) / 100),
                 ("round(11 + 19.01u, 2)", np.round(11 + 19.01 * u_ct, 2)),
                 ("round(11 + 19u, 2)", np.round(11 + 19 * u_ct, 2)),
                 ("floor(100(11 + 19u))/100", np.floor(100 * (11 + 19 * u_ct)) / 100)]:
    print(f"   {label:30s} equals {(np.abs(g - ct) < 1e-9).sum()} of 55 Ct values")
d = ct - (11 + 19.01 * u_ct)
print(f"   published - (11 + 19.01u) lies in [{d.min():.4f}, {d.max():.4f}] "
      f"(truncation gives values in (-0.01, 0])")

print("5. The six ages the stream does not reproduce")
bad = np.where(np.floor(18 + 71 * u_age) != age)[0]
for i in bad:
    print(f"   subject {no[i]:3d} ({res[i]}): published {age[i]}, "
          f"floor(18 + 71u) = {int(np.floor(18 + 71 * u_age[i]))} (draw {i}, u = {u_age[i]:.4f})")
print(f"   published minus generated: {[int(age[i] - np.floor(18 + 71 * u_age[i])) for i in bad]}")

print("6. Sex column (not reproduced)")
print(f"   F: {(sex == 'F').sum()}, M: {(sex == 'M').sum()}; "
      f"F among Positive: {(sex[pos] == 'F').sum()}, among Negative: {(sex[~pos] == 'F').sum()}")
best = (0, None, None)
n_tests = 0
for skip in range(0, 1000):
    w = u[skip:skip + 110]
    perm = np.argsort(w, kind="stable")  # MATLAB-style randperm from sort(rand)
    cands = {
        "u < 0.5 -> F": np.where(w < 0.5, "F", "M"),
        "randperm of 55 F + 55 M": np.array(["F"] * 55 + ["M"] * 55)[perm],
        "inverse randperm of 55 F + 55 M": np.array(["F"] * 55 + ["M"] * 55)[np.argsort(perm)],
    }
    for name, c in cands.items():
        s = (c == sex).sum()
        s = max(s, 110 - s)  # either label assignment
        n_tests += 1
        if s > best[0]:
            best = (s, skip, name)
print(f"   best of {n_tests} tested recipes (3 recipes x start draws 0-999, either F/M labelling): "
      f"{best[0]} of 110 agree ({best[2]}, start draw {best[1]})")
rng = np.random.RandomState(12345)
null = [max(s, 110 - s) for s in ((rng.random_sample((5000, 110)) < 0.5) == (sex == "F")).sum(1)]
print(f"   for comparison, the best of 5000 coin-flip columns agrees on {max(null)} of 110")
