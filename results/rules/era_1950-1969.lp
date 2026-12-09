% FOLD-SE model era_1950-1969: 2 rules, 4 literals, trained on 265 rows (ratio=0.5, tail=0.005)
success(X,'yes') :- host(X,'Nepal'), peak_height_m(X,N1), N1=<6799.0, not ab1(X,'True').
ab1(X,'True') :- peak_height_m(X,N1), N1=<6045.0, year(X,N2), not(N2=<1965.0).
