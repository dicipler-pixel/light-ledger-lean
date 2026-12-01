% Original hand transcription of SingerGap.rootBlockMap_injective.
% Untyped FOF encodes the two Lean types using idx/1 and val/1.
fof(p_sort,axiom, ! [X] : (idx(X) => val(p(X))) ).
fof(add_sort,axiom, ! [X,Y] : ((idx(X) & idx(Y)) => idx(add(X,Y))) ).
fof(p_injective,axiom, ! [X,Y] : ((idx(X) & idx(Y) & p(X) = p(Y)) => X = Y) ).
fof(add_left_cancels,axiom, ! [X,Y,Z] : ((idx(X) & idx(Y) & idx(Z) & add(X,Y) = add(X,Z)) => Y = Z) ).
fof(root_block_injective,conjecture,
    ! [I,R,J,T] :
      ((idx(I) & idx(R) & idx(J) & idx(T)
        & p(I) = p(J) & p(add(I,R)) = p(add(J,T)))
       => (I = J & R = T)) ).
