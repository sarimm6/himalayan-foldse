% FOLD-SE model era_1970-1989: 3 rules, 14 literals, trained on 1479 rows (ratio=0.5, tail=0.005)
success(X,'yes') :- not nationality(X,'UK'), not host(X,'India'), not nationality(X,'Canada'), not commercial_route(X,'yes'), not nationality(X,'Yugoslavia'), season(X,'spring'), peak_height_m(X,N1), N1>6395.0, N1=<7010.0, team_size(X,N2), not(N2>20.0), year(X,N3), N3>1971.0, N3=<1987.0.
success(X,'yes') :- peak_height_m(X,N1), N1=<6344.0.
success(X,'yes') :- oxygen_used(X,'yes'), not host(X,'China').
