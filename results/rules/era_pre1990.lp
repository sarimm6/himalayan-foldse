% FOLD-SE model era_pre1990: 5 rules, 31 literals, trained on 1798 rows (ratio=0.5, tail=0.005)
success(X,'yes') :- not nationality(X,'UK'), host(X,'Nepal'), not nationality(X,'Canada'), not nationality(X,'Netherlands'), not nationality(X,'other'), not commercial_route(X,'yes'), not nationality(X,'Yugoslavia'), not nationality(X,'S Korea'), not season(X,'summer'), not nationality(X,'France'), peak_height_m(X,N1), N1>6395.0, N1=<6985.0, team_size(X,N2), N2=<12.0, hired_staff(X,N3), not(N3>9.0), year(X,N4), N4>1969.0, N4=<1974.0.
success(X,'yes') :- not nationality(X,'UK'), host(X,'Nepal'), not nationality(X,'Netherlands'), not nationality(X,'S Korea'), not nationality(X,'Canada'), commercial_route(X,'yes'), peak_height_m(X,N1), N1>6344.0, N1=<6985.0, team_size(X,N2), not(N2>13.0).
success(X,'yes') :- peak_height_m(X,N1), N1=<6344.0, not ab1(X,'True').
success(X,'yes') :- oxygen_used(X,'yes'), not host(X,'China'), year(X,N4), not(N4=<1974.0).
ab1(X,'True') :- region(X,'Kangchenjunga-Janak'), commercial_route(X,'').
