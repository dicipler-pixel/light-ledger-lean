#!/usr/bin/env python3
"""KnotInfo audit of knot claims in results/atlas_bridges.md.

Loads the KnotInfo table through the installed skill script and checks, over every row:
  * reciprocity of the Alexander polynomial, det = |Delta(-1)|, deg = 2g;
  * the signature_function column against roots of Delta on the unit circle;
and specific cards: square knot (B7), determinant non-uniqueness (B10),
reciprocal reduction (B51), two-bridge knots (B94), T(3,4) (B107), figure-eight (B157),
torus knots vs |sigma|/2 (B163), equal-Jones volume-different pairs (B106).
"""
import importlib.util, ast, re, sys, math, cmath
from collections import defaultdict, Counter

spec = importlib.util.spec_from_file_location("ki", ".skill/knotinfo-query/scripts/knotinfo.py")
ki = importlib.util.module_from_spec(spec); spec.loader.exec_module(ki)
ROWS, LABELS = ki.table()
print("RELEASE", ki.wheel_path()[1], "| knot rows", len(ROWS))


# ---------- polynomial parsing (KnotInfo Alexander format: '1-t+ t^2', 't^3+ t^5-t^8') ----------
TERM = re.compile(r'([+-]?)\s*(\d+)?\s*\*?\s*(t(?:\^(\d+))?)?')


def parse_poly(s):
    s = re.sub(r'\s+', '', s)
    if not s:
        raise ValueError("empty")
    co = defaultdict(int)
    pos = 0
    while pos < len(s):
        m = TERM.match(s, pos)
        if not m or m.end() == pos:
            raise ValueError("bad term at %r in %r" % (s[pos:], s))
        sign, c, tpart, e = m.groups()
        pos = m.end()
        if tpart is None and c is None:
            continue
        coeff = int(c) if c else 1
        if sign == '-':
            coeff = -coeff
        e = int(e) if e else (1 if tpart else 0)
        co[e] += coeff
    return {k: v for k, v in co.items() if v}


def poly_str(co):
    if not co:
        return "0"
    top = max(co)
    out = []
    for e in range(top, -1, -1):
        c = co.get(e, 0)
        if not c:
            continue
        if e == 0:
            out.append(("+" if c > 0 else "-") + str(abs(c)))
        else:
            body = "t" if e == 1 else "t^%d" % e
            if abs(c) != 1:
                body = "%d*%s" % (abs(c), body)
            out.append(("+" if c > 0 else "-") + body)
    s = "".join(out)
    return s[1:] if s.startswith('+') else s


def mul(a, b):
    out = defaultdict(int)
    for i, x in a.items():
        for j, y in b.items():
            out[i + j] += x * y
    return {k: v for k, v in out.items() if v}


def shift_sym(co):
    d = max(co)
    return {e + d: c for e, c in co.items()}


def is_reciprocal(co):
    d = max(co)
    a = {e: co.get(e, 0) for e in range(d + 1)}
    return all(a[e] == a[d - e] for e in range(d + 1))


def ev(co, x):
    return sum(c * x ** e for e, c in co.items())


def poly_mul_dump():
    pass


# ---------- numeric helpers ----------
def im_round(x, nd=9):
    if abs(x) < 1e-12:
        return 0.0
    return round(x, nd)


