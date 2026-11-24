import re, json, collections, html

recs = json.load(open('(parsed from SRC)'))
byid = {r['id']: r for r in recs}

# id: (paper, plate, method, third-party, status)
# status A=no paper named (candidate Atlas-original), B=third-party classical only,
#        C=paper outside this workspace, D=internal test tag only, E=named but not cited in full
CLS = {
 'B4' :('', 'L1/L3', 'principal angles, path integration', '', 'A'),
 'B5' :('FOFT v2 §10.2', 'L3/L4', 'free-fermion covariance', '', 'C'),
 'B6' :('', 'L4', 'Fock-space brute force', 'Peschel 2003', 'B'),
 'B7' :('', 'L5', 'signature scan', 'Levine, Tristram', 'B'),
 'B8' :('', 'L5', 'finite-difference spectra', '', 'A'),
 'B9' :('', 'L1/L5', '2000-point loops', '', 'A'),
 'B10':('', 'L5/L6', 'symbolic identity', 'Riley 1984', 'B'),
 'B11':('', 'L6', '70-digit arithmetic', 'Thurston, Zagier', 'B'),
 'B13':('', 'L2/L7', 'continuity-tracked loops', '', 'A'),
 'B14':('', 'L4/L7', 'closed-form evaluation', 'Egan&ndash;Lineweaver', 'E'),
 'B23':('', 'L1', 'finite-difference biorthogonal QGT', '', 'D'),
 'B24':('', 'L1/L6', 'finite differences', '', 'A'),
 'B27':('', 'L1/L7', 'exact linear dynamics', 'Salamon&ndash;Berry; Sivak&ndash;Crooks', 'E'),
 'B28':('', 'L1', 'SLD solved in the eigenbasis', 'Bures&ndash;Fisher, Uhlmann', 'E'),
 'B29':('', 'L2/L6', 'exact spectrum', 'Seeley&ndash;DeWitt', 'E'),
 'B32':('', 'L1', 'random families', '', 'A'),
 'B33':('', 'L1/L7', 'grid convergence; plaquette count', 'an unnamed tomography paper', 'E'),
 'B45':('', 'L1/L6', 'projector polynomials', '', 'A'),
 'B46':('', 'L1/L3', 'finite steps', '', 'A'),
 'B49':('', 'L5', 'symbolic discriminant', 'Dimofte&ndash;Garoufalidis; Ohtsuki&ndash;Takata', 'E'),
 'B50':('', 'L5/L6', 'SU(2) arcs, 4000 to 16000 points', '', 'A'),
 'B51':('', 'L5', 'reduction, roots and arcs agree 11/11', '', 'A'),
 'B52':('', 'L5', 'SU(2) arcs, 11 knots', 'an unnamed source ("gap overlap")', 'E'),
 'B53':('', 'L5/L6', '40-digit sums; A-polynomial residual', 'Garoufalidis; Le', 'E'),
 'B54':('', 'L1', 'closed form and finite differences', '', 'D'),
 'B55':('', 'L1', 'closed form vs numerics', '', 'D'),
 'B56':('', 'L1', 'grid scan', '', 'D'),
 'B57':('', 'L1', 'finite differences', '', 'D'),
 'B59':('', 'L3', 'set comparison', '', 'A'),
 'B60':('', 'L1', 'zone scan, finite differences', '', 'D'),
 'B61':('', 'L0/L6', 'arithmetic', 'CODATA 2018', 'B'),
 'B62':('', 'L0/L7', 'synthetic mechanism', 'an unnamed galaxy scaling study', 'E'),
 'B63':('', 'L6/L7', 'free-fermion spectra', '', 'A'),
 'B65':('', 'L2', 'contour quadrature, resolvent norms', '', 'A'),
 'B67':('Four-Body Problem Thm 1', 'L1/L5', 'numerical lift', '', 'C'),
 'B68':('', 'L2/L5', 'random block; SSH chain', '', 'A'),
 'B69':('', 'L2/L0', 'high-precision products', '', 'A'),
 'B70':('', 'L1', 'exponent fits', '', 'A'),
 'B71':('', 'L1', 'finite differences along a line', '', 'A'),
 'B72':('', 'L2', 'finite-difference Jacobian', 'Davis&ndash;Kahan', 'E'),
 'B75':('', 'L2', 'exact sums', 'internal: "tripartite sheet"', 'E'),
 'B76':('', 'L3/L4', 'Newton search with Hessian check', 'a 2026 counterexample to the Maxwell bound', 'E'),
 'B77':('', 'L4/L6', 'explicit configurations', '"kissing records" (unnamed table)', 'E'),
 'B83':('', 'L0/L2', 'time-sliced propagation', '', 'A'),
 'B84':('', 'L2', 'slope fits', 'internal: "tripartite sheet"', 'E'),
 'B89':('', 'L5/L7', 'scattering calculation', 'Mahaux&ndash;Weidenm&uuml;ller', 'B'),
 'B91':('', 'L1', 'threshold roots, eigenvalue check', '', 'D'),
 'B93':('', 'L4/L5', 'argument principle, ray sweep', 'Atiyah&ndash;Patodi&ndash;Singer, Agmon', 'E'),
}
assert len(CLS) == 48, len(CLS)

