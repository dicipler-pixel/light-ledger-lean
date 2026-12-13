import csv

rows = list(csv.DictReader(open("balanced.csv")))


def cap(row):
    return [int(row["cap_" + s]) for s in ["same", "TT_RR", "TR_RT"]]


with open("windows.csv", "w") as f:
    w = csv.writer(f)
    w.writerow(
        [
            "state",
            "central_radius",
            "edge_points_each",
            "K_max",
            "max_center_cross_cap",
            "max_edge_same_cap",
            "strict_min_K",
            "feasible",
            "lower_separation_at_max_K",
        ]
    )
    for state in ["minus", "plus"]:
        for r in range(0, 11):
            for n in [1, 3, 5, 10]:
                R = [q for q in rows if q["state"] == state]
                center = [cap(q) for q in R if abs(int(q["i"]) - 49) <= r]
                edges = [cap(q) for q in R if int(q["i"]) < n or int(q["i"]) >= 99 - n]
                assert len(edges) == 12 * n and len(center) == 6 * (2 * r + 1)
                K = min(map(sum, center + edges))
                M = max(v + w for u, v, w in center)
                E = max(u for u, v, w in edges)
                low = max(0, K - E)
                upper = min(K, M)
                w.writerow(
                    [state, r, n, K, M, E, M + E + 1, K > E + M, (low - upper) / K]
                )
                if n in (1, 10) and r < 5:
                    print(state, r, n, K, M, E, M + E + 1, K > E + M, (low - upper) / K)
