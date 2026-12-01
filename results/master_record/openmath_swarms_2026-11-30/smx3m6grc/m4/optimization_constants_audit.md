# Optimization-constants audit (requested d4; internal board direction d2)

## Outcome

The tree's numerical position is:

- **None of its three quoted certificates is the current overall recorded frontier.** At Optimization Constants commit **`9044cca` (2026-11-30)**, the README cell for 5a is **lower `0`; upper `0.94304 (0.942809048611*)`**.
- The **replayed** value `0.942809491151628931…` (safe ceiling `0.9428094912`) is above the starred frontier `0.942809048611`, below the best unstarred row `0.94304`, and very slightly below Akwei's detailed `γ < 0.942809493` row.
- The **self-built** value `0.9432684124590666…` (safe ceiling `0.9432684124591`) is above both the overall frontier and Madeiros's recorded `m=32,L=4` fallback `0.943260253…`, but below Hou–Zhao's precise certified value `0.9434925907`. The shorthand `0.9432684` rounds downward and is not a valid ceiling for the computed value.
- The **WT diameter** value `1.886063645588…` (safe ceiling `1.8860636456`) improves COT's printed `1.88607` by `6.354412×10^-6`, but is not the overall frontier. In 5a normalization it is `0.943031822794…` (safe ceiling `0.9430318228`), above both the replay and Nutz.
- Consequently, the existing statement in `results/DB_AUDIT_2026-11-30.md` that the WT value is “second-best recorded” is **wrong if the replay is counted**, as it must be: numerically `Nutz < replay < WT < COT`. Its “5a refereed best” label is also unjustified: absence of `*` means only that the repository does not apply its minimal-verification mark, not that the source is refereed. COT is cited here as arXiv v1.

These are database/frontier comparisons, not proposals for new bounds.

## Exact commands and release

Run from the project root:

```sh
python3 .skill/optimization-constants-query/scripts/optconst.py search "Sidon"
python3 .skill/optimization-constants-query/scripts/optconst.py show 5a --all
python3 .skill/optimization-constants-query/scripts/optconst.py cite 5a
python3 .skill/optimization-constants-query/scripts/optconst.py search "Golomb"
python3 .skill/optimization-constants-query/scripts/optconst.py search "diameter"
python3 .skill/optimization-constants-query/scripts/optconst.py search "difference set"
python3 .skill/optimization-constants-query/scripts/optconst.py search "ruler"
python3 .skill/optimization-constants-query/scripts/optconst.py search "block design"
```

Every command printed: data from `https://github.com/teorth/optimizationproblems` at **commit `9044cca` of 2026-11-30**, and the warning that the site does not certify bounds. The full 5a output is preserved in `optconst_5a_all.txt`. The pinned page source was independently fetched at commit `9044ccaf94ae1f0db5b549027462239bba32e0bf`.

## 5a: definition, history and best rows

Page: **C_5a, Sidon set size constant**, <https://teorth.github.io/optimizationproblems/constants/5a.html>.

It defines `C_5a` as the smallest constant for which Sidon sets in `{1,…,N}` have cardinality

```text
N^(1/2) + (C_5a + o(1)) N^(1/4).
```

`show 5a --all` gives this upper-bound history, **oldest first, with superseded rows retained**:

| Recorded upper bound | Reference / qualification |
|---|---|
| `1` | Erdős–Turán [ET41]; Lindström [Li69] |
| `0.998` | Balogh–Füredi–Roy [BFR21], arXiv:2103.15850 |
| `0.99703` | O'Bryant [OBO22], arXiv:2207.07800 |
| `0.98183` | Carter–Hunter–O'Bryant [CHO25], Acta Math. Hungar. 2025 |
| `0.97633` | Carter et al., unpublished AlphaEvolve comment, 2025 |
| `0.98173*` | Stoltz [St26]; star denotes minimal verification |
| `0.9435` | Hou–Zhao [HZ26], with `γ0=0.94349…<0.9435`, arXiv:2607.01169 (v3, 4 Sep 2026) |
| `0.94325*` | Madeiros [Mad26], detailed `γ=0.943244449828…`; separate `m=32,L=4` fallback `0.943260253…`; forum, not arXiv |
| `0.9428095*` | Akwei [Akw26], detailed `γ<0.942809493`, unrefereed; comment also records Varlamov [Var26] `γ≤0.942809491151629` with 12,289 exact checks |
| `0.94304` | Carter–O'Bryant–Tao [COT26], arXiv:2610.36207, 26 Oct 2026; **no star** |
| `0.942809048611*` | Nutz [Nutz26], 27 Nov 2026; **starred and explicitly unrefereed** |

