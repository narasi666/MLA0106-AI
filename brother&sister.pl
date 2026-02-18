male(john).
male(bob).
female(mary).
female(ann).

parent(john,bob).
parent(mary,bob).
parent(john,ann).
parent(mary,ann).

brother(X,Y):-
    male(X),
    parent(Z,X),
    parent(Z,Y),
    X\=Y.

sister(X,Y):-
    female(X),
    parent(Z,X),
    parent(Z,Y),
    X\=Y.
