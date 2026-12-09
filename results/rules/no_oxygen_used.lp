% FOLD-SE model no_oxygen_used: 4 rules, 9 literals, trained on 11358 rows (ratio=0.5, tail=0.005)
success(X,'yes') :- commercial_route(X,'yes'), not ab1(X,'True').
success(X,'yes') :- not commercial_route(X,'yes'), year(X,N1), not(N1=<2016.0), hired_staff(X,N2), N2>1.0.
success(X,'yes') :- not commercial_route(X,'yes'), peak_height_m(X,N3), N3=<6369.0, year(X,N1), N1=<2012.0.
ab1(X,'True') :- hired_staff(X,N2), not(N2>0.0), peak_height_m(X,N3), not(N3=<8188.0).
