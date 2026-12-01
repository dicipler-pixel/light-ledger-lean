# SCRIPT: BRK_ENUM_RULERS
# Enumerate EVERY Golomb ruler with k marks and length <= G(k) + extra (both reflections kept, first mark 0).
# Output: rulers_k{k}.json.  Used for: Conjecture 2 with many rulers per size; the null for "is the split forced by k, N";
# the null for end crowding (near-optimal rulers versus the optimum).
import sys, json, time
G = {4: 6, 5: 11, 6: 17, 7: 25, 8: 34, 9: 44, 10: 55, 11: 72, 12: 85}


def enum(k, Lmax):
    out = []
    marks = [0]
    sys.setrecursionlimit(10000)

    def rec(last, diffs):
        placed = len(marks)
        if placed == k:
            out.append(list(marks)); return
        rem2 = k - placed - 1  # marks still to place after x
        need2 = G.get(rem2 + 1, (rem2 + 1) * rem2 // 2) if rem2 + 1 >= 4 else rem2 * (rem2 + 1) // 2
        for x in range(last + 1, Lmax - need2 + 1):
            nd = 0; ok = True
            for y in marks:
                b = 1 << (x - y)
                if diffs & b or nd & b:
                    ok = False; break
                nd |= b
            if not ok:
                continue
            marks.append(x)
            rec(x, diffs | nd)
            marks.pop()
    rec(0, 0)
    return out


if __name__ == "__main__":
    k = int(sys.argv[1]); extra = int(sys.argv[2])
    t0 = time.time()
    R = enum(k, G[k] + extra)
    R = [r for r in R if r[-1] >= G[k]]
    print("k=%d lengths %d..%d : %d rulers (%.1fs)" % (k, G[k], G[k] + extra, len(R), time.time() - t0))
    from collections import Counter
    print(" by length:", sorted(Counter(r[-1] for r in R).items()))
    json.dump(R, open("/home/claude/bb/true_r1_break/rulers_k%d.json" % k, "w"))
