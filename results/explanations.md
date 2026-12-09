# FOLD-SE explanations (official client proof trees)

Model: `full__all` (all data, ratio=0.5, tail=0.005)

```prolog
success(X,'yes') :- oxygen_used(X,'yes').
success(X,'yes') :- not oxygen_used(X,'yes'), commercial_route(X,'yes'), peak_height_m(X,N1), N1=<7126.0, not ab1(X,'True').
ab1(X,'True') :- season(X,'spring'), not nationality(X,'Sweden'), not nationality(X,'Russia'), no_hired_staff(X,'no'), year(X,N2), N2>1983.0, N2=<2019.0.
```

## 1953 British Everest expedition (first ascent)
`EVER53101` Everest 1953 spring, UK; actual: **yes**, predicted: **yes**

```
{'oxygen_used': 'yes', 'commercial_route': 'yes', 'peak_height_m': 8849.0, 'season': 'spring', 'nationality': 'UK', 'no_hired_staff': 'no', 'year': 1953.0}
success(X,'yes') does hold because
	the value of oxygen_used is 'yes' which should equal 'yes' does hold 

```

## A 2019 spring Everest expedition
`EVER19101` Everest 2019 spring, Nepal; actual: **yes**, predicted: **yes**

```
{'oxygen_used': 'yes', 'commercial_route': 'yes', 'peak_height_m': 8849.0, 'season': 'spring', 'nationality': 'Nepal', 'no_hired_staff': 'no', 'year': 2019.0}
success(X,'yes') does hold because
	the value of oxygen_used is 'yes' which should equal 'yes' does hold 

```

## A winter expedition on an 8000 m peak without oxygen
`ANN180401` Annapurna I 1980 winter, Japan; actual: **no**, predicted: **no**

```
{'oxygen_used': 'no', 'commercial_route': None, 'peak_height_m': 8091.0, 'season': 'winter', 'nationality': 'Japan', 'no_hired_staff': 'no', 'year': 1980.0}
success(X,'yes') does not hold because
	the value of oxygen_used is 'no' which should equal 'yes' does not hold 

success(X,'yes') does not hold because
	the value of oxygen_used is 'no' which should not equal 'yes' does hold and
	the value of commercial_route is null which should equal 'yes' does not hold and
	the value of peak_height_m is 8091.0 which should be less equal to 7126.0 does not hold 

```

## An Ama Dablam autumn expedition (commercial route, no oxygen)
`AMAD00301` Ama Dablam 2000 autumn, Italy; actual: **yes**, predicted: **yes**

```
{'oxygen_used': 'no', 'commercial_route': 'yes', 'peak_height_m': 6814.0, 'season': 'autumn', 'nationality': 'Italy', 'no_hired_staff': 'no', 'year': 2000.0}
success(X,'yes') does hold because
	the value of oxygen_used is 'no' which should not equal 'yes' does hold and
	the value of commercial_route is 'yes' which should equal 'yes' does hold and
	the value of peak_height_m is 6814.0 which should be less equal to 7126.0 does hold 
	exception ab1(X,'True') does not hold because
		the value of season is 'autumn' which should equal 'spring' does not hold and
		the value of nationality is 'Italy' which should not equal 'Sweden' does hold and
		the value of nationality is 'Italy' which should not equal 'Russia' does hold and
		the value of no_hired_staff is 'no' which should equal 'no' does hold and
		the value of year is 2000.0 which should be greater than 1983.0 does hold and
		the value of year is 2000.0 which should be less equal to 2019.0 does hold 

```

## An Ama Dablam spring expedition (commercial route, no oxygen)
`AMAD00102` Ama Dablam 2000 spring, Russia; actual: **yes**, predicted: **yes**

```
{'oxygen_used': 'no', 'commercial_route': 'yes', 'peak_height_m': 6814.0, 'season': 'spring', 'nationality': 'Russia', 'no_hired_staff': 'no', 'year': 2000.0}
success(X,'yes') does hold because
	the value of oxygen_used is 'no' which should not equal 'yes' does hold and
	the value of commercial_route is 'yes' which should equal 'yes' does hold and
	the value of peak_height_m is 6814.0 which should be less equal to 7126.0 does hold 
	exception ab1(X,'True') does not hold because
		the value of season is 'spring' which should equal 'spring' does hold and
		the value of nationality is 'Russia' which should not equal 'Sweden' does hold and
		the value of nationality is 'Russia' which should not equal 'Russia' does not hold and
		the value of no_hired_staff is 'no' which should equal 'no' does hold and
		the value of year is 2000.0 which should be greater than 1983.0 does hold and
		the value of year is 2000.0 which should be less equal to 2019.0 does hold 

```
