# The largest gap of a cyclic difference set: what is in the literature

Written 29 Nov after a search, because the lane had been measuring gaps for two weeks without a
baseline. This file is the baseline. It changes what "progress" means in this lane.

## The problem is a named open problem (Banakh, MathOverflow 2017)

Source read directly: <https://mathoverflow.net/questions/265085/large-gaps-in-singers-difference-sets>
(asked 2017-03-20 by Taras Banakh; tags nt.number-theory, co.combinatorics, additive-combinatorics,
finite-geometry). Notation in the question: `n` is the modulus, `gap(D)` the largest distance between
consecutive elements of `D` around the circle — our `Γ`, with `n = v = q²+q+1`.

* **Problem 1.** What is the largest possible gap in an `n`-cyclic difference set?
* **Problem 2.** Is it true that for every constant `C > 0` there is an `n`-cyclic difference set
  with `gap(D) > C√n`?
* **Remark 1** (the asker): Problem 2 is implicit in **Leech 1956** (*J. London Math. Soc.* 31, 160)
  and was discussed by **Golay 1972** (*J. London Math. Soc.* (2) 4, 729).
* **Remark 2** (the asker, quoting @Lucia's answer to his earlier question 262063): for every
  `ε > 0` there is `n_ε` such that `gap(D) < ε·n` for every `n`-cyclic difference set with
  `n ≥ n_ε`. So gaps cannot be a constant fraction of the circle.
* **The proved lower bound, in the asker's own words**: "I can prove that for any prime power
  `q = p^k` each `(1+q+q²)`-cyclic difference set `D` has `gap(D) ≥ q + √q − 1`, but it is very far
  from `gap(D) > Cq`."

From the answers (search snippet only — **not read at source, so treat as unverified**): gaps are at
most `O(n^{3/4} log n)`, the log removable "with a little more care"; and the remark that a gap of size
`C√n` would give a Sidon set in `[1, N]` with `N = n − C√n` and more than `√N + C/2` elements.

## What this means, and it is not what the lane assumed

1. **`√n ≈ q`.** So the best *proved* lower bound in the literature is `Γ ≥ q + √q − 1`, i.e. the
   trivial `v/k` bound plus `√q`. Our measured `min over images` reaches `0.6262 q ln q` at `q = 433`
   (`0.6347` at `q = 163`) — a factor `0.626 ln q ≈ 2.2` at `q = 32` and `3.4` at `q = 256` above the
   literature bound, and above `Cq` for **every** fixed `C`. *(Written on 29 Nov with `0.635`; corrected
   the same day: `0.635` is false, see `STATE.md` §21.)*
2. **Problem 2 being open means our target is beyond the literature.** "Is `Γ > Cq` possible for every
   `C`" is open; `Γ ≥ c q ln q` is strictly stronger, so it settles Problem 2 in the affirmative in a
   strong form. Nothing in the lane is a re-derivation of a known theorem, and nothing in it can be
   dismissed as classical.
3. **The bridge to the saving is a citable statement, not only our construction.** Cutting at a gap of
   length `Γ` leaves `k` marks of diameter `v − Γ`, so `s_k ≥ Γ + k − 1`. With the
   literature's `Γ ≥ q + √q − 1` this already gives `s_k ≥ q + √q + k − 3 ≈ 2k`, i.e. the known
   `h(N) ≥ (1−o(1))√N` with an explicit linear saving. Every improvement of the *proved* gap is an
   improvement of the *proved* saving, and a proof of `Γ ≥ c q ln q` gives `s_k ≥ c k ln k`.
4. **Our Fejér cap is best only in a range, and the constant `2` is not ours.** `Γ ≤ 2q^{3/2}+2` for every
   unit image (proved here, `STATE.md` §5) against the published `O(n^{3/4} \log n) = O(q^{3/2}\log q)`.
   **But `diam = v − Γ` exactly, so every diameter theorem is a gap theorem on this family**, and
   Carter–O'Bryant–Tao's Corollary 1.4 (`diam ≥ k² − 1.89k^{3/2}`, `1.88607k^{3/2}` for `k ≥ 483`) gives
   `Γ ≤ 1.89k^{3/2} − k + 1`, which is **better than the Fejér cap from `q = 97` onward**. What the Fejér cap
   keeps is the range `2 ≤ q ≤ 96`, an elementary threshold-free proof, and a sharper `O(q)` term. Their
   Corollary 1.6 (largest gap) does **not** improve on that here: it bounds a *linear* gap, and cutting at
   `Γ` makes `Γ` the complement, so the valid form is `Γ ≤ 4k^{3/2} − k + 2` — never competitive. The same
   correction kills the `√2` that an earlier version of this bullet derived from Cilleruelo's `2√2`; the
   honest form is `2√2k^{3/2} − k + O(1)`, also worse. See [`GAP_CEILING.md`](GAP_CEILING.md) §2.

## What the lane should therefore claim, and nothing more

* A proof of `Γ(uD) ≥ c q ln q` for some absolute `c > 0` and every prime power `q` would be a
  **new theorem about a classical object** (it answers Banakh's Problem 2 with `√n` replaced by
  `√n log n`), and it would give `s_k ≥ c k ln k`, the log law from below. It does **not** prove
  Erdős 30, which needs the upper bound `s_k ≤ k^{1+o(1)}`.
* A counterexample above `q = 256` to the recorded `min over images ≥ 0.635 q ln q` — **found, `q = 433`
  gives `0.6262`, and `q = 163` already gives `0.6347` below `0.635`** — is a correction to our own record,
  not to the literature, and is worth having for that reason alone.
* The natural weaker targets, in increasing order: `Γ ≥ Cq` for one explicit `C > 1` (already open);
  `Γ ≥ Cq` for every `C` (Banakh's Problem 2); `Γ ≥ c q ln q` (our target); `Γ ≥ cq²` (false by
  Remark 2).

*Provenance: the question text was read at source on 29 Nov; the answer bounds are from a search
snippet and are marked unverified. The upper bound `gap < εn` is attributed by the asker to @Lucia;
the lower bound `q + √q − 1` to the asker himself.*
