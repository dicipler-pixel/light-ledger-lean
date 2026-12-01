"""Scope scan: does the tree assert anything about an object LMFDB holds?
Scopes: results/atlas_bridges.md, results/atlas_bridges.json, results/corpus/, results/erdos30/."""
import os, re, json, collections

ROOT = "/workspace/nucleus/work/projects/p-53201fa78a4546d781a31ed3f7a486be/repo"
SCOPES = ["results/atlas_bridges.md", "results/atlas_bridges.json", "results/corpus", "results/erdos30"]
EXTS = (".md", ".txt", ".json", ".py", ".csv", ".tex", ".lean", ".out")

TERMS = {
 "number fields":      ["number field", "number-field", "quadratic field", "cubic field", "quartic field",
                        "cyclotomic", "class number", "class group", "ring of integers", "discriminant of the field",
                        "totally real field", "CM field", "signature (r1", "regulator of"],
 "Galois groups":      ["galois group", "galois extension", "galois closure", "transitive group", "24T74", "2T1"],
 "elliptic curves":    ["elliptic curve", "isogeny", "mordell", "rank of the curve", "birch", "swinnerton",
                        "37a1", "37.a1", "tate-shafarevich", "the rank is"],
 "modular forms":      ["modular form", "newform", "hecke eigen", "hecke operator", "sato-tate", "newspace",
                        "modular curve", "maass form", "hilbert modular", "bianchi"],
 "L-functions":        ["l-function", "l-value", "euler factor", "dirichlet character", "analytic rank",
                        "root number", "functional equation", "riemann zeta", "zeta zero"],
 "genus 2 / ab var":   ["genus 2 curve", "abelian variety", "hyperelliptic"],
 "p-adic / local":     ["p-adic field", "local field", "padic", "unramified", "ramified prime"],
 "belyi / artin / grp":["belyi", "artin representation", "abstract group", "smallgroup", "gap id"],
}
def files():
    out = []
    for s in SCOPES:
        p = os.path.join(ROOT, s)
        if os.path.isfile(p): out.append(p)
        else:
            for d, _, fs in os.walk(p):
                for f in fs:
                    if f.lower().endswith(EXTS): out.append(os.path.join(d, f))
    return out
FS = files()
print("files scanned:", len(FS), " bytes:", sum(os.path.getsize(f) for f in FS))
for s in SCOPES:
    p = os.path.join(ROOT, s)
    if os.path.isfile(p): print(f"  {s}: 1 file, {os.path.getsize(p)} bytes")
    else: print(f"  {s}/: {sum(1 for f in FS if f.startswith(p))} files, "
                f"{sum(os.path.getsize(f) for f in FS if f.startswith(p))} bytes")

def lines(f):
    try: txt = open(f, encoding="utf-8", errors="replace").read()
    except Exception: return []
    return txt.splitlines()

print("\n%-22s %8s %8s %8s %8s" % ("group", "atlas.md", "atlas.js", "corpus", "erdos30"))
hits = collections.defaultdict(list)
for grp, terms in TERMS.items():
    per = collections.Counter()
    for f in FS:
        rel = os.path.relpath(f, ROOT)
        scope = ("atlas.md" if rel == "results/atlas_bridges.md" else
                 "atlas.json" if rel == "results/atlas_bridges.json" else
                 "corpus" if rel.startswith("results/corpus") else "erdos30")
        for i, ln in enumerate(lines(f), 1):
            low = ln.lower()
            for t in terms:
                if t in low:
                    per[scope] += 1
                    hits[grp].append((rel, i, t, ln.strip()[:150]))
                    break
    print("%-22s %8d %8d %8d %8d" % (grp, per["atlas.md"], per["atlas.json"], per["corpus"], per["erdos30"]))

json.dump({g: v for g, v in hits.items()}, open(os.path.join(ROOT, ".ultramath/smx3m35vq/m3/q/scan_hits.json"), "w"), indent=1)
print("\nAtlas hits in full (line, matched term, text):")
seen = set()
for grp, hs in hits.items():
    for rel, i, t, ln in hs:
        if rel.startswith("results/atlas_bridges"):
            if (i, ln) in seen: continue
            seen.add((i, ln))
            print(f"  [{grp}/{t}] {rel}:{i}: {ln}")
