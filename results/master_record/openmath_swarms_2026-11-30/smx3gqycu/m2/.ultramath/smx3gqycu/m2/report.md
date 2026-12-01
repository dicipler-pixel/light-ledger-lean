# Floor question, m=5,6,7: exact framework, certified witness, limits  (member m2)

All arithmetic exact rationals (Python Fractions). No float enters any decision;
floats only located candidate optima. Every S reported is pinned by an exact
primal-dual pair: the covering rows, the equality energy = N - D, and the KKT
gradient conditions are all verified in Fractions (`cert=1` in floorlib.py).

## 1. Framework (derived and validated)
C_r is the N x N matrix (C_r)_{q,j} = p^r_{j-q} (N = L*m), b = sum_r lam_r C_r 1.
Primal S = min sum_r lam_r ||w^r||^2 s.t. sum_r lam_r (p^r * w^r)_q >= 1,
w^r_j = 1 for j >= N.  Dual: S = max_{y>=0}[ y.b - y^T M y/4 ], M = sum lam_r C_r C_r^T.
Deficit identity: D := N - S = min_{z>=0} sum_r lam_r || p^r * z - 1 ||^2, w = p*z.
Then b_floor = 1 - 2D/m and ab = P(m - 2D), P = sum_r lam_r ||p^r||^2.
So the floor claim is EXACTLY: D <= m/2 - 4/(9P) for every admissible system.
Validation: reproduces the known m=4 value ab = 0.927570 (boxes of length 2 and 4
with weights 1/9, 8/9, L = 2) quoted in (iv); box weights 1/4,3/4 give 0.937630 ~ the
(v) number 0.9375. Uniform and delta kernels give D = 0 and D = (m-1)/2 (delta, L=1).

## 2. L is monotone the WRONG way for a L=1 reduction
Extending an optimal w by 1 on [N, N'-1] is feasible and adds exactly N'-N to the
energy, hence D(L'm) >= D(Lm) and ab(L'm) <= ab(Lm) for L' > L: the infimum of ab
DECREASES in L. m=5, R=2, optimised at each L:
  L=1: 0.9039335   L=2: 0.8966772   L=3: 0.8963050   L=4: 0.8962966
  L=5: 0.8962963   L=6: 0.8962963  (limit)
So L=1 is the EASIEST case. A lower bound proved only at L=1 does not extend to L>=2.

## 3. Certified witness at m=5 (exact rational, all rows verified)
m=5, L=6, R=2, N=30:
  p1 = (5,7,8,7,5)/32 = (0.15625, 0.21875, 0.25, 0.21875, 0.15625)
  p2 = (0,2,13,2,0)/17 = (0, 0.117647, 0.764706, 0.117647, 0)
  lam = (907645/1000000, 92355/1000000)
  D = 0.66688622... (exact fraction below), P = 723487529/2959360000,
  a = mP = 723487529/591872000, b = 1 - 2D/m, and
  ab = 975221508559120496535531501810466010789125863678537611921547478750434362205067664520526741324813542869976712468346890952876529604469021990970441631349280049070934188973769374279438160195336285124804321160479181924306704047134547580936529809226136478116647983747377997749908203/1088054385412487494083299600594521872837830103613744082627778666655264004344688999021691233440244004870573933146970666346125749768852684206236457239793792232532881712596419669313407871459626499525690199299767604186912624383453466351275481162024076737499867999580768833536000000
  = 0.896298495  <  8/9 + 1/100.
Hence  inf_5 <= 0.8962985 (certified), i.e. the floor at m=5 has margin <= 0.00741.

## 4. Limiting values over all R and L (numerical, high confidence: 100+ restarts
all converge to the same point; R=2 is already optimal, R=4 gives the same)
  m=5: ab = 121/135 = 0.8962963   (a = 11/9, b = 11/15)   margin 1/135 = 0.007407
  m=6: ab = 49/54  = 0.9074074    (a = 7/6,  b = 7/9)     margin 1/54
  m=7: ab = 25/28  = 0.8928571    (a = 5/4,  b = 5/7)     margin 1/252
  m=9: ab ~ 0.89136 (L=3; a=1.2670, b=0.7035)              margin ~0.00248
Margin * m^2 = 0.185, 0.194, 0.201 for m = 5,7,9: the m-law is 8/9 + c/m^2 with
c ~ 0.2, NOT with c = 8/9: this settles question (iv) for the class we probed.
All values are ABOVE 8/9, so nothing found refutes the floor; but the m=9 margin
is 0.25%, and the margin is decreasing, so a refutation at larger m cannot be
excluded by this data.

## 5. Shape of the extremal systems (this is the qualitative news)
The optima are NOT box mixtures. At m=5 the extremal pair is one near-flat kernel
(5,7,8,7,5) plus one sharp spike kernel, with lam ~ 0.907. Box mixtures are far
from extremal (0.9375 at m=4 against the true 0.9276). A single peaked kernel
already gives 0.9059 at m=5, 0.9006 at m=7 (much better than any box mixture).
For m=6 and L=3,5 the optima found are block kernels (x,x,y,y,x,x); for even m the
block structure seems to dominate and the margin is much larger (1/54 at m=6).

## 6. The level set {S = N - m/2} (my registered object)
b_floor = 1 - 2D/m, so b_floor > 0 everywhere is necessary for the claim (ab = P(m-2D)
must be >= 8/9 with P >= 1/m). Max D/m seen anywhere in this search: 3/7 at m=7 for
the delta kernel, where D = (m-1)/2 exactly and ab = 1; the deficit of a delta is
(m-1)/2, i.e. m/2 - 1/2, so a delta sits exactly 1/2 below the level set and ab = 1.
No admissible system with D >= m/2 was found, so no refutation via the crossing
argument. The exact statement proved: for the delta D = (m-1)/2 and ab = 1 for all L.

## 7. Not settled
- No lower bound at all on inf_5 over the whole class: only the certified upper
  bound 0.8962985 (and the numerical limit 121/135). Proving inf_5 = 121/135, or
  any c_5 > 8/9, is open here.
- No refutation: the smallest ab found for any m is 0.89136 > 8/9.
- b_floor > 0 (equivalently D < m/2) is not proved in general; the crossing
  argument shows it is a necessary condition for the floor.
