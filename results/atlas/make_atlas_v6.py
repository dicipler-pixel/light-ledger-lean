import re, math, html, json
SRC = "attachments/we-are-going-to-vt2t/operator_first_atlas_continuous_v4 (3).html"
DST = "results/atlas/operator_first_atlas_continuous_v6.html"
s = open(SRC, encoding='utf-8').read()

COL = {'L0':'#9AA9B2','L1':'#4FA3C7','L2':'#E0793A','L3':'#D8534F','L4':'#C9A227','L5':'#79C089','L6':'#9B7FD4','L7':'#E8E3D4'}
GRADE_TXT = {'T': 'theorem', 'V': 'measured', 'D': 'derived', 'C': 'conjecture', 'H': 'reading'}
# the colour per grade, read off the original TOC (T green, V blue, D violet, C gold, H grey)
GRADE_COL = {'T': '#79C089', 'V': '#4FA3C7', 'D': '#9B7FD4', 'C': '#C9A227', 'H': '#9AA9B2'}
NAME = {'L0':'Calibration','L1':'Subspace','L2':'Spectrum','L3':'Wall','L4':'Census','L5':'Memory','L6':'Volume','L7':'Realizations'}
X = {f'L{i}': 12 + 26*i for i in range(8)}

def where_svg(a, b):
    pts = ''.join(f'<circle cx="{X[f"L{i}"]}" cy="30" r="2.6" fill="#2E434F"/>' for i in range(8))
    xa, xb = X[a], X[b]
    if a == b:
        arc = f'<path d="M{xa-6},25 Q{xa},{25-26} {xa+6},25" stroke="{COL[a]}" stroke-width="1.6" fill="none"/>'
    else:
        ctrl = (xa+xb)/2
        arc = f'<path d="M{xa},25 Q{ctrl},{25-27.44} {xb},25" stroke="{COL[a]}" stroke-width="1.6" fill="none"/>'
    ring = f'<circle cx="{xb}" cy="30" r="7" fill="none" stroke="{COL[b]}" stroke-width="1"/>'
    t = (f'<text x="{xb}" y="44" fill="{COL[b]}" font-size="9" font-family="ui-monospace,Menlo,monospace" '
         f'text-anchor="middle">{b}</text>'
         f'<text x="{xa}" y="44" fill="{COL[a]}" font-size="9" font-family="ui-monospace,Menlo,monospace" '
         f'text-anchor="middle">{a}</text>')
    return (f'<svg width="208" height="48" viewBox="0 0 208 48" xmlns="http://www.w3.org/2000/svg">'
            f'<path d="M12,30 H194" stroke="#22333D" stroke-width="1"/>{pts}{arc}'
            f'<circle cx="{xa}" cy="30" r="4.2" fill="{COL[a]}"/>' if a != b else
            f'<svg width="208" height="48" viewBox="0 0 208 48" xmlns="http://www.w3.org/2000/svg">'
            f'<path d="M12,30 H194" stroke="#22333D" stroke-width="1"/>{pts}{arc}') + ring + t + '</svg>'

def axes():
    return ('<path d="M70.0,262.0 L520.0,262.0" stroke="#22333D" stroke-width="1.2" fill="none"/>'
            '<path d="M70.0,262.0 L70.0,40.0" stroke="#22333D" stroke-width="1.2" fill="none"/>')

