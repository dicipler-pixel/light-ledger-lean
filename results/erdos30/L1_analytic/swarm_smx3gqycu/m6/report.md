# d8 (m6): universal non-vacuity theorem, rowwise bound, m>=7 status

## 0. Conventions, pinned exactly (machine-checked, see cert.py output in session)
Norm range is j = 0..N-1 with w^r_j = 1 for j >= N; covering rows q = 0..N. Validation:
* m=2, p=(1/2,1/2), L=1: S = 2, ab = 1 exactly (matches (i)).
* reflected lift m=4, L=1, p=(1/6,1/3,1/3,1/6): exact S = 34/9, ab = 80/81 exactly
  (matches guard rail (vii)). Other readings of the norm range reproduce neither.
So ab = P(m+2S-2N), and S is exactly computed from the concave dual
  S = max_{mu>=0} [2<c,mu> - <mu,G mu>],  c = A1, G_{qq'} = sum_r lam_r sum_{j<N} p^r_{j-q} p^r_{j-q'},
with an exact rational KKT certificate (support T, mu_T = G_TT^{-1} c_T >= 0,
(G mu - c) >= 0 off T => S = <c,mu>).

## 1. THEOREM A (universal deficit bound; all m, all L, all R, all kernels)
For every admissible system, with F^r_t = sum_{i<t} p^r_i and
  Bbar := sum_r lam_r sum_{t=1}^{m-1} (F^r_t)^2,
  N - S =: D <= Bbar <= (m-1)/2 (m odd), (2m-3)/4 (m even) <= m/2 - 1/2.
Hence m + 2S - 2N = m - 2D >= 1 > 0 and b = (m-2D)/m >= 1/m, ab >= P >= 1/m.

Proof. Take the admissible multiplier y = 1 on rows 0..N-1, y_N = 0, in the dual above.
 (i) Symmetry p_i = p_{m-1-i} and sum p_i = 1 give sum_{t=1}^{m-1} F_t = sum_i p_i (m-1-i) = (m-1)/2.
 (ii) c_q = sum_r lam_r F^r_{N-q} (q<=N), so <c,y> = sum_r lam_r [sum_{t=1}^{m-1}F^r_t + (N-m+1)]
      = (m-1)/2 + N-m+1.
 (iii) sum_{q<N} p_{j-q} = F_{j+1} for j <= m-2 and 1 for j >= m-1, so
      <y,Gy> = sum_r lam_r [sum_{t=1}^{m-1}(F^r_t)^2 + (N-m+1)] = Bbar + N-m+1.
 Therefore S >= 2<c,y> - <y,Gy> = N - Bbar.
 B(p) = sum_t F_t^2 is a sum of squares of linear functions, hence convex, so its maximum on
 the kernel simplex is at a vertex. Vertices are the centre delta (m odd) and the two-point
 kernels (1/2 at {i,m-1-i}); there B = (m-1)/4 + i/2 at i = floor((m-1)/2) gives (m-1)/2 (m odd)
 and (2m-3)/4 (m even); the even-m middle-pair kernel gives the same (2m-3)/4. Verified exactly
 for m = 5..12.

Corollaries.
 A1 (no vacuity): S < N - m/2 is IMPOSSIBLE, at every m, L, R. The condition
    m+2S-2N > 0 of the floor claim holds for every admissible system; the vacuous regime
    and the level set {D = m/2} are empty (so no continuity/crossing argument can refute).
 A2 (sharp): at odd m the centre delta has D = (m-1)/2 exactly (checked exactly m=5: D=2, m=7: D=3),
    so b = 1/m is attained: Theorem A is sharp.
 A3 (floor on a region): ab = P(m-2D) >= P(m - 2(m/2-1/2)) = P, so EVERY system with P >= 8/9
    satisfies ab >= 8/9, at every m, L, R.

## 2. THEOREM B (rowwise Cauchy-Schwarz; all m, L, R)
For q0 in [0, N-m] the whole window [q0,q0+m-1] lies in the free range, so
 1 <= sum_r lam_r sum_i p^r_i w^r_{q0+i} <= sqrt(P) sqrt(sum_r lam_r sum_{j<N}(w^r_j)^2),
hence S >= 1/P and  ab >= 2 - m P (2L-1)  (>= 2 - mP when L=1).
Corollary: at L=1 every system with mP <= 10/9 satisfies ab >= 8/9
(m=5: P <= 2/9, m=6: P <= 5/27, m=7: 10/63, m=8: 5/36); mixtures included, the proof sees
the mixture only through P. Equality needs w supported on one window and proportional to p.

## 3. Certified numbers (exact, all KKT-verified; upper bounds on infima, NOT proofs)
* m=5, L=1, p = (0,1/6,2/3,1/6,0): S = 5788/1689, D = 2657/1689, P = 1/2,
  ab = 3131/3378 = 0.9268798... (smallest certified value found anywhere, m=5 or m=7).
* m=5, L=2, p = (0,1/6,2/3,1/6,0) mixture (1/2 lift,1/2 uniform): ab = 0.9583019...; pure min on grid 22/23.
* m=6, L=1, p = (0,1/6,1/3,1/3,1/6,0) (the lift): ab = 80/81 exact; L=2 grid min 830/841.
* m=7, L=1 grid min 3131/3378 (same kernel shape); m=7, L=2 grid min 4415234078577/4785384287318
  = 0.9226498...; m=8 L=1: 151/153, L=2: 14789/14985.
Grid resolution 1/6 resp. 1/12 of the simplex, so these are upper bounds on the infima only.
No admissible system anywhere was found with ab < 8/9.

## 4. What is NOT settled here
The middle P-range at m=5,6 (2/9 < P < 8/9 at m=5, L=1) is not covered: Theorems A and B
give ab >= max(P, 2-mP(2L-1)), whose worst case is 2/(m+1) (1/3 at m=5), short of 8/9.
m >= 7 is not decided (no certified lower bound above 8/9; the m=7 L=2 value 0.9226 is the
lowest seen). The TASK's floor at m=5,6 for the whole class remains open from this lane.

## 5. Whole-class certified bound (rigorous, weak)
A1 and B give ab >= max(P, 2-mP(2L-1)) for every admissible system, all L, all R.
As P ranges over [1/m,1] the worst case is P = 2/(m+1), so
   ab >= 2/(m+1)  (m=5: 1/3, m=6: 2/7, m=7: 1/4, m=8: 2/9)
for EVERY admissible system at that m, every L, every R, every kernel, every weight.
This replaces the vacuous bound: the floor question is now a genuine inequality everywhere.
On a 1/24 grid of the (s,t)-simplex the sharper combination gives min max(2-mP, P(m-2B)) =
12095/20736 = 0.5833 (m=5, L=1) and 11507/20736 = 0.5549 (m=6, L=1); that figure is a grid
value, not a continuum proof.
