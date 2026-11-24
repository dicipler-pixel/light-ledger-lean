#!/usr/bin/env python3
"""Regenerate results/atlas_bridges.md from the Atlas v5 HTML.

The parsed Markdown is a derived artefact and used to go stale against the HTML: one tree, two
references for one card. This parses v5 (211 cards) and prints, per card, the route, grade, hero,
equation, the say/closed text and a REF line. For the 48 cards whose reference was split into four
fields, the REF line carries the four fields; for the rest it carries the original string.

Run from the repo root:  python3 results/atlas/parse_atlas.py
"""
import re, html, sys

SRC = 'results/atlas/operator_first_atlas_continuous_v5.html'
DST = 'results/atlas_bridges.md'

def clean(x):
    x = re.sub(r'<svg.*?</svg>', '', x, flags=re.S)
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', x)).split())

s = open(SRC, encoding='utf-8').read()
out = ['# The Atlas, parsed', '',
       'Generated from `results/atlas/operator_first_atlas_continuous_v5.html` by',
       '`results/atlas/parse_atlas.py`. **Do not edit by hand** — regenerate.',
       'The 48 cards whose reference was split carry `paper · plate · method · prior source · status`;',
       'the rest carry the original string.', '']
n = 0
for m in re.finditer(r'<article class="card" id="(B\d+)">(.*?)</article>', s, re.S):
    cid, body = m.group(1), m.group(2)
    n += 1
    route = clean(re.search(r'<span class="broute">(.*?)</span>', body).group(1))
    grade = clean(re.search(r'<span class="bgrade [A-Z]">(.*?)</span>', body).group(1))
    hero = clean(re.search(r'<p class="bhero">(.*?)</p>', body, re.S).group(1))
    eqm = re.search(r'<div class="e">(.*?)</div>', body, re.S)
    eq = clean(eqm.group(1)) if eqm else ''
    say = re.search(r'<p class="bsay">(.*?)</p>', body, re.S)
    closed = re.search(r'<div class="closed">(.*?)</div>', body, re.S)
    ref = re.search(r'<div class="srcrow ref">(.*?)</div>', body, re.S)
    out.append(f'## {cid} · {route} · {grade}')
    out.append('')
    out.append(f'SAY: {hero}')
    if eq:
        out.append(f'EQ: {eq}')
    if say:
        out.append(f'{clean(say.group(1))}')
    if closed:
        out.append(f'CLOSED: {clean(closed.group(1)).replace("Closed when ", "")}')
    out.append(f'REF: {clean(ref.group(1)) if ref else ""}')
    out.append('')
open(DST, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(f'wrote {DST}: {n} cards')
