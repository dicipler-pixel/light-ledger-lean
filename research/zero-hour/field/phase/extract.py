import hashlib, zipfile, sys
from pathlib import Path

# ETH repository ETag verified as MD5 on 13 Dec 2026
z = Path(sys.argv[1])
assert (
    z.stat().st_size == 249542027
    and hashlib.md5(z.read_bytes()).hexdigest() == "e441ff9900594c9a9d823a9f2bdfd7ce"
)
out = Path("eth")
out.mkdir(exist_ok=True)
with zipfile.ZipFile(z) as f:
    assert f.testzip() is None
    for k in [
        "readme.txt",
        "fig3a.csv",
        "Fig3a_inset.txt",
        "Fig3c_exp.txt",
        "Fig3c_fit.txt",
        "ED1_exp.txt",
        "ED1_fit.txt",
        "Fig3d.txt",
        "Fig4a_delta_transit_NaCl.txt",
        "ED2a_H2O.txt",
        "ED2a_NaF.txt",
        "ED2b_NaCl.txt",
        "ED2c_NaBr.txt",
        "ED2d_NaI.txt",
        "ED3b_NaCl.txt",
        "ED3b_KCl.txt",
        "ED9a.csv",
        "ED9b_H2O.txt",
        "ED9b_NaCl.txt",
    ]:
        (out / k).write_bytes(f.read("data_all_Nature_submission/" + k))