# ---- candidate papers for the status-A cards, by verbatim phrase and by term margin
PAPERS = {'Light 7.2': '.scratch/fit/src/light_7_2.txt', 'WBEL v4': '.scratch/fit/src/wb_exit_v4.txt',
          'VOTKP v2.9': '.scratch/fit/src/votkp_v2_9.txt', 'MTOD': '.scratch/fit/src/matter_at_a_scale.txt',
          'WPMK v1.1': '.scratch/fit/corpus/What_the_Present_Must_Keep_v1_1_code_and_proofs/paper_source/what_the_present_must_keep_v1_1.tex'}
texts = {k: open(v, encoding='utf-8', errors='ignore').read().lower() for k, v in PAPERS.items()}
STOP = set('the and for with that this from its their which where when then than into over under about each both only also such have has been are was were not but can may will would could should one two three four more less most much very same other another first second'.split())
def terms(s): return [x for x in re.findall(r'[a-zA-Z]{6,}', s.lower()) if x not in STOP]
def norm(s): return re.sub(r'[^a-z0-9 ]', ' ', s.lower()).split()

def candidates(r):
    """High-precision only: the hero sentence verbatim, or a six-gram carrying two long words."""
    hero = ' '.join(norm(r.get('hero', '')))
    sc = []
    for n_, txt in texts.items():
        score = sum(1 for t in set(terms(' '.join(str(r.get(k, '')) for k in ('say', 'eq', 'why')))) if t in txt) /                 max(len(set(terms(' '.join(str(r.get(k, '')) for k in ('say', 'eq', 'why'))))), 1)
        sc.append((score, n_))
    sc.sort(reverse=True)
    hero_hit = [n_ for n_, txt in texts.items() if hero and hero in ' '.join(norm(txt))]
    w = norm(' '.join(str(r.get(k, '')) for k in ('hero', 'say')))
    grams = {tuple(w[i:i+6]) for i in range(max(len(w)-5, 0))}
    strong = {}
    for n_, txt in texts.items():
        to = ' '.join(norm(txt))
        hits = [g for g in grams if sum(1 for x in g if len(x) >= 6) >= 2 and ' '.join(g) in to]
        if hits: strong[n_] = hits[0]
    if len(hero_hit) == 1:
        return sc[0], sc[1], ('**strong:** hero sentence in ' + hero_hit[0])
    if len(strong) == 1:
        n_ = list(strong)[0]
        return sc[0], sc[1], (f'**strong:** six-gram "{" ".join(strong[n_])}" in {n_}')
    if len(strong) > 1:
        return sc[0], sc[1], 'ambiguous: ' + ', '.join(sorted(strong))
    return sc[0], sc[1], 'no candidate'

STATUS_TXT = {'A': 'unidentified &mdash; no paper named', 'B': 'third-party only, his part uncited',
              'C': 'names a paper outside this workspace', 'D': 'internal test tag only, not a citation',
              'E': 'named but not cited in full'}
Q = {'A': 'Is this Atlas-original, or does it belong to a paper?',
     'B': 'Which of your papers extends the cited result, and where?',
     'C': 'Supply that paper (or its theorem list) and the locator.',
     'D': 'Nothing to cite &mdash; move the tag to the witness. Confirm.',
     'E': 'Full reference, plus where your extension sits.'}

rows = []
for cid, (paper, plate, meth, third, st) in CLS.items():
    r = byid[cid]
    cand = ''
    if st == 'A':
        (f1, n1), (f2, n2), verb = candidates(r)
        cand = (verb if verb != 'no candidate' else
                (f'*weak:* {n1} (terms {f1:.2f} vs {f2:.2f}, phrase absent)' if f1 - f2 >= 0.10 else 'no candidate'))
    rows.append((cid, r['route'], r['hero'], paper, plate, meth, third, st, cand, Q[st]))

