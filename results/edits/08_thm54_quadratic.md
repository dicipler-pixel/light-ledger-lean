# Edit 8 — the quadratic in the proof of Thm 5.4(b) carries an extra `u²`

**Where:** *The Weight Between and the Exit Line* v4, proof of Theorem 5.4(b).

**As printed** (with `W = w′`, `r = E₀E_π`):

> Lemma 5.1 makes `w′²` and `v′²` the roots of `x² − (2W² − r + u²)x + W²(W² − r) = 0`.

**Why it fails.** With Lemma 5.1, `E₀E_π = w′² − v′²`, so `r = W² − v′²`. Then

$$2W^2-r \;=\; W^2+v'^2 \quad\text{and}\quad W^2(W^2-r)\;=\;W^2v'^2,$$

i.e. the quadratic **without** the `+u²` is exactly `(x − w′²)(x − v′²)`. With it, neither root works.
Exact instance `(v,w,u) = (3/10, 1, 1/2)`, inside the gapped domain:

| quantity | value |
|---|---|
| `W = w′`, `r = E₀E_π` | `0.844949`, `0.587878` |
| `w′²`, `v′²` | `0.713939`, `0.126061` |
| `2W² − r` | `0.840000` = `w′² + v′²` |
| `W²(W² − r)` | `0.090000` = `w′²v′²` |
| `Q_printed(v′²)` | `−u²v′² = −0.031515` |
| `Q_printed(w′²)` | `−(√6+6)²/400 = −0.178356` |
| `Q_without_u²(w′²)` and `(v′²)` | `0` and `0` |

**Repair:** delete the `+u²` from the coefficient. The claimed roots are then correct, and the
identity is exact: `x² − (2W² − r)x + W²(W² − r) = (x − w′²)(x − v′²)`.

**But that is not the end of it, and this is the part to read carefully.** The proof goes on to use
`δ = u² − r²`, `D = √(4W²u² + δ²)` and `w′² − v′² = ½(u² + r² + D)`. With the corrected quadratic,
`w′² − v′² = r` exactly, which is *not* `½(u²+r²+D)`: on the instance above the first is `0.587878`
and the second `0.722974`. So the arithmetic that follows the quadratic does not close either. The
theorem itself is not in doubt — `θ = π/2` exactly on `E₀E_π = u²` is confirmed numerically
(`0.61632976994541` against `u* = 0.61632976994552`) — but **this proof needs the author's eye, not a
one-symbol fix.** Flagging it as a repair of record would be dishonest.

**What this means for the audit.** Theorem 5.4 is graded `[T]` and its proof had never been audited:
the coverage row for it was carrying *Statement* 5.3's numerical evidence (residual `8.3705e-12`,
spacing `2.42e-8`) as if it were 5.4's. Both rows are now separate, and 5.4's is marked
"`[T]` — proof has a defect, see edit 8".