def unit_circle_roots(co, tol=1e-7):
    """distinct unit-circle roots of a real palindromic poly as angles theta in (0,pi]."""
    # reduce to u = t + 1/t: root on unit circle <=> real root of the u-polynomial in [-2,2]
    d = max(co)
    a = [co.get(e, 0) for e in range(d + 1)]
    # build u-reduction by iterated substitution, degree d//2
    up = {0: a[d // 2] if d % 2 == 0 else 0}
    # easier: work with sympy-free recursion using t^k + t^-k = P_k(u)
    # f(t)/t^g ; degree 2g with a symmetric vector a[0..2g]
    g = d // 2
    # represent in basis t^-g..t^g: coefficient of t^(j-g) is a[j]
    # write as sum_{k=0..g} c_k (t^k + t^-k) + const
    c = {}
    for j in range(0, d + 1):
        k = abs(j - g)
        c[k] = c.get(k, 0) + a[j]
    # P_0=1?  t^k+t^-k = Q_k(u), Q_0=2, Q_1=u, Q_k=u Q_{k-1}-Q_{k-2}
    Q = [{0: 2}, {1: 1}]
    for k in range(2, g + 1):
        prev, prev2 = Q[k - 1], Q[k - 2]
        cur = defaultdict(int)
        for e, v in prev.items():
            cur[e + 1] += v
        for e, v in prev2.items():
            cur[e] -= v
        Q.append({e: v for e, v in cur.items() if v})
    U = defaultdict(int)
    for k, v in c.items():
        for e, w in Q[k].items():
            U[e] += v * w
    U = {e: v for e, v in U.items() if v}
    # numeric roots of U in [-2,2]
    coeffs = [U.get(e, 0) for e in range(max(U) + 1)]
    # Durand-Kerner
    n = len(coeffs) - 1
    if n <= 0:
        return [], U
    lead = coeffs[-1]
    cs = [c0 / lead for c0 in coeffs]
    roots = [(0.4 + 0.9j) ** k for k in range(n)]
    for _ in range(200):
        new = []
        for i, r in enumerate(roots):
            p = sum(c0 * r ** k for k, c0 in enumerate(cs))
            dp = sum(k * c0 * r ** (k - 1) for k, c0 in enumerate(cs) if k)
            if abs(dp) < 1e-300:
                dp = 1e-30
            new.append(r - p / dp)
        if max(abs(a - b) for a, b in zip(new, roots)) < 1e-14:
            roots = new
            break
        roots = new
    thetas = []
    for r in roots:
        if abs(r.imag) < 1e-7 and -2 - 1e-9 <= r.real <= 2 + 1e-9:
            u = max(-2.0, min(2.0, r.real))
            th = math.acos(u / 2)
            thetas.append(th)          # theta in [0,pi]
    thetas.sort()
    # multiplicities: evaluate roots numerically from the original polynomial along the circle
    return thetas, U


def sigfunc(row):
    """parse signature_function -> list of (x, [before, mid, after], mult) with w = exp(i*pi*x)."""
    s = row.get("signature_function", "").strip()
    if not s or s.lower().startswith("show"):
        return None
    try:
        v = ast.literal_eval(s)
    except Exception:
        return None
    if v == [0]:
        return []
    return [(float(a), list(b), int(c)) for a, b, c in v]


def seifert(row):
    s = row.get("seifert_matrix", "").strip()
    if not s:
        return None
    try:
        return ast.literal_eval(s)
    except Exception:
        return None


def lt_signature(V, theta):
    """Levine-Tristram signature of the Hermitian form (1-w)V + (1-wbar)V^T at w = exp(i theta)."""
    import numpy as np
    w = cmath.exp(1j * theta)
    Vm = np.array(V, dtype=complex)
    H = (1 - w) * Vm + (1 - w.conjugate()) * Vm.T
    H = (H + H.conjugate().T) / 2
    ev = np.linalg.eigvalsh(H)
    tol = 1e-8 * max(1.0, abs(ev).max())
    return int(sum(1 for x in ev if x > tol) - sum(1 for x in ev if x < -tol))


def num(v):
    try:
        return float(re.sub(r'\s+', '', v))
    except Exception:
        return None

# ================= global convention checks over all 12,966 rows =================
def global_checks():
    bad = Counter()
    tot = Counter()
    worst = {}
    d1sign = Counter()
    for r in ROWS:
        n = r["name"]
        co = parse_poly(r["alexander_polynomial"])
        tot["rows"] += 1
        tot["recip"] += 1
        if not is_reciprocal(co):
            bad["recip"] += 1; worst.setdefault("recip", []).append(n)
        d1sign[(1 if ev(co, 1) == 1 else (-1 if ev(co, 1) == -1 else 0))] += 1
        det = int(r["determinant"])
        if abs(ev(co, -1)) != det and not (n == "0_1"):
            bad["det"] += 1; worst.setdefault("det", []).append((n, co, det))
        g = num(r["three_genus"])
        if g is not None and max(co) != 2 * int(g):
            bad["deg"] += 1; worst.setdefault("deg", []).append((n, max(co), g))
    print("\n[GLOBAL over %d rows]" % tot["rows"])
    print("  reciprocal (Delta(t) = Delta(1/t)) failures:", bad["recip"], worst.get("recip", [])[:5])
    print("  |Delta(-1)| != determinant failures:", bad["det"], worst.get("det", [])[:5])
    print("  deg Delta != 2*three_genus failures:", bad["deg"], worst.get("deg", [])[:5])
    print("  Delta(1) signs:", dict(d1sign))
    return bad


def sigfunc_vs_roots():
    """Does every jump of the signature function sit at a unit-circle root of Delta?"""
    stats = Counter()
    misses = []
    sf_bad = 0
    for r in ROWS:
        n = r["name"]
        sf = sigfunc(r)
        if sf is None:
            stats["unparsed"] += 1
            continue
        stats["parsed"] += 1
        co = parse_poly(r["alexander_polynomial"])
        thetas, U = unit_circle_roots(co)
        # roots as x = theta/pi in (0,1]
        xs = sorted({round(t / math.pi, 6) for t in thetas if t > 1e-9} | ({1.0} if abs(ev(co, -1)) < 1e-9 else set()))
        jumps = sorted(round(x, 6) for x, _, _ in sf)
        stats["sf_nonempty"] += 1 if sf else 0
        if len(jumps) != len([x for x in xs if x <= 1.0]):
            stats["count_mismatch"] += 1
            if len(misses) < 8:
                misses.append((n, r["alexander_polynomial"], jumps, xs))
        # each jump must be a root
        for x in jumps:
            th = math.pi * x
            val = abs(sum(c * cmath.exp(1j * th) ** e for e, c in co.items()))
            if val > 1e-6 * max(1.0, sum(abs(c) for c in co.values())):
                stats["jump_not_root"] += 1
                if len(misses) < 8:
                    misses.append((n, "jump not root", x, r["alexander_polynomial"]))
    print("\n[SIGNATURE FUNCTION vs UNIT-CIRCLE ROOTS]")
    print("  ", dict(stats))
    for m in misses:
        print("   e.g.", m)
    return stats

# ---------- v2: numpy root finding, no premature rounding ----------
import numpy as np


def circle_roots(co, tol=1e-6):
    """roots of the (real, palindromic) Delta on |t|=1, as x = |arg| / pi  in (0,1], with multiplicity."""
    d = max(co)
    if d == 0:
        return []
    coeffs = [co.get(e, 0) for e in range(d + 1)][::-1]
    rts = np.roots(coeffs)
    out = []
    for r in rts:
        if abs(abs(r) - 1) < tol:
            th = abs(cmath.phase(r)) if abs(cmath.phase(r)) < math.pi - 1e-12 else math.pi
            out.append(th / math.pi)
    out.sort()
    return out


def check_sigfunc_roots(tol=5e-4, verbose=5, sample_lt=None):
    stats = Counter()
    miss_pairs = []
    for r in ROWS:
        n = r["name"]
        sf = sigfunc(r)
        if sf is None:
            stats["sf_unparsed"] += 1
            continue
        stats["rows"] += 1
        co = parse_poly(r["alexander_polynomial"])
        roots = circle_roots(co)
        jumps = [x for x, _, _ in sf]
        stats["jumps"] += len(jumps)
        stats["roots"] += len(roots)
        # every jump must be a root
        for x in jumps:
            if not roots or min(abs(x - y) for y in roots) > tol:
                stats["jump_not_root"] += 1
                if len(miss_pairs) < verbose:
                    miss_pairs.append((n, "jump at x=%.6f not a Delta root" % x,
                                       "roots x=" + ",".join("%.6f" % y for y in roots)))
        # roots with no jump
        for y in roots:
            if not jumps or min(abs(y - x) for x in jumps) > tol:
                stats["root_no_jump"] += 1
                if len(miss_pairs) < verbose:
                    miss_pairs.append((n, "Delta root x=%.6f, no jump" % y,
                                       "jumps x=" + ",".join("%.6f" % x for x in jumps)))
        # multiplicity of each root vs jump size of the matching entry
        mult = Counter(round(y, 6) for y in roots)
        for x, tri, m in sf:
            close = [y for y in roots if abs(y - x) < tol]
            if close:
                stats["mult_%d" % mult[round(close[0], 6)]] += 1
                stats["jump_abs_%d" % abs(tri[2] - tri[0])] += 1
    print("\n[SIGNATURE FUNCTION vs UNIT-CIRCLE ALEXANDER ROOTS, all rows]")
    print("  ", {k: v for k, v in sorted(stats.items())})
    for m in miss_pairs:
        print("   e.g.", m)
    return stats

# ================= canonical Laurent/HOMFLY parsing and blind-pair counts =================
TERM_J = re.compile(r'([+-]?)\s*(\d+)?\s*\*?\s*(?:(1)/)?\s*(t(?:\^\(?(-?\d+)\)?)?)?')


def parse_laurent(s):
    """parse KnotInfo Jones format: 't^(-2)-t^(-1)+ 1-t+ t^2', '-1/t^5 + 4/t^6', '60 - 58*t'."""
    s = re.sub(r'\s+', '', s)
    co = defaultdict(int)
    pos = 0
    while pos < len(s):
        m = TERM_J.match(s, pos)
        if not m or m.end() == pos:
            raise ValueError("bad term at %r in %r" % (s[pos:], s))
        sign, c, inv, tpart, e = m.groups()
        pos = m.end()
        if tpart is None and c is None:
            continue
        coeff = int(c) if c else 1
        if sign == '-':
            coeff = -coeff
        if tpart is None:
            ex = 0
        else:
            ex = int(e) if e else 1
            if inv:
                ex = -ex
        co[ex] += coeff
    return {k: v for k, v in co.items() if v}


def split_top(s):
    """split a HOMFLY string into top-level signed terms, respecting parentheses."""
    out, depth, cur = [], 0, ''
    for ch in re.sub(r'\s+', '', s):
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
        if ch in '+-' and depth == 0 and cur:
            out.append(cur)
            cur = ch
        else:
            cur += ch
    if cur:
        out.append(cur)
    return out


def parse_v_poly(s):
    """polynomial in v from a string without z: '(2*v^2-v^4)' or '-v^(-2)' or '3'"""
    s = s.strip()
    if s.startswith('(') and s.endswith(')'):
        s = s[1:-1]
    co = defaultdict(int)
    for term in split_top(s):
        sign = 1
        if term[0] in '+-':
            sign = -1 if term[0] == '-' else 1
            term = term[1:]
        if not term:
            continue
        c = 1
        ex = 0
        for fac in term.split('*'):
            if fac.startswith('v^'):
                e = fac[2:]
                ex += int(e[1:-1]) if e.startswith('(') else int(e)
            elif fac == 'v':
                ex += 1
            elif fac.isdigit():
                c *= int(fac)
            elif fac == '':
                pass
            else:
                raise ValueError("bad v factor %r in %r" % (fac, s))
        co[ex] += sign * c
    return {k: v for k, v in co.items() if v}


def parse_homfly(s):
    """HOMFLY in (v,z) -> {(v_exp, z_exp): coeff}"""
    out = defaultdict(int)
    for term in split_top(re.sub(r'\s+', '', s)):
        sign = 1
        if term[0] in '+-':
            sign = -1 if term[0] == '-' else 1
            term = term[1:]
        if not term:
            continue
        zexp = 0
        vpart = None
        for fac in re.split(r'\*(?![^(]*\))', term):
            pass
        # split factors at '*' outside parentheses
        facs, depth, cur = [], 0, ''
        for ch in term:
            if ch == '(':
                depth += 1
            elif ch == ')':
                depth -= 1
            if ch == '*' and depth == 0:
                facs.append(cur); cur = ''
            else:
                cur += ch
        if cur:
            facs.append(cur)
        for fac in facs:
            if fac.startswith('z^'):
                e = fac[2:]
                zexp += int(e[1:-1]) if e.startswith('(') else int(e)
            elif fac == 'z':
                zexp += 1
            elif 'v' in fac or (fac.startswith('(')) or fac.isdigit():
                vp = parse_v_poly(fac)
                for e, c in vp.items():
                    out[(e, zexp)] += sign * c
                vpart = None
            elif fac == '':
                pass
            else:
                raise ValueError("bad homfly factor %r in %r" % (fac, s))
        if all(f.startswith('z') for f in facs):
            out[(0, zexp)] += sign
    return {k: v for k, v in out.items() if v}


def mirror_homfly(h):
    return {( -a, b): c for (a, b), c in h.items()}


def mirror_laurent(p):
    return {-e: c for e, c in p.items()}


def canon(d):
    return tuple(sorted(d.items()))


def volume(r):
    v = r.get("volume", "")
    try:
        return float(re.sub(r'\s+', '', v))
    except Exception:
        return None

# ---------- v2 parsers: Jones (with 1/t^k) and HOMFLY as a (v,z) polynomial ----------
TERM_J2 = re.compile(r'([+-]?)\s*(\d+)?\s*\*?\s*(?:(1)?\s*(/)\s*)?(t(?:\^\(?(-?\d+)\)?)?)?')


def parse_laurent(s):
    s = re.sub(r'\s+', '', s)
    co = defaultdict(int)
    pos = 0
    while pos < len(s):
        m = TERM_J2.match(s, pos)
        if not m or m.end() == pos:
            raise ValueError("bad term at %r in %r" % (s[pos:], s))
        sign, c, one, slash, tpart, e = m.groups()
        pos = m.end()
        if tpart is None and c is None:
            continue
        coeff = int(c) if c else 1
        if sign == '-':
            coeff = -coeff
        if tpart is None:
            ex = 0
        else:
            ex = int(e) if e else 1
            if slash:
                ex = -ex
        co[ex] += coeff
    return {k: v for k, v in co.items() if v}


def mulp(p, q):
    o = defaultdict(int)
    for a, ca in p.items():
        for b, cb in q.items():
            o[(a[0] + b[0], a[1] + b[1])] += ca * cb
    return {k: v for k, v in o.items() if v}


def factors_of(term):
    facs, depth, cur = [], 0, ''
    for ch in term:
        if ch == '(':
            depth += 1
            cur += ch
        elif ch == ')':
            depth -= 1
            cur += ch
        elif ch == '*' and depth == 0:
            facs.append(cur); cur = ''
        else:
            cur += ch
    if cur:
        facs.append(cur)
    return facs


def v_mono(fac):
    """a single v-factor or number -> {(v_exp,0): coeff}"""
    fac = fac.strip()
    try:
        return {(0, 0): int(fac)}
    except ValueError:
        pass
    if fac == 'v':
        return {(1, 0): 1}
    if fac.startswith('v^'):
        e = fac[2:]
        return {(int(e[1:-1]) if e.startswith('(') else int(e), 0): 1}
    raise ValueError("bad v factor %r" % fac)


def parse_v_poly(s):
    """polynomial in v only (no parentheses inside) -> {(v_exp,0): coeff}"""
    out = defaultdict(int)
    for term in split_top(s):
        sign = 1
        if term[0] in '+-':
            sign = -1 if term[0] == '-' else 1
            term = term[1:]
        if not term:
            continue
        p = {(0, 0): sign}
        for fac in factors_of(term):
            p = mulp(p, v_mono(fac))
        for k, c in p.items():
            out[k] += c
    return {k: v for k, v in out.items() if v}


def parse_homfly(s):
    out = defaultdict(int)
    for term in split_top(re.sub(r'\s+', '', s)):
        sign = 1
        if term[0] in '+-':
            sign = -1 if term[0] == '-' else 1
            term = term[1:]
        if not term:
            continue
        p = {(0, 0): sign}
        for fac in factors_of(term):
            fac = fac.strip()
            if fac.startswith('(') and fac.endswith(')'):
                q = parse_v_poly(fac[1:-1])
            elif fac == 'z':
                q = {(0, 1): 1}
            elif fac.startswith('z^'):
                e = fac[2:]
                q = {(0, int(e[1:-1]) if e.startswith('(') else int(e)): 1}
            else:
                q = v_mono(fac)
            p = mulp(p, q)
        for k, c in p.items():
            out[k] += c
    return {k: v for k, v in out.items() if v}


def mirror_homfly(h):
    return {(-a, b): c for (a, b), c in h.items()}


def mirror_laurent(p):
    return {-e: c for e, c in p.items()}


def canon(d):
    return tuple(sorted(d.items()))
