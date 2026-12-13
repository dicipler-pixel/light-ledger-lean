# Exact integer independent check of all 60 extracted time-window pairs
import zipfile, csv
from fractions import Fraction
from io import StringIO

with zipfile.ZipFile("Figure3.zip") as z:
    rows = list(csv.DictReader(open("timing.csv")))

    def c(f, t):
        a = csv.reader(StringIO(z.read(f).decode()), delimiter="\t")
        assert next(a) == ["Time (ps)", "Counts per bin"]
        return sum(
            int(cnt) for u, cnt in a if 1000 * int(t) <= int(u) < 1000 * (int(t) + 1000)
        )

    for r in rows:
        for key in ("pre", "post"):
            assert c(r["file"], r[key + "_start_ns"]) == int(r[key + "_count"])
    for day in ("15", "16"):
        low, high = [
            [
                r
                for r in rows
                if day + "_05_" in r["file"]
                and int(float(r["Omega_over_Gamma"]) >= 5) == i
            ]
            for i in [0, 1]
        ]

        def frac(r):
            return Fraction(int(r["post_count"]), int(r["pre_count"]))

        print(
            day,
            "lower drive has larger post/pre",
            sum(frac(a) > frac(b) for a, b in zip(low, high)),
            len(low),
            "absolute counts reverse",
            sum(int(a["post_count"]) > int(b["post_count"]) for a, b in zip(low, high)),
        )
    print("verified pairs", len(rows))
