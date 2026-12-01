# LMFDB query log (d4 / lmfdb-query), 2026-11-30

Transport: official MCP endpoint `https://mcp.lmfdb.org/mcp`, JSON-RPC 2.0 over
Streamable HTTP, no authentication. `initialize` replies
`serverInfo = {"name":"LMFDB","version":"1.28.1"}` (saved: `q/mcp_initialize.txt`).
Client: `mcp.py` in this directory (`python3 mcp.py --sql < file.sql`).
All queries below are read-only `SELECT`s against the mirror as of 2026-11-30.

The public fallback route `https://www.lmfdb.org/api/` was used first and returned
three JSON documents (timestamps `2026-11-30T18:41:15.735491`, `…19.548709`,
`…23.503525`); from 18:41:27Z onward every route — including one that had
succeeded 90 seconds earlier — returned a Google reCAPTCHA challenge page. I
stopped using that route at that point and did not retry (the challenge bodies are
kept: `q/ec37a1.json`, `q/ec37a1b.json`, `q/char3b_values.json`, `q/retest_nf.json`).
The three documents obtained before the block are `q/nf_2.0.3.1.json`,
`q/charmod3.json`, `q/char3b.json`; they agree with the MCP rows below.

---

## Q1 — elliptic curve 37.a1 (`ec_curvedata`)

```sql
SELECT lmfdb_label, "Clabel", ainvs, conductor, rank, torsion, torsion_structure,
       cm, jinv, analytic_rank, min_quad_twist_ainvs
FROM ec_curvedata WHERE lmfdb_label = '37.a1';
```
```json
{"columns": ["lmfdb_label","Clabel","ainvs","conductor","rank","torsion","torsion_structure","cm","jinv","analytic_rank","min_quad_twist_ainvs"], "row_count": 1, "rows": [{"lmfdb_label": "37.a1", "Clabel": "37a1", "ainvs": ["0","0","1","-1","0"], "conductor": 37, "rank": 1, "torsion": 1, "torsion_structure": [], "cm": 0, "jinv": ["110592","37"], "analytic_rank": 1, "min_quad_twist_ainvs": ["0","0","1","-1","0"]}]}
```
(file `q/sql_37a1.txt`)

## Q2 — isogeny class 37.a (`ec_classdata`): the stored `aplist`

```sql
SELECT lmfdb_iso, class_size, class_deg, conductor, array_length(aplist,1) AS nap
FROM ec_classdata WHERE lmfdb_iso = '37.a';
SELECT lmfdb_iso, aplist[1:12] AS ap_first12, anlist[1:8] AS an_first8
FROM ec_classdata WHERE lmfdb_iso = '37.a';
```
```json
{"row_count": 1, "rows": [{"lmfdb_iso": "37.a", "class_size": 1, "class_deg": 1, "conductor": 37, "nap": 25}]}
{"row_count": 1, "rows": [{"lmfdb_iso": "37.a", "ap_first12": [-2,-3,-2,-1,-5,-2,0,0,2,6,-4,-1], "an_first8": [0,1,-2,-3,2,-2,6,-1]}]}
```
(file `q/sql_ecclass37a.txt`; `aplist` holds 25 entries = a_p for p = 2,3,…,97, with
the bad prime p = 37 present as a_37 = −1)

## Q3 — the newform 37.2.a.a and its Hecke eigenvalues

```sql
SELECT label, hecke_orbit_code, level, weight, dim, char_orbit_label, trace_hash
FROM mf_newforms WHERE label = '37.2.a.a';
```
```json
{"row_count": 1, "rows": [{"label": "37.2.a.a", "hecke_orbit_code": 33554469, "level": 37, "weight": 2, "dim": 1, "char_orbit_label": "a", "trace_hash": 1127515239490717889}]}
```

```sql
-- generated: the 168 primes below 1000
SELECT n, trace_an FROM mf_hecke_traces
WHERE hecke_orbit_code = 33554469 AND n IN (2,3,5,…,997) ORDER BY n;
```
Run in two halves (the tool caps a reply at 100 rows):
`row_count 78` (p < 400) and `row_count 90` (400 ≤ p < 1000); 168 values collected,
including a_37 = −1. Files `q/q_ap37a.sql`, `q/q_ap37b.sql`, `q/ap37a.txt`,
`q/ap37b.txt`, consolidated `q/ap37.json`.
First values: a_2 = −2, a_3 = −3, a_5 = −2, a_7 = −1, a_11 = −5, a_13 = −2,
a_17 = 0, a_19 = 0, a_23 = 2, a_29 = 6, a_31 = −4, a_37 = −1.

