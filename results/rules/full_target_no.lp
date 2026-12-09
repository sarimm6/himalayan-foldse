% FOLD-SE model full_target_no: 2 rules, 7 literals, trained on 11358 rows (ratio=0.5, tail=0.005)
success(X,'no') :- not oxygen_used(X,'yes'), not host(X,'China'), peak_height_m(X,N1), N1>7126.0, N1=<8586.0, team_size(X,N2), not(N2>5.0).
success(X,'no') :- not oxygen_used(X,'yes'), peak_height_m(X,N1), not(N1=<8586.0).