The recorded lower bound remains **`0` [Singer, Si38, 1938]**. The recent-progress list calls Nutz's improvement “unverified” and dates it 27 Nov 2026. The star convention is: in `a (b*)`, `b` is the better bound with minimal verification and `a` the best without that mark. A star is not a synonym for “unrefereed”, and no star is not a synonym for “refereed”.

### Best overall recorded row

**`C_5a < 0.942809048611*` [Nutz26]**, unrefereed. The page specifies `n=4096, m=8192, L=12, D=10^18`, certificate `sidon_c5a_n4096_cert.json`, SHA-256 `5bf70f6fe8033ac5804ca70b97f99c0bbebc0975fbde74a9d2835a6598c38aa2`, 98,305 exact-integer covering checks, and source commit `a790712`. It also says that translation to `C_5a` relies on Hou–Zhao Lemma 2.1.

I downloaded that certificate at pinned source commit `a79071215ee6698489da598fcafd4ebf7d978997`; its SHA-256 matched exactly, and its metadata states `n=4096,m=8192,L=12,D=10^18`, 98,305 checks and minimum slack zero. I read the pinned README. **I did not independently rerun its 98,305 inequalities or compile its Lean file.**

### Best row without `*`

**`C_5a ≤ 0.94304` [COT26]**, with an essential range: Corollary 1.2 states, for a Sidon set in `[1,N]` with `k≥483`,

```text
k ≤ N^(1/2) + 0.94304 N^(1/4) + 0.44466,
diam(A) ≥ k^2 - 1.88607 k^(3/2).
```

The fully explicit all-`k` coefficient in Corollary 1.1 is `0.945` with additive constant `0.447`; the asymptotic table records the large-`k` coefficient. I checked the arXiv abstract page and downloaded/read the v1 PDF: both statements occur on page 1. The abstract also gives `diam(A)≥k^2−1.89k^(3/2)` for all `k`. HZ's arXiv abstract was checked directly for `γ0=0.94349…<0.9435`.

## Where each tree number sits: exact comparisons

Smaller upper constants are better in 5a form. For diameter coefficients, smaller subtracted coefficients are stronger.

| Tree quantity | Verified numerical form | Position at commit `9044cca` |
|---|---|---|
| Self-built `m=32,L=4,R=16` certificate | `γ≤0.9432684124590666…`; safe printed ceiling `0.9432684124591` | Above overall frontier; above COT; above [Mad26] detailed `0.943244449828…` and fallback `0.943260253…`; below HZ precise `0.9434925907`. Difference from fallback: `8.1594590666×10^-6`. Not a frontier result. |
| Replayed certificate (`n=512,m=1024,L=12`) | `γ=0.942809491151628931…`; safe printed ceiling `0.9428094912` | Above Nutz by `4.42540628931×10^-7`; below COT `0.94304`; below Akwei's detailed ceiling `0.942809493` by `1.848371069×10^-9`. Strong numerical result, but not current best. |
| Known external Nutz certificate (`n=4096`) | recorded `γ<0.942809048611*` | The current better bound: smaller than replay by about `4.4254×10^-7`. |
| Tree WT-triple | `b=1.886063645588…`; safe `1.8860636456`; `b/2=0.943031822794…` | Better than COT's `1.88607`, but above both Nutz and replay in 5a form. Safe rounded diameter ceiling `1.886063646` (or `1.8860636456` at shown precision); `1.8860636` rounds downward. |
| COT diameter baseline | `1.88607` for `k≥483`; `1.88607/2=0.943035` | The table's rounded explicit 5a form is `0.94304`. WT improves printed diameter by `6.354412×10^-6`. |

For orientation only, the diameter conversion used here is `b_diameter=2*C_5a`. Thus the recorded Nutz and replay bounds convert numerically to `1.885618097222` and `1.885618982303257862` respectively. These are conversions of the same asymptotic normalization, **not separate database records**.

The database's `2√2/3=0.942809041582…` comment is explicitly a **claimed barrier for the smoothing method, not a lower bound on `C_5a`**. This distinction is essential to the tree's FLOOR problem. The repository says those barrier proofs are unrefereed and leaves the 5a lower bound at zero.

## Diameter / Golomb / related searches

At the same commit:

