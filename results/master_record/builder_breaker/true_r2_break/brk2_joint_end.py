# SCRIPT: BRK2_JOINT_END
# Does requiring BOTH ends to be Sidon together raise the end-lemma floor?
# For a ruler of length L > 3n, the marks in [0, n-1] (block B1, contains 0) and in [L-n+1, L] (mirrored: block B2, contains 0)
# must each be Sidon AND have disjoint positive difference sets (a shared difference d would repeat d; cross differences
# collide only through a shared internal difference). h2(n) = max |B1| + |B2|. Single-end lemma uses 2 h(n).
# Exhaustive for small n.
import json, sys
def sidon_sets_with0(n):
    """all Sidon subsets of [0, n-1] containing 0, as (size, difference bitmask)"""
    out = []
    def rec(marks, mask):
        out.append((len(marks), mask))
        for p in range(marks[-1] + 1, n):
            nm = mask; ok = True
            for x in marks:
                b = 1 << (p - x)
                if nm & b:
                    ok = False; break
                nm |= b
            if ok:
                rec(marks + [p], nm)
    rec([0], 0)
    return out

res = []
for n in range(2, 27):
    S = sidon_sets_with0(n)
    h = max(s for s, _ in S)
    # best pair with disjoint masks: group by size, search from the largest sums down
    by = {}
    for s, m in S:
        by.setdefault(s, set()).add(m)
    best = 0
    sizes = sorted(by, reverse=True)
    for s1 in sizes:
        for s2 in sizes:
            if s2 > s1 or s1 + s2 <= best:
                continue
            found = False
            for m1 in by[s1]:
                for m2 in by[s2]:
                    if not (m1 & m2):
                        found = True; break
                if found:
                    break
            if found:
                best = s1 + s2
    res.append(dict(n=n, h=h, two_h=2 * h, h2=best, sets=len(S)))
    print("n=%2d  h(n)=%d  2h=%d  joint h2(n)=%d  loss %d   (%d Sidon sets with 0)" % (n, h, 2 * h, best, 2 * h - best, len(S)))
    sys.stdout.flush()
json.dump(res, open("/home/claude/bb/true_r2_break/brk2_joint_end_out.json", "w"), indent=1)