## Q4 — the quadratic-twist class of 37.a1 (same j-invariant)

```sql
SELECT lmfdb_label, conductor, ainvs, jinv, rank, torsion, cm
FROM ec_curvedata WHERE jinv = ARRAY[110592,37]::numeric[] AND conductor <= 3000
ORDER BY conductor, lmfdb_label;
```
```json
{"row_count": 8, "rows": [
 {"lmfdb_label":"37.a1","conductor":37,"ainvs":["0","0","1","-1","0"],"jinv":["110592","37"],"rank":1,"torsion":1,"cm":0},
 {"lmfdb_label":"333.d1","conductor":333,"ainvs":["0","0","1","-9","-7"],"jinv":["110592","37"],"rank":0,"torsion":1,"cm":0},
 {"lmfdb_label":"592.e1","conductor":592,"ainvs":["0","0","0","-16","-16"],"jinv":["110592","37"],"rank":0,"torsion":1,"cm":0},
 {"lmfdb_label":"925.e1","conductor":925,"ainvs":["0","0","1","-25","31"],"jinv":["110592","37"],"rank":0,"torsion":1,"cm":0},
 {"lmfdb_label":"1369.e1","conductor":1369,"ainvs":["0","0","1","-1369","12663"],"jinv":["110592","37"],"rank":1,"torsion":1,"cm":0},
 {"lmfdb_label":"1813.a1","conductor":1813,"ainvs":["0","0","1","-49","-86"],"jinv":["110592","37"],"rank":0,"torsion":1,"cm":0},
 {"lmfdb_label":"2368.b1","conductor":2368,"ainvs":["0","0","0","-4","-2"],"jinv":["110592","37"],"rank":1,"torsion":1,"cm":0},
 {"lmfdb_label":"2368.q1","conductor":2368,"ainvs":["0","0","0","-4","2"],"jinv":["110592","37"],"rank":0,"torsion":1,"cm":0}]}
```
(file `q/sql_twistclass.txt`). No curve of conductor 148 carries this j-invariant, so
148.a1 (j = 65536/37) is not a twist of 37.a1; the twist by −1 is 592.e1.

## Q5 — the two quadratic fields of card B11

```sql
SELECT label, coeffs, degree, disc_abs, disc_sign, galois_label, class_number,
       class_group, ramps, num_ram, cm, r2, is_galois, torsion_order, regulator
FROM nf_fields WHERE label IN ('2.0.3.1','2.0.4.1') ORDER BY label;
```
```json
{"row_count": 2, "rows": [
 {"label":"2.0.3.1","coeffs":["1","-1","1"],"degree":2,"disc_abs":"3","disc_sign":-1,"galois_label":"2T1","class_number":"1","class_group":[],"ramps":["3"],"num_ram":1,"cm":true,"r2":1,"is_galois":true,"torsion_order":6,"regulator":"1"},
 {"label":"2.0.4.1","coeffs":["1","0","1"],"degree":2,"disc_abs":"4","disc_sign":-1,"galois_label":"2T1","class_number":"1","class_group":[],"ramps":["2"],"num_ram":1,"cm":true,"r2":1,"is_galois":true,"torsion_order":4,"regulator":"1"}]}
```
(file `q/sql_nf_3_4.txt`; `torsion_order` 6 and 4 are the unit groups μ₆ and μ₄)

## Q6 — the Dirichlet characters of modulus 3 and 4

```sql
SELECT label, modulus, conductor, "order", is_primitive, is_real, is_even, degree,
       orbit, primitive_orbit
FROM char_dirichlet WHERE modulus IN (3,4) ORDER BY modulus, label;
```
```json
{"row_count": 4, "rows": [
 {"label":"3.a","modulus":3,"conductor":1,"order":1,"is_primitive":false,"is_real":true,"is_even":true,"degree":1,"orbit":1,"primitive_orbit":1},
 {"label":"3.b","modulus":3,"conductor":3,"order":2,"is_primitive":true,"is_real":true,"is_even":false,"degree":1,"orbit":2,"primitive_orbit":2},
 {"label":"4.a","modulus":4,"conductor":1,"order":1,"is_primitive":false,"is_real":true,"is_even":true,"degree":1,"orbit":1,"primitive_orbit":1},
 {"label":"4.b","modulus":4,"conductor":4,"order":2,"is_primitive":true,"is_real":true,"is_even":false,"degree":1,"orbit":2,"primitive_orbit":2}]}
```
(file `q/sql_char34.txt`)

