import hashlib, zipfile, json, struct, csv, xml.etree.ElementTree as ET, numpy as np
from pathlib import Path

data = Path("experimental.zip")
assert "md5:" + hashlib.md5(data.read_bytes()).hexdigest() == next(
    f["checksum"]
    for f in json.load(open("metadata.json"))["files"]
    if f["key"] == "experimental data.zip"
)
z = zipfile.ZipFile(data)


def parse(f):
    b = z.read(f)
    ofs = struct.unpack_from("<Q", b, 678)[0]
    e = ET.fromstring(b[ofs:])

    def find(t):
        return next(j for j in e.iter() if j.tag.split("}")[-1] == t)

    a = find("DataBlock")
    cc = a.attrib
    n = int(cc["count"])
    fmt = {"MonochromeUnsigned16": "<u2", "MonochromeFloating32": "<f4"}[
        cc["pixelFormat"]
    ]
    wl = np.array(find("Wavelength").text.split(","), float)
    assert (
        len(wl) == int(a[0].attrib["width"]) == 1340 and int(a[0].attrib["height"]) == 1
    )
    assert ofs - 4100 == int(cc["stride"]) * n == int(cc["size"]) * n
    pix = np.frombuffer(b[4100:ofs], fmt).reshape(n, len(wl)).astype(float)
    assert np.all(np.isfinite(pix)) and (
        np.all(np.diff(wl) < 0) or np.all(np.diff(wl) > 0)
    )
    en = (6.62607015e-34 * 299792458 / 1.602176634e-19 * 1e12) / wl
    return pix, en, float(find("ExposureTime").text)


def scores(y, en):
    out = []
    for k in [1, 3, 9]:
        a = np.convolve(y, np.ones(k), mode="valid")
        i = np.argmax(a) + k // 2
        out.extend([i, float(en[i]), int((a == a.max()).sum())])
    return out


def main():
    with open("peaks.csv", "w") as g:
        w = csv.writer(g)
        w.writerow(
            ["file", "frame", "exp_header", "V", "pA", "zoff_nm", "ref", "min", "max"]
            + [f"{t}_k{k}" for k in [1, 3, 9] for t in ["bin", "meV", "ties"]]
        )
        for f in sorted(z.namelist()):
            if not f.startswith(
                ("Fig2/Fig2a/", "Fig2/Fig2d/", "Fig3/")
            ) or not f.endswith(".spe"):
                continue
            meta = next(
                (
                    v
                    for v in [f[:-4] + "_meta.txt", f + "_meta.txt"]
                    if v in z.namelist()
                ),
                None,
            )
            d = (
                dict(
                    t.split("\t", 1)
                    for t in z.read(meta).decode().splitlines()
                    if "\t" in t
                )
                if meta
                else {}
            )
            sett = [
                float(d.get(t, "nan")) * k
                for t, k in [
                    ("Voltage (V)", 1),
                    ("Current (A)", 1e12),
                    ("z_off (m)", 1e9),
                ]
            ]
            x, en, ex = parse(f)
            for i, y in enumerate([x.mean(0), *x]):
                a = scores(y, en)
                w.writerow(
                    [
                        f,
                        "avg" if not i else i,
                        ex,
                        *sett,
                        d.get("position ref", ""),
                        y.min(),
                        y.max(),
                        *a,
                    ]
                )
                if not i:
                    print(
                        f[-14:],
                        len(x),
                        [round(r, 4) for r in sett],
                        np.round(a[1::3], 2),
                    )


if __name__ == "__main__":
    main()
