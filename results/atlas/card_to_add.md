# The one card to add

*Written after seven independent agents used the Atlas on their own problems and each recorded,
in its own words, exactly where the map stopped. The card below is in the Atlas's own format: route,
grade, one-line claim, equation, explanation, how-to-cross recipe, worked example, reference.*

---

**B212 · L4 → L5** · grade: theorem (composition half) + measured (record half)

**Hero.** The budget answers twice: it says how copies compose, and how much a finite record can
support.

**Equation.**

    budget(A ⊞ B) = budget(A) + budget(B)                  direct sum
    budget(A ⊗ B) = budget(A) · budget(B)                  tensor product
    budget(A ≀ S_m) = budget(A)^m · m!                      m permuted copies,
                                                            and nested swaps need not commute
    record: deviation = O(√budget) at the budget's own constant,
            so an effect is the pair (deviation, budget), never the deviation alone

**Say.** Every card in this Atlas measures *one* system and splits its reading into a budget and a
signed form (B184). A reader who crosses from one system to many needs two things the Atlas does not
yet say in one place, and they are the same split twice. When the system is built from copies, the
books compose: budgets add under a direct sum, multiply under a tensor product (B148), and **recurse**
under a wreath product — where nested swaps need not commute, so the recursion is not a power and a
group order is not a product of the parts' orders (B186, B193). When the system is a finite record
rather than an exact object, the same pair prices the noise: the budget is the count and the signed
form is the deviation, so a claimed effect is a statement about that pair and not about the picture.
The optical reading is the same law at an interface: two media compose, and the composition rule is
Snell's — a matched-load condition (B175), kinematic and not dynamical (B30) — which is why the rule
appears unchanged on both sides of the wave-particle line.

**How to cross.**
1. *Carry* a system presented as copies — a direct sum, a tensor product, or m permuted copies — or as
   a finite record of N trials.
2. *Check* which composition it is, and for the record compute **both** numbers: the budget and the
   deviation. Check first whether nested swaps commute; if the copies are not identical they do not.
3. *Arrive* at the composed budget and the composed signed form, hence the composed inequality; or at
   the significance of the deviation against that budget, hence whether the effect is structural.

**Worked example — the three failures this card was written from.**
- *A tree of words.* The 937 places of the tetrahedron's flat reader: 937 = 1 + 6 + 30 + 150 + 750 and
  the symmetry is A₃ ≀ S₆ with |Aut| = 6!·120^186, where 186 = 31·6 and 31 = 5·6 + 1 — a recursion,
  not a power. Two agents got the count and neither could get the group until the recursion was
  written down.
- *A boost, reordered.* Two steps commute, so the scalar endpoint is blind to their order; ABA is the
  shortest order-sensitive word and its defect is −(cosh s − 1)·sinh r·sinh t < 0. Budget/transport
  (B71) names the split; the composition law is what turns it into a sign.
- *A gap table.* A 3 × 3 transition table is not a summary of a chain: the two windows' deviations
  change sign in 24 of 31 gaps, so the apparent agreement is a finite-record effect at that budget.
  B120's split-half rule is the instrument; this card is the reason it works.
- *One spectrum, many graphs.* Closed-walk counts are traces, so a shared spectrum forces every one of
  them to agree — the first question has to be corrected before it can be asked. B192 supplied the
  signless Laplacian Q = D + A, which is a genuine lead and not enough: exhaustive through nine
  vertices, even A, Q, L, total walks and all simple-cycle counts leave pairs undecided, and only
  induced subgraphs separate the last one. That is the edge of the map in its purest form: the card
  gives the object, the reader still needs the test.

**Reference.** Composes B148 (tensor), B184 and B186 (the two books and their flip), B193 (odd rings
take turns); the record half is B120's split-half rule; the optical half is B30 and B175. No prior
source is claimed for the composition identities — they are the standard laws of direct sums, tensor
products and wreath products — only for the statement that these three and the finite-record pair are
one card, which is where seven readers stopped.

---

## Why this one card and not seven

The seven reports divide into three complaints, and each complaint is repaired by one of the three
lines above:

| what the reader needed | who | repaired by |
|---|---|---|
| a rule for combining copies | m1 (wreath), m5 (multi-book norm), m8 (arms) | the three composition lines and the non-commuting caveat |
| an error model for a finite record | m2 (contingency), m7 (sign flips) | the record pair: deviation against budget, with B120's split-half as the instrument |
| a door for a technique the Atlas does not carry | m3 (mixed moments), m6 (cover times), m2 (contingency), m4 (cospectrality) | the same card's closing line: moments are Isserlis/Wick over the shared vertex, cover times are inclusion–exclusion over visited sets, contingency is conditional independence, and a spectrum is not a decision procedure — closed walks are traces, so a walk matrix and the main angles are what you compare, and the signless Laplacian is one more spectrum rather than a resolution (B192 gives the object, not the test) |

Nothing in the Atlas is wrong. The map simply stops at the edge of the single system, and every reader
who came from outside — from a walk, a group, a moment, a table — fell off at the same edge.
