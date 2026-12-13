import pandas as pd, numpy as np, itertools

d = pd.read_csv("log-audit.csv", keep_default_na=False)
for m in ["Toluene", "Anisole"]:
    x = d[(d.molecule == m) & (d.evidence == "")]
    print(m)
    out = []
    for (r, t), a in x.groupby(["trial", "T"]):
        for b, c in itertools.combinations(
            a.sort_values("P").itertuples(index=False), 2
        ):
            out.append(
                [
                    m,
                    r,
                    t,
                    b.P,
                    c.P,
                    b.id,
                    c.id,
                    c.W - b.W,
                    c.rate / b.rate,
                    c.counts / b.counts,
                    b.comment == c.comment,
                    b.id < c.id,
                ]
            )
    u = pd.DataFrame(
        out,
        columns=[
            "m",
            "r",
            "t",
            "low",
            "high",
            "id_low",
            "id_high",
            "delta",
            "rate_ratio",
            "count_ratio",
            "comment_match",
            "ascending_ID",
        ],
    )
    u.to_csv(m + "-pairs.csv", index=False)
    v = u[u.low < u.high]
    for label, sel in [
        ("all", v),
        ("same comment", v[v.comment_match]),
        ("up", v[v.ascending_ID]),
        ("down", v[~v.ascending_ID]),
        ("rate fell", v[v.rate_ratio < 1]),
        ("count fell", v[v.count_ratio < 1]),
        ("same rate ±10%", v[v.rate_ratio.between(0.9, 1.1)]),
        ("same rate ±25%", v[v.rate_ratio.between(0.75, 1.25)]),
        ("same count ±10%", v[v.count_ratio.between(0.9, 1.1)]),
        ("same count ±25%", v[v.count_ratio.between(0.75, 1.25)]),
    ]:
        print(
            label,
            len(sel),
            "trials",
            sel.r.nunique(),
            "shorter",
            sum(sel.delta < 0),
            "ties",
            sum(sel.delta == 0),
            "median",
            sel.delta.median(),
        )
    dup = u[u.low == u.high]
    if len(dup):
        print("same setting")
        print(
            dup[
                [
                    "r",
                    "t",
                    "low",
                    "id_low",
                    "id_high",
                    "delta",
                    "rate_ratio",
                    "comment_match",
                ]
            ].to_string(index=False)
        )
