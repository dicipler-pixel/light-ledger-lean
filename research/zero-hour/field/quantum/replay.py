"""Contrast two quadratures with vacuum and a power-linearity check.
Common physical sideband windows, native resolutions. No event assumption.
"""

import math, json, hashlib, csv, zipfile, pathlib, sys
from statistics import mean, median

root = pathlib.Path(__file__).parent


def db(q):
    return 10 * math.log10(q) if q > 0 else None


metadata = json.loads((root / "metadata.json").read_text())
traces = {}
for e in metadata["files"]:
    p = root / e["key"]
    assert "md5:" + hashlib.md5(p.read_bytes()).hexdigest() == e["checksum"]
    d = {}
    with zipfile.ZipFile(p) as z:
        for k in z.namelist():
            lines = z.read(k).decode("latin1").splitlines()
            header = {a.split(";")[0]: a.split(";")[1] for a in lines[:29]}
            assert (
                header["x-Unit"] == "Hz"
                and header["y-Unit"] == "dBm"
                and float(header["RBW"]) == 300000
            )
            t = [
                (float(l.split(";")[0]) / 1e6, float(l.split(";")[1]))
                for l in lines[29:]
            ]
            assert len(t) == int(header["Values"]) == 32000 and all(
                b[0] > a[0] for a, b in zip(t, t[1:])
            )
            d[pathlib.Path(k).stem] = t
    traces[p.stem.split("-")[-1]] = d
print(sys.version)


def sample(d, l, h):
    x = [q for f, q in d if l <= f < h]
    return (len(x), mean(10 ** (v / 10) for v in x), median(x))


with open(root / "windows.csv", "w", newline="") as f:
    c = csv.writer(f)
    c.writerow(
        "system center_MHz halfwidth_MHz n_sq n_asq n_vac n_dark sq_dB asq_dB dark_dB sq_dark_corrected asq_dark_corrected sq_med_diff asq_med_diff LOstep_dB".split()
    )
    for i in [1, 2]:
        s = traces[f"SQZ{i}"]
        lin = traces[f"BHD{i}"]
        vac = next(n for n in s if n.startswith("VAC"))
        for r in [5, 10, 20]:
            for center in [30, 830, 1000, 1100, 1500]:

                def win(z):
                    return sample(z, center - r, center + r)

                n, v, m = zip(*[win(s[k]) for k in ("SQ", "ASQ", vac, "DN")])
                x, y, u, e = v
                powers = [
                    win(lin[k])[1] for k in sorted(lin, key=lambda k: float(k[:-2]))
                ]
                lo, mid, hi = powers
                # Same additive dark power cancels from differences. For linear power: 2, for quadratic: 4.
                row = [
                    i,
                    center,
                    r,
                    *n,
                    db(x / u),
                    db(y / u),
                    db(e / u),
                    db((x - e) / (u - e)) if u > e else None,
                    db((y - e) / (u - e)) if u > e else None,
                    m[0] - m[2],
                    m[1] - m[2],
                    db((hi - mid) / (mid - lo)) if mid > lo else None,
                ]
                c.writerow(row)
                if r == 10:
                    print(*[round(o, 4) if o != None else "?" for o in row])
# Extra exploratory checks after encountering sharp outliers in linear-power means.
with open(root / "detail.csv", "w", newline="") as f:
    c = csv.writer(f)
    c.writerow(
        "system center_MHz radius_MHz n sq_minus_vac_median_dB n_below_vac sq_mW_peak_share vac_mW_peak_share dark_mW_peak_share dark_peak_MHz".split()
    )
    for i in (1, 2):
        s = traces[f"SQZ{i}"]
        vac = next(n for n in s if n.startswith("VAC"))
        for r in (5, 10, 20):
            for center in (30, 830, 1000, 1100, 1500):

                def win(name):
                    return [(f, v) for f, v in s[name] if center - r <= f < center + r]

                x, u, e = [win(name) for name in ("SQ", vac, "DN")]
                assert [f for f, _ in x] == [f for f, _ in u] == [f for f, _ in e]
                dif = [a[1] - b[1] for a, b in zip(x, u)]

                def peak(a):
                    v = [10 ** (q / 10) for _, q in a]
                    return max(v) / sum(v)

                row = [
                    i,
                    center,
                    r,
                    len(dif),
                    median(dif),
                    sum(q < 0 for q in dif),
                    peak(x),
                    peak(u),
                    peak(e),
                    max(e, key=lambda a: a[1])[0],
                ]
                c.writerow(row)
                if r == 10:
                    print(*[round(o, 4) for o in row])
