# m3 / d4 report: exact certified m=5 witness + scale-profile asymptotics

## 1. Exact machinery (core.py, driver cert5.py)
System (m, N=Lm, R): variables w^r_j free for j<N, w^r_j=1 for j>=N.
Covering rows q=0..N, S = min sum_r lam_r |w^r|^2, P = sum_r lam_r |p^r|^2,
ab = P*(m+2S-2N).  Matrix A[(q),(r,j)] = lam_r p^r_{j-q} (j<N), b_q = 1 - sum_r lam_r sum_{i:q+i>=N} p^r_i.
Dual: S = max_{y>=0} b.y - (1/4) y'My with M = A D^{-1} A^T (the TRUNCATED Gram matrix; using
the full autocorrelation c_{q'-q} is WRONG near q~N and produced a false sub-8/9 value once).
Optimal w^r_j = (1/2) sum_q y_q p^r_{j-q}. Exact certificate: y rational >= 0, Aw >= b,
complementary slackness, then S = b.y/2 = sum_r lam_r |w^r|^2 exactly.  All checks are in Fractions.

Checks reproduced: reflected lift (m=4k) has S = 34k/9 OPTIMAL (dual-certified) hence ab = 80/81
exactly for every k; m=3 kernel (1/4,1/2,1/4) has S = 14/5, ab = 39/40.

## 2. Certified admissible system at m=5, R=2, L=1 with ab = 0.9036085356
k1 = (445/17962, 4879/19487, 78704434/175012747, 4879/19487, 445/17962)
k2 = (2221/18830, 3569/11203, 13390112/105476245, 3569/11203, 2221/18830)
lam = (49782691/10^8, 50217309/10^8).
Each k is symmetric, nonneg, sums to 1 exactly; R=2 <= floor(5/2); L=1.
Covering rows with the optimal w are EXACTLY 1 at q=0..5.
P = 3126175694933246123240109098423618261/10866073284215267335755881564101562500 = 0.2877005900
S = 61645315083733364810211951476110925525296570602784180441337558517101937438.../... = 4.0703974323
   (full value printed by cert5.py; S < N = 5, so F = S-N = -0.9296...)
ab = 0.9036085356321245 > 8/9 = 0.8888888..., margin 0.0147196467.
So inf ab(5) <= 0.9036085356 (CERTIFIED UPPER BOUND, not a lower bound).
This is lower than the certificate family (v) at m=6 (0.9122) and shows the floor's margin at m=5
is at most 0.0147, so any whole-class proof at m=5 must be sharp to ~1.6%.

WARNING (recorded because it nearly produced a false refutation): optimising on a float dual
(L-BFGS-B) gave ab = 0.8736 < 8/9 for m=5; the y returned was not optimal, so the w it defines
does not cover, and |w|^2 is not an upper bound for S. Only exact primal-dual certified values count.

## 3. Scale-profile asymptotics (d4's lane): centred uniform boxes
Family: m=2n, kernel_l = uniform on the centred box of length l (m-l even), weights lam_l >= 0.
Optimising the profile over all n scales (SLSQP, many Dirichlet starts, float inner QP):
  m=4  0.9448849   (c=(ab-8/9)m^2 = 0.896)
  m=6  0.9240889   (1.267)
  m=8  0.9127749   (1.529)
  m=10 0.9066115   (1.772)
  m=12 0.9021841   (1.915)
  m=14 0.9011326   (2.400)
The deviation from 8/9 grows in c, i.e. decays like ~1/m, NOT like 1/m^2. So the centred-box
scale family does NOT saturate the floor and is strictly worse than the certificate family (v)
(8/9 + 8/(9m^2)). The mechanism behind (v) therefore is not a box-profile mixture; the box family
cannot be used to test whether the floor is tight.
Also: best two-box mixtures saturate at 0.91269 from m=12 on (fixed lengths (4,6)); best single
box gives ab = 1 exactly (P=1/m, S=N).

## 4. Not settled
No refutation at m=5,6: the certified value at m=5 is above 8/9 by 0.01472, and no admissible
system below 8/9 was found. No lower bound for the whole class at m=5,6 either (that is d1/d2/d3's
lane). The asymptotic law of inf ab(m) is not determined; the box-profile evidence above only
shows that that particular family is not the right object.
