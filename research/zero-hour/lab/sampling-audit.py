from logbook import *
import pandas as pd
from collections import defaultdict

matches = defaultdict(list)
bookhash = {}
spec = []
for n, rows in books():
    sha = hashlib.sha256(z.read(n)).hexdigest()
    if "Spectra/" in n:
        spec.append(sha)
        continue
    m, r = n.split("/")[3:5]
    r = int(r[-1])
    bookhash[m, r] = sha
    for i, row in enumerate(rows[14:], start=15):
        if type(row[0]) == int and 1 <= row[0] <= 100:
            matches[m, r, row[0]].append((i, *row[2:8]))
print("paired spectral books", [k for k, v in bookhash.items() if v in spec])
cols = [
    "molecule",
    "trial",
    "T",
    "P",
    "index",
    "id",
    "counts",
    "W",
    "log_rows",
    "log_P",
    "T1",
    "T2",
    "rate",
    "comment",
    "evidence",
]
ids = Counter((key(n)[0], key(n)[1], int(n.split("/")[-1][:3])) for n in names)
data = []
for i, n in enumerate(names):
    m, r, t, p = key(n)
    j = int(n.split("/")[-1][:3])
    rows = matches[m, r, j]
    row, P, u, v, rate, exp, comment = rows[0]
    issues = []
    if len(rows) != 1:
        issues.append("repeat in sheet")
    if ids[m, r, j] != 1:
        issues.append("repeat ID in files")
    if abs(p - P) > 25:
        issues.append("pressure")
    if abs(t - u) > 2 or abs(t - v) > 2:
        issues.append("temperature")
    if m == "Toluene" and r == 1 and j == 44:
        issues.append("after repeated file ID 43")
    y = read(n)
    q = quant(y[None, :])[0]
    data.append(
        (
            m,
            r,
            t,
            p,
            i,
            j,
            y.sum(),
            int(q[-1] - q[0]) * 125 / 1024,
            "|".join(str(x[0]) for x in rows),
            P,
            u,
            v,
            rate,
            comment,
            " / ".join(issues),
        )
    )
d = pd.DataFrame(data, columns=cols)
d.to_csv("log-audit.csv", index=False)
print("log IDs with no file", set(matches) - set(ids))
print(
    d[d.evidence != ""][["molecule", "trial", "T", "P", "id", "evidence"]].to_string(
        index=False
    )
)


def report(d, name):
    c = d.groupby(["molecule", "trial", "T", "P"]).W.mean().unstack()
    for m in ["Toluene", "Anisole"]:
        u = c.loc[m]
        stop = u[[100, 2000]].dropna()
        y = stop[2000] - stop[100]
        a = u.dropna()
        print(
            name,
            m,
            "paired n",
            len(y),
            "neg",
            sum(y < 0),
            "median",
            y.median(),
            "complete n",
            len(a),
            "decreasing all 8",
            np.sum((np.diff(a) < 0).all(axis=1)),
        )
        for mode in ("same", "diff"):
            sc = []
            for (r, t), row in stop.iterrows():
                tr = stop.loc[
                    (stop.index.get_level_values(0) != r)
                    & ((stop.index.get_level_values(1) == t) == (mode == "same"))
                ]
                if not len(tr):
                    continue
                f = tr.median().values
                for i, x in enumerate(row.values):
                    sc.append(0.5 + 0.5 * np.sign(abs(x - f[1 - i]) - abs(x - f[i])))
            print(mode, sum(sc), len(sc))


report(d, "all")
report(d[d.evidence == ""], "no-flags")
keys = ["molecule", "trial", "T", "P"]
for mode in ["first", "last"]:
    report(d.drop_duplicates(keys, keep=mode), mode)
report(d[~d.duplicated(keys, keep=False)], "remove-all-repeats")
for m, x in d.groupby("molecule"):
    z1 = x.groupby(keys).W.agg(["size", "max", "min"])
    z1 = z1[z1["size"] > 1]
    if len(z1):
        print(m, len(z1), "duplicate ranges", list(z1["max"] - z1["min"]))
# conservative subgroup, fixed comment and unique file IDs across all pressures, and logged counter rate cap for complete endpoints
by = ["molecule", "trial", "T"]
tmp = d[d.evidence == ""]
safe = tmp.groupby(by).filter(lambda a: a.comment.nunique() == 1 and a.P.nunique() == 8)
report(safe, "fixed-log-comment")
print("rate-range", tmp.rate.min(), tmp.rate.max())
for threshold in [100000, 50000]:
    report(tmp[tmp.rate <= threshold], "rate<=" + str(threshold))