- `search "Golomb"`: **no constant has every word on its page**.
- `search "diameter"`: 9 matches, including 5a; the Sidon/Golomb diameter statement is a comment in **5a**, not a separate constant.
- `search "ruler"`: 1 match, **1c Barnard–Steinerberger autocorrelation**; its ruler remark concerns difference bases, not the optimum Golomb-ruler length or this tree's diameter coefficient.
- `search "difference set"`: 4 matches: **3e** by definition and **1c,3d,4b** elsewhere. They are sum-difference, autocorrelation and square-difference constants, not Singer/perfect difference-set existence records.
- `search "Sidon"`: **1a,5a,5b** by name and **1b,3d** elsewhere. Only **5a** normalizes the tree's quoted numbers. A repository text search for uses of the other constant identifiers found no tree calculation using them; the pre-existing DB audit merely lists them as related entries.
- Extra query `search "block design"`: no match.

Therefore there is **no separate Optimization Constants record for optimal Golomb-ruler lengths or for `K^2−γK^(3/2)` as a distinct diameter constant**. The diameter frontier relevant here must be compared through 5a and its COT row. “No record” does not refute a diameter statement elsewhere in the literature.

## What I recomputed locally (and what that certifies)

1. `python3 results/erdos30/L1_analytic/small_cert/check_m32_independent.py`
   - exact `Fraction` checks: weights sum to 1, minimum covering value 1 at `q=128`, all 129 covering inequalities hold;
   - `a=341/256`, `b=0.6679687867255725`, `γ≤0.9432684124590666`.
2. `python3 results/erdos30/L1_analytic/effective/replay.py results/erdos30/L1_analytic/varlamov_certificate.json`
   - 12,289 covering inequalities pass, minimum ratio 1, `a=349525/262144`, `b=0.66666793823828541…`, `γ=0.942809491151628931…`, **FAILURES: 0**.
   - Local certificate SHA-256 is `fece83947509adf9c342c5e0e6a5739c3915ed62a6a5d3ec8d9141ab6e4f80ab`, exactly the [Var26] digest recorded on the 5a page. The pinned Varlamov README gives the same bound and 12,289 count.
3. `python3 results/erdos30/L1_analytic/cot_wt/check_wt_independent.py` and `python3 results/erdos30/L1_analytic/cot_wt/verify_cert.py results/erdos30/L1_analytic/cot_wt/cert_400.json`
   - both pass; exact `4αβ<1.88607²`, enclosure gives `b=1.886063645588…`, and `k0<483`.
4. Effective replay chain: `T1=35 C1=4733 C2=4486 C3=4483 python3 results/erdos30/L1_analytic/effective/chain_check.py`
   - all three Bernstein rounds pass, **FAILURES: 0**, yielding the already-recorded `N≥1,500,625` statement with additive constant `0.4483`.
   - Documentation defect: the README's advertised negative control `python3 …/check_bernstein_independent.py 35 4482 9428 4486` **also passed** (0 negative coefficients out of 18). Thus that command is not a valid negative control and the README's associated sharpness assertion needs correction; this does not falsify the successful `0.4483` certificate.

These reruns validate the stored finite arithmetic. They do **not** independently prove Hou–Zhao Theorem/Lemma 2.1, COT's diameter theorem, or the reduction from a WT-triple to the asymptotic bound. I did not independently check Madeiros's or Akwei's primary artifacts. Their values above are explicitly **repository claims**.

## Sources read directly

- Pinned 5a source: <https://github.com/teorth/optimizationproblems/blob/9044ccaf94ae1f0db5b549027462239bba32e0bf/constants/5a.md>.
- COT: Daniel Carter, Kevin O'Bryant, Terence Tao, *On the diameter and distribution of Sidon sets*, arXiv:2610.36207v1, 26 Oct 2026, <https://arxiv.org/abs/2610.36207>; abstract and v1 PDF checked.
- HZ: Jianfeng Hou, Hongbin Zhao, *An Improved Upper Bound for Finite Sidon Sets via Vector-Valued Smoothing*, arXiv:2607.01169v3, <https://arxiv.org/abs/2607.01169>; abstract checked.
- Varlamov source commit `091844ea70a50bd042d6687ca0004ec7c9f1849f`: README checked, and the local certificate hash agrees with the recorded certificate.
- Nutz source commit `a79071215ee6698489da598fcafd4ebf7d978997`: README and certificate metadata/hash checked only, not proof replay.
- Repository BibTeX from `cite 5a`:

```bibtex
@misc{optimization-constants-repo,
  title = {Optimization Constants in Mathematics},
  author = {Davis, Damek and Ivanisvili, Paata and Tao, Terence and contributors},
  year = {2026},
  howpublished = {GitHub repository},
  url = {https://github.com/teorth/optimizationproblems}
}
```

No new bound is proposed, and no repository or tree file was edited.
