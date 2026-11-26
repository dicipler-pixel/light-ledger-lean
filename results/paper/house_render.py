#!/usr/bin/env python3
"""Render an audit Markdown document in the house style of the papers.

The look is not reimplemented: the <style> block, the font <link>s and the MathJax
configuration are lifted verbatim out of the paper's own HTML at build time, and the
script asserts afterwards that the stylesheet in the output is byte-identical to the
paper's.  Restyle the paper, re-run this, and the audit documents follow.

Markdown is parsed by mistune; only the presentation is post-processed (tables and
quotations get the paper's panel classes, [T]/[L]/[V]/[R]/[C] become the grade chips).

Usage:  python3 results/paper/house_render.py DOC.md [DOC2.md ...] [--source PAPER.html]
"""
import html, os, re, sys, mistune

PAPER = "attachments/we-are-going-to-vt2t/weight_between_exit_line_v4 (1).html"
args = sys.argv[1:]
if "--source" in args:
    i = args.index("--source"); PAPER = args[i + 1]; del args[i:i + 2]

paper = open(PAPER, encoding="utf-8").read()
STYLE = re.search(r"<style>.*?</style>", paper, re.S).group(0)
MATHJAX_CFG = re.search(r"<script>\s*window\.MathJax=.*?</script>", paper, re.S).group(0)
FONTS = "\n".join(re.findall(r"<link[^>]*fonts[^>]*>", paper))
MATHJAX_SRC = re.search(r'<script src="https://cdnjs[^"]*"[^>]*></script>', paper, re.S).group(0)

md_parser = mistune.create_markdown(plugins=["table"], escape=False)

CHIP = re.compile(r"\[(T|L|V|R|C)\]")
def chip_html(m):
    g = m.group(1)
    cls = {"V": "g v", "C": "g c"}.get(g, "g")
    return f'<span class="{cls}">{g}</span>'

def present(body):
    """Post-process the rendered HTML into the paper's component classes."""
    parts = re.split(r"(<pre>.*?</pre>)", body, flags=re.S)
    for k, part in enumerate(parts):
        if part.startswith("<pre>"):
            continue                                     # leave code alone
        part = CHIP.sub(chip_html, part)
        parts[k] = part
    body = "".join(parts)
    body = body.replace("<table>", '<div class="tablewrap"><table>').replace("</table>", "</table></div>")
    body = re.sub(r"<blockquote>\s*<p>(.*?)</p>\s*</blockquote>",
                  r'<div class="thm">\1</div>', body, flags=re.S)
    body = body.replace("<blockquote>", '<div class="thm">').replace("</blockquote>", "</div>")
    n = [0]
    def numbered(m):
        n[0] += 1
        txt = re.sub(r"^\d+\.\s*", "", m.group(1))
        return f'<h2><span class="n">{n[0]}</span>{txt}</h2>'
    body = re.sub(r"<h2>(.*?)</h2>", numbered, body, flags=re.S)
    body = re.sub(r"<h1>.*?</h1>", "", body, flags=re.S)          # the hero carries the title
    body = re.sub(r"<hr\s*/?>", '<div class="ornament"><span></span></div>', body)
    body = re.sub(r"<li><p>(.*?)</p></li>", r"<li>\1</li>", body, flags=re.S)
    return body

for path in args:
    src = open(path, encoding="utf-8").read()
    title = re.match(r"#\s+(.*)", src).group(1).strip()
    lead = ""
    for para in [p.strip() for p in src.split("\n\n")[1:]]:
        if para.startswith("#") or para.startswith("|") or para.startswith("```"):
            continue
        lead = re.sub(r"[*`>]", "", " ".join(para.split()))[:180]
        if lead:
            break
    body = present(md_parser(src))
    page = f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
{FONTS}
{MATHJAX_CFG}
{MATHJAX_SRC}
{STYLE}
<main>
<header class="hero"><div>
  <div class="eyebrow">Opened matter · the audit</div>
  <h1>{html.escape(title)}</h1>
  <div class="ornament"><span></span></div>
  <p class="lede">{html.escape(lead)}</p>
  <div class="byline">JEROMIE BEASLEY · AUDIT RECORD</div>
</div>
<div class="abstract">
  <h2><span class="n">§</span>How to read this</h2>
  <p class="evidence">Typeset in the house style of the papers: the stylesheet, the four font
  families and the MathJax configuration are copied from the v4 page of
  <em>The Weight Between and the Exit Line</em> at build time, and the build asserts the
  stylesheet is byte-identical to the paper's. Mathematics is TeX between <code>$…$</code>.</p>
</div>
</header>
<div class="col">
{body}
</div>
<footer>THE LEDGER · AUDIT · {html.escape(os.path.basename(path))}</footer>
</main></html>"""
    out = os.path.splitext(path)[0] + ".html"
    open(out, "w", encoding="utf-8").write(page)
    got = re.search(r"<style>.*?</style>", page, re.S).group(0)
    assert got == STYLE, "stylesheet drifted from the paper"
    assert page.count("<div") == page.count("</div>"), "unbalanced divs"
    print(f"{out}: {len(page):>7} bytes   tables={page.count('<table')}  h2={page.count('<h2')}  "
          f"thm={page.count('class=\"thm\"')}  style identical to paper: {got == STYLE}")
