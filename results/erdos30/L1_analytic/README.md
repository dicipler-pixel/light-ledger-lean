# L1: the 0.9428095 certificate, replayed from scratch — and what it means for the lane

**Status: verified by me, independently of the supplier's verifier. And it closes the lane.**

## What the bridge is

Hou–Zhao (arXiv:2607.01169v3) prove a *transfer*: if a **kernel–boundary system** — symmetric
probability vectors `p^(r)` of length `m`, boundary vectors `w^(r)` with `w_j = 1` for `j ≥ Lm`, and
weights `λ_r ≥ 0` summing to 1 — satisfies the **finite covering inequalities**

$$\sum_{r}\lambda_r\sum_{i=0}^{m-1}p_i^{(r)}w_{q+i}^{(r)}\ \ge\ 1\qquad(0\le q\le Lm),\tag{2}$$

then with

$$a=m\sum_r\lambda_r\sum_i\bigl(p_i^{(r)}\bigr)^2,\qquad
b=1+2\Bigl(\tfrac1m\sum_r\lambda_r\sum_{j<Lm}\bigl(w_j^{(r)}\bigr)^2-L\Bigr)>0,$$

one has `F(N) ≤ N^{1/2} + √(ab)·N^{1/4} + O(1)`. **That theorem is the bridge**: an integer/rational
object becomes a statement about Sidon sets only when it is carried across by (2). Without it, the
number is geometry.

## The replay

`replay_certificate.py` implements (2), (3), (4) from the paper's formulas in exact integer arithmetic,
using only the certificate's data — `n = 512` kernels (centred uniform boxes of width `2ℓ`), weights
`λ_ℓ = 4ℓ³/n⁴`, boundaries `w_j = (⌊pulse_j/ℓ⌋ + 43922)/10¹⁸` with tail 1, built from 6,144 renewal
numerators. It does not call the supplier's code.

| check | result |
|---|---|
| `m = 2n` | 1024 = 2·512 ✓ |
| weights non-negative, sum to 1 | ✓ |
| **all 12,289 covering inequalities** | **hold**, min cover / target = 1 |
| last inequality `q = Lm` | **equality** ✓ (the structure the theorem needs) |
| `a`, `b` | `a = 349525/262144`, `b ≈ 0.66667`, both positive ✓ |
| `γ = √(ab)` | **0.942809491151628931** |

So the certificate is valid and gives

$$F(N)\le N^{1/2}+0.9428095\,N^{1/4}+O(1),$$

which is **below** Hou–Zhao's own certified `0.9434925907` by `1.29×10⁻³` in the square, and far below
`0.98183`. Provenance: the certificate data is a November certificate supplied upstream (m1 of this
run replayed it); the theorem is Hou–Zhao's; **the verification above is mine.**

## Why this closes the lane rather than opening it

`γ² = 0.888889736…` against the floor `8/9 = 0.888888…`: the certificate sits **`8.48×10⁻⁷` above `8/9`**
in the square, i.e. `γ` is within `4.5×10⁻⁷` of `2√2/3 = 0.9428090416…`. An unrefereed analytic report
(Akwei, as quoted by m1) states that `2√2/3` is the **sharp floor of the entire vector-valued smoothing
method**. If that is right — and the certificate landing within `5×10⁻⁷` of it is strong support — then:

* the best this whole family can ever give is `√N + 0.9428…·N^{1/4}`, and
* **no amount of further work in this lane can reach `√N + O(N^ε)`**, which needs the coefficient to go
  to zero, not to `2√2/3`.

The lane's answer, then, is not "keep pushing": it is **"this method is finished, near-optimally, and the
prize needs a different one."** That is the most useful thing it could have produced.

**Not verified by me:** Akwei's floor (unrefereed), the upstream certificate's authorship and history, and
the standard-smoothing proof of Theorem 2.1 beyond its statement and the argument in §2 of the paper.
