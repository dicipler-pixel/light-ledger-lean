# Higher-horizon exponential tests and what they do (not) quantify

## Result

Assume the review's limit framework, including stationarity and
`sum_{r<=h} nu_r <= Lebesgue`. At the critical maximal-gap value `L=3/2`,
the optimal exponential test is explicitly solvable for every `h`.
The best frequency is `lambda=2x_*`, where `x_*` is the unique root in
`(pi,2pi)` of `tan x=x` (equivalently `x cos x-sin x=0`). It lies in
`(pi,3pi/2)`, and

```
x_*   = 4.4934094579090641753078809272803...
c_min = cos(x_*) = -0.2172336282112216574082793255625...
```

The negative energy using coefficients all equal to one is

```
Q_h = (h+1)(1+h c_min).
```

Thus higher horizons really do strengthen the contradiction. However, the
negative energy is not a gap epsilon. Without a quantitative stability
estimate for the induction, neither `h=8` nor `h=12` supplies an effective
numerical gap epsilon or an effective threshold in `q`.

There is also a genuine stationary process satisfying the capacity inequality
for every `h` with gaps bounded by `2`. Hence the optimum of the full abstract
stationary relaxation is at most `2`; its gap improvement over `3/2` is at
most `1/2`. This example is not asserted to be a Singer limit.

## Exact optimization at `L=3/2`

The capacity induction gives, for every `r<=h`,

```
nu_r = Unif[r-1/2,r+1/2].
```

(To recall the induction briefly: `nu_1` is the top uniform by maximal mean.
Once the preceding laws tile `[1/2,r-1/2]`, capacity and `S_r>=r/2` leave
`nu_r` to the right of `r-1/2`; its mean `r` is then the least mean possible
for a density at most one, forcing the stated unit interval.)

Put `S_0=0` and

```
Z_j(lambda) = exp(i lambda (S_j-j)),
c_r(lambda) = E exp(i lambda (S_r-r)),   0<=r<=h.
```

For `r>=1`, the uniform laws give

```
c_r(lambda) = integral_{-1/2}^{1/2} exp(i lambda t) dt
            = sin(lambda/2)/(lambda/2) =: c,
```

independently of `r`; also `c_0=1`. For every complex vector
`a=(a_0,...,a_h)`,

```
E |sum_j a_j Z_j|^2
 = (1-c) sum_j |a_j|^2 + c |sum_j a_j|^2.       (1)
```

Equivalently, the relevant Toeplitz matrix is `(1-c)I+cJ`, whose eigenvalues
are `1-c` (multiplicity `h`) and `1+hc` (multiplicity one). Positivity holds
exactly when `-1/h <= c <= 1`.

Write `C(x)=sin x/x`. Its derivative has numerator
`A(x)=x cos x-sin x`. On `(pi,2pi)`, `A'(x)=-x sin x>0`, with `A(pi)<0` and
`A(2pi)>0`; consequently `C` has exactly one minimum in that interval. At the
minimizer `x_*`, `sin(x_*)/x_*=cos(x_*)`. Outside this interval no smaller
value occurs: `C>=0` on `[0,pi]`, and `C(x)>=-1/(2pi)>c_min` for
`x>=2pi`. Therefore `c_min=cos(x_*)` is the global minimum.

For `h<=4`, even this minimum satisfies `c_min>-1/4>=-1/h`, so no exponential
quadratic form (1) can give a contradiction. For every `h>=5`,
`c_min<-1/5<=-1/h`, and the all-ones vector is a negative eigenvector. Formula
(1) with that vector gives `Q_h` above. In particular:

| horizon | exact optimal negative energy | decimal |
|---|---:|---:|
| `h=5` | `6(1+5 cos(x_*))` | `-0.51700884633664972224838` |
| `h=8` | `9(1+8 cos(x_*))` | `-6.64082123120795933339611` |
| `h=12` | `13(1+12 cos(x_*))` | `-20.88844600095057855569157` |

At the review's particular frequency `lambda=3pi`, one has
`c=-2/(3pi)` and the energies are respectively

```
6-20/pi  =  -0.36619772367581343075535,
9-48/pi  =  -6.27887453682195223381284,
13-104/pi = -20.10422816311422983992782.
```

Another way to see the greater robustness of longer horizons is that failure
of positivity requires `c<-1/5` at `h=5`, but only `c<-1/8` at `h=8` and
`c<-1/12` at `h=12`. The optimal frequency itself does not depend on `h`.

These calculations use no floating-point sign decisions. The accompanying
`check_exponential_opt.py` uses exact rational Taylor remainders to bracket
`x_*` and `c_min`, prove all the signs above, and independently repeat the
negativity test at the rational frequency `lambda=9`.

## Why this is not an effective gap epsilon

At `L=3/2`, the induction leaves no free laws, so a single negative quadratic
form is a contradiction. For `L=3/2+delta`, the first law need no longer be
exactly uniform; one must control all later laws and their joint couplings,
including the quantitative loss of the almost-sure lower bounds
`S_r>=r/2`. Larger negative values of `Q_h` would help only after such a
stability estimate with explicit constants is inserted.

Accordingly, this calculation proves a stronger critical-point obstruction,
not a larger numerical gap epsilon. In particular it does **not** verify the
review's `epsilon=10^-60` addendum, any effective threshold in `q`, or any
specific value of the Singer infimum. Discretising the laws and solving an
LP/SDP without those joint lower-tail constraints is not a substitute: it
changes the problem near `L=3/2`.

## A full-horizon feasible process with gap bound `2`

Let `U` be uniform on `[0,1)`, let `eps_n` be iid uniform on `[-1/2,1/2]`,
and define the point process

```
T_n = n + U + eps_n,     n in Z.
```

Its consecutive gaps and `r`-block sums are

```
X_n = 1 + eps_{n+1} - eps_n,
S_{n,r} = r + eps_{n+r} - eps_n.
```

The gap-index process is stationary, `E X_n=1`, and almost surely
`0<=X_n<=2`. For every `r>=1`, the law of `S_{n,r}` has density

```
nu_r(x) = g(x-r),        g(t)=(1-|t|)_+.
```

The triangular hats tile exactly. If `x=m+t` with `m` integral and
`0<=t<1`, only the hats centred at `m` and `m+1` contribute (with just one
contributor at integral boundaries), and their sum is `(1-t)+t=1`. Hence

```
sum_{r in Z} g(x-r) = 1
```

for every real `x`, so `sum_{r=1}^h nu_r<=Lebesgue` simultaneously for every
`h`. This is not merely a collection of marginal laws: it comes from the
stationary process displayed above.

The characteristic correlation in this example is

```
c_r(lambda) = char_g(lambda)
            = (sin(lambda/2)/(lambda/2))^2 >= 0,
```

so the negative-correlation mechanism at `L=3/2` has disappeared, as it must.

Therefore, if `L_*` denotes the infimum of the essential gap bound over the
full abstract stationary relaxation (with all horizons included), then
`L_*<=2`. If the qualitative compactness argument is also assumed, this yields
`3/2<L_*<=2`. The upper endpoint is the only new bound here; the exact value
of `L_*` remains undetermined, and the construction says nothing by itself
about realizability by Singer projections.

## Replay

```
python3 check_exponential_opt.py
```

All rational-root, trigonometric-sign, energy-sign, triangular-mass, and tiling
checks pass. Exploratory files `search_lp.py`, `search_lp2.py`,
`search_sdp.py`, `step_sdp.py` are numerical search code only and are not used
for any claim above.
