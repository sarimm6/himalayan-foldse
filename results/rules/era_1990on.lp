% FOLD-SE model era_1990on: 3 rules, 10 literals, trained on 9560 rows (ratio=0.5, tail=0.005)
success(X,'yes') :- oxygen_used(X,'yes').
success(X,'yes') :- not oxygen_used(X,'yes'), commercial_route(X,'yes'), peak_height_m(X,N1), N1=<7126.0, not ab1(X,'True').
ab1(X,'True') :- season(X,'spring'), not nationality(X,'Sweden'), not nationality(X,'Russia'), not nationality(X,'New Zealand'), year(X,N2), N2>2006.0, N2=<2019.0.
