% FOLD-SE model all_fold0_tail0.001: 4 rules, 12 literals, trained on 10222 rows (ratio=0.5, tail=0.001)
success(X,'yes') :- oxygen_used(X,'yes'), not ab1(X,'True').
success(X,'yes') :- commercial_route(X,'yes'), peak_height_m(X,N1), N1=<7126.0, not ab2(X,'True').
ab1(X,'True') :- host(X,'China'), year(X,N2), N2=<1992.0.
ab2(X,'True') :- season(X,'spring'), not nationality(X,'Sweden'), not nationality(X,'New Zealand'), not nationality(X,'Russia'), not no_hired_staff(X,'yes'), year(X,N2), N2>1983.0, N2=<2019.0.
