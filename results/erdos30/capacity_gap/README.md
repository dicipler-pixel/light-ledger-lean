# The 14-mark replay: what is ready, and what it will check

The lead asked for an independent check of the capacity-gap test against the **nine 14-mark rows** before any
larger job runs. The three files needed — `CAPACITY_GAP_07.py`, `CAPACITY_GAP_07_pairs_k14.csv`,
`CAPACITY_GAP_07_shuffled_k14.csv` — are not on this machine as I write. The harness is built and tested so that
the check is one command when they arrive.

## Ready now

`replay_check.py` — checks the nine rows from the CSVs alone, without re-running the closure. It asserts:

* **A.** exactly nine rows, and the two files share their row keys;
* **B.** `candidate ≥ window-only ≥ two-pair` in every row — each stage restricts the previous one, so the counts
  must be non-increasing. A violation is a bookkeeping bug, not a mathematical finding;
* **C.** the row quoted in the run orders is present and carries `111,555 / 110,133 / 4,427`
  (tolerates the fibre written as three columns or as `37,69,80`);
* **D.** the shuffled control needs **at least as many pairs** as the real run in every row — shuffling destroys
  structure, so it cannot clear a case more cheaply;
* **E.** no count exceeds its own row's candidate count.

Tested against a fixture table in the expected shape: 9 rows, all five checks pass. Column names are matched
loosely (`cand*`, `window*`, `two*`/`pair*`), so the real CSVs should need no adjustment; if they do, the harness
prints the column names it saw rather than guessing.

## Then, and only then

1. Run `CAPACITY_GAP_07.py` unchanged and diff its output against `CAPACITY_GAP_07_pairs_k14.csv` — the
   calibration line the orders require before anything else. Full log, wall time, machine size, SHA-256 of the
   script.
2. Report expected vs got for all nine rows, real and shuffled, optimal ruler as control.
3. Only after that: the global 15-mark run. **Split counts do not count** — they are upper bounds, and the reason
   is in [`../CAPACITY_GAP_NOTE.md`](../CAPACITY_GAP_NOTE.md) §2.

## What I still will not do without the files

Re-implement the closure from the description alone. A test re-implemented from prose is not the same test, and an
independent check of the wrong test is worse than none. The nine rows are the specification; send them and the
replay is mechanical.
