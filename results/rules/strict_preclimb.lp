% FOLD-SE model strict_preclimb: 4 rules, 10 literals, trained on 11358 rows (ratio=0.5, tail=0.005)
success(X,'yes') :- commercial_route(X,'yes'), not ab1(X,'True').
success(X,'yes') :- not commercial_route(X,'yes'), year(X,N1), not(N1=<2016.0), team_size(X,N2), not(N2=<8.0).
success(X,'yes') :- not commercial_route(X,'yes'), peak_height_m(X,N3), N3=<6369.0.
ab1(X,'True') :- season(X,'spring'), year(X,N1), N1>2013.0, N1=<2015.0, team_size(X,N2), N2=<3.0.
