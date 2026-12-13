import csv, json, pathlib, collections
from pathlib import Path

S = collections.defaultdict(lambda: collections.defaultdict(list))
for r in csv.DictReader(open("log-audit.csv")):
    S[r["molecule"], int(r["trial"]), int(r["T"])][int(r["P"])].append(float(r["W"]))
K = sorted(S, key=lambda k: (k != ("Toluene", 2, -8), k[0] != "Toluene", k[1], -k[2]))
obs = {int(i): list(map(float, v)) for i, *v in csv.reader(open("CIE.csv"))}
col = [
    [
        int(r["nm"]),
        float(r["A_early"]),
        float(r["B_early"]),
        [obs[int(r["nm"]) + i] for i in [-1, 0, 1]],
    ]
    for r in csv.DictReader(open("color-books.csv"))
]
data = dict(
    col=col,
    names=[f"{m} · {r} · {t} °C" for m, r, t in K],
    sweeps=[sorted(S[k].items()) for k in K],
)
h = collections.defaultdict(list)
for r in csv.DictReader(open("raw-horizons.csv")):
    h[r["molecule"] + r["start"]].append(
        [float(r["median_ns"]), int(r["shorter"]), int(r["longer"]), int(r["ties"])]
    )
data["horizons"] = h
out = Path("lab.template").read_text()
out = out.replace("<div id=thin></div>", Path("window.part").read_text()).replace(
    "</script>", Path("window.js").read_text() + "</script>"
)
mat = [
    list(map(float, r.split()))
    for r in open("search/7938744_fig1c.dat")
    if r.strip() and not r.startswith("#")
]
data["wl"] = [r[0] for r in mat]
data["framePairs"] = [
    [i, j, [int(r[i + 1]) for r in mat], [int(r[j + 1]) for r in mat]]
    for i, j in [(33, 133), (37, 104), (75, 95)]
]
out = (
    out.replace(
        "<section id=limits>", Path("frame.part").read_text() + "<section id=limits>"
    )
    .replace("05 &nbsp; / &nbsp; Boundaries", "06 &nbsp; / &nbsp; Boundaries")
    .replace(
        '<a href="#limits">', '<a href="#frames">Matched frames</a><a href="#limits">'
    )
    .replace("</script>", Path("frame.js").read_text() + "</script>")
)
data["cuts"] = [
    [
        float(r["last_short_nm"]),
        float(r["first_long_nm"]),
        int(r["matches_among_146"]),
        int(r["additional_matches_with_original_cut"]),
    ]
    for r in csv.DictReader(open("thresholds.csv"))
]
assert out.count("__DATA__") == 1 and len(data["cuts"]) == 77
out = out.replace("__DATA__", json.dumps(data, ensure_ascii=False))
Path("Zero-Hour.html").write_text(out)
