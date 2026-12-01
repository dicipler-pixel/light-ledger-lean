#!/bin/bash
# LMFDB-scope keyword scan over the whole repository text tree.
EXCL='--glob=!.git --glob=!.ultramath --glob=!.scratch --glob=!.skill --glob=!*.pdf --glob=!*.png --glob=!*.jpg'
kws=(
 "number field" "quadratic field" "cubic field" "quartic field" "cyclotomic"
 "zeta_3" "ζ_3" "ζ3" "Q(ζ" "class number" "class group" "ring of integers"
 "ramification" "ramified" "unramified" "splits completely" "split completely"
 "splitting field" "Galois group" "Galois" "Kronecker" "Hilbert class"
 "elliptic curve" "j-invariant" "congruent number" "Mordell" "BSD" "Sha"
 "modular form" "newform" "Hecke" "L-function" "L(s," "Dirichlet L"
 "Dirichlet character" "quadratic character" "Legendre symbol" "Jacobi symbol"
 "Ramanujan sum" "Gauss sum" "Artin representation" "abelian variety"
 "genus 2" "genus-2" "Maass" "Bianchi" "Hilbert modular" "automorphic"
 "ideal class" "fundamental unit" "regulator" "discriminant of" "p-adic"
]
for k in "${kws[@]}"; do
  n=$(rg -c -i -F "$k" $EXCL . 2>/dev/null | wc -l)
  tot=$(rg -i -F "$k" $EXCL . 2>/dev/null | wc -l)
  printf '%-24s files=%-4s hits=%-6s\n' "$k" "$n" "$tot"
done
