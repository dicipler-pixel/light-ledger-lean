# Erdős problem 30 — exact endpoint computation (member m6)

## Outcome

**The largest $N$ settled in this run is $N=587$, and**
\[
  \boxed{h(587)=28}.
\]
This is one value beyond $N=586$, the last threshold obtained from the
currently tabulated range of OEIS A003022 ($a(28)=585$).  In ruler language,
the same argument gives
\[
  a(29)\ge 587,
\]
where $a(k)$ is the least possible diameter of a $k$-mark Golomb ruler.

The construction itself is checked here over the integers.  The upper half is
an elementary, complete deletion argument given below.  Its sole nontrivial
input is the **published, not independently re-searched**, OGR-28 optimality
theorem $a(28)=585$.  Thus this is not a rerun of the eight-year distributed
OGR-28 search; it is a new exact consequence of that published theorem.

The next value was **not** settled.  What is proved here is
\[
  h(588)\in\{28,29\}.
\]

## Conventions and external result actually used

For a finite Sidon set, translate its minimum to zero.  Distinct positive
integer differences are then exactly the Golomb-ruler condition, and its
length/diameter is $\max A-\min A$.  Hence a $k$-mark ruler in $[0,N-1]$ is the
same object as a $k$-element Sidon set in $\{1,\ldots,N\}$ after adding 1.

The external input is:

* OEIS **A003022**, whose b-file ends at $a(28)=585$.
* distributed.net, **“Completion of OGR-28 project”**, 23 November 2022:
  <https://blogs.distributed.net/2022/11/23/03/28/bovine/>.  It reports an
  exhaustive search over 524,091,443 stubs, each completed at least twice with
  identical node counts, and gives the 28-mark ruler used below.
* The same ruler is tabulated in OEIS **A106683**:
  <https://oeis.org/A106683/b106683.txt>.

No value of $a(29)$ or $h(N)$ for $N>586$ is imported.  The inequality
$a(29)\ge587$ and $h(587)=28$ are deductions made in this run.

## Lower bound: independently checked witness

Shift the published OGR-28 ruler by $+1$ to obtain
\[
\begin{split}
S=\{&1,4,16,42,67,96,98,107,143,153,221,222,226,243,296,331,339,\\
    &355,383,389,403,416,487,505,524,547,554,586\}.
\end{split}
\]
It has 28 marks, lies in $\{1,\ldots,586\}\subset\{1,\ldots,587\}$, and has
integer diameter $586-1=585$.  `verify_h587.py` directly recomputes:

* $378=\binom{28}{2}$ positive differences, all distinct;
* $406=\binom{29}{2}$ sums $a+b$ with $a\le b$, all distinct.

Therefore both standard definitions of a Sidon set are verified, and
$h(587)\ge28$.  The full witness and counts are in
`h587_certificate.json`; no floating-point comparison is used.

## Upper bound: a complete endpoint-deletion lemma

The computational searches below are **not needed for this proof**.

### Lemma

If $n\ge2$ and $a(n)=L$, then $a(n+1)\ge L+2$.  Equivalently, no
$(n+1)$-mark ruler has diameter at most $L+1$.

### Proof

Suppose $0=x_0<x_1<\cdots<x_n\le L+1$ are the marks of such a ruler; first
translate if necessary so that its minimum is zero, and write
$M=x_n-x_0=x_n\le L+1$.  Delete its largest mark.  The remaining $n$ marks form
an $n$-mark ruler, so
\[
  x_{n-1}-x_0\ge L,
  \qquad\text{and hence}\qquad
  x_n-x_{n-1}=M-(x_{n-1}-x_0)\le1.
\]
Similarly, deleting the smallest mark gives an $n$-mark ruler, forcing
$x_1-x_0\le1$.  Both outer gaps are positive integers, so both equal 1.
These are two distinct unordered pairs of marks with the same positive
difference, a contradiction.  Every step reverses only by deleting marks or
translating, so there are no omitted cases.  $\square$

A useful equivalent formulation is
\[
  h(a(n)+2)=n.
\]
Indeed, the $n$-mark optimum gives the lower bound, while the lemma excludes
$n+1$ marks at diameter at most $a(n)+1$ (and any larger set would contain such
an $(n+1)$-subset).

### Application at the current frontier

Take $n=28$ and the published OGR-28 value $L=585$.  Any 29-element Sidon set
in $\{1,\ldots,587\}$ would give a 29-mark ruler of diameter at most 586,
contrary to the lemma.  Together with the checked witness, this proves
$h(587)=28$.  It does **not** assume that the published 28-mark ruler is unique.

## Exact reduction of the next, unsettled case

Suppose a 29-mark ruler has diameter at most $587=585+2$.  The same two
endpoint deletions now show that each outer gap is at most 2.  They are
distinct positive differences, so the gaps are $1$ and $2$ in some order.
Reflecting if necessary, assume that they are $1$ at the left and $2$ at the
right.  Diameter at most 586 is already excluded, so the diameter is exactly
587.  Consequently the normalized ruler must contain
\[
  \boxed{0,1,585,587}.
\]
Its first 28 marks are an optimal 28-mark ruler of diameter 585 beginning
$0,1$; its last two gaps are $2$ and the right endpoint is 587.  Conversely,
any such ruler gives $h(588)\ge29$.

