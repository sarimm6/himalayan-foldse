% FOLD-SE model no_commercial_route: 2 rules, 6 literals, trained on 11358 rows (ratio=0.5, tail=0.005)
success(X,'yes') :- oxygen_used(X,'yes').
success(X,'yes') :- not oxygen_used(X,'yes'), not season(X,'spring'), region(X,'Khumbu-Rolwaling-Makalu'), peak_height_m(X,N1), N1=<7126.0, hired_staff(X,N2), not(N2>5.0).
