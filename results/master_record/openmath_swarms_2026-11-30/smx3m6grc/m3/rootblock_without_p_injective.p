% Premise-deletion probe: rootblock_full.p without p_injective.
% No ATP has been run; minimality_checks.py checks an explicit finite countermodel.
fof(p_sort,axiom, ! [X] : (idx(X) => val(p(X))) ).
fof(add_sort,axiom, ! [X,Y] : ((idx(X) & idx(Y)) => idx(add(X,Y))) ).
fof(add_left_cancels,axiom, ! [X,Y,Z] : ((idx(X) & idx(Y) & idx(Z) & add(X,Y) = add(X,Z)) => Y = Z) ).
fof(root_block_injective,conjecture,
    ! [I,R,J,T] :
      ((idx(I) & idx(R) & idx(J) & idx(T)
        & p(I) = p(J) & p(add(I,R)) = p(add(J,T)))
       => (I = J & R = T)) ).
