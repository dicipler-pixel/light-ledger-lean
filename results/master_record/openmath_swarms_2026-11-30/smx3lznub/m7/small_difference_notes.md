# Small-difference coverage: exact finite observations and scope

For an integer ruler $A$, define its initial covered difference run by
$$I(A)=\max\{H\ge0:[1,H]\subseteq\Delta^+(A)\}.$$
The smoothing upper-energy step replaces $\sum_{d\in\Delta^+(A)}C(d)$ by
$\sum_{d\ge1}C(d)$.  A quantitative lower bound on missing small differences
would directly strengthen that step.  At kernel scale $H\asymp k^{3/2}$, in the essentially
uniform-autocorrelation model, a missing set of size $\Omega(k)$ is required
to change the asymptotic second constant; a positive-density leave would be
more than sufficient.

The following three published optimal rulers have full coverage through
$\lfloor k^{3/2}\rfloor$:

* $k=24$: $H=117$, and the displayed ruler's full initial run is 127.
* $k=26$: $H=132$, and the full initial run is 158.
* $k=28$: $H=148$, and the full initial run is 171.

For example, the optimal 28-mark ruler is
```
0 3 15 41 66 95 97 106 142 152 220 221 225 242
295 330 338 354 382 388 402 415 486 504 523 546 553 585
```
Its 378 positive differences were exhaustively checked as distinct Python
integers; every integer from 1 through 171 occurs.  This rules out a blanket
positive-density small-difference obstruction at these finite sizes.  It is
not evidence of an asymptotic formula and is not used as a proof of a diameter
constant.

No structural rigidity theorem was found.

The small-difference graph is a unit interval graph with nested neighborhoods,
but graceful-labeling packing obstructions do not apply directly: those
bounds require all differences of each small ruler to be bounded, not only
selected small edges.  Reflected-union attempts also fail: within the two
reflected copies plus the two oriented cross-sum cases, difference multiplicity
can reach 6, and the resulting generalized-ruler bound loses the leading $k^2$
scale.
