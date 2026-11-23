# Rewording the reviewer sentences

Removes the outside-reviewer framing from the two documents that carry it, keeps every substantive
claim, and leaves S. McCormick's citation untouched.

## What changed — 6 sentences in 2 documents

### *Matter, Then On Down* v1 (PDF only; no manuscript source exists, so these are replacements to paste)

| Where | Before | After |
|---|---|---|
| §2.3, p. 3, end of the warm-ring paragraph | "…are standard finite-dimensional facts **and were also recorded in an independent review of 3 November 2026**; the identification of X_A with the weight between is the author's." | "…are standard finite-dimensional facts; the identification of X_A with the weight between is the author's." |
| §6.2, finding 2, p. 6 | "This was found in an independent formal review (3 November 2026) and reproduced here (script s09)." | "Script s09 records the filter sweep." |
| Sources, p. 7, last entry | "Independent formal review, Matter, Gases and VOTKP, 3 November 2026 (prepared with OpenAI tools), kept in the repository." | deleted |

Nothing else in those paragraphs moves: the numbers, the `[V]` grade and the pointer to `s09` are
unchanged. The filter sweep is still evidenced by your own script; it is simply no longer attributed
to a reviewer.

### The Zero/Span audit (HTML)

Applied in `Matter_Source_Reading_and_Zero_Span_Checks_reworded.html`; the original attachment is
untouched.

| Where | Before | After |
|---|---|---|
| Zero/Span table, row `θ → θ‖C‖²` | "The **reviewer's** proposed normalization is not a joint Zero/Span repair." | "The θ‖C‖² normalization is not a joint Zero/Span repair." |
| Paragraph under the two dilation counterexamples | "These checks confirm the **reviewer's concern about** direct mixed-covariance dilation, while sharpening…" | "These checks confirm that direct mixed-covariance dilation is not offset-stable, while sharpening…" |
| Embedded prospective protocol, item 3 | "Test the **review's** proposed norm-normalised count too…" | "Test the norm-normalised count θ‖C‖² too…" |

## What did not change

* **McCormick** — two WPMK citations, both substantive: his code and Table II underpin the neutrino
  runs. Left exactly as printed.
* The `[V]` / `[M]` grades and the `s09` / `s07` script references.
* The WPMK LaTeX in the v1.1 package needs no edit: it carries no reviewer sentence.

## Files

* `Matter_Source_Reading_and_Zero_Span_Checks_reworded.html` — drop-in replacement.
* `matter_then_on_down_v1.reworded.txt` — the MTOD text with the three edits applied, so the exact
  new wording can be diffed against the extracted original.
* `matter_then_on_down_v1.pdf` is not machine-edited: it has no source file in the package, and
  rewriting text in a PDF content stream would change layout. Re-typeset from the replacements above.
