% FOLD-SE model era_2010on: 3 rules, 14 literals, trained on 4763 rows (ratio=0.5, tail=0.005)
success(X,'yes') :- oxygen_used(X,'yes').
success(X,'yes') :- peak_height_m(X,N1), N1=<7126.0, not ab1(X,'True').
ab1(X,'True') :- commercial_route(X,'no'), not nationality(X,'Nepal'), not nationality(X,'Mexico'), not season(X,'summer'), not region(X,'Annapurna-Damodar-Peri'), not nationality(X,'Japan'), hired_staff(X,N2), N2=<3.0, year(X,N3), N3=<2015.0, peak_height_m(X,N1), N1>5929.0, N1=<6893.0, team_size(X,N4), N4>1.0, N4=<7.0.