Also $h(N+1)\le h(N)+1$: from an optimal set at $N+1$, delete the point $N+1$
if it occurs.  Since $h(587)=28$, this yields $h(588)\in\{28,29\}$ and the
precise dichotomy
\[
 h(588)=28
 \iff
 \text{no 29-mark ruler of diameter at most 587 exists}.
\]
This reduction was used for the searches below.  They did not close it.

## Reproducibility

### Main certificate (no third-party solver)

```sh
python3 verify_h587.py
sha256sum -c SHA256SUMS   # certificate and source-file hashes
sha256sum -c results/SHA256SUMS # captured search logs and small SAT checks
```

The first command checks both Sidon criteria and regenerates
`h587_certificate.json`.  `verify_h587.out` is the captured output.  After
rerunning the certificate, its output can additionally be checked against the
hash printed by the command itself.

### Bounded frontier searches

The optional CP-SAT environment used here was OR-Tools 9.15.6755:

```sh
python3 -m venv .scratch/venv
.scratch/venv/bin/pip install ortools==9.15.6755

.scratch/venv/bin/python frontier_cpsat.py 29 587 \
  --seconds 90 --workers 4 --certified-through 28
.scratch/venv/bin/python frontier_bool.py 29 587 --case587 \
  --seconds 90 --workers 4
.scratch/venv/bin/python frontier_cpsat.py 28 585 --second 1 \
  --seconds 90 --workers 4 --certified-through 28
```

`frontier_cpsat.py` uses integer position variables $x_i$, integer variables
for every $x_j-x_i$, and an all-different constraint.  The optional subruler
bound $x_j-x_i\ge a(j-i+1)$ is restricted to proper subrulers ($j-i+1<n$), so a
benchmark cannot become circular by assuming the value being proved.  The
published values through $a(28)$ are valid inputs for the 29-mark frontier.

`frontier_bool.py` instead uses a Boolean variable for every possible mark and
for every possible pair $(i,i+d)$.  Full equivalence clauses identify the pair
variables, and an at-most-one constraint for each $d$ forbids repeated
distances.  `--case587` applies only the proved normalization above.  The
standalone `make_sat.py` emits an equivalent DIMACS model, with sequential
counters for at-most-one and a full odd-even sorting network for the exact
mark count.

All three 90-second frontier runs returned **`UNKNOWN`**.  Raw logs are in
`results/frontier_*.json` and summarized in `results/search_summary.json`:

| model | branches | conflicts | wall time (s) | status |
|---|---:|---:|---:|---|
| integer, 29 marks, length 587 | 256123 | 111315 | 90.008 | UNKNOWN |
| Boolean, forced $0,1,585,587$ | 193424 | 23603 | 91.238 including model build | UNKNOWN |
| integer, length-585 28-mark ruler with second mark 1 | 233175 | 122202 | 90.008 | UNKNOWN |

A timeout is not an unsatisfiability proof and contributes nothing to the
claimed upper bound.

### Small encoding checks and measured onset of infeasibility

These are checks of the search apparatus, **not new optimal-ruler proofs**.
Fixed-length tests immediately below the tabulated optimum were run with one
worker each, without subruler bounds; the four jobs ran concurrently:

| marks | fixed length | branches | conflicts | wall time (s) | status |
|---:|---:|---:|---:|---:|---|
| 8 | 33 | 9028 | 3637 | 0.525 | INFEASIBLE |
| 9 | 43 | 65005 | 19744 | 2.881 | INFEASIBLE |
| 10 | 54 | 165233 | 91892 | 15.532 | INFEASIBLE |
| 11 | 71 | 632423 | 389718 | 60.247 | UNKNOWN (60 s limit) |

A fixed-length infeasibility test alone does not reprove minimality over all
shorter lengths; these rows are deliberately described only as benchmarks.
They indicate why extending by another full ruler order was not feasible here.

CaDiCaL 2.1.2 agreed on the small DIMACS tests:

```sh
python3 make_sat.py 10 54 results/n10_54.cnf
cadical --unsat -q -t 60 results/n10_54.cnf   # exit 20, UNSATISFIABLE
# Exit 10/20 are solver answers, not shell success; handle them accordingly.
python3 make_sat.py 10 55 results/n10_55.cnf
cadical -q -t 30 -w results/n10_55.sol results/n10_55.cnf  # exit 10, SAT
python3 check_cnf_solution.py results/n10_55.cnf results/n10_55.sol 55
```

The last command independently evaluates all 12,290 clauses and obtains the
valid ruler
`[0,2,14,21,29,32,45,49,54,55]`, whose 45 differences are distinct.
The captured checks are under `results/`.

## What was not established

* The distributed OGR-28 search was not independently reproduced.  Its
  published optimality theorem is explicitly the base premise for $h(587)$.
* No 29-mark ruler was found, and no completed search proves one impossible at
  length 587.  Thus $a(29)$ is not known here; only $a(29)\ge587$ is proved.
* $h(588)$ and every later previously unknown value remain unsettled here.
  Since $h(588)$ is the immediate binary frontier, no later value can be
  slipped past it without additional information.
* Nothing here attacks the asymptotic Erdős conjecture or its error term.