def fig_bound():
    "# tau-dot^2 and 4gS along the pair's trajectory: one curve, log scale, diverging."
    w = 0.7
    tmax = math.acos(math.sqrt(16*w*w/1000.0))/(2*w)   # where tau-dot^2 reaches 10^3
    pts = []
    for k in range(121):
        t = tmax*k/120
        val = 16*w*w/math.cos(2*w*t)**2
        yy = 262 - (math.log10(val)/3.0)*222
        pts.append((70 + 450*t/tmax, yy))
    line = 'M' + ' L'.join(f'{p[0]:.1f},{p[1]:.1f}' for p in pts)
    dots = ''.join(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="2.2" fill="{COL["L4"]}"/>' for p in pts[::6])
    ticks = ''.join(f'<path d="M66,{262-(math.log10(v)/3.0)*222:.1f} L70,{262-(math.log10(v)/3.0)*222:.1f}" '
                    f'stroke="#4E6470" stroke-width="1"/>'
                    f'<text x="58" y="{262-(math.log10(v)/3.0)*222+4:.1f}" fill="#4E6470" font-size="10" '
                    f'text-anchor="end">{lab}</text>'
                    for v, lab in ((1,'1'),(10,'10'),(100,'100'),(1000,'10^3')))
    return (f'<figure class="bart"><svg viewBox="0 0 560 340" xmlns="http://www.w3.org/2000/svg" font-family="Georgia,serif">'
            f'{axes()}{ticks}'
            f'<path d="{line}" stroke="{COL["L5"]}" stroke-width="6" fill="none" opacity="0.40" '
            f'stroke-linejoin="round" stroke-linecap="round"/>{dots}'
            f'<text x="84" y="66" fill="#8FA3AC" font-size="13">the pair: τ̇² (dots) lies on 4gS (band)</text>'
            f'<text x="84" y="86" fill="#8FA3AC" font-size="12">log scale; both diverge at t = \u03c0/4\u03c9</text>'
            f'<text x="96" y="176" fill="{COL["L5"]}" font-size="13">one curve, not two</text>'
            f'</svg></figure>')

def fig_alignment():
    pts = []
    for k in range(145):
        phi = 2*math.pi*k/144
        yy = 262 - (math.sin(phi)**2)*200
        pts.append((70 + 450*phi/(2*math.pi), yy))
    line = 'M' + ' L'.join(f'{p[0]:.1f},{p[1]:.1f}' for p in pts)
    marks = ''.join(f'<circle cx="{70+450*phi/(2*math.pi):.1f}" cy="{262-200:.1f}" r="5" fill="none" '
                    f'stroke="{COL["L2"]}" stroke-width="2"/>' for phi in (math.pi/2, 3*math.pi/2))
    return (f'<figure class="bart"><svg viewBox="0 0 560 340" xmlns="http://www.w3.org/2000/svg" font-family="Georgia,serif">'
            f'{axes()}<path d="M70.0,62.0 L520.0,62.0" stroke="#4E6470" stroke-width="1" stroke-dasharray="4 4\"/>'
            f'<path d="{line}" stroke="{COL["L2"]}" stroke-width="2.4" fill="none" stroke-linejoin="round"/>{marks}'
            f'<text x="84" y="56" fill="#4E6470" font-size="12">R = 1</text>'
            f'<text x="84" y="308" fill="#8FA3AC" font-size="13">R = sin&#178;&#966;: the four data are flat, R is not</text>'
            f'<text x="84" y="288" fill="#8FA3AC" font-size="12">&#966; = &#960;/2 and 3&#960;/2: the two aligned phases</text>'
            f'</svg></figure>')

def fig_break():
    def bar(y, val, col, lab):
        wpx = 450*val/45.0
        return (f'<rect x="70" y="{y}" width="{wpx:.1f}" height="26" fill="{col}" opacity="0.55"/>'
                f'<text x="{78+wpx:.1f}" y="{y+18}" fill="{col}" font-size="13">{lab} = {val:.4g}</text>')
    return (f'<figure class="bart"><svg viewBox="0 0 560 340" xmlns="http://www.w3.org/2000/svg" font-family="Georgia,serif">'
            f'{axes()}' + bar(90, 25.045, COL['L1'], '4gS') + bar(150, 39.0625, COL['L3'], 'τ̇^2')
            + f'<rect x="{70+450*25.045/45:.1f}" y="150" width="{450*(39.0625-25.045)/45:.1f}" height="26" '
              f'fill="{COL["L3"]}" opacity="0.18"/>'
            + f'<text x="84" y="216" fill="#8FA3AC" font-size="13">slack 14.0175 -- the printed bound is short by exactly K/(2S)</text>'
            + f'<text x="84" y="240" fill="#8FA3AC" font-size="13">K = 122070625/6261266, 2gK = 39.0625002</text>'
            + f'</svg></figure>')


def fig_census_range():
    "# |Gamma_b| = |sqrt(1-4 lambda)|: above the rim for lambda < 0, imaginary past 1/4."
    pts = []
    for k in range(241):
        lam = -1.0 + 1.5*k/240
        val = math.sqrt(abs(1-4*lam))
        pts.append((70 + 450*(lam+1)/1.5, 262 - (val/2.3)*222))
    line = 'M' + ' L'.join(f'{p[0]:.1f},{p[1]:.1f}' for p in pts)
    rim_y = 262 - (1/2.3)*222
    qx = 70 + 450*(0.25+1)/1.5
    return (f'<figure class="bart"><svg viewBox="0 0 560 340" xmlns="http://www.w3.org/2000/svg" font-family="Georgia,serif">'
            f'<rect x="70" y="40" width="450" height="{rim_y-40:.1f}" fill="{COL["L4"]}" opacity="0.10"/>'
            f'{axes()}'
            f'<path d="M70.0,{rim_y:.1f} L520.0,{rim_y:.1f}" stroke="#4E6470" stroke-width="1.2" stroke-dasharray="5 4"/>'
            f'<path d="{line}" stroke="{COL["L3"]}" stroke-width="2.8" fill="none" stroke-linejoin="round"/>'
            f'<path d="M{qx:.1f},40 L{qx:.1f},262" stroke="{COL["L4"]}" stroke-width="1" stroke-dasharray="3 4"/>'
            f'<text x="86" y="66" fill="#E8E3D4" font-size="12">outside the disk: |Gamma_b| &gt; 1</text>'
            f'<text x="86" y="{rim_y+18:.1f}" fill="#4E6470" font-size="12">|Gamma_b| = 1, the rim</text>'
            f'<text x="{qx-10:.1f}" y="52" fill="{COL["L4"]}" font-size="12" text-anchor="end">lambda = 1/4</text>'
            + ''.join(f'<text x="{70+450*(t+1)/1.5:.1f}" y="278" fill="#4E6470" font-size="11" text-anchor="middle">{lab}</text>'
                      for t,lab in ((-1,'-1'),(0,'0'),(0.25,'1/4'),(0.5,'1/2'))) +
            f'<text x="300" y="306" fill="#8FA3AC" font-size="12">lambda = nu(1-nu) of an idempotent block</text>'
            f'</svg></figure>')

def card(cid, a, b, grade, hero, eq, mathc, cap, say, carry, check, arrive, closed, why, witness, ref, links, fig, ext):
    chips = ''.join(f'<a class="chip" href="#{t}" title="{html.escape(heroes[t])}"><i>{rel}</i>'
                    f'<b style="color:{COL[route[t][0]]}">{t}</b><span>{html.escape(heroes[t])}</span></a>'
                    for t, rel in links)
    return f'''<article class="card" id="{cid}"><div class="cardwrap">
<section class="bridge" style="color:{COL[a]}">
  <div class="bhead"><span class="bnum">{cid}</span><span class="broute">{a} → {b}</span>
    <span class="where">{where_svg(a,b)}<span class="rname">{NAME[a]} → {NAME[b]}</span></span>
    <span class="bgrade T">{grade}</span></div>
  <div class="bbody"><div class="btext">
    <p class="bhero">{hero}</p>
    <div class="beq"><div class="e">{eq}</div><div class="mathc">{mathc}</div><div class="c">{cap}</div></div>
    <p class="bsay">{say}</p>
  </div>{fig}</div>
  <div class="cross"><span class="lab">How to cross</span>
    <div class="legs">
      <div class="leg"><span class="node">1</span><span class="k">Carry</span><p>{carry}</p></div>
      <div class="leg"><span class="node">2</span><span class="k">Check</span><p>{check}</p></div>
      <div class="leg"><span class="node">3</span><span class="k">Arrive</span><p>{arrive}</p></div>
    </div>
    <div class="closed"><span class="bar"></span><span class="lab">Closed when</span><span>{closed}</span></div>
  </div>
  <div class="links">
    <span class="lab">Links</span><div class="chips">{chips}</div>
    <span class="lab">Why it holds</span><div class="srcrow why">{why}</div>
    <span class="lab">Witness</span><div class="srcrow">{witness}</div>
    <span class="lab">Reference</span><div class="srcrow ref">{ref}</div>
  </div>
<div class="ext"><span class="lab">Extended by</span><div class="exi"><b>AU</b><span class="t">The audit's derivation</span><p>{ext}</p><span class="s">light-ledger-lean · results/</span></div></div></section>
<div class="stamp"><span>{cid} &middot; {a}-{b} &middot; THE OPERATOR-FIRST ATLAS &middot; Jeromie Beasley</span><span>Operator-First Atlas v5</span></div>
</div></article>
'''

# heroes and routes for the existing cards, parsed from SRC so this script needs nothing but SRC
heroes, route = {}, {}
for _m in re.finditer(r'<article class="card" id="(B\d+)">(.*?)</article>', s, re.S):
    _cid, _body = _m.group(1), _m.group(2)
    _h = re.search(r'<p class="bhero">(.*?)</p>', _body, re.S)
    heroes[_cid] = html.unescape(re.sub(r'<[^>]+>', '', _h.group(1))).strip() if _h else ''
    _r = re.search(r'<span class="broute">(.*?)</span>', _body)
    if _r:
        _rt = re.match(r'\s*(L\d)\s*→\s*(L\d)', _r.group(1))
        if _rt: route[_cid] = (_rt.group(1), _rt.group(2))

def fig_composition():
    """One system's split, applied to copies: add, multiply, recurse, and the record's envelope."""
    C = COL
    def dots(cx, cy, n, r=3.0, gap=11):
        return ''.join(f'<circle cx="{cx + (i%n)*gap}" cy="{cy + (i//n)*gap}" r="{r}" fill="{C["L4"]}"/>'
                       for i in range(n*n))
    parts = []
    # 1: direct sum -- two blocks side by side, budgets add
    parts.append(f'<rect x="28" y="46" width="72" height="34" rx="3" fill="none" stroke="{C["L1"]}" stroke-width="1.2"/>'
                 f'<rect x="112" y="46" width="72" height="34" rx="3" fill="none" stroke="{C["L1"]}" stroke-width="1.2"/>'
                 + dots(40, 56, 2) + dots(124, 56, 2)
                 + f'<text x="28" y="100" fill="#8FA3AC" font-size="11">direct sum: add</text>')
    # 2: tensor product -- a grid, budgets multiply
    parts.append(dots(70, 150, 3) + f'<text x="28" y="200" fill="#8FA3AC" font-size="11">tensor: multiply</text>')
    # 3: wreath -- a root, three branches, two leaves each
    x0, y0 = 330, 60
    tr = f'<circle cx="{x0}" cy="{y0}" r="4" fill="{C["L5"]}"/>'
    for k, dx in enumerate((-52, 0, 52)):
        tr += f'<line x1="{x0}" y1="{y0}" x2="{x0+dx}" y2="{y0+40}" stroke="#4E6470" stroke-width="1.1"/>'
        tr += f'<circle cx="{x0+dx}" cy="{y0+40}" r="3.4" fill="{C["L5"]}"/>'
        for ddx in (-16, 16):
            tr += f'<line x1="{x0+dx}" y1="{y0+40}" x2="{x0+dx+ddx}" y2="{y0+70}" stroke="#4E6470" stroke-width="1"/>'
            tr += f'<circle cx="{x0+dx+ddx}" cy="{y0+70}" r="2.6" fill="{C["L4"]}"/>'
    tr += f'<text x="300" y="152" fill="#8FA3AC" font-size="11">wreath: recurse &mdash; nested swaps need not commute</text>'
    parts.append(tr)
    # 4: the record -- a sqrt envelope with the measured deviations scattered inside it
    env_l, env_r, y_base = 40, 520, 300
    curve = 'M' + ' L'.join(f'{env_l + (env_r-env_l)*k/40:.1f},{y_base - 46*math.sqrt(k/40):.1f}' for k in range(41))
    pts = ''.join(f'<circle cx="{env_l + (env_r-env_l)*k/23:.1f}" cy="{y_base - 46*math.sqrt(k/23)*(1+0.28*math.sin(2.7*k)):.1f}" '
                  f'r="2.6" fill="{C["L1"]}"/>' for k in range(24))
    parts.append(f'<path d="{curve}" fill="none" stroke="{C["L3"]}" stroke-width="1.4" stroke-dasharray="4 3"/>' + pts
                 + f'<text x="40" y="326" fill="#8FA3AC" font-size="11">record: deviation against &radic;budget</text>')
    return ('<figure class="bart"><svg viewBox="0 0 560 340" xmlns="http://www.w3.org/2000/svg" font-family="Georgia,serif">'
            + ''.join(parts) + '</svg><figcaption>The three compositions and the record envelope.</figcaption></figure>')



NEW = [
 dict(cid='B208', a='L4', b='L5',
      hero='A record moves no faster than twice the square root of the weight.',
      eq='τ̇&sup2; &le; 4gS,&nbsp; S = Tr[(C(I&minus;C))&#8315;&sup1;]',
      mathc='g = &frac12;&#8214;P&#775;&#8214;&sup2; &middot; equality &hArr; P&#775; &prop; [P,[P,F]] &middot; F = EWE&dagger;, W = &minus;(C(I&minus;C))&#8315;&sup1;',
      cap="the offset's rate is bounded by the weight between and the cut's sensitivity",
      say='The offset is the log-odds of a cut, and its rate is the Hilbert&ndash;Schmidt inner product of the velocity with the projected gradient of the offset. The bound is therefore Cauchy&ndash;Schwarz and nothing else: for an orthogonal projector the velocity is P-off-diagonal, so only T = [P,[P,F]] can pair with it, and &#8214;T&#8214;&sup2; = 2S. Two preparations sit on it, in opposite directions &mdash; the two signs of the alignment.',
      carry='A smooth family of orthogonal projectors on &#8450;&#8319;, an isometry E onto the region, C = E&dagger;PE with 0 &lt; C &lt; I, and g = &frac12;&#8214;P&#775;&#8214;&sup2;.',
      check='Differentiating P&sup2; = P makes P&#775; P-off-diagonal; W = &minus;(C(I&minus;C))&#8315;&sup1; is a function of C and commutes with it.',
      arrive='τ̇ = &lang;P&#775;,T&rang;, &#8214;T&#8214;&sup2; = 2S, and the bound with its equality case.',
      closed='Drop orthogonality (P &ne; P*) and the bound fails &mdash; B210 measures where. Equality is a separate question (B209).',
      why='τ̇ = Tr[W&#264;] = Tr[FP&#775;]. Only T = [P,[P,F]] pairs with an off-diagonal velocity, and &#8214;T&#8214;&sup2; = 2Tr[W(I&minus;C)WC] = 2S because W and C commute. Cauchy&ndash;Schwarz gives τ̇&sup2; &le; &#8214;P&#775;&#8214;&sup2;&#8214;T&#8214;&sup2; = 4gS; for P&#775; = &minus;i[H,P] one has g = &#8214;PH(1&minus;P)&#8214;&sup2;.',
      witness='&rho;<sub>&plusmn;</sub> = &frac12;(I &plusmn; &sigma;<sub>y</sub>) with H = &omega;&sigma;<sub>x</sub> has R = τ̇&sup2;/(4gS) = 1 to 1e-16 at &omega; = 0.7, t = 0.1, 0.3, 0.6, with τ̇ = &#8723;4&omega; and closed form τ<sub>&plusmn;</sub> = &#8723;2 artanh(sin 2&omega;t). The identities τ̇ = &lang;&#264;,T&rang;, &#8214;T&#8214;&sup2; = 2S and R = cos&sup2; hold to 2.3e-12 on 1,559 random instances (n = 3&hellip;7). The WPMK rank-one gap 4gS &minus; τ̇&sup2; = 4(Im b&#772;b&#775;)&sup2;/(c(1&minus;c))&sup2; is the 2&times;2 case, to 4.8e-13.',
      ref='Operator-First Atlas v5 &middot; Weight between and exit line v4, Thm 3.8 and Prop 3.9 &middot; WPMK thm:osl &middot; audit: results/scripts/sat_converse.py',
      links=[('B133','builds on'),('B209','sharpened by'),('B210','contrasts')],
      fig=fig_bound(), ext='Derived here; the identity is the Gram determinant ||P&#775;||&sup2;||T||&sup2; &minus; &lang;P&#775;,T&rang;&sup2;, whose 2&times;2 case is WPMK&rsquo;s printed gap formula.'),
 dict(cid='B209', a='L4', b='L4',
      hero='The bound is tight exactly when the velocity lies along the projected gradient.',
      eq='R = &lang;P&#775;,T&rang;&sup2; / (&#8214;P&#775;&#8214;&sup2;&#8214;T&#8214;&sup2;) = cos&sup2; &ang;(P&#775;,T)',
      mathc='two-level, transverse H, g &gt; 0: R = s<sub>y</sub>&sup2;/((1&minus;s<sub>z</sub>&sup2;)(s<sub>y</sub>&sup2;+s<sub>z</sub>&sup2;)) &middot; saturated &hArr; &nu; = &frac12; or &lang;&sigma;<sub>x</sub>&rang; = 0',
      cap='the ratio is a squared cosine, so it sees the direction of the velocity',
      say='Saturation is not a property of the census, the offset or the coupling; it is the statement that the velocity is aligned with [P,[P,F]]. In two levels with a transverse Hamiltonian the alignment is forced by the data, which is why the exhibit looks canonical rather than curated. With an oblique component it is not forced: two states with identical four data give 44/93 and 4/31.',
      carry='A state, a Hamiltonian, and the four data: census, offset, cross weight, coupling.',
      check='R is a squared cosine, so it depends on the direction of P&#775;, which the four data do not fix.',
      arrive='Saturation &hArr; alignment, and a reading of which data determine the ratio.',
      closed='The data determine the ratio when the data-fibre carries a single value: v_z = 0 (transverse), nu = 1/2, maximal coupling g = |v|^2, or a fibre with only one admissible branch. They do not in general — and an oblique H is not automatically a failure: with v = (1,0,1) at nu = 3/4, g = 1 both fibre states give R = 2/3. At n &gt;= 3 failure is generic but not universal (transverse H at nu = 1/4 gives R = (4g - |chi|^2)/(3g) for every state). All statements need g &gt; 0, 0 &lt; nu &lt; 1 and H Hermitian.',
      why='&lang;P&#775;,T&rang;&sup2; &le; &#8214;P&#775;&#8214;&sup2;&#8214;T&#8214;&sup2; is Cauchy&ndash;Schwarz with equality iff P&#775; &prop; T. The data fix C and &#8214;P&#775;&#8214;&sup2; = 2g, never the direction. For a general fixed two-level H = v&middot;&sigma;, R = (v<sub>x</sub>s<sub>y</sub> &minus; v<sub>y</sub>s<sub>x</sub>)&sup2;/(g(1&minus;s<sub>z</sub>&sup2;)) with g = |v|&sup2; &minus; (v&middot;s)&sup2;.',
      witness='At fixed data, H(&phi;) = h|&psi;&rang;&lang;&psi;<sub>&perp;</sub>| + h.c. with |h| = &omega; gives R = sin&sup2;&phi; to 2.2e-16 over a full phase circle, the four data constant to 1.1e-16. H = &sigma;<sub>x</sub>+&sigma;<sub>z</sub> with s<sub>1</sub> = (&minus;&frac14;, &radic;11/4, &frac12;) and s<sub>2</sub> = (&minus;&frac34;, &radic;3/4, &frac12;): &nu; = &frac34;, &tau; = &minus;log 3, Tr X<sub>A</sub> = 3/16, g = 31/16 for both, and R = 44/93 against 4/31. At fixed transverse H the ratio is a function of the data (201 fibres, spread 0).',
      ref='Operator-First Atlas v5 &middot; Weight between and exit line v4, Prop 3.9 &middot; audit: results/saturation_hunt.md, results/scripts/sat_converse.py',
      links=[('B60','same form as'),('B208','sharpens'),('B210','contrasted with')],
      fig=fig_alignment(), ext='B60&rsquo;s statement for the geometric tensor, carried to the offset: saturation diagnoses alignment, not a count of data.'),
 dict(cid='B210', a='L5', b='L3',
      hero='Without self-adjointness the bound fails, and S stops being a norm.',
      eq='τ̇&sup2; = 625/16 &gt; 4gS = 5009/200',
      mathc='broken step: 2S = &#8214;PFQ&#8214;&sup2; + &#8214;QFP&#8214;&sup2; &middot; sharp: τ̇&sup2; &le; 2gK, K = &#8214;&Pi;<sub>V</sub>(F*)&#8214;&sup2;, V = {X = PXQ + QXP}',
      cap='the printed proof needs an identity only orthogonal projectors satisfy',
      say='The proof needs S = &#8214;PFQ&#8214;&sup2; = &#8214;QFP&#8214;&sup2;, a fact about orthogonal projectors. Off that locus S and the norm of the off-diagonal part of F are unrelated &mdash; median discrepancy 4.1 over 300 random idempotent cases &mdash; and the bound fails. What survives is Cauchy&ndash;Schwarz against the whole velocity space V, not against the two blocks separately: their ranges are not mutually orthogonal once P &ne; P*, and the cross terms carry the constant. K is not a function of C, so no census-only functional can be sharp.',
      carry='An idempotent P (P&sup2; = P, P &ne; P*), a region E, C = E&dagger;PE, and a velocity.',
      check='The diagonal blocks of H still cancel, so only S is at risk; Q = I &minus; P.',
      arrive='An exact violation, the sharp constant, and why it cannot be read off the census.',
      closed='Sharp off the locus but not computable from the census; the best C-only repair is K &le; &#8214;[C(I&minus;C)]&#8315;&sup1;&#8214;<sub>F</sub>&sup2;, valid and loose. On the orthogonal locus K = 2S and the two agree; in the family P(c,b) with b REAL the exact constant is K = (b&#8308;+t&sup2;)/(t&sup2;&Delta;). For complex b that form fails &mdash; it can exceed &#8214;F&#8214;&sup2; &mdash; and the repair is &beta; = |b|&sup2; in place of b&sup2;.',
      why='Tr(FP&#775;) = Tr(PFQ&middot;QP&#775;P) + Tr(QFP&middot;PP&#775;Q), and &lang;F*,X&rang; over X &isin; V is maximised at X = &Pi;<sub>V</sub>(F*) with squared value &#8214;&Pi;<sub>V</sub>(F*)&#8214;&sup2;. S = Tr[(C(I&minus;C))&#8315;&sup1;] equals half of &#8214;PFQ&#8214;&sup2;+&#8214;QFP&#8214;&sup2; only when C is Hermitian and P orthogonal, because &#8214;PFQ&#8214;&sup2; = Tr[W(I&minus;C)WC] uses the adjoint structure.',
      witness='P(c,b) = [[c,b],[c(1&minus;c)/b,1&minus;c]] is idempotent, and at c = 1/5, b = 10 it is the corpus&rsquo;s A1 witness: τ̇&sup2; = 39.0625 against 4gS = 25.045, machine-checked as Fit.MThm8_fails_without_orthogonality. It is **near-extremal**: K = 122070625/6261266 = 19.4961570072, so 2gK = 39.0625001797 against 39.0625000000 &mdash; slack 9/50090128 = 1.797e-7, utilisation 1 &minus; 4.6e-9 &mdash; and 4gS understates the sharp bound by 1.5597 to eight digits, though not exactly by K/(2S) (K/(2S) = 1.5596925606 against taudot&sup2;/(4gS) = 1.5596925534). The same C = 1/5 with b = 10, 1, 0.4 gives K = 19.4962, 16.6152, 12.5.',
      ref='Operator-First Atlas v5 &middot; MTOD eq. (4) / WPMK Thm 8 &middot; FAILURES A1 &middot; audit: results/nonnormal_speed_limit.md, results/scripts/nonnormal_bound.py, nn_sharp.py',
      links=[('B23','contrasts'),('B208','contrasts'),('B91','pairs with')],
      fig=fig_break(), ext='B23&rsquo;s statement for the geometric tensor, carried to the offset, with the sharp constant and the extremal witness.'),
 dict(cid='B211', a='L3', b='L4',
      hero='Off the orthogonal locus the census has no quarter bound, and an eigenvalue is not a level.',
      eq='&lambda; = &nu;(1&minus;&nu;): every &lambda; &isin; &#8450; is attained',
      mathc='C(A) = [[A,I],[A&minus;A&sup2;,I&minus;A]] &middot; &Gamma;<sub>b</sub> = |1&minus;2&nu| = &radic;|1&minus;4&lambda;| &isin; [0,&infin;), not [0,1]',
      cap='the census survives as an algebraic-multiplicity identity and nothing more',
      say='With an idempotent cut, Y<sub>A</sub> = A &minus; A&sup2; = &nu;(1&minus;&nu;) and the eigenvalues of Y<sub>A</sub> are the image of those of A, with algebraic multiplicity; no positivity is used. But the image of &#8450; under &nu; &#8614; &nu;(1&minus;&nu;) is all of &#8450;, so there is no quarter bound to inherit: the boundary coordinate &radic;(1&minus;4&lambda;) leaves the disk, and past &lambda; = &frac14; it is imaginary. Orthogonality is what restores &lambda; &isin; [0,&frac14;] and |&Gamma;<sub>b</sub>| &le; 1. What survives opening is the algebraic-multiplicity statement, which is weaker than it sounds: a defective block can carry two counted levels and one eigenvector.',
      carry='An idempotent cut C with block A, and no positivity.',
      check='The (A,A) block of C&sup2; = C gives Y<sub>A</sub> = BE = A &minus; A&sup2;; the image of a triangle under the quadratic is again triangular.',
      arrive='Every &lambda; &isin; &#8450; attained, &Gamma;<sub>b</sub> out of the disk, and the count an algebraic-multiplicity statement.',
      closed='Sharp as stated: every &lambda; is attained by the dilation C(A) for arbitrary A, so no further restriction exists. On the orthogonal locus &lambda; &isin; [0,&frac14;] and the wall chart of B124 applies.',
      why='Schur-triangularise A: spec(A &minus; A&sup2;) = {&nu;(1&minus;&nu;)} with algebraic multiplicity. The dilation C(A) = [[A,I],[A&minus;A&sup2;,I&minus;A]] is idempotent with Y<sub>A</sub> = A&minus;A&sup2; for every A, so the achievable set is the whole image of &#8450;, namely &#8450;. And &Gamma;<sub>b</sub> = &radic;(1&minus;4&lambda;) is real only for &lambda; &le; &frac14;.',
      witness='&nu; = 2 gives C = [[2,1],[&minus;2,&minus;1]] &mdash; the corpus&rsquo;s oblique example &mdash; with Y<sub>A</sub> = &minus;2 and &Gamma;<sub>b</sub> = 3, outside the disk. &nu; = &#8531; gives Y<sub>A</sub> = [[2/9,&#8531;],[0,2/9]]: algebraic multiplicity 2, geometric 1. &nu; = &frac12; gives a scalar block for m &le; 2, but only to first order: with a Jordan block A = &frac12;I + N one gets Y<sub>A</sub> = &frac14;I &minus; N&sup2;, which is <em>not</em> scalar once N&sup2; &ne; 0 (m &ge; 3). An earlier version of this card claimed the collapse outright. The dilation is idempotent to 1.9e-14 on 200 random A through m = 4, and spec(A&minus;A&sup2;) = {&nu;(1&minus;&nu;)} to 5.0e-14. Note &Gamma;<sub>b</sub> is the modulus |1&minus;2&nu| = &radic;|1&minus;4&lambda;|; the complex root carries a branch (&nu; = (1&minus;i&radic;3)/2 gives &lambda; = 1 and root i&radic;3).',
      ref='Operator-First Atlas v5 &middot; Weight between and exit line v4, Thm 4.1 &middot; audit: results/scripts/nn_census.py, results/wall_exact.md',
      links=[('B5','pairs with'),('B76','pairs with'),('B124','contrasts')],
      fig=fig_census_range(), ext='The range statement behind Thm 4.1: the census survives opening, but only as a statement about algebraic multiplicity, and the boundary coordinate is not confined to the disk.'),
]

NEW.append(dict(cid='B212', a='L4', b='L5',
      hero='One system&rsquo;s budget is many systems&rsquo; law: copies compose, and the record is priced.',
      eq='budget(A &#8862; B) = budget(A) + budget(B) &middot; budget(A &otimes; B) = budget(A)&middot;budget(B) &middot; budget(A &#8768; S<sub>m</sub>) = budget(A)<sup>m</sup>&middot;m!',
      mathc='record: deviation = O(&radic;budget) at the budget&rsquo;s own constant &middot; nested swaps need not commute',
      cap='the split that reads one system also says how many combine, and how much a finite record can support',
      say='Every card here measures one system and splits its reading into a budget and a signed form. A reader crossing from one system to many needs two things the Atlas does not yet say in one place, and they are the same split twice. Built from copies, the books compose: budgets add under a direct sum, multiply under a tensor product, and recurse under a wreath product, where nested swaps need not commute, so the recursion is not a power. Built as a finite record rather than an exact object, the same pair prices the noise: the budget is the count, the signed form the deviation, and a claimed effect is a statement about that pair and not about the picture. The optical reading is the same law at an interface: two media compose, the rule is Snell&rsquo;s &mdash; a matched-load condition, kinematic and not dynamical &mdash; which is why it appears unchanged on both sides of the wave&ndash;particle line.',
      carry='A system presented as copies &mdash; a direct sum, a tensor product, or m permuted copies &mdash; or as a finite record of N trials.',
      check='Which composition it is; and for a record both numbers, the budget and the deviation, never one alone. Check first whether nested swaps commute: when the copies are only isomorphic they do not.',
      arrive='The composed budget and the composed signed form, hence the composed inequality; or the significance of the deviation against that budget, hence whether the effect is structural.',
      closed='Stated for identical copies. For copies that are merely isomorphic the recursion survives and the order does not: a group order is not the product of its parts&rsquo; orders.',
      why='Under a direct sum the books add term by term; under a tensor product the energy multiplies and the misses multiply (B148); under a wreath product the copies are permuted, so the composition is the recursion |A<sub>k</sub>| = |A<sub>k&minus;1</sub>|<sup>m</sup>&middot;m! and not a power. For a record the budget is the count and the signed form the deviation, so an effect is the pair.',
      witness='Four failures this card was written from. A tree of words: 937 = 1 + 6 + 30 + 150 + 750, symmetry A<sub>3</sub> &#8768; S<sub>6</sub> with |Aut| = 6!&middot;120<sup>186</sup> (186 = 31&middot;6, 31 = 5&middot;6+1) &mdash; a recursion, not a power. A boost reordered: two steps commute, so the scalar endpoint is blind; ABA is the shortest order-sensitive word, defect &minus;(cosh s &minus; 1)&middot;sinh r&middot;sinh t. A gap table: a 3&times;3 table is not a summary of a chain &mdash; the deviations change sign in 24 of 31 gaps, so the agreement is a finite-record effect. One spectrum, many graphs: closed walks are traces, so a shared spectrum forces them; even A, Q, L, total walks and all simple cycles leave nine-vertex pairs undecided, and only induced subgraphs separate the last.',
      ref='Operator-First Atlas v6 &middot; composes B148, B184, B186, B193 &middot; record half B120 &middot; optical half B30 and B175 &middot; written after eight independent readers of v5 each recorded where the map stopped',
      links=[('B184','builds on'),('B148','builds on'),('B120','pairs with'),('B193','pairs with')],
      fig=fig_composition(),
      ext='The composition identities are the standard laws of direct sums, tensor products and wreath products and are not claimed as new. What is claimed is that these three and the finite-record pair are one card, which is where eight readers stopped.'))

for n in NEW:
    heroes[n['cid']] = n['hero']
    route[n['cid']] = (n['a'], n['b'])
for _n in NEW:
    assert f'<article class="card" id="{_n["cid"]}">' not in s, (
        f'{_n["cid"]} already present in the source - this generator expects the v4 original, '
        f'not its own output (running it on v5 would duplicate the new cards)')
body = ''.join(card(grade='theorem', **n) for n in NEW)
anchor = '</article>\n<div id="web"'
assert s.count(anchor) == 1
s = s.replace(anchor, '</article>\n' + body + '<div id="web"')

toc = ''.join(f'<a href="#{n["cid"]}" class="toc-it"><b style="color:{COL[n["a"]]}">{n["cid"]}</b>'
              f'<span class="rt">{n["a"]}&rarr;{n["b"]}</span>'
              f'<span class="g" style="color:#79C089">theorem</span>'
              f'<span class="h">{n["hero"]}</span></a>\n' for n in NEW)
i = s.index('<a href="#B207" class="toc-it">')
j = s.index('</a>', i) + 4
s = s[:j] + '\n' + toc + s[j:]


N_ALL = 207 + len(NEW)
s = s.replace('<span>207 bridges</span>', f'<span>{N_ALL} bridges</span>')
s = s.replace('<span>207 cards</span>', f'<span>{N_ALL} cards</span>')
s = s.replace('color:#79C089">149 theorem', f'color:#79C089">{149+len(NEW)} theorem')
s = s.replace('<div class="imp">',
              '<p class="deck" style="font-size:15px;margin-top:16px">Every bridge here is my own work. '
              'Where a result is already known and was reinvented, the prior source is named in the '
              'card&rsquo;s reference; where nothing is named, the result is mine.</p>\n<div class="imp">', 1)

# --- make every TOC entry agree with its card: hero markup, route and grade
# (the v4 original drops subscripts in two TOC heroes: B176 'w/T_H' and B198 'a_p^2')
_toc_fixes = 0
for _m in re.finditer(r'<article class="card" id="(B\d+)">(.*?)</article>', s, re.S):
    _cid, _body = _m.group(1), _m.group(2)
    _h = re.search(r'<p class="bhero">(.*?)</p>', _body, re.S)
    _r = re.search(r'<span class="broute">(.*?)</span>', _body)
    _g = re.search(r'<span class="bgrade ([A-Z])">', _body)
    _t = re.search(r'(<a href="#%s" class="toc-it">)(.*?)(</a>)' % _cid, s, re.S)
    if not (_h and _r and _g and _t):
        continue
    _new = (f'{_t.group(1)}<b style="color:{COL[route[_cid][0]]}">{_cid}</b>'
            f'<span class="rt">{_r.group(1)}</span>'
            f'<span class="g" style="color:{GRADE_COL[_g.group(1)]}">{GRADE_TXT[_g.group(1)]}</span>'
            f'<span class="h">{_h.group(1).strip()}</span>{_t.group(3)}')
    if _new != _t.group(0):
        s = s[:_t.start(0)] + _new + s[_t.end(0):]
        _toc_fixes += 1
print('TOC entries resynced to their cards:', _toc_fixes)

# --- the embedded "closing plate" graph
m = re.search(r'srcdoc="(.*?)"\s*></iframe>', s, re.S)
inner = html.unescape(m.group(1))
mm = re.search(r'(\w+)\s*=\s*(\{.*?\})\s*;\s*(?:const|var|let)\s+L\s*=', inner, re.S)
d = json.loads(mm.group(2))
base = len(d['nodes'])
for k, n in enumerate(NEW):
    d['nodes'].append({"n": base+1+k, "src": n['a'], "dst": n['b'], "grade": "T", "hero": html.unescape(n['hero'])})
    d['have'].append(base+1+k)
for k, n in enumerate(NEW):
    for tgt, rel in n['links']:
        d['links'].append({"a": base+1+k, "b": int(tgt[1:]), "v": rel})
d['stats']['bridges'] = len(d['nodes'])
d['stats']['internal'] = sum(1 for n in d['nodes'] if n['src']==n['dst'])
d['stats']['crossing'] = sum(1 for n in d['nodes'] if n['src']!=n['dst'])
d['stats']['links'] = len(d['links'])
d['stats']['joins'] = len({(n['src'],n['dst']) for n in d['nodes']})
d['stats']['grades']['T'] = sum(1 for n in d['nodes'] if n['grade']=='T')
inner2 = inner[:mm.start(2)] + json.dumps(d) + inner[mm.end(2):]
s = s[:m.start(1)] + html.escape(inner2, quote=True) + s[m.end(1):]
print('graph patched:', d['stats'])

# --- the four-field reference split, for the cards that name no paper
import json as _json
PROV = _json.load(open('results/atlas/prov_fields.json'))
STATUS_TXT = {'A': 'own discovery &mdash; nothing earlier known to me',
              'B': 'own discovery; the same result is known and was rediscovered &mdash; source named',
              'C': 'own discovery, cross-referenced to another of my papers',
              'D': 'own discovery &mdash; test gate moved to the witness',
              'E': 'own discovery; an earlier source is named but not identified',
              'F': 'imported &mdash; the card itself names it as the source&rsquo;s'}

def refblock(f):
    bits = []
    def span(label, val):
        return (f'<span style="color:#4E6470">{label}</span> <b style="font-weight:400">{val}</b>')
    bits.append(span('paper', f['paper'] or '&mdash;'))
    bits.append(span('plate', f['plate']))
    bits.append(span('method', f['method']))
    bits.append(span('prior source', f['third'] or '&mdash;'))
    bits.append(span('status (audit)', STATUS_TXT[f['status']]))
    if f.get('self'):
        bits.append(span('in the card&rsquo;s own words', f['self']))
    return ' <span style="color:#4E6470">&middot;</span> '.join(bits)

for cid, f in PROV.items():
    ai = s.find(f'<article class="card" id="{cid}">')
    assert ai > 0, cid
    aj = s.find('</article>', ai)
    seg = s[ai:aj]
    m = re.search(r'<div class="srcrow ref">(.*?)</div>', seg, re.S)
    assert m, cid
    old = m.group(1)
    new = (f'<span title="{html.escape(re.sub(chr(60)+chr(94)+chr(62)+"+", " ", old))}">' + refblock(f) + '</span>')
    seg2 = seg[:m.start(1)] + new + seg[m.end(1):]
    if f.get('tag'):
        wm = re.search(r'<span class="lab">Witness</span><div class="srcrow">(.*?)</div>', seg2, re.S)
        if wm:
            wit = wm.group(1).rstrip()
            add = (f'<br><span style="color:#4E6470">Test gate</span> '
                   f'<b style="font-weight:400">{f["tag"]}</b>&nbsp;&mdash; an internal gate identifier, kept '
                   f'here rather than in the reference.')
            seg2 = seg2[:wm.start(1)] + wit + add + seg2[wm.end(1):]
    s = s[:ai] + seg2 + s[aj:]
print('ref blocks rewritten:', len(PROV))

open(DST, 'w', encoding='utf-8').write(s)
print('written', DST, len(s), 'bytes')
