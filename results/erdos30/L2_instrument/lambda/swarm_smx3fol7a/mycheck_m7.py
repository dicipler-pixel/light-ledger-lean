from math import gcd
from collections import Counter

def singer_ok(v,k,D):
    seen={}
    for x in D:
        for y in D:
            if x!=y:
                d=(y-x)%v; seen[d]=seen.get(d,0)+1
    return len(seen)==v-1 and all(c==1 for c in seen.values())

cases = {
 4:(21,5,7,3,[7,9,14,15,18],{0:3,1:3,2:1},[0,1,2,4],[1,2,4]),
 7:(57,8,19,3,[4,19,24,25,28,36,38,54],{0:12,1:6,2:1},[0,4,5,6,9,16,17],[1,7,11]),
 9:(91,10,13,7,[0,10,14,30,35,42,64,82,88,90],{0:6,1:4,2:3},[0,1,3,4,9,10,12],[1,3,4,9,10,12]),
 32:(1057,33,151,7,[33,53,66,106,132,212,221,264,365,403,424,442,453,528,545,555,639,711,730,755,801,806,848,884,906,929,993,1025,1041,1049,1053,1055,1056],None,None,None),
 243:(59293,244,4561,13,None,None,None,None),
}
D243=[0, 104, 244, 312, 421, 732, 883, 936, 1263, 1450, 1958, 2196, 2287, 2456, 2649, 2808, 2828, 3196, 3206, 3253, 3292, 3538, 3789, 3878, 4096, 4350, 4514, 4709, 5159, 5819, 5867, 5874, 6588, 6861, 7019, 7240, 7368, 7873, 7947, 8249, 8424, 8484, 8557, 8788, 9122, 9322, 9588, 9618, 9759, 9876, 10444, 10550, 10614, 11367, 11564, 11634, 12112, 12230, 12288, 13050, 13223, 13542, 14051, 14127, 14212, 14522, 14948, 15086, 15477, 15491, 15763, 15862, 15931, 15946, 16160, 16523, 17063, 17188, 17457, 17601, 17622, 17653, 17720, 18364, 19076, 19229, 19670, 19764, 19799, 20417, 20583, 20707, 20833, 21057, 21269, 21334, 21484, 21704, 21720, 22104, 22514, 22805, 23281, 23619, 23841, 24172, 24448, 24605, 24747, 24793, 24928, 25151, 25272, 25452, 25671, 26123, 26174, 26321, 26364, 26570, 26854, 26999, 27269, 27366, 27966, 28148, 28472, 28489, 28538, 28621, 28764, 28854, 29147, 29255, 29277, 29480, 29516, 29591, 29603, 29628, 29632, 30121, 30559, 30865, 31070, 31332, 31650, 31842, 32248, 32384, 33302, 33745, 33917, 34101, 34692, 34703, 34902, 34981, 35311, 35657, 36106, 36233, 36336, 36370, 36690, 36864, 37451, 37859, 38527, 39150, 39610, 39669, 39823, 40012, 40291, 40594, 40613, 40626, 40708, 40894, 41942, 42153, 42381, 42458, 42636, 43010, 43566, 44266, 44783, 44816, 44839, 44844, 45258, 45413, 45650, 46431, 46473, 46640, 46690, 47289, 47586, 47678, 47793, 47838, 48480, 49025, 49069, 49406, 49569, 49715, 49817, 50278, 50777, 51189, 51299, 51564, 51652, 52371, 52732, 52803, 52866, 52959, 53060, 53098, 53160, 54284, 54475, 55092, 55885, 56288, 56746, 57106, 57228, 57687, 58157, 58444, 58564, 59010, 59050, 59212, 59266, 59284, 59290, 59292]
cases[243]=(59293,244,4561,13,D243,None,None,None)

for q,(v,k,d,n,D,hist,P,stab) in cases.items():
    print(f"q={q} v={v} k={k} d={d} n={n}: k(k-1)={k*(k-1)} v-1={v-1}", end="  ")
    ok=singer_ok(v,k,D)
    print("SINGER:",ok)
    assert ok
    f=Counter(x%d for x in D)
    full={r:f.get(r,0) for r in range(d)}
    hist_mine={c:sum(1 for r in range(d) if f.get(r,0)==c) for c in set(f.values())}
    if hist is not None:
        print("   histogram mine",dict(sorted(hist_mine.items())),"claimed",hist,"MATCH" if hist_mine==hist else "MISMATCH")
    else:
        print("   histogram mine",dict(sorted(hist_mine.items())))
    s=sum(1 for r in range(d) if f.get(r,0)>0)
    sf=sum(c*c for c in f.values())
    print(f"   s={s}  sum f^2={sf} (k+n-1={k+n-1})  sum f(f-1)={sf-k} (n-1={n-1})  k-(n-1)/2={k-(n-1)/2}")
    if P is not None:
        sup=sorted(r for r in range(d) if f.get(r,0)>0)
        print("   support mine",sup,"claimed",P,"MATCH" if sup==P else "MISMATCH")
        st=sorted(u for u in range(1,d) if gcd(u,d)==1 and set((u*x)%d for x in P)==set(P))
        print("   Stab mine",st,"claimed",stab,"MATCH" if st==stab else "MISMATCH")
    print("   ord_d(q):", end=" ")
    o=1; x=q%d
    while x% d !=1: x=(x*q)%d; o+=1
    print(o)

print()
print("=== AP counterexample: P={0,s,...,(s-1)s} in Z/s^2 ===")
for s in [2,3,5,10,100]:
    d=s*s; P=sorted((i*s)%d for i in range(s))
    gaps=[(P[(i+1)%s]-P[i])%d for i in range(s)]
    cnt=Counter()
    for x in P:
        for y in P:
            if x!=y: cnt[(y-x)%d]+=1
    print(f"  s={s}: gaps={set(gaps)} G={max(gaps)} mu=d/s={d//s} G/mu={max(gaps)/(d/s)} maxdiffmult={max(cnt.values())} (capacity n=1 fails: {max(cnt.values())>1})")

print()
print("=== Ramanujan: |c_d(t)| <= (d,t) for all d<=150, all t ===")
def csum(d,t):
    return sum(1 for u in range(1,d) if gcd(u,d)==1 for _ in [0] if True and (lambda e: (e*d)) ((0)) is None) if False else sum(__import__('cmath').exp(2j*__import__('math').pi*u*t/d).real for u in range(1,d) if gcd(u,d)==1)
bad=0; worst=0
for d in range(2,151):
    for t in range(0,d):
        c=round(csum(d,t))
        if abs(c)>gcd(d,t)+1e-9: bad+=1
        worst=max(worst,abs(c)-gcd(d,t))
print("  violations:",bad," max(|c|-gcd):",worst)
print("  c_91(13) =",round(csum(91,13))," tau(91)=",4)
