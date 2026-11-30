# Ball Mapper: the fourth placement reading

29 November 2026. Companion to [the first three placement readings](https://drive.google.com/file/d/1QoIeA4KFivCV68ut_fFCGWQsBwiw-lTJ/view). Jeromie Beasley's instrument and placement loop. This is an exact placement test, not a new sphere geometry, a speed claim, or a bound on Erdős 30. No mixer modified and no run dispatched.

## Keep the right-pair addresses

Fix a Sidon seed plus its proposed left mark x, forming B. Draw an edge between two right sites exactly when both can be added together to B. For a triangle y < w < z in this graph (all right sites exceed every mark in B), it survives exactly when:

- z−w ≠ w−y;
- y−(z−w) is not in B.

Proof: the edges already exclude all repeated unordered sums, with doubles allowed, involving at most two distinct right sites. A surviving obstruction uses all three sites. With one old mark b, order forces the equal-sum pairing b+z=y+w. With no old mark, it has to be y+z=2w. These are the two tests. For a proposed left move, save one surviving right triangle or the blocking witness (the old mark b or midpoint w). No need to redraw the base instrument.

## Exact controls

- On seed (0,2,8,11,18,30), symmetric padding 25 and nearest-left tie-break: maximizing right pairs picks x=−23. Its four pairs are (35,50), (47,51), (50,51), (50,54). The graph has **zero triangles**, hence zero right triples. Choosing by right triples picks x=−15: only three pairs, but they form the valid triple (50,54,55). The pair count selects the wrong left mark for this goal.
- On seed (0,1,7,9,12,25), every three-element subset of (−14,29,56,99) extends the seed legally. All four together fail exactly at −14+99=29+56=85, repeating distances 43 and 70. A triple-only acceptance rule misses a real four-mark collision.
- Independently replayed both fixtures, with 55 candidate triples on the first fixture and 16,401 more over all normalized five-mark Sidon seeds contained in [0,24] at padding 15. The formula matched direct positive-difference testing throughout. The four-mark fixture was additionally checked by unordered sums including doubles.

## Where the hierarchy stops

Any repeat involves at most four distinct newly added marks because an equal-sum witness uses four summand slots. For a fixed seed, a larger set of new marks is therefore legal if and only if every subset of at most four new marks extends the seed legally. When right-hand triples are already legal and four new sites all lie to the right, the only new four-site check, for a<b<c<d, is a+d≠b+c. This gives a complete finite constraint description. It does not make selecting a large compatible set cheap or prove an asymptotic saving.

## Checker (Python 3)

```python
from itertools import combinations, combinations_with_replacement

def sidon(a):
    a=sorted(a)
    d=[j-i for i,j in combinations(a,2)]
    return len(set(a))==len(a) and len(d)==len(set(d))

def scan(a,pad):
    D=max(a)
    report={}
    checked=0
    for x in range(-pad,0):
        b=(x,)+a
        if not sidon(b): continue
        v=[i for i in range(D+1,D+pad+1) if sidon(b+(i,))]
        e={p for p in combinations(v,2) if sidon(b+p)}
        t=[]
        for y,w,z in combinations(v,3):
            edges={(y,w),(y,z),(w,z)}
            observed=edges<=e and z-w!=w-y and y-(z-w) not in b
            assert observed==sidon(b+(y,w,z)),(b,y,w,z)
            checked+=1
            if observed:t.append((y,w,z))
        report[x]=(sorted(e),t)
    return report,checked

a=(0,2,8,11,18,30)
report,n=scan(a,25)
pair=max(report,key=lambda x:(len(report[x][0]),x))
triple=max(report,key=lambda x:(len(report[x][1]),x))
assert pair==-23 and triple==-15
assert len(report[pair][0])==4 and report[pair][1]==[]
assert len(report[triple][0])==3 and report[triple][1]==[(50,54,55)]
print("k=6, D=30, padding=25;",n,"direct triangle checks;",pair,report[pair],triple,report[triple])

b=(0,1,7,9,12,25)
q=(-14,29,56,99)
assert all(sidon(b+t) for t in combinations(q,3))
def repeated_sums(a):
    sums={}
    for i,j in combinations_with_replacement(sorted(a),2):
        sums.setdefault(i+j,[]).append((i,j))
    return {s:p for s,p in sums.items() if len(p)>1}
assert repeated_sums(b+q)=={85:[(-14,99),(29,56)]}
dists=[j-i for i,j in combinations(sorted(b+q),2)]
assert sorted({d for d in dists if dists.count(d)>1})==[43,70]
print("four-new-mark control:",repeated_sums(b+q),"; repeated distances 43 and 70")
n=0
for a in combinations(range(1,25),4):
    b=(0,)+a
    if not sidon(b): continue
    _,c=scan(b,15)
    n+=c
print("additional checks",n)
```