## Q7 — where character VALUES live in this mirror

```sql
SELECT table_name FROM information_schema.tables
WHERE table_schema='public' AND table_name LIKE 'char%' ORDER BY 1;
```
```json
{"row_count": 3, "rows": [{"table_name":"char_dirichlet"},{"table_name":"char_dirichlet_counts"},{"table_name":"char_dirichlet_stats"}]}
```
(file `q/sql_chartables.txt`). There is no character-value table in the mirror.
(Correspondingly `https://www.lmfdb.org/api/char_values/?label=3.b` was the first
request that came back as a reCAPTCHA page.)

## Q8 — the L-function of χ₋₃ (`lfunc_lfunctions`)

```sql
SELECT label, conductor, degree, motivic_weight, symmetry_type, "group",
       order_of_vanishing, root_number, leading_term, values, st_group, types
FROM lfunc_lfunctions WHERE conductor = 3 AND degree = 1 ORDER BY label;
```
```json
{"row_count": 1, "rows": [{"label":"1-3-3.2-r1-0-0","conductor":"3","degree":1,"motivic_weight":0,"symmetry_type":"orthogonal","group":null,"order_of_vanishing":0,"root_number":"1","leading_term":"0.480867557696828626181220063236","values":[[1,"0.604599788078072616864692752547"]],"st_group":"mu(2)","types":["DIR"]}]}
```
```sql
SELECT label, analytic_normalization, precision, accuracy, leading_term, values, gamma_factors
FROM lfunc_lfunctions WHERE label = '1-3-3.2-r1-0-0';
```
```json
{"row_count": 1, "rows": [{"label":"1-3-3.2-r1-0-0","analytic_normalization":"0","precision":null,"accuracy":null,"leading_term":"0.480867557696828626181220063236","values":[[1,"0.604599788078072616864692752547"]],"gamma_factors":[[1],[]]}]}
```
(files `q/sql_lfunc_c3.txt`, `q/sql_lfunc_c3b.txt`)
The same query with `conductor = 4` (and with `conductor IN (3,4)`) did not return
within 60 s twice and is reported as unreached.

## Q9 — the transitive group 24T7418 (`gps_transitive`)

Two attempts with guessed column lists failed on column names; the row was not
obtained live. The tree's saved record `results/igp24/lmfdb_24T7418.json`
(`https://www.lmfdb.org/api/gps_transitive/?_format=json&label=24T7418`, timestamp
`2026-11-26T12:56:32.154934`) contains: `label 24T7418, n 24, order 4608,
num_conj_classes 80, solv 1, abstract_label 4608.ek`, plus the three generators.
`verify_24T7418.py` recomputed |G| = 4608 and 80 classes from those generators.

## Q10 — number fields with Galois group 24T7418

```sql
SELECT count(*) AS n_fields, used_grh, array_agg(r2 ORDER BY r2) AS r2s
FROM nf_fields WHERE galois_label = '24T7418' GROUP BY used_grh;
```
```json
{"row_count": 1, "rows": [{"n_fields": 11, "used_grh": true, "r2s": [0,3,4,5,6,7,8,9,10,11,12]}]}
```
(file `q/sql_nf24T7418.txt`). 11 fields, 11 distinct r2, so r1 = 24 − 2·r2 runs over
{24,18,16,14,12,10,8,6,4,2,0} exactly once each.

## Q11 — `run_sql` arguments and `describe_table` calls

`run_sql` takes the key `sql` (not `query`); `describe_table` takes `table_name`.
Schemas inspected: `ec_curvedata`, `ec_classdata`, `mf_hecke_traces`, `nf_fields`,
`lfunc_lfunctions`, `gps_transitive` (files `q/desc_ec.txt`, `q/desc_nf.txt`).
Column documentation quoted in the report comes from these.
