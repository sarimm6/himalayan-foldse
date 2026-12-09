% FOLD-SE model full_all: 3 rules, 10 literals, trained on 11358 rows (ratio=0.5, tail=0.005)
success(X,'yes') :- oxygen_used(X,'yes').
success(X,'yes') :- not oxygen_used(X,'yes'), commercial_route(X,'yes'), peak_height_m(X,N1), N1=<7126.0, not ab1(X,'True').
ab1(X,'True') :- season(X,'spring'), not nationality(X,'Sweden'), not nationality(X,'Russia'), no_hired_staff(X,'no'), year(X,N2), N2>1983.0, N2=<2019.0.
