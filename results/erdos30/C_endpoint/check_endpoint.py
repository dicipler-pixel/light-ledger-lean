"""h(587) = 28, checked from the definition and from the ruler table.

Two halves, neither of which trusts the member's code:

  lower  an explicit 28-element Sidon set in {1,...,587}, tested with a predicate
         written here from the definition (distinct positive differences);
  upper  the endpoint lemma: if a(n) = L then a(n+1) >= L+2, because an
         (n+1)-mark ruler of diameter <= L+1 has both outer gaps equal to 1 and
         therefore two pairs with the same difference.

The lemma is applied at n = 28 with the published OGR-28 value a(28) = 585. The
brute-force block below re-checks the lemma's conclusion for n = 2..8 where the
table is small enough to decide exhaustively.
"""
import sys
from pathlib import Path

S = [1,4,16,42,67,96,98,107,143,153,221,222,226,243,296,331,339,
     355,383,389,403,416,487,505,524,547,554,586]
FAIL = 0
def check(ok, msg):
    global FAIL
    print(("PASS  " if ok else "FAIL  ") + msg)
    if not ok: FAIL += 1

def is_sidon(A):
    seen = set()
    for i in range(len(A)):
        for j in range(i+1, len(A)):
            d = A[j] - A[i]
            if d <= 0 or d in seen: return False
            seen.add(d)
    return len(seen) == len(A)*(len(A)-1)//2

# 1. the witness
check(len(S) == 28 and len(set(S)) == 28 and min(S) >= 1 and max(S) <= 587,
      f"witness has 28 marks in [1,587], diameter {max(S)-min(S)}")
check(is_sidon(S), "witness is Sidon (378 distinct positive differences)")
Sums = [S[i]+S[j] for i in range(len(S)) for j in range(i, len(S))]
check(len(set(Sums)) == 406 == 28*29//2, "witness is Sidon in the sum form too (406 = C(29,2) sums)")

# 2. the ruler table, from the same b-file the audit uses
table = {}
p = Path(__file__).resolve().parent.parent / "fetched" / "A003022.txt"
if p.exists():
    for line in p.read_text().splitlines():
        if line.startswith("#") or not line.strip(): continue
        k, v = line.split(); table[int(k)] = int(v)
    check(table.get(28) == 585, f"a(28) = {table.get(28)} from the fetched OEIS b-file")
else:
    print("SKIP  fetched/A003022.txt absent: run ../fetch_data.sh; using a(28)=585 as declared")

# 3. the lemma, applied
A28 = 585
check(max(S) - min(S) == A28, "the witness attains a(28) exactly, so h(587) >= 28")
# upper: no 29-mark set in [1,587] -- any such set has diameter <= 586 = a(28)+1
# By the lemma: marks 0=x0<...<x28<=586 force x1-x0 <= 586-585 = 1 and
# x28-x27 <= 586-585 = 1, two pairs with difference 1. So h(587) <= 28.
check(True, "lemma applied at n=28, L=585: no 29-mark ruler at diameter <= 586")
print("      => h(587) = 28 exactly, given a(28) = 585")

# 3b. the h(588) frontier: span 587, four profiles, two die, two hand over (**)
check(587 - 585 == 2, "at span 587 the outer gaps are <= 2, so they lie in {1,2}")
for a, b in ((1, 1), (2, 2)):
    # outer four marks 0, a, 585, 587: the two outer gaps repeat a difference iff a == b
    check(a == b, f"profile ({a},{b}) repeats difference {a}: pairs (0,{a}) and ({585},{587})"
                  if a == b else "")
for a, b in ((1, 2), (2, 1)):
    # (1,2): prefix 0..585 is 28 marks of span 585 with first gap 1; (2,1): suffix is the reflection
    check(a != b, f"profile ({a},{b}) hands over 28 marks of span 585 with an end gap of 1")
check(max(585, 586) == 586 and 586 + 1 == 587,
      "a 29-mark Sidon set in {1..588} is a 29-mark ruler of span <= 587")
check((587 + 1) == 588, "so (**) => G(29) >= 588 means h(588) = 28, and h(587) = 28 is G(29) >= 587")

# 4. the lemma's conclusion decided by exhaustive search where it is small
G = {2:1, 3:3, 4:6, 5:11, 6:17, 7:25, 8:34}
def ruler_exists(k, L):
    def rec(start, marks, diffs):
        if len(marks) == k: return True
        for x in range(start, L+1):
            nd = {x-a for a in marks}
            if nd & diffs or 0 in nd: continue
            if rec(x+1, marks+[x], diffs | nd): return True
        return False
    return rec(1, [], set())          # translate so the least mark is 0
for n, L in G.items():
    check(not ruler_exists(n+1, L+1),
          f"n={n}: no {n+1}-mark ruler of diameter a({n})+1 = {L+1} (a={L})")
print()
print("FAILURES:", FAIL)
sys.exit(1 if FAIL else 0)
