% FOLD-SE model all_fold0_tail0.01: 2 rules, 4 literals, trained on 10222 rows (ratio=0.5, tail=0.01)
success(X,'yes') :- oxygen_used(X,'yes').
success(X,'yes') :- not oxygen_used(X,'yes'), commercial_route(X,'yes'), peak_height_m(X,N1), N1=<7126.0.
