% Premise-deletion probe: rootblock_full.p without add_left_cancels.
% No ATP has been run; minimality_checks.py checks an explicit finite countermodel.
fof(p_sort,axiom, ! [X] : (idx(X) => val(p(X))) ).
fof(add_sort,axiom, ! [X,Y] : ((idx(X) & idx(Y)) => idx(add(X,Y))) ).
fof(p_injective,axiom, ! [X,Y] : ((idx(X) & idx(Y) & p(X) = p(Y)) => X = Y) ).
fof(root_block_injective,conjecture,
    ! [I,R,J,T] :
      ((idx(I) & idx(R) & idx(J) & idx(T)
        & p(I) = p(J) & p(add(I,R)) = p(add(J,T)))
       => (I = J & R = T)) ).
