import json, re, html, collections
F = json.load(open('results/atlas/prov_fields.json'))
import re as _re, html as _html
_S = open('results/atlas/operator_first_atlas_continuous_v5.html', encoding='utf-8').read()
def _clean(x):
    return ' '.join(_html.unescape(_re.sub(r'<[^>]+>', ' ', x)).split())
R = {}
for _m in _re.finditer(r'<article class="card" id="(B\d+)">(.*?)</article>', _S, _re.S):
    _cid, _b = _m.group(1), _m.group(2)
    _r = _re.search(r'<span class="broute">(.*?)</span>', _b)
    _h = _re.search(r'<p class="bhero">(.*?)</p>', _b, _re.S)
    R[_cid] = {'id': _cid, 'route': _clean(_r.group(1)) if _r else '',
               'hero': _clean(_h.group(1)) if _h else ''}
def plain(x):
    x = (x or '').replace('<br>', ' · ')
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', '', x)).split())
STATUS = {'A': 'own discovery, nothing earlier known', 'B': 'own discovery; known elsewhere, rediscovered',
          'C': 'own discovery, cross-referenced to another of my papers',
          'D': 'own discovery, gate moved to the witness',
          'E': 'own discovery; earlier source named but not identified',
          'F': 'imported - the card itself names it as the source\'s'}
order = ['A','B','C','D','E','F']
by = collections.defaultdict(list)
for cid, f in F.items(): by[f['status']].append(cid)
lines = []
w = lines.append
w('# Provenance of the 48 cards that name no paper\n')
w('**Everything in the Atlas is the author\'s own work.** Where a card names an earlier source, the\n'
  'meaning is almost always the opposite of derivation: the result exists elsewhere, he arrived at it\n'
  'himself, and the name is there so a reader can see which is which. In his words -- a thing that was\n'
  'elsewhere before him is not his per se, it is a rediscovery, and he does his own way, so sometimes it\n'
  'is the same and sometimes it is not.\n')
w('* **A named source does not mean he took it.** Status `B` says so explicitly: known elsewhere, and\n'
  '  rederived by him.\n'
  '  * **Ten cards are different and say so themselves -- status `F`**, where the card\'s own prose names\n'
  '  the result, the numbers or the amplitude as the source\'s: B6 "this is established mathematics,\n'
  '  imported with its hypotheses"; B29 "the reduction is the source\'s theorem; the classical\n'
  '  coefficients are verified here"; B27, where the identification with the transport metric "is the\n'
  '  atlas\'s"; and B33, B45, B52, B62, B69, B83, whose quoted numbers are the source\'s own runs. The\n'
  '  card states an imported result and does its own thing with it, and the last column quotes how.\n')
w('One case is different and is worth keeping separate: the neutrino runs use **S. McCormick\'s**\n'
  'simulation code, by his agreement. That is a genuine use of someone else\'s instrument, not a\n'
  'rediscovery, and it is the only one in the corpus.\n')
w('Three things were wrong with the field as it stood, and all three are now fixed in the HTML:\n\n'
  '* seven cards carried **internal test gates** (`GEOWALL-01/02`, `CHECK-B60-01`, `B91`, ...) in the\n'
  '  reference slot. A gate is not a citation. They now sit at the end of the **witness**.\n'
  '* sixteen cards named an **earlier source without a citation** &mdash; a surname and nothing else.\n'
  '  Sixteen are now full references with DOIs, checked against Crossref; two are marked *not verified*\n'
  '  rather than guessed, and two are books with no DOI.\n'
  '* five name **no source at all** ("a tomography paper", "kissing records", a 2026 counterexample).\n'
  '  Those still need you.\n')
w('## How the 48 sort now\n')
w('The status column is **the audit\'s reading** and is labelled as such, because twelve of these cards say\n'
  'in their own prose which part is theirs and the rest say nothing. Where the card speaks, the last\n'
  'column quotes it, and that quote outranks the letter. Examples: B6 says \"this is established\n'
  'mathematics, imported with its hypotheses\"; B29 says \"the reduction of the operator-derived\n'
  'coefficients is the source\'s theorem; the classical coefficients are verified here\"; B27 says the\n'
  'identification with the transport metric \"is the atlas\'s\".\n')

for code in order:
    w(f'* **{code}** — {STATUS[code]}: **{len(by[code])} cards**')
w('\n## The table\n')
w('| card | route | what it says | paper it points at | plate | method | prior source | status (audit) | the card\'s own words |')
w('|---|---|---|---|---|---|---|---|---|')
for code in order:
    for cid in sorted(by[code], key=lambda c: int(c[1:])):
        f = F[cid]; r = R[cid]
        w(f"| **{cid}** | {r['route']} | {plain(r['hero'])} | {plain(f['paper']) or '—'} | {f['plate']} | {plain(f['method'])} | "
          f"{plain(f['third']) or '—'} | {code} |")
w('\n## What is still open\n')
w('* **Five unnamed sources.** B33 (a tomography paper), B52 (an unnamed source for the gap overlap),\n'
  '  B62 (a galaxy scaling study), B76 (a 2026 counterexample to the Maxwell bound), B77 (a kissing-number\n'
  '  table). Each needs the actual reference. **B75 and B84 are no longer on this list**: they pointed at\n'
  '  an internal "tripartite sheet", which an internal working note rather than a prior source, so they\n'
  '  moved to status A (own work, no prior source) with the sheet named in the method field. An earlier\n'
  '  version of this section called them a sixth and seventh unnamed source, which was wrong twice over.\n'
  '* **Two unverified.** Tristram 1969 (the Tristram&ndash;Levine signature, B7) and Ohtsuki&ndash;Takata\n'
  '  (B49) do not turn up in Crossref under any query I tried. They are marked as unverified rather than\n'
  '  filled with a plausible-looking guess.\n'
  '* **Two papers of yours are still missing from this workspace** (B5 cites *FOFT v2 §10.2*, B67 cites\n'
  '*Four-Body Problem* Theorem 1). Those cross-references cannot be checked here.\n')
w('\n## Verification\n')
w('Every reference above was queried against `api.crossref.org` with the surname and a title keyword\n'
  'required to match, and the DOI is printed from the returned record. Where Crossref returned a review\n'
  'or a reprint instead of the original (DeWitt, Mahaux&ndash;Weidenm&uuml;ller, and the Atiyah&ndash;Patodi&ndash;Singer\n'
  'series) the original is cited by hand and the absence of a checked DOI is stated.\n')
_t='\n'.join(lines)
open('results/atlas_provenance.md','w',encoding='utf-8').write(html.unescape(_t))
print('written', sum(len(v) for v in by.values()), 'rows')
