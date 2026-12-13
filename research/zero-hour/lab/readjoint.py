import numpy as np, openpyxl as op, pathlib, json, hashlib, sys

f = pathlib.Path("search")
d = json.load(open(f / "15575709"))


def label(n):
    return (
        "none"
        if "NO_OCP" in n
        else "both"
        if "alpha_1" in n
        else "alpha"
        if "alpha" in n
        else "beta"
    )


def load():
    out = {}
    for a in d["files"]:
        n = a["key"]
        p = f / ("15575709_" + n)
        assert "md5:" + hashlib.md5(p.read_bytes()).hexdigest() == a["checksum"]
        b = op.load_workbook(p, read_only=True, data_only=True)
        assert len(b.sheetnames) == 1
        x = np.array(list(b.active.values), dtype=float)
        assert x.shape == (500, 4096) and np.isfinite(x).all()
        print(
            label(n),
            x.shape,
            x.min(),
            x.max(),
            x.sum(),
            "noninteger",
            (x % 1 != 0).sum(),
            "zeros",
            np.sum(x == 0),
            "peak",
            np.unravel_index(np.argmax(x), x.shape),
            flush=True,
        )
        out[label(n)] = x
    return out


if __name__ == "__main__":
    np.savez_compressed("matrices.npz", **load())
