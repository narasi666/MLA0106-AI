parent(john,mary).
parent(mary,alice).
parent(john,robert).

grandparent(X,Y):-parent(X,Z),parent(Z,Y).