with open('results/atlas_provenance.md', 'w', encoding='utf-8') as f:
    f.write('# The 48 bridges that name no paper\n\n')
    f.write('Every one of the 207 original cards has a `reference` field, but 48 of them name no paper of\n'
            'yours: the field holds the Atlas plate, a method tag, and sometimes a third-party name or an\n'
            'internal test code. This splits each into the four things that field was carrying.\n\n')
    f.write('## What the 48 are made of\n\n')
    cnt = collections.Counter(st for *_, st, _c, _q in [(r_[0], r_[1], r_[2], r_[3], r_[4], r_[5], r_[6], r_[7], r_[8], r_[9]) for r_ in rows])
    for code in 'ABCDE':
        n = sum(1 for r in rows if r[7] == code)
        f.write(f'* **{code}** — {html.unescape(STATUS_TXT[code])}: **{n} cards**\n')
    f.write('\n## The table\n\n')
    f.write('| card | route | what it says | paper | plate | method | third party | status | candidate | the one question |\n')
    f.write('|---|---|---|---|---|---|---|---|---|---|\n')
    for cid, route, hero, paper, plate, meth, third, st, cand, q in rows:
        u = html.unescape
        f.write(f'| **{cid}** | {u(route)} | {u(hero)} | {u(paper) or "—"} | {u(plate)} | {u(meth)} | '
                f'{u(third) or "—"} | {st} | {u(cand) or "—"} | {u(q)} |\n')
    f.write('\n## What each group needs, and from whom\n\n')
    f.write(f'**A ({sum(1 for r in rows if r[7]=="A")} cards)** — nothing but a plate and a method. Either they are\n'
            'Atlas-original, in which case no citation is owed and the Atlas needs one sentence in its front\n'
            'matter saying that it contains original results; or they belong to a paper. The candidate column\n'
            'is the only automatic signal, and it is deliberately strict: the hero sentence verbatim, or a\n'
            'six-gram carrying two long words. A looser test was tried first and threw up matches like\n'
            '&ldquo;on the unit circle&rdquo;, which is not evidence. On this test **one card resolves strongly\n'
            '(B63: its hero is literally MTOD&rsquo;s Remark 2 title) and four have weak vocabulary overlap with\n'
            'no phrase present** &mdash; checked, the phrases are absent from the paper. So thirteen of the\n'
            'eighteen have nothing. The candidate column is a lead, never an attribution. **Needs: your\n'
            'yes/no per card.**\n\n')
    f.write(f'**B ({sum(1 for r in rows if r[7]=="B")}) and E ({sum(1 for r in rows if r[7]=="E")})** — a third party is named, so the card is not unattributed, but the name is\n'
            'not a citation and your own extension of it is unnamed. E includes five cards whose\n'
            '"third party" is an unnamed source ("a tomography paper", "a galaxy scaling study", "kissing\n'
            'records", a 2026 counterexample) — those need the actual reference before anything else.\n'
            '**Needs: full references (I can find them), plus your line on what you added.**\n\n')
    f.write(f'**C ({sum(1 for r in rows if r[7]=="C")})** — B5 cites *FOFT v2 §10.2* and B67 cites *Four-Body Problem Theorem 1*. Both are\n'
            'papers I do not have, so I cannot check the locator. **Needs: the PDFs.**\n\n')
    f.write(f'**D ({sum(1 for r in rows if r[7]=="D")})** — B23, B54, B55, B56, B57, B60, B91 carry internal test codes (`GEOWALL-01/02`,\n'
            '`B54 revision`, `CHECK-B60-01`, `PUBLISHED-BANDS-02`, `B91`). These are not provenance at all.\n'
            '**Needs: nothing from you — the tag moves to the witness in the HTML.**\n\n')
    f.write('## The harder constraint\n\n')
    f.write('Fixing these 48 properly is limited less by the cards than by the library. The reference fields\n'
            'across the whole Atlas name seventeen of your papers that are not in this workspace —\n'
            '*Connection Energy* (25 cards), *Gravity Ledger* (13), *Black Hole* (13), *IQGT* (13),\n'
            '*FOFT* (11), *Ladder* (11), *UPG* (9), *Three-Body* (7), *Price of a Direction* (6),\n'
            '*What Transport Keeps* (6), *Suns* (5), *Paper XI* (4), *Directional Transport Geometry* (3),\n'
            '*Filament* (3), *Obstruction Interfaces* (2), *Coboundary* (2). Only five of your papers plus\n'
            'Offset v31 are readable here. A card whose true home is *Connection Energy* cannot be\n'
            'attributed from this VM, and a locator I guessed would be worse than a blank.\n\n')
    f.write('So: **the 48 need about twenty yes/nos from you, and the rest of the corpus needs the other\n'
            'papers.** With them, the candidate column becomes checkable and most of A, B and E resolve\n'
            'mechanically.\n')
print('table written')
_t = open('results/atlas_provenance.md', encoding='utf-8').read()
open('results/atlas_provenance.md','w',encoding='utf-8').write(html.unescape(_t))
json.dump({cid: {'paper': p, 'plate': pl, 'method': m, 'third': t, 'status': s}
           for cid, (_r, _rt, _h, p, pl, m, t, s, _c, _q) in zip([r[0] for r in rows], rows)},
          open('results/atlas/prov_fields.json', 'w'), indent=1)
print('field map written')
