# Expert check: every learned rule against *The Himalaya by the Numbers* (2025)

One checker per rule group (main, eras, ablations) wrote a claim per rule with a data check and book evidence; two skeptics per group (citation lens, data lens) tried to refute each claim; an adjudicator settled disputes and drafted hypothesis verdicts. Book page numbers are printed pages (PDF page minus 1).

Final verdicts: partly_supported 20, supported 7, data_artifact 3, not_addressed 1 (of 31 rule claims).

## Hypotheses

**H2: partly supported.** Oxygen and commercial routes: supported. Oxygen is rule 1 of the headline model (3,298 rows, 82.8% vs 48.0%). Every failure rule needs 'no oxygen'. Removing oxygen costs the most cross-validated accuracy (-4.9 points). The book agrees (Chart O-2a; Everest 35.7% to 84.1%, printed p.207). Commercial routes enter the headline model only as the Ama Dablam SW Ridge (79% after the exception). They become the lead rule once oxygen is removed (5,767 rows, 67.9%), and Table A-2 agrees. Caveats: commercial_route is an AMCE-only flag, blank before 2005, and most of its lift is oxygen (55.3% without O2). Winter: NOT supported by the rules. No learned rule in any model contains winter, from the headline and target_no models through the 5 era models and 4 ablations down to the tail-0.001 sweep. ablations-6 even groups winter with autumn in a success rule ('not spring'), and the headline Ama Dablam rule predicts success in winter (75.7%, n=70). The data and the book do show winter lowers success. Data: 45.3% (n=342) vs 58.1% overall, and 37.2% vs 56.1% outside Ama Dablam. Book: HBN printed p.50 (PDF p.51), Table C-14, 'the probability of success in winter at 43.9 is significantly lower than in spring and autumn seasons (p=.0001)'; Chart A-7, member rate 22.2% vs a 35.2% mean (printed p.64). Why no rule picks it up: the headline model already predicts 'no' for 236 of the 342 winter rows (37.3% success). The one group it gets wrong, winter oxygen climbs on 8000ers (34 rows, 35.3% success), is below the tail=0.005 cut of about 57 rows.

**H3: partly supported.** The rules' content clearly differs. The pre-1990 models are height-and-pocket models: a low-peak rule (6,344 m or lower), narrow 6,396-6,985 m pockets with nationality lists and year windows, and oxygen only after 1974 and outside China. They predict 'yes' for only 16-19% of rows, so failure is effectively the default. The 2010on model puts oxygen first (87.6%) plus a bare 7,126 m cut (Ama Dablam, Himlung), with failure only for small 2010-15 pockets. Base rates are 46.0% vs 63.7%, and FOLD-SE cross-validated F1 is 0.28 pre-1990 vs 0.83 from 2010 on. The book describes the same shift: member rates rise from 21.4% to 40.9% (Table A-1), and Chart A-10 shows 'the increasing success of commercial climbing since the mid-1980s'. But the core overlaps: low peaks succeed and oxygen helps in both. The transfer test also shows the 2010on model reaching balanced accuracy 0.606 on pre-1990 rows, above the pre-1990 model's own cross-validated 0.542. So the pre-1990-specific pockets are mostly fitted noise. What really differs is the weight of oxygen and the commercial routes, and how predictable the outcome is, not a wholly different mechanism. (The transfer and in-era scores use different protocols, so compare them loosely.)

**H4: supported.** Several suspicious rules expose leakage or recording artifacts. (1) oxygen_used is realised during the climb. Among failed 8000er teams, recorded O2 rises from 0.8% for teams that turned back below 80% of the height to 46% for those above 95%. Removing oxygen_used, hired_staff and no_hired_staff (strict_preclimb) costs 5.3 points of FOLD-SE cross-validated accuracy (-2.5 for XGBoost). (2) The Everest no-oxygen failure rule includes 132 rows from the 2014 and 2015 disaster seasons, all failed, and strict_preclimb learns an exception just for spring 2014-15 (ablations-11). (3) Missing-value artifacts: a missing hired_staff passes not(N2>0) in 53 of the Everest blocks (ablations-4), and commercial_route='' is tested directly in eras-4. (4) One blocked row (MARD67001) has an inconsistent outcome (TERMREASON success, SUCCESS1=F). (5) Trekking peaks are recorded selectively after designation, but only 16-30% of the low-peak rows fall in that period, and it explains about 2-5 points. Caveat: leakage inflates the oxygen effect but does not create it. Everest teams that reached 8,000 m still succeed 85.2% with O2 vs 24.0% without.

## Rule by rule

### main-1 (full__all): supported

```prolog
success(X,'yes') :- oxygen_used(X,'yes').
```

Any expedition that used supplementary oxygen (for climbing or sleeping) is predicted to succeed, with no exceptions.

*Data:* Full data (11,358 rows, base 58.1%). The body holds on 3,298 rows (29.0%) with 82.8% success, against 48.0% for oxygen_used=no (n=7,974) and 48.8% for unknown (n=86). Top peaks: Everest 1,795 (82.6%), Cho Oyu 365 (91.5%), Manaslu 348 (81.9%), Lhotse 296 (86.5%), Makalu 144 (72.2%), Kangchenjunga 102 (81.4%). Years 1922-2025, median 2011. 3,216 of these rows (97.5%) are 8000ers. Oxygen vs no oxygen by era: 1950-69 47.1% (n=34) vs 50.9%; 1970-89 60.0% (n=205) vs 43.7%; 1990-2009 80.8% (n=1,257) vs 48.7%; 2010-25 87.6% (n=1,797) vs 49.1%. On 8000ers: 83.1% vs 35.2%; on Everest: 82.6% vs 7.5%. Leakage audit using the raw HIGHPOINT field (an audit only, not a model feature): among failed 8000er expeditions, oxygen is recorded for 0.8% (4/487) of teams whose high point was at most 80% of the peak's height, but for 46.0% (286/622) of teams that got above 95%.

- HBN printed p.207 (PDF p.208), Oxygen and the 8000ers (text for Charts O-2a-b): "especially for Everest where the use of oxygen boosts the success rate from 35.7% to 84.1%" (member ascent rate (members above high camp on summit bids, 8000ers, 1990-2024)). Same direction as the rule, and a large effect. The authors call the gap 'probably very conservative' because the climbers who go without oxygen are the more experienced ones. The book covers only 8000ers in 1990-2024, but that is where almost all of the rule's rows sit (97.5% 8000ers, 93% from 1990 on).
- HBN printed p.209 (PDF p.210), Chart O-2a: "Chart O-2a: Success rates with and without supplementary oxygen for" (member ascent rate). Data labels show oxygen ahead on every 8000er: Cho Oyu 90.6 vs 70.1, Manaslu 84.6 vs 60.8, Lhotse 90.2 vs 62.2, Makalu 74.3 vs 52.5, Kangchenjunga 72.9 vs 44.5, Everest 84.1 vs 35.7. This matches the rule's top peaks and their order (Cho Oyu and Lhotse highest, Makalu lowest).
- HBN printed p.207 (PDF p.208), Oxygen and the 8000ers (Charts O-1a-b): "most commercial clients are more interested in success than climbing style" (other (share of ascents made without oxygen)). Oxygen use is concentrated among commercial clients and guides, so part of the rule's effect is really a commercial-support effect. Data: of the R1 rows, 2,424 are on commercial routes (85.2% success) and 701 are not (76.0%).

*Skeptic corrections:* All three quotes are on the cited pages, and the page numbers follow the convention: PDF p.208 has footer 'Oxygen and the 8000ers 207', and PDF p.210 has footer '209'. I checked the Chart O-2a values against the rendered chart (hbn_render/pg210-210.png). They are correct, but the checker misreads their order. It says the book's order matches the data's, 'Cho Oyu and Lhotse highest, Makalu lowest'. In the chart, Kangchenjunga is lowest with oxygen (72.9), below Makalu (74.3), and Dhaulagiri I is 75.0. In the data, Kangchenjunga is 81.4%, fifth of six, so the book's order does not match for Kang / All data_check numbers reproduce exactly with an independent pandas script (3,298 rows, 29.0%, 82.8%; oxygen_used=no 48.0% n=7,974; unknown 48.8% n=86; top peaks, years and era splits; 3,216 of 3,298 are 8000ers; 8000ers 83.1% vs 35.2%; Everest 82.6% vs 7.5%; commercial 2,424 at 85.2% vs 701 at 76.0%, plus 173 blank at 76.9%). The plain-English reading is right: oxygen used only for descent or medical care was recoded to 'no' in prep (240 rows), and R1 has no exception. One logic error is in the book comparison. The checker says Chart O-2a 'matches the rule's top peaks and their order (Cho Oyu

*Suspicious (H4):* Leakage (H4). oxygen_used records oxygen that was actually used during the climb, not what was planned. Teams that fail low never reach the altitude where oxygen is turned on, so 'no oxygen' is partly a consequence of failing. Among failed 8000er teams, recorded oxygen use rises from 0.8% for those that turned back below 80% of the summit height to 46% for those that got above 95%. Oxygen is also confounded with commercial routes and clients (HBN p.207). The real effect exists, but the rule's precision overstates what is knowable before the climb.

### main-2 (full__all): supported

```prolog
success(X,'yes') :- not oxygen_used(X,'yes'), commercial_route(X,'yes'), peak_height_m(X,N1), N1=<7126.0, not ab1(X,'True').
```

An expedition without oxygen that is on a commercial route on a peak no higher than 7126 m is predicted to succeed, unless the spring exception ab1 applies. In practice this means Ama Dablam's commercial south-west ridge.

*Data:* Before the exception, the body holds on 1,523 rows (13.4%), all on Ama Dablam (6814 m), with 75.8% success against a 58.1% base. After the exception, 1,420 rows remain at 79.3%. commercial_route=yes is set only on Everest (2,155), Ama Dablam (1,533), Cho Oyu (1,300), Manaslu (777) and Lhotse (2), so any threshold from 6814 to 8162 picks exactly the same rows. For comparison, Ama Dablam with commercial_route=no succeeds 43.6% (n=94). By season: autumn 1,216 rows (81.9%), spring 237 (44.7%), winter 70 (75.7%). Years 1958-2025, median 2011; most rows are from 1990 on. 10 rows have unknown oxygen (they pass 'not oxygen_used yes'). Ama Dablam has no blank commercial_route values.

- HBN printed p.75 (PDF p.76), Charts A-14 and A-15a-d: "Team ascent rates for Ama Dablam, Manaslu, and Everest have steadily increased to over 80%." (expedition (team) ascent rate, AMCE commercial routes since 1970). This is the book's closest measure to SUCCESS1. It agrees with the data's 75.8% (79.3% after the exception) for Ama Dablam commercial expeditions.
- HBN printed p.59 (PDF p.60), Table A-2: "Table A-2: Member ascents for Ama Dablam, Manaslu, Cho Oyu, and Everest" (member ascent rate). Ama Dablam commercial route 52.5% (4344/8268) vs non-commercial 41.5% in 1990-2024, and 49.1% vs 41.7% in 1950-89. Same direction as the data (75.9% vs 43.6%).
- HBN printed p.60 (PDF p.61), Chart A-3: "Member ascent rates for two commercial peaks, Ama Dablam at 51.9%" (member ascent rate, 1950-2024). Ama Dablam is significantly above the 37.0% mean for all peaks and is the most successful of the popular peaks, which fits a default-success rule for it.

### main-3 (full__all): partly_supported

```prolog
ab1(X,'True') :- season(X,'spring'), not nationality(X,'Sweden'), not nationality(X,'Russia'), no_hired_staff(X,'no'), year(X,N2), N2>1983.0, N2=<2019.0.
```

Blocks the Ama Dablam commercial-route success rule (main-2) for spring expeditions from 1984 to 2019 that had hired staff above base camp (or unknown), unless the team is Swedish or Russian. Those expeditions are predicted to fail.

*Data:* Rows blocked (main-2 body AND exception): 103 Ama Dablam expeditions, 1984-2019 (median 2007). They succeed 28.2%, against 75.8% for the main-2 body and a 58.1% base. 74 failed and 29 succeeded, so the exception gains 45 correct predictions. All spring main-2 rows: 44.7% (n=237) vs autumn 81.9% (n=1,216). Checking each literal within spring 1984-2019: with hired staff 28.2% (n=103) vs no hired staff 45.5% (n=66), both far below autumn. The Russia carve-out covers 7 rows (6 succeeded). The Sweden carve-out covers 2 rows, both failures, so it costs 2 rows in-sample. Spring after 2019 succeeds 77.5% (n=40, 2021-2025), which explains the 2019 upper bound. The 1983 lower bound excludes only 2 rows. Only peak: Ama Dablam, 103 rows (28.2%). 3 blocked rows are from spring 2015 (earthquake) and 2 from 2014.

- HBN printed p.65 (PDF p.66), Table A-8: "Table A-8: Member ascent rates by season for selected peaks from 1950-2024" (member ascent rate). The AMAD row gives spring 29.1% (353/1213), autumn 56.1% (4098/7306) and winter 44.9% (193/430). Same direction and a similar ratio as the data (spring 44.7% vs autumn 81.9% for Ama Dablam commercial expeditions without oxygen). This backs the season literal, which is the core of the exception.
- HBN printed p.36 (PDF p.37), Climbing Activity (Charts C-8b-e): "schedule their Ama Dablam, Cho Oyu, and Manaslu trips for the autumn season" (other (seasonal activity and operator scheduling)). Gives a mechanism: commercial operators send guides and resources to Everest in spring, so spring is Ama Dablam's off-season. This fits the exception targeting spring Ama Dablam trips with hired support. The book says nothing about the 1984-2019 window or nationality.
- HBN printed p.113 (PDF p.114), Table A-36: "Table A-36: Member ascents by citizenship from 1950-2024" (member ascent rate by citizenship, all peaks). Russia 50.7% (834/1644) is well above the 37.0% mean, which weakly fits exempting Russian teams. Sweden 36.1% (147/407) is average, so nothing supports exempting Swedish teams. The table is not specific to Ama Dablam or spring.

*Skeptic corrections:* Citation checks. Table A-8 is on PDF p.66 (footer 65) and the Ama Dablam row is exact. The p.36 quote is on PDF p.37 (footer 36). Table A-36 is on PDF p.114 (footer 113), with Russia 50.7 and Sweden 36.1 exact. The p.115 hired-staff quote is on PDF p.116 (footer 115). Problems: (1) The plain-English reading is wrong: 'hired staff above base camp (or unknown)'. no_hired_staff(X,'no') is a positive test, so a missing value would fail it. The column also has no missing values (7,976 no, 3,382 yes). (2) The reasoning contradicts itself. It says hired staff 'make little difference in spring Ama Dab / The core counts reproduce: 103 blocked rows, 29 successes and 74 failures (28.2%, net +45), years 1984-2019 with median 2007; Russia carve-out 7 rows (6 successes); Sweden carve-out 2 rows (0 successes); spring after 2019 77.5% (n=40); 3 rows from 2015 and 2 from 2014. The plain-English reading is correct: NOHIRED=F means hired staff above base camp or unknown, and ab1 applies only to main-2. Problems: (1) The literal check 'with hired staff 28.2% (n=103) vs no hired staff 45.5% (n=66)' is silently limited to non-Russian, non-Swedish teams. Over all spring 1984-2019 body rows it is 31.2% (n=11

*Suspicious (H4):* Overfitting rather than leakage. The two-country carve-out rests on tiny groups (Russia 7 rows; Sweden 2 rows, both failures, so it does not even help in-sample). The year bounds track a recent shift (spring 2021-25) and exclude 2 early rows. no_hired_staff is a during-climb field (hired staff who actually went above base camp). The real signal, spring on Ama Dablam, would survive with season alone.

### main-4 (full__target_no): partly_supported

```prolog
success(X,'no') :- not oxygen_used(X,'yes'), not host(X,'China'), peak_height_m(X,N1), N1>7126.0, N1=<8586.0, team_size(X,N2), not(N2>5.0).
```

An expedition without oxygen, not climbing from the Chinese (Tibetan) side, on a peak above 7126 m up to Kangchenjunga's 8586 m, with at most 5 members, is predicted to fail. This covers small no-oxygen teams on the high 7000ers and the 8000ers other than Everest and Tibetan Cho Oyu.

*Data:* The body holds on 1,819 rows (16.0%) with 32.1% success against a 58.1% base (67.9% fail). Top peaks: Manaslu 303 (35.6%), Dhaulagiri I 195 (33.3%), Baruntse 164 (32.9%), Lhotse 149 (34.2%), Makalu 138 (29.0%), Pumori 133 (35.3%), Annapurna I 129 (25.6%). Years 1905-2025, median 2008. The rate is stable across eras: up to 1969 25.0% (n=56), 1970-89 31.5% (n=292), 1990-2009 34.8% (n=755), 2010-25 30.0% (n=716). By height: 7127-7499 m 31.4% (n=574), 7500-7999 m 22.9% (n=188), 8000-8586 m 34.2% (n=1,057). Literal checks in the no-oxygen 7127-8586 m band: China host 53.6% (n=918, of which 888 are Cho Oyu) vs Nepal 36.4%. Outside China, teams of at most 5 succeed 32.1% vs 41.8% for larger teams (n=1,480), lower in every era. The 7126 lower bound excludes Himlung Himal (7126 m; 71.6% success without oxygen, n=225). Kangchenjunga (8586 m) is included and does better (54.1%, n=61). 34 rows with unknown oxygen and 4 with unknown team size pass the negated tests.

- HBN printed p.57 (PDF p.58), Table A-1 and Chart A-1: "higher the peak, the more difficult it is to summit" (member ascent rate by altitude band). 1950-89: 47.9% at 6000-6499 m falling to 12.5% at 8500-8850 m. 1990-2024 excluding AMCE routes: 7000-7499 m 28.6%, 7500-7999 m 12.6%, 8000-8499 m 26.8%. This supports low success in the 7127-8586 m band off the commercial routes.
- HBN printed p.207 (PDF p.208), Oxygen and the 8000ers: "the heavy use of hired on Cho Oyu, the easiest of the 8000ers" (other (qualitative statement; share of ascents without oxygen)). Supports the 'not host China' exclusion: 888 of the 918 China-host rows in this band are Cho Oyu from Tibet, where expeditions without oxygen succeed 53.6%.
- HBN printed p.114 (PDF p.115), Chart A-37a: "Teams with fewer members (3 and under) did better than larger teams" (member ascent rate by team size, 8000ers 1950-2024). This is the opposite of the rule's team_size<=5 literal, at the member level. At the expedition level the data agree with the rule (32.1% vs 41.8%, in every era). The likely reason is the measure: more members give more chances that at least one reaches the summit, while the per-member rate favours small elite alpine-style teams.

*Skeptic corrections:* All quotes are on the cited pages and the page numbers follow the convention. One small slip: Chart A-1 is on PDF p.59 (printed p.58), not p.57. Reading problems: (1) Table A-1. The quote 'higher the peak, the more difficult' describes 1950-1989 only. The checker quotes the 1990-2024 figures that exclude AMCE routes but leaves out 8500-8850 m at 37.1%. That is above the 30.4% mean outside the AMCE routes and above 7000-7499 m (28.6%). The rule's band includes Lhotse (8516) and Kangchenjunga (8586). The rule also includes the Manaslu commercial route, its top peak with 303 rows, which is exactl / All headline numbers reproduce under the official semantics. _eval_item confirms that a missing team_size passes not(N2>5). Figures: 1,819 rows, 32.1%; top peaks; eras; height bands; China host 53.6% (918, of which 888 Cho Oyu) vs not China 36.4%; small 32.1% vs large 41.8% (1,480), lower in every era; Himlung 71.6% (225 with oxygen_used=no); Kangchenjunga 54.1% (61); 34 rows with unknown oxygen and 4 with unknown team size. Problems: (1) The team-size effect sits on the 7000ers, not the 8000ers. On the 8000ers, which are 58% of the rule's rows, small vs large teams succeed 34.2% (n=1,057) vs 

*Suspicious (H4):* Partly leakage. 58% of the rows (1,057) are 8000ers, where 'no oxygen recorded' partly means the team turned back before oxygen would be used (see main-1). On the 7000ers oxygen is rarely used, so there the literal is harmless. The team-size effect reflects how SUCCESS1 is counted per expedition. The upper bound 8586 sits exactly on Kangchenjunga, which then lands on the failure side although it does better (54.1%, n=61).

### main-5 (full__target_no): supported

```prolog
success(X,'no') :- not oxygen_used(X,'yes'), peak_height_m(X,N1), not(N1=<8586.0).
```

Any expedition to a peak above 8586 m (that is, Everest) without oxygen is predicted to fail.

*Data:* The body holds on 570 rows (5.0%), all Everest, the only peak above 8586 m. Success is 7.4%, against a 58.1% base and 82.6% for Everest with oxygen (n=1,795). Years 1933-2024, median 2006. By era: 1970-89 15.0% (n=60), 1990-2009 8.4% (n=263), 2010-25 4.7% (n=236). By host: China 10.4% (n=299), Nepal 4.1% (n=271). 133 rows (23%) come from the 2014 (54) and 2015 (79) disaster seasons. All of them failed, with a median high point of 5700 m. Excluding them, success is 9.6% (n=437). Leakage audit with raw HIGHPOINT/O2TAKEN: 69.1% of the failed no-oxygen Everest teams turned back below 7900 m, vs 12.8% of the failed oxygen teams. 125 no-oxygen rows had oxygen with them but never used it. 7 rows with unknown oxygen pass the negated test.

- HBN printed p.207 (PDF p.208), Oxygen and the 8000ers (Charts O-2a-b): "especially for Everest where the use of oxygen boosts the success rate from 35.7% to 84.1%" (member ascent rate (members above high camp on summit bids, 1990-2024)). Same direction. The book's 35.7% without oxygen counts only members who already reached high camp. The rule's 7.4% is per expedition and includes teams that never got near high camp.
- HBN printed p.207 (PDF p.208), Charts O-1a-b: "and lowest for Everest as would be logically expected" (other (share of ascents made without oxygen)). Ascents without oxygen are rarest on Everest (per the curated facts, 2.4% of member ascents on the commercial routes in 1990-2024). This fits only 42 successes without oxygen among 570 expeditions.
- HBN printed p.11 (PDF p.12), Introduction: "the cessation of climbing on Everest, and in April 2015 a powerful earthquake in Nepal halted all spring climbing" (other (disaster seasons)). Explains 133 of the rule's 570 rows: the 2014 and 2015 Everest teams stopped low and were recorded as using no oxygen. This adds coverage to the rule but is not evidence of an oxygen effect.

*Skeptic corrections:* The quotes are present, but two citations are mislabelled. (1) The p.11 earthquake quote is on PDF p.12, whose footer reads 'Climbing Activity 11'. It is in the Climbing Activity chapter, not the 'Introduction'. (2) The figure of 2.4% of member ascents made without oxygen on Everest's commercial routes comes from Chart O-1b on printed p.208 (PDF p.209), not from the p.207 text cited. It is also a share of ascents, not a success rate, so it does not compare directly with '42 successes among 570 expeditions'. The comparable data figure is 42 of about 1,524 Everest successes made without oxygen,  / The main numbers reproduce: 570 rows, all Everest; 7.4% (42 successes); years 1933-2024, median 2006; eras 15.0/8.4/4.7 (11 rows before 1970 at 0%, not listed); China 10.4% (299) vs Nepal 4.1% (271); 2014 and 2015 rows all failed with median high point 5700 m; 9.6% (437) without 2014-15; 69.1% vs 12.8% turned back below 7900 m; 7 rows with unknown oxygen. Small errors: (1) The 79 rows for 2015 include 1 autumn row, so the earthquake season itself is 78 and the disaster-season total is 132, not 133. Excluding only spring 2014 and 2015 gives 9.6% (n=438), so nothing changes. (2) The suspicious_r

*Suspicious (H4):* Leakage plus disaster seasons (H4). 23% of the covered rows are the 2014 Icefall-avalanche and 2015 earthquake seasons, recorded as 'no oxygen' because the climbing stopped near base camp. More generally, no-oxygen Everest failures mostly turned back below the high camps (69%) and 125 of them carried unused oxygen. So 'no oxygen' is partly a result of failing, not a choice made before the climb. The effect is real, but its precision here is inflated.

### eras-1 (full__era_pre1990): data_artifact

```prolog
success(X,'yes') :- not nationality(X,'UK'), host(X,'Nepal'), not nationality(X,'Canada'), not nationality(X,'Netherlands'), not nationality(X,'other'), not commercial_route(X,'yes'), not nationality(X,'Yugoslavia'), not nationality(X,'S Korea'), not season(X,'summer'), not nationality(X,'France'), peak_height_m(X,N1), N1>6395.0, N1=<6985.0, team_size(X,N2), N2=<12.0, hired_staff(X,N3), not(N3>9.0), year(X,N4), N4>1969.0, N4=<1974.0.
```

Before 1990, a small team (12 members or fewer, at most 9 hired staff above base camp) on a Nepal-side peak of 6,396-6,985 m in 1970-1974, outside summer, from any nation except the UK, Canada, Netherlands, Yugoslavia, South Korea, France or 'other', succeeds.

*Data:* pre1990 rows (n=1798, base 46.0%). Covers 16 rows (0.9%); 14 of 16 succeeded (87.5%); all 16 are covered by this rule alone; years 1970-1974. 14 of 16 are Japanese university or alpine-club teams of 4-9 members. Top peaks: Baudha 2 (100%), Tukuche 2 (100%), Kanjiroba South 2 (100%), Chobuje 1 (100%), Hiunchuli 1 (100%). Without the 10 nationality exclusions the body covers 22 rows at 81.8%; the exclusions remove 4 successes and 2 failures. The same height, team and season body by 5-year bin: 1965-69 37.5% (n=8), 1970-74 81.8% (n=22), 1975-79 39.3% (n=28), 1980-84 61.6% (n=86), 1985-89 52.3% (n=88). All pre-1990 Nepal-side 6395-6985 m rows: 58.5% (n=323). Two of the excluded nations, S Korea (60%, n=100) and Yugoslavia (58%, n=38), have the highest success rates of any nation in the pre-1990 data.

- HBN printed p.57 (PDF p.58), Table A-1 / Chart A-1: "are the highest at 47.9% for the lower 6000m+ peaks and then drop steadily to 12.5% as peak height increases to 8850m" (member ascent rate, 1950-1989). Backs only the general idea that moderate heights (6500-6999 m: 40.4%) beat higher peaks. Says nothing about 1970-74, small teams or nationality.
- HBN printed p.28 (PDF p.29), regional history text: "The Japanese dominated in the Dhaulagiri-Mukut region during the first half of the 1970s." (other (activity history)). Explains why the covered rows are almost all early-1970s Japanese club teams. It describes who was climbing, not a success effect.
- HBN printed p.112-113 (PDF p.114), Table A-36: "Table A-36: Member ascents by citizenship from 1950-2024" (member ascent rate, all peaks, 1950-2024). The excluded nations are below the 37.0% all-years mean (UK 34.9, France 31.6, Netherlands 29.9, S Korea 23.2, Yugoslavia 20.2). That pooled ranking does not hold in the pre-1990 data, and the authors attribute nationality gaps to selection effects.

*Skeptic corrections:* (1) Page convention broken for Table A-36. The cite reads 'printed p.112-113 (PDF p.114)', but PDF p.114 is printed p.113 (footer 'Ascent Analysis 113'). The intro text is on PDF p.113 = printed p.112. It should read 'HBN printed p.113 (PDF p.114), Table A-36', or 'printed p.112-113 (PDF p.113-114)'. (2) The Dhaulagiri-Mukut quote (PDF p.29) is verbatim but covers only 3 of the 16 rows (Sita Chuchura, Tukuche x2). The others are Kanjiroba-Far West 7, Manaslu-Ganesh 2, Annapurna-Damodar-Peri 2, Khumbu 1, Langtang 1. For the main region the book says 'The Kanjiroba-Far West region generally has  / I agree with the verdict, but several numbers and statements are wrong. (1) There are 7 nationality exclusions, not 10. The data_check says 'Without the 10 nationality exclusions' and the reasoning says 'Ten nationality exclusions on 16 rows'. The rule has 10 negated tests in total if you also count not commercial_route yes, not summer and not(hired>9). The plain-English text and suspicious_reason correctly say 7. (2) The 5-year bins for 1975-89 leave out the rule's 'not commercial_route(X,yes)' test. The checker's 39.3% (n=28), 61.6% (n=86) and 52.3% (n=88) are reproduced only if that test is

*Suspicious (H4):* Tiny group (n=16), a narrow year window and a 7-nation exclusion list. It captures one cohort of Japanese university expeditions, not a general mechanism. hired_staff counts staff who actually went above base camp, so it is realised during the climb.

### eras-2 (full__era_pre1990): partly_supported

```prolog
success(X,'yes') :- not nationality(X,'UK'), host(X,'Nepal'), not nationality(X,'Netherlands'), not nationality(X,'S Korea'), not nationality(X,'Canada'), commercial_route(X,'yes'), peak_height_m(X,N1), N1>6344.0, N1=<6985.0, team_size(X,N2), not(N2>13.0).
```

Before 1990, a Nepal-side team of 13 members or fewer on the commercial route of a 6,345-6,985 m peak (in practice the Ama Dablam SW Ridge) succeeds, unless it is British, Dutch, South Korean or Canadian.

*Data:* pre1990 rows (n=1798, base 46.0%). Covers 22 rows (1.2%), 77.3% success, years 1961-1989, all Ama Dablam; none overlap other rules. Before 1990 commercial_route='yes' appears only on the AMCE routes (Everest 89, Cho Oyu 50, Manaslu 41, Ama Dablam 34), and 72.8% of pre-1990 rows have commercial_route missing. Ama Dablam pre-1990: commercial route 61.8% (n=34) vs non-commercial 48.3% (n=29). The 12 Ama Dablam commercial-route rows the rule leaves out: UK 7 (all failed), Canada 1 (failed), S Korea 2 (both succeeded), plus a 22-member Italian and a 16-member French team (both succeeded; excluded by the team cap).

- HBN printed p.59 (PDF p.60), Table A-2: "Segregating out the commercial routes for the 1950-1989 period does not substantially affect the member ascent rates during that earlier period" (member ascent rate (Ama Dablam 1950-1989: commercial route 49.1% vs non-commercial 41.7%)). Same direction (the SW Ridge is somewhat easier), but the authors call the pre-1990 commercial/non-commercial gap minor.
- HBN printed p.70 (PDF p.71), Charts A-12/A-13 text: "Before 1980, minimal interest was shown in the southwest ridge of Ama Dablam" (other (activity history)). Before 1990 the 'commercial route' label marks a route, not commercial expeditions. Activity on it was thin before 1980.

*Suspicious (H4):* Anachronistic proxy: before 1990, commercial_route='yes' is a retrospective route label recorded only for the AMCE routes, while most other rows are missing. So the literal works as a peak/route identifier. The nationality list (n=22) is overfit.

### eras-3 (full__era_pre1990): partly_supported

```prolog
success(X,'yes') :- peak_height_m(X,N1), N1=<6344.0, not ab1(X,'True').
```

Before 1990, expeditions to low peaks (6,344 m or lower) succeed, except those caught by the Kangchenjunga-region exception (eras-4).

*Data:* pre1990 rows (n=1798, base 46.0%). Body alone: 117 rows (6.5%), 76.9% success. After the exception: 102 rows (5.7%), 83.3% success (101 covered only by this rule), years 1949-1989. Top peaks (net): Dhampus 7 (100%), Lobuche East 7 (86%), Imjatse 6 (67%), Parchamo 6 (83%), Kwangde 5 (80%). 45 of the 102 rows are on peaks now listed as trekking peaks (86.7% success); 16 of those are in or after the peak's trekking-designation year (93.8%). Non-trekking low peaks: 80.7% (n=57). By decade: 1950s 69% (n=32), 1960s 77% (n=30), 1970s 83% (n=23), 1980s 80% (n=30).

- HBN printed p.57 (PDF p.58), Table A-1 / Chart A-1: "are the highest at 47.9% for the lower 6000m+ peaks and then drop steadily to 12.5% as peak height increases to 8850m" (member ascent rate, 1950-1989). Same direction and same period: the lowest height band is the most successful.
- HBN printed p.7 (PDF p.8), Methodology: "The Himalayan Database generally records only first ascents or unusual events such as new routes, exceptional climbs, or major accidents." (other (recording/coverage)). For trekking peaks, which make up 44% of the covered rows, the record is selective. That inflates their success rate, and the book excludes them after designation.

*Skeptic corrections:* (1) The recording-bias quote is clipped. On PDF p.8 the sentence begins 'For trekking peaks, The Himalayan Database generally records only first ascents...'. It follows directly on the rule that trekking peaks are excluded 'starting either in 1978 ... or in the year that they were subsequently added'. The selective recording therefore belongs to the designation period. Only 16 of the 102 covered rows are in or after the designation year. The other 29 trekking-peak rows predate designation and were ordinary expedition peaks then, and the book keeps them in its statistics. So 'trekking peaks, wh / The coverage numbers reproduce, but the recording-bias argument is overstated. (1) The book says trekking peaks are excluded 'starting either in 1978 ... or in the year that they were subsequently added' (HBN PDF p.8). So the selective recording applies to rows in or after the designation year: 16 of 102 rows (16%), not 45 (44%). The 29 rows on trekking peaks before designation succeed 82.8%, the same as non-trekking peaks (80.7%). Dropping the 16 post-designation rows only moves the net rate from 83.3% to 81.4% (n=86). Recording bias therefore explains about 2 points, not a meaningful part of

*Suspicious (H4):* Recording bias: trekking-peak expeditions are recorded selectively (first ascents, unusual events), and the book leaves them out of its statistics after designation.

### eras-4 (full__era_pre1990): partly_supported

```prolog
ab1(X,'True') :- region(X,'Kangchenjunga-Janak'), commercial_route(X,'').
```

Blocks the pre-1990 low-peak rule (eras-3) for Kangchenjunga-Janak region expeditions whose commercial_route field is missing. They are predicted to fail.

*Data:* pre1990 rows (n=1798, base 46.0%). Blocks 15 rows (0.8%) with 33.3% success (5/15), against 83.3% for the low-peak rows it leaves in. Years 1949-1988. Top peaks: Kotang 10 (20%; all 10 are India-host, Sikkim-side climbs), Boktoh 1 (0%), Merra 1 (0%), Mojca 1 (100%), Ombak Himal 1 (100%). Pre-1990 Kangchenjunga-Janak rows have commercial_route missing in 159 and 'no' in 16, never 'yes'. Among Kangchenjunga-Janak rows of 6,344 m or lower, the only 3 with the field recorded are 1962-63 Japanese teams (Sharphu IV, Tsisima x2), all successful. The missing-value literal exists only to carve those 3 out.

- HBN printed p.51 (PDF p.52), Table C-15: "Table C-15: Reasons for expedition termination by season for all peaks from 1950-2024" (expedition outcome (Success (Main Peak): Kangchenjunga region 53.8% vs Khumbu 63.1%, all peaks 58.8%)). The book rates the Kangchenjunga region somewhat below average. That is weak, all-era, all-height support for the region part only.
- HBN printed p.7 (PDF p.8), Methodology: "Expeditions to a few peaks entirely outside of Nepal such as Changtse and Kabru Dome are also excluded." (other (coverage)). Most of the blocked rows are India-host Sikkim-side climbs (Kotang), a population the book largely sets aside.

*Adjudication:* In practice the exception means 'Kotang fails'. Kotang is 10 of the 15 blocked rows and succeeds 2/10. Eight of those 10 are India-host; two are Nepal-host UK teams from 1953 and 1955, so the checker's 'all India-host' is wrong. The book backs Kotang being hard and keeps it in scope: HBN printed p.238 (PDF p.239), Table A-4s, 'Kotang 70 17 53 24.3' against 'All 6000ers 13887 6599 7288 47.5' (p<0.001). The literals themselves are not backed. Table C-15 (printed p.51, PDF p.52) has Kangchenjunga at 53.8%, the second-best of the seven regions. The commercial_route='' test only exists to spare three successful Japanese rows from 1962-63. The 5 blocked rows that are not Kotang succeed 3/5, so outside Kotang the exception is wrong. Verdict: a real peak-level signal reached through an artifact literal. Keep suspicious=true.

*Skeptic corrections:* (1) Table C-15 is misread. The Kangchenjunga region's 53.8% 'Success (Main Peak)' is the SECOND-HIGHEST of the seven regions. Only Khumbu (63.1) is higher; the others are Far West 46.3, Dhaulagiri 49.4, Annapurna 48.3, Manaslu 51.9 and Langtang 47.4. It falls below the all-peaks 58.8 only because Khumbu dominates that figure. The table does not support the region literal at all. (2) The Methodology bearing is wrong. The book does NOT set Kotang aside: it excludes peaks 'entirely outside of Nepal' (Kabru Dome, Changtse), but Kotang is in its statistics. Appendix A (PDF p.225, printed 224) lists / I agree with the verdict, but one stated fact is wrong. Not all 10 Kotang rows are India-host: 8 are, and 2 are Nepal-host (KOTA53101 and KOTA55101, UK teams in 1953 and 1955, both failed). So the reasoning 'Kotang from India fails' should be 'Kotang fails'. Kotang is 2/10 overall, the India-host rows 2/8 (the two 1982 Indian teams succeeded) and the Nepal-host rows 0/2. 'Most of the blocked rows are India-host' holds only narrowly: 8 of 15. The 5 non-Kotang blocked rows succeed 3/5 (Tengkoma 1949, Ombak Himal 1963, Mojca 1974), so the exception gets them wrong. The top-peak list also leaves o

*Suspicious (H4):* Uses commercial_route='' (missing, a time and recording proxy) on 15 rows. The pattern is driven by one India-host peak (Kotang, 10 rows).

### eras-5 (full__era_pre1990): partly_supported

```prolog
success(X,'yes') :- oxygen_used(X,'yes'), not host(X,'China'), year(X,N4), not(N4=<1974.0).
```

Before 1990, expeditions from 1975 on that used supplementary oxygen succeed, unless they climbed from the Chinese (Tibetan) side.

*Data:* pre1990 rows (n=1798, base 46.0%). Covers 143 rows (8.0%), 70.6% success (142 covered only by this rule), years 1975-1989. Top peaks: Everest 62 (60%), Kangchenjunga 11 (82%), Lhotse 11 (82%), Makalu 8 (88%), Dhaulagiri I 7 (71%). Oxygen-using non-China rows by period: 1950-69 46.9% (n=32), 1970-74 54.2% (n=24, mostly big Everest siege teams), 1975-79 89.5% (n=38), 1980-84 68.6% (n=51), 1985-89 59.3% (n=54). Oxygen-using China-host rows 1980-89: 30.0% (n=10) and 18.5% (n=27), almost all Everest north side. Pre-1990 8000ers: oxygen 56.1% (n=214) vs none 30.0% (n=463). 88% of pre-1990 oxygen rows are on 8000ers.

- HBN printed p.207 (PDF p.208), Chart O-2a: "especially for Everest where the use of oxygen boosts the success rate from 35.7% to 84.1%" (member success rate above high camp on summit bids, 8000ers, 1990-2024). Same direction for oxygen, but for a later era. The book gives no oxygen success comparison before 1990.
- HBN printed p.68 (PDF p.69), Chart A-11: "Only for the 8000ers has there been a steady increase since 1970, starting at about 5% in 1970 increasing to 40% after 2005" (member ascent rate by 5-year period, 8000ers). Consistent with the 1974 cut: chart labels show 8000ers at 6.5% in 1970-74 and 17.1% in 1975-79.
- HBN printed p.125 (PDF p.126), Table A-43: "Table A-43: Ascent rates for members that went above base camp and went above high camp from 1990-2024" (member ascent rate (Everest commercial routes, spring: South 58.2% vs North 47.4%)). The north (China) side does worse than the south, but the table covers 1990-2024 and Everest only. Partial support for excluding China host.

*Suspicious (H4):* oxygen_used is recorded after the fact: teams that fail low never reach the altitude where oxygen is used (in the full database O2USED is 43% among successes vs 13% among failures). This is partial outcome leakage. Oxygen is also nearly a proxy for an 8000m peak.

### eras-6 (full__era_2010on, full__era_1990on): supported

```prolog
success(X,'yes') :- oxygen_used(X,'yes').
```

Any expedition on which at least one member used supplementary oxygen (for climbing or sleeping) succeeds.

*Data:* 2010on (n=4763, base 63.7%): 1797 rows (37.7%), 87.6% success, 2010-2025. Top peaks: Everest 865 (91%), Manaslu 305 (85%), Lhotse 205 (89%), Cho Oyu 127 (94%), Makalu 92 (72%). 1990on (n=9560, base 60.4%): 3054 rows (31.9%), 84.8%, 1990-2025. Top peaks: Everest 1675 (85%), Cho Oyu 362 (91%), Manaslu 335 (83%), Lhotse 281 (88%), Makalu 130 (72%). 98% of oxygen rows are on 8000ers. 1990on 8000ers: oxygen 85.1% vs none 36.1%; on commercial routes 86.6 vs 37.8; non-commercial 79.5 vs 31.4. Everest 85.4 vs 6.6. 2010on 8000ers: 88.0 vs 24.1. Peaks under 8000 m (1990on): 71.2% (n=52) vs 57.9%.

- HBN printed p.207 (PDF p.208), Chart O-2a: "especially for Everest where the use of oxygen boosts the success rate from 35.7% to 84.1%" (member success rate above high camp on summit bids, 8000ers, 1990-2024). Same direction, same era and the same peaks (the rule's coverage is 98% 8000ers). Oxygen is higher on every 8000er in Chart O-2a.
- HBN printed p.207 (PDF p.208), Charts O-1a/b text: "most commercial clients are more interested in success than climbing style and route difficulty" (other (who uses oxygen)). Oxygen use goes with commercial clients and routes, so part of the gap is confounding. The book also says the gap is 'probably very conservative', because the climbers who go without oxygen are the more experienced ones.

*Suspicious (H4):* Possible leakage (H4): oxygen_used records oxygen actually used during the expedition, including for sleeping. Teams that turn back low never use it, so the field partly encodes how high the team got. It is also confounded with 8000m commercial expeditions.

### eras-7 (full__era_2010on): partly_supported

```prolog
success(X,'yes') :- peak_height_m(X,N1), N1=<7126.0, not ab1(X,'True').
```

From 2010 on, expeditions to peaks no higher than Himlung Himal (7,126 m) succeed, unless the small-team exception (eras-8) applies.

*Data:* 2010on rows (n=4763, base 63.7%). Body alone: 1602 rows (33.6%), 68.3%. After the exception: 1511 rows (31.7%), 70.4% (1491 not covered by the oxygen rule), years 2010-2025. Top peaks (net): Ama Dablam 869 (78%), Himlung Himal 194 (74%), Tukuche 17 (24%), Gyajikang 12 (25%), Tengkangpoche 8 (38%). Without oxygen: 7,126 m or lower 68.1% (n=1582) vs higher 27.4% (n=1384). Within the body, commercial route (Ama Dablam only) 78.9% vs non-commercial 56.3%. The 7,126 m cut is Himlung's height. Other peaks of 7,001-7,126 m do poorly (Gyajikang 25%, Ratna Chuli 14%, Saipal 0%).

- HBN printed p.68 (PDF p.69), Chart A-11: "40-50% for the 6000ers and 20-30% for the 7000ers" (member ascent rate over time by altitude class). The book also sees a step down from 6000ers to 7000ers, so it backs the low-peak part.
- HBN printed p.61 (PDF p.62), Chart A-5: "Himlung Himal and Putha Hiunchuli have the highest member ascent rates for the 7000ers and are often attempted by commercial expeditions as training peaks for the 8000ers." (member ascent rate, 1950-2024). Explains why the threshold sits exactly at Himlung: it is the easy commercial 7000er.
- HBN printed p.60 (PDF p.61), Chart A-3: "Member ascent rates for two commercial peaks, Ama Dablam at 51.9%, Cho Oyu at 40.0%, and Everest at 42.1% are significantly higher than the mean" (member ascent rate, 1950-2024). Ama Dablam is 57% of the covered rows and is singled out as significantly above average.

### eras-8 (full__era_2010on): not_addressed

```prolog
ab1(X,'True') :- commercial_route(X,'no'), not nationality(X,'Nepal'), not nationality(X,'Mexico'), not season(X,'summer'), not region(X,'Annapurna-Damodar-Peri'), not nationality(X,'Japan'), hired_staff(X,N2), N2=<3.0, year(X,N3), N3=<2015.0, peak_height_m(X,N1), N1>5929.0, N1=<6893.0, team_size(X,N4), N4>1.0, N4=<7.0.
```

Blocks the 2010-on low-peak rule (eras-7) for small teams (2-7 members) with at most 3 hired staff above base camp, on a non-commercial route of a 5,930-6,893 m peak, in 2010-2015, outside summer and outside Annapurna-Damodar-Peri, unless Nepali, Mexican or Japanese. They are predicted to fail.

*Data:* 2010on rows (n=4763, base 63.7%). Blocks 91 rows (1.9%) at 33.0% success, against 70.4% for the rows the parent rule keeps. Years 2010-2015 (13/14/11/19/21/13 per year). Top peaks: Ama Dablam 8 (50%), Kyashar 4 (0%), Tsartse 4 (0%), Tawoche 4 (0%), Ganchenpo 3 (0%). 60 of 91 rows are in Khumbu-Rolwaling-Makalu, and 70 of 91 had no hired staff above base camp (35.7% vs 23.8% with 1-3). The same body without the year, nationality and region literals: 51.8% (n=326); 2015 or earlier 43.1% (n=130), after 2015 57.7% (n=196); worst year 2014 (28%). Non-commercial routes on peaks of 7,126 m or lower: 3 or fewer hired 50.7% (n=582) vs more 77.6% (n=156). The literals that exempt Japanese and Annapurna-Damodar-Peri rows release mostly successful exploratory first ascents.

- HBN printed p.115 (PDF p.116), Chart A-37b: "teams with no hired personnel or with very low ratios (<.50) did worse on average than teams with higher ratios" (member ascent rate by hired:member ratio (Manaslu, Cho Oyu, Everest)). Same direction for the low-hired-staff part, but shown for 8000m commercial routes, not 6000m peaks.
- HBN printed p.114 (PDF p.115), Chart A-37a: "Teams with fewer members (3 and under) did better than larger teams, especially single climbers on the 8000m non-commercial routes." (member ascent rate by team size, 8000ers). Points the other way for small teams. The book's small-team advantage is for skilled alpine-style teams on 8000ers.
- HBN printed p.70 (PDF p.71), Chart A-12a text: "since 2000 that ascent rate has increased possibly due to recent emphasis on exploratory expeditions to the newly opened 6000m peaks" (member ascent rate over time, 6000ers excluding Ama Dablam). Fits the newly opened peaks (Damodar/Peri, Japanese exploratory teams) being exempted, and the rising trend fits the block being limited to 2015 or earlier.

*Adjudication:* The book studies exactly this scope: team size and hired ratio for 'the remainder of the 6000ers without the commercial route' (Charts A-40a-b). It finds no clear pattern: HBN printed p.116 (PDF p.117), 'For the sub-8000m peaks, the results are less clear.' Its only clear hired-ratio finding is limited to Manaslu, Cho Oyu and Everest (printed p.115). My data check: the core body (non-commercial 5,930-6,893 m, 2-7 members, at most 3 hired, not summer) succeeds 51.8% (n=326) from 2010 on, so predicting failure needs the 2010-15 window (43.1%, n=130; 2014 28%) plus the nationality and region exemptions. The book does not back it, and the extra literals look overfit. Keep suspicious=true.

*Skeptic corrections:* (1) The checker missed the book's passage for this exact scope. Charts A-40a-b cover team size and hired ratio for the Ama Dablam SW Ridge and 'the remainder of the 6000ers without the commercial route'. The text on PDF p.117 (printed 116) concludes: 'For the sub-8000m peaks, the results are less clear. The optimal team size and number of hired personnel employed are most likely very dependent on the particular peak.' The book's only clear hired-ratio finding (Chart A-37b) is limited to 'Manaslu, Cho Oyu, and Everest teams', and the book explicitly declines to extend it to sub-8000m peaks. So 

*Suspicious (H4):* A 14-literal exception with a nationality list, a region exemption and a year window (2010-2015) is a strong overfitting signature. hired_staff (staff who actually went above base camp) is realised during the climb, so it is partly leaky.

### eras-9 (full__era_1950-1969): supported

```prolog
success(X,'yes') :- host(X,'Nepal'), peak_height_m(X,N1), N1=<6799.0, not ab1(X,'True').
```

In 1950-1969, Nepal-side expeditions to peaks of 6,799 m or lower succeed, unless the 1966-69 small-peak exception (eras-10) applies.

*Data:* 1950-1969 rows (n=265, base 49.8%). Body alone: 108 rows (40.8%), 72.2%. After the exception: 106 rows (40.0%), 73.6%, years 1952-1969. Top peaks: Imjatse 6 (67%), Pethangtse 4 (100%), Kangchung Nup 3 (100%), Ghustang North 3 (100%), Mera Peak 3 (67%). All peaks of 6,799 m or lower: 68.4% (n=114) vs higher 35.8% (n=151). The host literal removes only 6 India-host rows (Kotang x4, Rathong, Kabru Dome), all failed. By period: 1950-54 70%, 1955-59 64%, 1960-65 81%, 1966-69 40% (n=5). 23 of 106 rows are on today's trekking peaks (78%), none after designation.

- HBN printed p.57 (PDF p.58), Table A-1 / Chart A-1: "are the highest at 47.9% for the lower 6000m+ peaks and then drop steadily to 12.5% as peak height increases to 8850m" (member ascent rate, 1950-1989). Same direction for the same early period: lower peaks are much easier (6000-6499 m 47.9%, 6500-6999 m 40.4%, vs 8000ers 12.5-16.5%).
- HBN printed p.7 (PDF p.8), Methodology: "Expeditions to a few peaks entirely outside of Nepal such as Changtse and Kabru Dome are also excluded." (other (coverage)). The non-Nepal rows the host literal removes include Kabru Dome, which the book leaves out entirely.

*Skeptic corrections:* (1) 'The host literal ... the book does not address it' is inaccurate. Of the 6 India-host rows removed (Kotang x4, Rathong, Kabru Dome), only Kabru Dome is outside the book's scope. Kotang is in Table A-4s (PDF p.239, printed 238) at 24.3%, significantly below the 47.5% mean for 6000ers (p<0.001). Rathong is listed in Appendix A (PDF p.233, printed 232). So the book indirectly backs dropping these rows as low-success peaks. (2) 'Same early period' is loose: Table A-1 covers 1950-1989, and the rule covers 1950-69. (3) Table A-1's bands start at 6,000 m, so covered peaks below 6,000 m have no b

### eras-10 (full__era_1950-1969): data_artifact

```prolog
ab1(X,'True') :- peak_height_m(X,N1), N1=<6045.0, year(X,N2), not(N2=<1965.0).
```

Blocks the 1950-69 low-peak rule (eras-9) for expeditions to very small peaks (6,045 m or lower) after 1965. They are predicted to fail.

*Data:* 1950-1969 rows (n=265, base 49.8%). Blocks 2 rows (0.8%), 0% success: KAG166101 (1966 Kagmara I, a 1-member Nepali team) and MARD67001 (1967 Mardi Himal, UK, season unknown, team size missing). All 22 earlier rows of 6,045 m or lower (1952-1965) succeeded. The codebook lists MARD67001 among the 8 rows with TERMREASON=1 (main-peak success) but SUCCESS1=F, a known recording inconsistency.

- HBN printed p.11 (PDF p.12), activity history: "From 1966 to 1968, Nepal closed its peaks to foreign expeditions." (other (history)). Explains why there are almost no 1966-68 rows. Climbs in those years were exceptional, not typical.
- HBN printed p.11 (PDF p.12), activity history: "a few unauthorized climbs of minor peaks were made within Nepal, often by American Peace Corps volunteers or trekking groups" (other (history)). The blocked rows are this kind of irregular minor-peak record, which is poorly documented.

*Skeptic corrections:* Both quotes are verbatim on PDF p.12 = printed p.11. But the bearing 'The blocked rows are this kind of irregular minor-peak record' fits only MARD67001 (a UK team, 1967). KAG166101 is a 1-member NEPALI team. The book's closure applied 'to foreign expeditions', so the 'unauthorized climbs ... by American Peace Corps volunteers or trekking groups' passage does not describe it. Also, irregular 1967-68 climbs were not uniformly failures: in the data, Mukut Himal (1967, Netherlands) and Tukuche (1968, USA) both succeeded. The verdict stands (2 rows, one with an inconsistent outcome).

*Suspicious (H4):* Tiny group (n=2), during the 1966-68 closure. One row (MARD67001) has contradictory outcome fields (TERMREASON success but SUCCESS1=F) and a missing season and team size.

### eras-11 (full__era_1970-1989): partly_supported

```prolog
success(X,'yes') :- not nationality(X,'UK'), not host(X,'India'), not nationality(X,'Canada'), not commercial_route(X,'yes'), not nationality(X,'Yugoslavia'), season(X,'spring'), peak_height_m(X,N1), N1>6395.0, N1=<7010.0, team_size(X,N2), not(N2>20.0), year(X,N3), N3>1971.0, N3=<1987.0.
```

In 1972-1987, spring expeditions of up to 20 members to 6,396-7,010 m peaks succeed, if not on a commercial route, not from the Indian side, and not British, Canadian or Yugoslav.

*Data:* 1970-1989 rows (n=1479, base 45.8%). Covers 67 rows (4.5%), 71.6% success, all covered only by this rule, years 1972-1987. Top peaks: Ama Dablam 8 (75%, non-SW-Ridge or missing route flag), Kang Guru 5 (60%), Kangtega 4 (75%), Tukuche 4 (75%), Lamjung Himal 4 (100%). All 1970-89 rows at 6,396-7,010 m: spring 62.1% (n=103) vs autumn 55.4% (n=130) vs winter 58.3% (n=24). The spring-autumn gap is about 7 points (z about 1.0, not significant). With the rule's other literals: spring 67.5% (n=77) vs autumn 53.8% (n=93). Spring at the same heights in 1970-71 and 1988-89: 31.2% (n=16). For contrast, 1990on 6000-6999 m: autumn 71.4% vs spring 46.2%.

- HBN printed p.64 (PDF p.65), Table A-8 / Chart A-8: "Overall, the spring member ascent rates are higher for the 8000m peaks except for Cho Oyu and Manaslu, and lower for the 6000m and 7000m peaks." (member ascent rate by season, 1950-2024 pooled (6000ers spring 35.5 vs autumn 50.8; 7000ers 20.8 vs 26.5)). Opposite direction for exactly the height range of the rule. The book's table pools all eras, so post-1990 Ama Dablam autumn dominates it.
- HBN printed p.57 (PDF p.58), Table A-1: "are the highest at 47.9% for the lower 6000m+ peaks and then drop steadily to 12.5% as peak height increases to 8850m" (member ascent rate, 1950-1989). Backs the moderate-height part only.

*Adjudication:* The 'contradicted' verdict used the pooled Table A-8 figures. Those are driven by the Ama Dablam SW Ridge, which this rule excludes. At comparable scope, HBN printed p.68 (PDF p.69), Table A-9b gives 'Khumbu-Makalu-Rolwaling w/o AMAD Com Rte' at spring 27.3 vs autumn 31.9. Taking that route out of the totals gives about 27.2 vs 30.2. The text adds that Annapurna-Damodar-Peri, Langtang-Jugal and Kangchenjunga-Janak 'remain significantly more favorable in the spring' for sub-8000m peaks. So on season the book is near-even and region-dependent: it neither backs nor contradicts the spring literal. Only the moderate-height band is backed (Table A-1, printed p.57). My in-era data check: with the rule's other literals, spring 71.6% (n=67) vs autumn 50.0% (n=76). Partly_supported only through the height element. The report must not say the book backs a spring advantage, and the 1972-87 window and nationality list remain overfit.

*Skeptic corrections:* 'Contradicted' rests on the pooled Table A-8 figure (6000ers spring 35.5 vs autumn 50.8), which the Ama Dablam SW Ridge dominates. The rule explicitly excludes commercial-route rows, so that figure is the wrong scope. The book's comparable-scope evidence was not cited. (a) PDF p.65 (printed 64), just before the quoted sentence: 'The overall differences between spring and autumn season are small, but when examined on a peak by peak or region by region basis, they are more significant.' (b) Table A-9b (PDF p.69, printed 68), 6000m and 7000m peaks: Khumbu-Makalu-Rolwaling without the AMAD commerc / (1) The data_check mislabels a comparison. 'With the rule's other literals: spring 67.5% (n=77) vs autumn 53.8% (n=93)' actually drops the nationality tests (z about 1.8). With all the other tests: spring 71.6% (n=67) vs autumn 50.0% (n=76), z about 2.6. Without the year window: 67.9% (78) vs 50.6% (89), z about 2.3. So the gap the rule actually uses is 14-22 points. The 7-point, non-significant gap in the suspicious_reason is the raw height band, before the rule's other conditions. (2) The contradiction comes from the Ama Dablam SW Ridge, which this rule excludes (not commercial_route yes). I

*Suspicious (H4):* Overfitting: 13 literals including a 16-year window and three nationality exclusions, for 67 rows. The spring-vs-autumn gap it exploits is about 7 points and not significant within the era.

### eras-12 (full__era_1970-1989): partly_supported

```prolog
success(X,'yes') :- peak_height_m(X,N1), N1=<6344.0.
```

In 1970-1989, expeditions to low peaks (6,344 m or lower) succeed.

*Data:* 1970-1989 rows (n=1479, base 45.8%). Covers 53 rows (3.6%), 81.1% success (52 covered only by this rule), years 1970-1989. Top peaks: Lobuche East 6 (100%), Dhampus 5 (100%), Kwangde 5 (80%), Kwangde Shar 5 (100%), Kotang 4 (50%). 27 of 53 rows are on today's trekking peaks: 92.6% success, 16 of them in or after the designation year (93.8%). Non-trekking low peaks: 69.2% (n=26).

- HBN printed p.57 (PDF p.58), Table A-1 / Chart A-1: "are the highest at 47.9% for the lower 6000m+ peaks and then drop steadily to 12.5% as peak height increases to 8850m" (member ascent rate, 1950-1989). Same direction and period.
- HBN printed p.7 (PDF p.8), Methodology: "The Himalayan Database generally records only first ascents or unusual events such as new routes, exceptional climbs, or major accidents." (other (recording/coverage)). Half the covered rows are trekking peaks, which are recorded selectively. The book excludes them from 1978 or their designation year.

*Skeptic corrections:* Same overstatement as in eras-3. The PDF p.8 quote drops its qualifier 'For trekking peaks,', and the book ties selective recording and exclusion to the designation year. Only 16 of the 53 covered rows (30%) are in or after designation. The other 11 trekking-peak rows predate designation and count as ordinary expeditions in the book. So 'Half the covered rows are trekking peaks, which are recorded selectively' and 'trekking-peak records (51% of coverage) mostly document first ascents and unusual events' overstate the scope. The underlying point (the 16 post-designation rows at 93.8% inflate th / Coverage numbers reproduce, but the recording-bias logic is overstated, as in eras-3. Selective recording applies to trekking peaks from their designation year (1978 or later; HBN PDF p.8). That is 16 of 53 rows (30%), not 27 (51%). The 11 pre-designation trekking rows (90.9%) are ordinary records. The right sensitivity check drops the 16 post-designation rows, giving 75.7% (n=37), not 69.2%, which drops all trekking peaks. The effect is still well above the 45.8% base. Recording bias explains about 5 points of the 81.1%, not 12.

*Suspicious (H4):* Recording bias: trekking-peak records (51% of coverage) mostly document first ascents and unusual events, which inflates success. The book excludes these expeditions.

### eras-13 (full__era_1970-1989): partly_supported

```prolog
success(X,'yes') :- oxygen_used(X,'yes'), not host(X,'China').
```

In 1970-1989, expeditions that used supplementary oxygen succeed, unless they climbed from the Chinese (Tibetan) side.

*Data:* 1970-1989 rows (n=1479, base 45.8%). Covers 167 rows (11.3%), 68.3% success (166 covered only by this rule), years 1970-1989. Top peaks: Everest 71 (56%), Lhotse 13 (69%), Makalu 11 (82%), Kangchenjunga 11 (82%), Manaslu 11 (55%). Oxygen-using China-host rows: 23.7% (n=38, 36 of them Everest north side 1975-89). Oxygen-using non-China rows by 5-year bin: 1970-74 54.2% (n=24), 1975-79 89.5% (n=38), 1980-84 68.6% (n=51), 1985-89 59.3% (n=54). 8000ers: oxygen 59.0% (n=188) vs none 31.5% (n=432); Everest 44.3 vs 15.8.

- HBN printed p.207 (PDF p.208), Chart O-2a: "especially for Everest where the use of oxygen boosts the success rate from 35.7% to 84.1%" (member success rate above high camp on summit bids, 8000ers, 1990-2024). Same direction, later era. The book has no oxygen success comparison for 1970-1989.
- HBN printed p.125 (PDF p.126), Table A-43: "Table A-43: Ascent rates for members that went above base camp and went above high camp from 1990-2024" (member ascent rate (Everest spring: South 58.2% vs North 47.4%)). North side lower than south, which is partial, later-era support for the China exclusion.

*Skeptic corrections:* One small numeric error: 35 of the 38 China-host oxygen rows are Everest north side, not 36. The others are Cho Oyu x2 and Changtse x1. Everything else reproduces, and the verdict is fine.

*Suspicious (H4):* oxygen_used is recorded after the fact (failing teams may never reach oxygen altitude), which is partial outcome leakage. It is also a near-proxy for 8000m peaks (92% of oxygen rows).

### eras-14 (full__era_1990on): supported

```prolog
success(X,'yes') :- not oxygen_used(X,'yes'), commercial_route(X,'yes'), peak_height_m(X,N1), N1=<7126.0, not ab1(X,'True').
```

From 1990 on, expeditions without oxygen on a commercial route of a peak no higher than 7,126 m succeed. In practice this is the Ama Dablam SW Ridge, unless the spring exception (eras-15) applies.

*Data:* 1990on rows (n=9560, base 60.4%). Body alone: 1489 rows (15.6%), 76.2%. After the exception: 1407 rows (14.7%), 79.0%, years 1990-2025. Ama Dablam is the only peak; no other commercial route is at 7,126 m or lower. Ama Dablam non-commercial routes 1990on: 41.5% (n=65). Body by season: autumn 82.1% (n=1201), winter 76.6% (n=64), spring 44.2% (n=224). The 'not oxygen' literal is redundant (only 10 Ama Dablam rows used oxygen, and the oxygen rule covers them anyway).

- HBN printed p.59 (PDF p.60), Table A-2: "Table A-2: Member ascents for Ama Dablam, Manaslu, Cho Oyu, and Everest" (member ascent rate, Ama Dablam 1990-2024: commercial route 52.5% vs non-commercial 41.5%). Same direction and era: the SW Ridge is easier than other Ama Dablam routes.
- HBN printed p.60 (PDF p.61), Chart A-3: "Member ascent rates for two commercial peaks, Ama Dablam at 51.9%, Cho Oyu at 40.0%, and Everest at 42.1% are significantly higher than the mean" (member ascent rate, 1950-2024). Ama Dablam has the highest rate of the popular peaks.

### eras-15 (full__era_1990on): partly_supported

```prolog
ab1(X,'True') :- season(X,'spring'), not nationality(X,'Sweden'), not nationality(X,'Russia'), not nationality(X,'New Zealand'), year(X,N2), N2>2006.0, N2=<2019.0.
```

Blocks the Ama Dablam commercial-route rule (eras-14) for spring expeditions in 2007-2019, unless Swedish, Russian or New Zealand. They are predicted to fail.

*Data:* 1990on rows (n=9560, base 60.4%). Blocks 82 rows (0.9%), all Ama Dablam, 28.0% success, against 79.0% for the Ama Dablam rows the rule keeps. Years 2007-2019. Spring Ama Dablam commercial route without oxygen: 1990-2006 42.4% (n=85), 2007-2019 32.3% (n=99), 2020-2025 77.5% (n=40); autumn 84.8/75.9/98.9% in the same periods. Russian spring rows: 63.2% (n=19), so that exemption fits the data. Swedish spring rows 0/5 and New Zealand 0/3 all failed, so those two exemptions go against the training data. Spring 2015 (earthquake): 3 blocked rows, all failed; 2014: 3 rows, 2 succeeded.

- HBN printed p.125 (PDF p.126), Table A-43: "Ama Dablam Com Rte 26.7 56.9 43.5" (member ascent rate above base camp, Ama Dablam commercial route, 1990-2024: spring 26.7 / autumn 56.9 / winter 43.5 (above high camp 70.4 / 92.4 / 81.3)). Same direction, era and route: spring is far worse on the Ama Dablam commercial route. (Whitespace in the table row collapsed.)
- HBN printed p.65 (PDF p.66), Table A-8: "Table A-8: Member ascent rates by season for selected peaks from 1950-2024" (member ascent rate, Ama Dablam spring 29.1 vs autumn 56.1 vs winter 44.9). Confirms the Ama Dablam spring deficit over all years.

*Skeptic corrections:* (1) The nationality figures cover the wrong rows. The exemption only matters for spring 2007-2019 rows in the rule body, where it releases Russia 15 rows (60.0%), Sweden 1 row (failed) and New Zealand 1 row (failed). The quoted 63.2% (n=19), 0/5 and 0/3 are spring body rows across all of 1990-2025. The conclusion that the Sweden and New Zealand exemptions go the wrong way still holds, but on 1 row each. (2) The bad-season check misses spring 2007. That season gives 13 of the 82 blocked rows, all failed, with termination notes such as 'bad snow conditions', 'too much snowfall' and 'bad weather'

*Suspicious (H4):* The year window and the 3-nation exemption list are overfit. The Sweden and New Zealand exemptions are contradicted by their own training rows. The window includes the 2015 earthquake spring (3 failures), a minor share.

### ablations-1 (full__no_oxygen_used, full__strict_preclimb): partly_supported

```prolog
success(X,'yes') :- commercial_route(X,'yes'), not ab1(X,'True').
```

An expedition on a recorded commercial route succeeds unless that model's exception applies. In the data that means the AMCE routes: Ama Dablam SW Ridge, Manaslu NE Face, Cho Oyu NW Ridge and Everest S Col/N Col. In no_oxygen_used the exception is Everest teams with no hired staff; in strict_preclimb it is small spring teams in 2014-2015.

*Data:* All 11,358 rows, base rate 58.1%. Body: 5,767 rows (50.8%), 67.9% success, 1951-2025 (median 2009). Comparison groups: commercial_route=no 3,356 rows (49.6%); missing 2,235 rows (45.7%, all 1905-2004). After the no_oxygen exception: 5,452 rows, 70.1%. After the strict exception: 5,696 rows, 68.7%. Top peaks (body): Everest 2155 (68%), Ama Dablam 1533 (76%), Cho Oyu 1300 (64%), Manaslu 777 (57%), Lhotse 2 (50%), so the flag is exactly the AMCE routes. By era: before 1990, 214 rows at 48.1%; 1990-2004, 1,569 at 67.4%; 2005 on, 3,984 at 69.2%. On AMCE peaks 38 rows have a missing flag (Manaslu 30, Everest 8; 31.6% success). The flag is confounded with oxygen: 73.5% of oxygen_used=yes rows are on commercial routes; on commercial routes success is 85.2% with O2 vs 55.3% without.

- HBN printed p.59 (PDF p.60), Table A-2: "Table A-2: Member ascents for Ama Dablam, Manaslu, Cho Oyu, and Everest" (member ascent rate). For 1990-2024, commercial vs non-commercial routes: Ama Dablam 52.5 vs 41.5, Manaslu 41.0 vs 18.8, Cho Oyu 41.1 vs 21.8, Everest 51.1 vs 8.5. Before 1990 the gap is small (e.g. Everest 10.7 vs 6.9), as in our pre-1990 rows.
- HBN printed p.75 (PDF p.76), Charts A-14/A-15a-d: "Team ascent rates for Ama Dablam, Manaslu, and Everest have steadily increased to over 80%." (team (expedition) ascent rate). This team-level measure is close to SUCCESS1. It agrees with the 68-76% we see on Everest and Ama Dablam commercial routes, against roughly 50-70% for all teams.
- HBN printed p.68 (PDF p.69), Chart A-10: "illustrates the increasing success of commercial climbing since the mid-1980s" (member ascent rate by 5-year period). Same direction and timing: the commercial-route advantage appears after the 1980s.

*Adjudication:* The book backs the direction for 1990-2024. Table A-2 (printed p.59, PDF p.60), commercial vs non-commercial member rates: AMAD 52.5/41.5, MANA 41.0/18.8, CHOY 41.1/21.8, EVER 51.1/8.5. Printed p.75 says team rates 'have steadily increased to over 80%' for Ama Dablam, Manaslu and Everest. After 1990 the data agree peak by peak: Everest 69.5 vs 25.0, Ama Dablam 76.2 vs 41.5, Cho Oyu 64.6 vs 42.9, Manaslu 57.9 vs 35.7. But the rule is unconditional. (1) It fires before 1990 (214 rows, 48.1%, a wrong-majority call), where the book says separating the commercial routes 'does not substantially affect' rates (printed p.59). (2) The Cho Oyu and Manaslu commercial-route member rates sit only at the era mean. (3) Without oxygen, commercial-route rows succeed 55.3% (Everest 7.1%). So in these ablations the flag carries the removed oxygen signal, which the book ties to commercial clients (printed p.207). Partly_supported, not supported.

*Skeptic corrections:* All three quotes are on the cited pages and the page numbers follow the convention. The p.69 quote breaks 'mid-/1980s' across a line, and Chart A-10 itself is on PDF p.70. The problems are in the reading:
(1) The p.76 quote names MANASLU among the peaks whose team ascent rates 'have steadily increased to over 80%'. So the reasoning 'Cho Oyu (64%) and Manaslu (57%) gain less, which matches their lower team ascent rates in the book' contradicts the cited text. Chart A-15b (PDF p.77) shows Manaslu commercial team rates mostly at 20-50% before about 2010, so the claim holds only for that history. 

### ablations-2 (full__no_oxygen_used): partly_supported

```prolog
success(X,'yes') :- not commercial_route(X,'yes'), year(X,N1), not(N1=<2016.0), hired_staff(X,N2), N2>1.0.
```

From 2017 on, an expedition off the AMCE commercial routes succeeds if it took two or more hired staff above base camp.

*Data:* All 11,358 rows, base rate 58.1%. Body: 569 rows (5.0%), 73.1% success, 2017-2025 (median 2022). Top peaks: Lhotse 113 (88%), Himlung Himal 108 (85%), Makalu 51 (73%), Dhaulagiri I 50 (58%), Kangchenjunga 38 (79%). Comparison: post-2016 non-AMCE teams with hired <=1 are 403 rows at 48.9%. Hired >1 beats hired <=1 in every period: 1990-2004 47.2 vs 42.7; 2005-12 52.6 vs 43.7; 2013-16 46.9 vs 35.6; 2017+ 73.1 vs 48.9. In this rule 277/569 rows (48.7%) used oxygen, at 85.9% success, vs 61.3% without O2. 8000ers: 284 rows at 78.5%; lower peaks: 285 rows at 67.7%. Every row has commercial_route='no' (no missing values after 2004).

- HBN printed p.70 (PDF p.71), Charts A-12a-c: "For the 8000ers, an increase in ascent rates occurs for peaks other than Manaslu, Cho Oyu, and Everest, most likely due to the increasing interest in climbing all of the fourteen 8000ers." (member ascent rate over time). Explains the recent high success on Lhotse, Makalu, Kangchenjunga and Dhaulagiri off the AMCE routes.
- HBN printed p.70 (PDF p.71), Charts A-12a-c: "renewed interest in Baruntse, Himlung Himal, and Putha Hiunchuli by commercial and small private groups" (member ascent rate over time). Commercial activity on Himlung and Baruntse is not captured by the AMCE-only commercial_route flag. These two peaks are among this rule's top peaks.
- HBN printed p.115 (PDF p.116), Chart A-37b: "Manaslu, Cho Oyu, and Everest teams with no hired personnel or with very low ratios (<.50) did worse on average than teams with higher ratios." (member ascent rate by hired:member ratio (commercial routes)). Same direction (more hired support means more success), but the book measures a ratio on AMCE routes, not an absolute count on other routes.

*Suspicious (H4):* hired_staff counts hired staff who actually went above base camp, so it is realised during the climb (the codebook calls it partly leaky), and here it proxies the removed oxygen field. The year>2016 cut is a time proxy. It marks the post-2016 commercialisation of non-AMCE peaks, which the commercial_route flag does not record.

### ablations-3 (full__no_oxygen_used): partly_supported

```prolog
success(X,'yes') :- not commercial_route(X,'yes'), peak_height_m(X,N3), N3=<6369.0, year(X,N1), N1=<2012.0.
```

Up to 2012, expeditions to low peaks (6,369 m or lower, i.e. low 6000ers) off the commercial routes succeed.

*Data:* All 11,358 rows, base rate 58.1%. Body: 261 rows (2.3%), 73.9% success, 1949-2012 (median 1995). Top peaks: Dhampus 14 (93%), Kotang 12 (17%), Saribung 12 (83%), Lobuche East 10 (80%), Tengkoma 8 (75%). No AMCE peak is this low, so the commercial_route literal is redundant. 127 of the 448 low-peak rows have a missing commercial_route (pre-2005), at 74.8% success. The same peaks after 2012: 187 rows at 58.3%, the base rate. By decade: 1970s 82.6%, 1980s 80.0%, 2000s 69.5%, 2010s 59.2%, 2020s 63.2%. The data are sparse: 149 distinct peaks, median 2 rows per peak, 60 peaks with a single row. Lobuche East, a heavily climbed trekking peak, has only 12 expeditions in 70 years.

- HBN printed p.57 (PDF p.58), Table A-1/Chart A-1: "are the highest at 47.9% for the lower 6000m+ peaks" (member ascent rate by 500 m band (1950-1989; 1990-2024 6000-6499m = 46.2%)). Supports the height part: the lowest band is the easiest.
- HBN printed p.70 (PDF p.71), Chart A-12a: "since 2000 that ascent rate has increased possibly due to recent emphasis on exploratory expeditions to the newly opened 6000m peaks" (member ascent rate, 6000ers excluding Ama Dablam). Does not back the year<=2012 cut. The book sees 6000er rates rising after 2000, while our expedition-level rate falls after 2012.
- HBN printed p.7 (PDF p.8), Methodology: "For trekking peaks, The Himalayan Database generally records only first ascents or unusual events" (recording practice). Low peaks are often trekking peaks or minor peaks that are recorded selectively, which can inflate their recorded success.

*Skeptic corrections:* The quotes are on PDF p.58, p.71 and p.8, and the page numbers are correct. Problems:
(1) The p.71 quote is truncated. The full sentence starts 'For the 6000ers until 2000, a gradual decrease in ascent rates actually occurred when Ama Dablam is removed; since 2000 that ascent rate has increased...'. The book's trend is a fall and then a rise, so the falling expedition-level rate up to the 2000s partly matches the book. 'The book's 6000er trend runs against it' is only half right.
(2) 'The lowest band is the easiest' holds for 1950-1989, and for 1990-2024 only once the AMCE routes are excluded. / (1) 'i.e. low 6000ers' is wrong: 39 of the 261 covered rows (55 of the 448 low-peak rows) are below 6000 m, down to 5550 m. (2) '149 distinct peaks, median 2 rows per peak, 60 with a single row' describes all 448 low-peak rows, not this rule's 261. The rule's own body has 90 peaks, median 2, 32 single-row peaks. (3) The checker missed that the year<=2012 literal lowers accuracy in-sample. Dropping it raises the no_oxygen model's training accuracy from 0.6458 to 0.6470: the post-2012 low-peak rows not already covered by the hired>1 rule succeed at 54.9% (144 rows), which is still a majority. So

*Suspicious (H4):* There is recording bias on minor and trekking peaks: the database records them selectively, and Lobuche East has only 12 rows. The groups are tiny, with a median of 2 rows per peak. The year cut-off tracks changes in what gets recorded and in which peaks are open, not the difficulty of climbing.

### ablations-4 (full__no_oxygen_used): partly_supported

```prolog
ab1(X,'True') :- hired_staff(X,N2), not(N2>0.0), peak_height_m(X,N3), not(N3=<8188.0).
```

This blocks the commercial-route success rule for teams on peaks higher than Cho Oyu (in practice Everest) that had no hired staff above base camp, or whose hired-staff count is missing.

*Data:* All 11,358 rows, base rate 58.1%. Blocked rows (commercial route AND exception): 315 (2.8%), 30.2% success, 1969-2022 (median 2006). Peaks: Everest 314 (30%), Lhotse 1 (0%). For comparison, Everest commercial-route teams with hired >0 are 1,841 rows at 74.9%. Of the blocked rows, 262 have hired=0 (32.4% success) and 53 have hired_staff MISSING (18.9%). The missing rows pass the negated test, so this is a missing-value effect. Hosts: China 198, Nepal 117. Mostly spring (285). Blocked rows without O2: 209 at 10.0% success; with O2: 104 at 71.2%. In-sample accuracy is 0.646 with the exception and 0.635 without. The exception body over all rows covers 744 rows at 34.8% (Everest, Lhotse, Makalu, Kangchenjunga, Lhotse Shar).

- HBN printed p.115 (PDF p.116), Charts A-38a-b: "Everest teams with few or no hired personnel had lower ascent rates" (member ascent rate, Everest 1990-2024). Same direction on the same peak.
- HBN printed p.207 (PDF p.208), Chart O-2a: "especially for Everest where the use of oxygen boosts the success rate from 35.7% to 84.1%" (member success above high camp on summit bids, 8000ers 1990-2024). Explains the mechanism. Teams without hired staff mostly climb without O2: two thirds of the blocked rows had no oxygen, and they succeed at only 10%.

*Suspicious (H4):* hired_staff is realised during the climb (hired staff who actually went above base camp), and here it proxies the removed oxygen field. 53 of the 315 blocked rows match only because a missing hired_staff passes not(N2>0). That is a missing-value artifact: those rows have NOHIRED=F and TOTHIRED=0, which the codebook treats as missing.

### ablations-5 (full__no_commercial_route, full__no_year): partly_supported

```prolog
success(X,'yes') :- oxygen_used(X,'yes').
```

An expedition that used supplementary oxygen (for climbing or sleeping) succeeds. The same rule is also the first rule of the headline full__all model.

*Data:* All 11,358 rows, base rate 58.1%. Body: 3,298 rows (29.0%), 82.8% success, 1922-2025 (median 2011). Comparison: oxygen=no 7,974 rows (48.0%); missing 86 rows (48.8%). Top peaks: Everest 1795 (83%), Cho Oyu 365 (92%), Manaslu 348 (82%), Lhotse 296 (86%), Makalu 144 (72%). 97.5% of covered rows are 8000ers and 73.5% are on commercial routes. 8000ers: 1990+, O2 85.1% vs no O2 36.1%; before 1990, 56.1% vs 30.0%. Everest 1990+: 85.4% (1,675) vs 6.6% (497). Below 8000 m: 70.7% (82 rows) vs 56.3%.

- HBN printed p.207 (PDF p.208), Chart O-2a: "especially for Everest where the use of oxygen boosts the success rate from 35.7% to 84.1%" (member success above high camp on summit bids, 8000ers 1990-2024). Same direction. Every 8000er is higher with O2 in Chart O-2a.
- HBN printed p.207 (PDF p.208), Chart O-2a text: "This difference is probably very conservative, considering that climbing without oxygen is usually only done by the more experienced climbers." (member success on summit bids). The authors see selection effects in who uses O2, a confound the rule cannot separate.
- HBN printed p.207 (PDF p.208), Charts O-1a-b: "most commercial clients are more interested in success than climbing style" (share of ascents without O2). Shows O2 is tied to commercial routes, which is why the two features substitute for each other in these ablations.

*Skeptic corrections:* All three quotes are verbatim on PDF p.208 (printed p.207). Problems:
(1) The bearing 'Every 8000er is higher with O2 in Chart O-2a' comes from the chart, which is on PDF p.210 (printed p.209), not p.208. The p.208 text adds 'For the lower peaks under 8200m, only on Manaslu and Cho Oyu is the use of oxygen significantly more beneficial'. So the gaps are not all significant.
(2) The reasoning says 'The data gap (83% vs 48%) is much larger than any plausible causal effect'. That runs against the passage the checker quotes. The book's Everest gap is about 48 points (35.7 to 84.1), and the authors

*Suspicious (H4):* oxygen_used records oxygen actually used during the expedition, so it is realised during the climb. The codebook notes O2USED is 43% among successes vs 13% among failures, partly because failed teams turn back before reaching the altitude where O2 is used. The flag is also heavily confounded with commercial routes and with 8000m peaks.

### ablations-6 (full__no_commercial_route): partly_supported

```prolog
success(X,'yes') :- not oxygen_used(X,'yes'), not season(X,'spring'), region(X,'Khumbu-Rolwaling-Makalu'), peak_height_m(X,N1), N1=<7126.0, hired_staff(X,N2), not(N2>5.0).
```

Without oxygen, an expedition outside spring (autumn, winter or summer) to a Khumbu-Rolwaling-Makalu peak of 7,126 m or lower, with at most 5 hired staff (or an unknown number), succeeds. In practice this means autumn and winter Ama Dablam.

*Data:* All 11,358 rows, base rate 58.1%. Body: 1,529 rows (13.5%), 71.5% success, 1935-2025 (median 2009). Top peaks: Ama Dablam 1171 (77%), Cholatse 21 (57%), Tengkangpoche 19 (26%), Kangtega 17 (41%), Tawoche 17 (47%). Seasons: autumn 1420, winter 107, summer 2. 1,106 of the 1,171 Ama Dablam rows are commercial_route=yes, so the rule rebuilds the removed Ama Dablam commercial flag. The 358 non-Ama Dablam rows succeed at only 53.1%, below the base rate. Same peaks in spring: 413 rows at 50.1%, vs 1,716 non-spring rows at 74.1%. Ama Dablam alone: spring 44.7% (264), autumn 80.0% (1287), winter 73.7% (76). The hired<=5 literal removes 187 rows with 95.7% success (182 on Ama Dablam, mostly 2020s). Dropping that literal would raise training accuracy from 0.667 to 0.682.

- HBN printed p.64 (PDF p.65), Chart A-8 / Table A-8 (PDF p.66, printed p.65): "Overall, the spring member ascent rates are higher for the 8000m peaks except for Cho Oyu and Manaslu, and lower for the 6000m and 7000m peaks." (member ascent rate by season). Supports 'not spring' for peaks of 7,126 m or lower. Table A-8 gives Ama Dablam 29.1 in spring, 56.1 in autumn and 44.9 in winter.
- HBN printed p.67 (PDF p.68), Table A-9a: "The Khumbu region is still slightly more favorable in spring when the expeditions to Ama Dablam, Cho Oyu, and Everest are factored out" (regional member ascent rate by season). Contradicts extending the not-spring advantage to the rest of the Khumbu. Matches our non-Ama Dablam rows being below the base rate.
- HBN printed p.51 (PDF p.52), Table C-15: "Bad weather and bad conditions are more prevalent in the central Nepal regions of Dhaulagiri, Annapurna, and Manaslu." (expedition termination reasons / main-peak success by region). At expedition level, Khumbu has the highest success (63.1%) in Table C-15, which supports the region literal in general. The same table gives Khumbu spring 64.4% vs autumn 62.7%.

*Skeptic corrections:* The quotes are on the cited pages (PDF p.65, p.68, p.52). Table A-8 is on PDF p.66 and Chart A-8 on PDF p.67. The values given for Table A-8 and Table C-15 are correct.

Main error, wrong-scope evidence. The PDF p.68 sentence ('Khumbu region is still slightly more favorable in spring when ... Ama Dablam, Cho Oyu, and Everest are factored out') describes Table A-9a, which covers ALL peaks. That includes the Khumbu 8000ers Lhotse and Makalu, which are spring peaks (Table A-8: LHOT 39.7 in spring vs 18.1 in autumn; MAKA 32.6 vs 8.6). The rule is limited to peaks of 7,126 m or lower. For that scop

*Suspicious (H4):* hired_staff is realised during the climb, and its literal here excludes a 95.7%-success group, so it looks like an artifact of greedy literal selection. The region and height part generalises poorly beyond Ama Dablam (358 rows at 53%). Overall it is an Ama Dablam proxy, not a general rule.

### ablations-7 (full__no_year): supported

```prolog
success(X,'yes') :- not oxygen_used(X,'yes'), commercial_route(X,'yes'), peak_height_m(X,N1), N1=<7126.0, not ab1(X,'True').
```

An expedition without oxygen on a commercial route on a peak of 7,126 m or lower succeeds unless the exception applies. In the data this is exactly the Ama Dablam SW Ridge. The same rule text appears in full__all, with a different exception.

*Data:* All 11,358 rows, base rate 58.1%. Body: 1,523 rows (13.4%), 75.8% success, 1958-2025 (median 2011), all on Ama Dablam. After the exception: 1,428 rows, 79.0%. Comparison: Ama Dablam on non-commercial routes, 94 rows at 43.6%. Seasons: commercial-route Ama Dablam without O2 is 44.7% in spring (237), 81.9% in autumn (1216) and 75.7% in winter (70).

- HBN printed p.59 (PDF p.60), Table A-2: "Table A-2: Member ascents for Ama Dablam, Manaslu, Cho Oyu, and Everest" (member ascent rate). Ama Dablam commercial vs non-commercial: 52.5 vs 41.5 (1990-2024), 49.1 vs 41.7 (1950-1989). Same direction.
- HBN printed p.75 (PDF p.76), Charts A-14/A-15a-d: "Team ascent rates for Ama Dablam, Manaslu, and Everest have steadily increased to over 80%." (team (expedition) ascent rate). Close to our 79% for the surviving rows, and on a comparable team-level measure.

*Skeptic corrections:* The two cited quotes are verified (PDF p.60 and p.76), and Table A-2's Ama Dablam figures are correct. Citation errors:
(1) The reasoning cites 'Table A-3s' for Ama Dablam's 51.9%. There is no Table A-3s, and no page is given. The figure is in the Chart A-3 text on PDF p.61 (printed p.60): 'Member ascent rates for two commercial peaks, Ama Dablam at 51.9%...'. The rendered chart confirms AMAD is the tallest bar among popular peaks with 1000 or more members above base camp, so the substance is right.
(2) 'Over 80%' (p.76) is the recent end of the team-rate trend. Chart A-15a (PDF p.77) shows Am

### ablations-8 (full__no_year): partly_supported

```prolog
ab1(X,'True') :- season(X,'spring'), not nationality(X,'other'), not nationality(X,'Sweden'), not nationality(X,'Russia'), no_hired_staff(X,'no'), hired_staff(X,N2), N2=<3.0.
```

This blocks the Ama Dablam commercial-route rule for spring teams that had 1-3 hired staff, unless the team's nationality is Russia, Sweden or a pooled rare nation ('other').

*Data:* All 11,358 rows, base rate 58.1%. Blocked rows: 95 (0.8%), 28.4% success, 1983-2025 (median 2007), all Ama Dablam. The rule's surviving rows succeed at 79.0%. Blocked by decade: 1980s 6 (17%), 1990s 11 (18%), 2000s 38 (32%), 2010s 30 (20%), 2020s 10 (60%). Blocked nationalities: USA 25, Switzerland 10, UK 9, Spain 7. Spring commercial-route Ama Dablam without O2: hired<=3 114 rows (35.1%), hired>3 34 (70.6%), no hired staff 84 (46.4%). The nationality list spares 19 rows: Russia 6 (83%), other 11 (73%), Sweden 2 (0%). The Sweden exclusion is wrong in-sample. Training accuracy: no exception 0.6788; exception without nationalities 0.6818; with all three 0.6824; with only other+Russia 0.6826. Compared with the full__all exception (1983<year<=2019 instead of hired<=3), which blocks 103 rows; the two overlap on 84.

- HBN printed p.64 (PDF p.65), Chart A-8 / Table A-8 (PDF p.66, printed p.65): "Overall, the spring member ascent rates are higher for the 8000m peaks except for Cho Oyu and Manaslu, and lower for the 6000m and 7000m peaks." (member ascent rate by season). Supports the spring part. Ama Dablam is 29.1 in spring vs 56.1 in autumn in Table A-8.
- HBN printed p.113 (PDF p.114), Table A-36: "Table A-36: Member ascents by citizenship from 1950-2024" (member ascent rate by citizenship). Russia is 50.7% (above the 37.0% mean), which fits sparing Russians. Sweden is 36.1% (at the mean), so there is no reason to spare Swedes.
- HBN printed p.116 (PDF p.117), Charts A-39/A-40: "For the sub-8000m peaks, the results are less clear." (member ascent rate by team size / hired ratio). The book gives no clear support for a hired-staff threshold on Ama Dablam and other sub-8000m peaks.

*Suspicious (H4):* Three nationality exclusions affect only 19 rows (Sweden: 2 rows, both failures), which looks like overfitting. hired_staff is realised during the climb. The exception covers only 95 rows.

### ablations-9 (full__strict_preclimb): partly_supported

```prolog
success(X,'yes') :- not commercial_route(X,'yes'), year(X,N1), not(N1=<2016.0), team_size(X,N2), not(N2=<8.0).
```

From 2017 on, an expedition off the AMCE commercial routes with more than 8 members (or an unknown team size) succeeds.

*Data:* All 11,358 rows, base rate 58.1%. Body: 215 rows (1.9%), 81.9% success, 2017-2025 (median 2023). No team_size values are missing in this period. Top peaks: Himlung Himal 56 (89%), Lhotse 37 (84%), Kangchenjunga 20 (85%), Dhaulagiri I 20 (65%), Makalu 19 (95%). Comparison: post-2016 non-AMCE teams of <=8 members are 774 rows at 57.2%. Large non-AMCE teams beat small ones at expedition level in every era: 1950-89 49.0 vs 45.1; 1990-2004 52.4 vs 42.1; 2005-16 54.8 vs 42.7. All rows: <=3 members 51.2%, 4-8 57.7%, >8 69.3%. Non-AMCE 8000ers: <=3 47.2%, 4-8 44.0%, >8 54.3%. Covered rows have a median of 9 hired staff, 100/215 used O2, and the top nationalities are India 26, Nepal 26 and UK 23.

- HBN printed p.114 (PDF p.115), Chart A-37a: "Teams with fewer members (3 and under) did better than larger teams, especially single climbers on the 8000m non-commercial routes." (member ascent rate by members above base camp, 8000ers 1950-2024). Opposite direction on the book's member-level measure, for the same kind of routes.
- HBN printed p.47 (PDF p.48), Charts C-13a-c note: "many teams are now managed by Nepalese operators who bundle together individual or small groups of clients into larger teams" (team composition (activity chapter)). Explains why large recent non-AMCE teams are operator-run commercial groups.
- HBN printed p.115 (PDF p.116), Charts A-38a-b: "the few very large commercial route teams also did exceptionally well" (member ascent rate, Everest 1990-2024). Partial support for large well-supported teams, but on Everest commercial routes only.

*Adjudication:* 'Contradicted' over-reads Chart A-37a (printed p.114). It reports a member rate on 8000ers, so it cannot contradict an expedition-level rule. The book also hedges: operator bundling 'blurs the distinction between small and larger teams' (printed p.75, PDF p.76); 'the few very large commercial route teams also did exceptionally well' (printed p.115); for sub-8000m peaks 'the results are less clear' (printed p.116). The time and commercialisation part is backed: rising success on the other 8000ers and renewed commercial interest in Baruntse, Himlung and Putha Hiunchuli (printed p.70, PDF p.71). Data for post-2016 non-AMCE teams: 1-3 members 55.2% (n=411), 4-8 members 58.1% (351), 9 or more 81.9% (215). 100 of the 215 large teams used oxygen, and those succeed 94.0%. The team-size cut is not book-backed and partly stands in for the removed oxygen and hired support. A reviewer found that dropping it raises training accuracy from 0.6316 to 0.6394.

*Skeptic corrections:* All three quotes are verbatim on PDF p.115, p.48 and p.116, and the page numbers are correct. 'Contradicted' over-reads them:
(1) Measure. Chart A-37a is a MEMBER ascent rate. A lower per-member rate in large teams is fully compatible with a higher chance that at least one member summits, so the book cannot contradict an expedition-level claim. The checker concedes this in its own reasoning.
(2) Scope. Chart A-37a covers 8000ers in 1950-2024. The book attributes the small-team advantage to 'alpine-style ascents by highly skilled and experienced Himalayan veterans', a selection effect that does / (1) 'Contradicted' overreaches. The checker's own reasoning says the gap is one of measure. The book's statement (p.114, Chart A-37a) is about member ascent rates on 8000m non-commercial routes, 1950-2024. It says nothing about expedition-level success by team size, and the data show large teams ahead at expedition level in every era. About half of the covered rows are sub-8000m (e.g. Himlung), where the book says 'the results are less clear'. The book does back the time and commercialisation part: rising 8000er success off the AMCE routes, renewed commercial interest in Himlung, and operators

*Suspicious (H4):* Part of the effect is mechanical: expedition success rises with the number of people trying. In the strict model, team_size stands in for the removed hired staff and oxygen (median 9 hired, 47% used O2). The year>2016 cut is a time proxy for post-2016 commercialisation of non-AMCE peaks such as Himlung, Lhotse and Makalu, which the AMCE-only commercial flag misses. A missing team_size would pass the negated test, but no such rows exist after 2016.

### ablations-10 (full__strict_preclimb): partly_supported

```prolog
success(X,'yes') :- not commercial_route(X,'yes'), peak_height_m(X,N3), N3=<6369.0.
```

Expeditions to low peaks (6,369 m or lower) succeed, in any year. Being off a commercial route is always true for these peaks.

*Data:* All 11,358 rows, base rate 58.1%. Body: 448 rows (3.9%), 67.4% success, 1949-2025 (median 2008). Top peaks: Dhampus 14 (93%), Saribung 12 (83%), Lobuche East 12 (75%), Kotang 12 (17%), Tengkoma 11 (82%). The commercial_route literal is redundant because no AMCE peak is this low. 127 rows have a missing commercial_route (74.8%) and 321 have 'no' (64.5%). Up to 2012: 261 rows at 73.9%; after 2012: 187 rows at 58.3%. The data are sparse: 149 peaks, median 2 rows per peak, 60 single-row peaks; the 122 rows on peaks with <=2 rows succeed at 71.3%. Lobuche East, a popular trekking peak, has only 12 rows in 70 years. Seasons: autumn 261, spring 132. Overlaps the other strict rule on 8 rows.

- HBN printed p.57 (PDF p.58), Table A-1/Chart A-1: "are the highest at 47.9% for the lower 6000m+ peaks" (member ascent rate by 500 m band). Same direction. 6000-6499 m is the easiest band in 1950-1989, and in 1990-2024 once the AMCE routes are excluded (46.2%).
- HBN printed p.60 (PDF p.61), Chart A-4: "the overall ascent rate for the other 6000ers would drop from 47.5% to 39.8%" (member ascent rate, 6000ers without Ama Dablam). Non-Ama Dablam 6000ers are still above the 37.0% all-peak mean, which supports the rule's scope (non-commercial low peaks).
- HBN printed p.7 (PDF p.8), Methodology: "For trekking peaks, The Himalayan Database generally records only first ascents or unusual events" (recording practice). Warns that the low-peak records are a selective sample.

*Skeptic corrections:* All quotes are verified (PDF p.58, p.61, p.8), and the page numbers are correct. Scope problems:
(1) Chart A-4 (PDF p.61) covers only 6000m peaks with 60 or more members above base camp. Those are popular peaks across 6000-6999 m, and the 39.8% still includes Ama Dablam's non-commercial routes. That is not comparable to this rule's sparse peaks of 6,369 m or lower, where the median is 2 rows per peak. 39.8% vs the 37.0% mean is a thin margin, and the book does not say it is significant. 'Supports the rule's scope' overstates it.
(2) The p.8 paragraph that is quoted also says trekking-peak expe / The numbers reproduce, and the verdict can stand. Three points in the reasoning are off. (1) The book's 6000-6499 m band figures (Table A-1, 47.9% / 46.2%) and the 39.8% figure for 6000ers without Ama Dablam leave out trekking peaks entirely (PDF p.8: 'Expeditions to trekking peaks are excluded starting either in 1978'). This rule's rows include trekking peaks such as Lobuche East, Imjatse, Mera Peak, Pokalde and Parchamo, so the book evidence covers a different set of peaks. (2) The claim that recording bias inflates success on the many tiny peaks is not borne out. Peaks with 2 or fewer rows 

*Suspicious (H4):* Recording bias: per the book, trekking peaks are recorded only for first ascents or unusual events, and Lobuche East has 12 rows in 70 years. Most of these peaks have only 1-2 rows. The pre-2005 missing commercial_route values are lumped in through 'not commercial_route' (harmless here, but a missing-value pattern).

### ablations-11 (full__strict_preclimb): data_artifact

```prolog
ab1(X,'True') :- season(X,'spring'), year(X,N1), N1>2013.0, N1=<2015.0, team_size(X,N2), N2=<3.0.
```

This blocks the commercial-route success rule for small teams (3 or fewer members) in spring 2014 and spring 2015.

*Data:* All 11,358 rows, base rate 58.1%. Blocked rows: 71 (0.6%), 5.6% success, 2014-2015. Peaks: Everest 57 (4%), Cho Oyu 11 (0%), Ama Dablam 3 (67%). Spring 2014: 36 rows at 11.1%; spring 2015: 35 at 0%. Larger commercial-route teams in those seasons also failed: >3 members, 2014 29.8% (47), 2015 3.4% (59). Spring commercial-route success in neighbouring years: 2013 69.4%, 2016 91.1%. Everest spring commercial routes: 2014 16.7%, 2015 0%, other 2005-2019 years 78.7%. Training accuracy: 0.6316 with this exception, 0.6261 with none, and 0.6381 with a plain 'spring 2014-2015' exception. So the team_size<=3 literal does not help.

- HBN printed p.11 (PDF p.12), Climbing Activity: "In April 2014 an avalanche in the Khumbu Icefall that killed 16 hired personnel caused the cessation of climbing on Everest, and in April 2015 a powerful earthquake in Nepal halted all spring climbing in the Nepal Himalaya, both on the Nepal and China sides." (narrative / activity). Confirms that both seasons were disaster-cancelled on both sides of the border. This explains the 0-17% success.
- HBN printed p.120 (PDF p.121), Charts A-42c-e: "the massive earthquake that ended the spring 2015 climbing season without any ascents" (high-camp ascent rates). Confirms zero ascents in spring 2015 on Cho Oyu and Everest.

*Skeptic corrections:* Both quotes are verbatim on PDF p.12 (printed p.11) and PDF p.121 (printed p.120). Reading error: the bearing says the book 'Confirms that both seasons were disaster-cancelled on both sides of the border'. In the quote, 'both on the Nepal and China sides' applies only to the April 2015 earthquake. For 2014 the book says only 'cessation of climbing on Everest', and PDF p.48 (printed p.47) specifies 'the cancellation of the Everest season in Nepal'. The data agrees. In spring 2014, China-side Everest teams succeeded 10 of 16 times and Nepal-side teams 1 of 50. The blocked 2014 rows include China / The verdict and the numbers hold. One factual overreach in the first book-evidence bearing: 'Confirms that both seasons were disaster-cancelled on both sides of the border.' The quoted passage applies 'both on the Nepal and China sides' only to the 2015 earthquake. The 2014 avalanche stopped Everest climbing on the Nepal side. The data agree: China-side spring 2014 commercial routes succeeded 15/28 (53.6%). Larger China-side teams went 14/15, while the 13 small China-side teams the exception blocks went 1/13. So 'larger teams in those seasons also failed' is true for Nepal 2014 and for all of 

*Suspicious (H4):* A disaster-season artifact (2014 avalanche, 2015 earthquake) that FOLD-SE learned as a rule. It is useless for prediction and overfits a team-size cut on 71 rows.

## Caveats and open points

- Measure mismatch everywhere: the book never uses SUCCESS1. Almost all of its comparisons are member ascent rates. Only Tables C-14/C-15 (main-peak success, printed p.50-51) and the team-rate Charts A-14/A-15 (no data labels) are expedition-level. Verdicts are about direction, not size, and the report should say so.
- Winter: the book (Table C-14, 43.9% vs 58.8%, p=.0001; Chart A-7) and the data (45.3%, n=342) both show lower winter success, but no learned rule in any model contains winter, even at tail=0.001. Do not write that FOLD-SE 'learned' a winter effect. ablations-6 even treats winter as a success season.
- Chart values with no page text: Chart O-2a peak values, Chart A-10/A-11 period values, Chart O-1b shares (2.4%/6.6%), and the Charts A-15b/c and A-37a team-size readings come from data labels or visual reading of rendered charts. Cite them as chart readings. I did not re-check the A-15b/c and A-37a visual readings.
- Chart O-2a measure: the caption says 'members above base camp', while the chart title and the printed p.207 text say above high camp on summit bids. Word it as 'member success rate (Chart O-2a)' rather than asserting the high-camp definition.
- The leakage audit (HIGHPOINT, O2TAKEN) uses raw database fields that are not in the CSV. I did not re-run it; a data reviewer did, with a small denominator correction (4/487 vs 4/553). Present it as an audit, not a model feature.
- Citation fixes still needed: Table A-36 is 'printed p.113 (PDF p.114)', not 'printed p.112-113 (PDF p.114)'. The earthquake quote is in Climbing Activity (printed p.11), not the Introduction. Chart A-1 is on PDF p.59. Chart O-2a itself is on printed p.209 (PDF p.210). Table A-3s does exist (printed p.237, PDF p.238), contrary to one reviewer of ablations-7.
- Main-group notes need corrections. In main-1 the book's lowest oxygen rate is Kangchenjunga (72.9), not Makalu. The disaster seasons are 132 rows (+1 autumn row), not 133. Of the 932 uncovered Cho Oyu rows, only 888 are China-host. 'Himlung on the success side' is true only for target_no: under full__all, Himlung rows without oxygen (71.8% success) are predicted to fail. 'One clash' understates it: Putha Hiunchuli, one of the book's easiest 7000ers, sits inside the failure band.
- Era-group notes: 'the authors attribute nationality gaps to selection effects' overstates the source. Printed p.112 gives a selection explanation only for the Soviet-bloc advantage. Nationality literals in every model are search artifacts; several point the wrong way in-sample (Sweden, New Zealand, S Korea, Yugoslavia). Never present them as nationality effects.
- Trekking-peak recording bias is overstated in eras-3, eras-12, ablations-3 and ablations-10. The book's selective-recording sentence applies only from a peak's designation year: 16 of 102 rows and 16 of 53 rows, not 44% or 51%. It explains about 2-5 points of the low-peak success rates. Table A-1 also excludes trekking peaks and peaks below 6,000 m.
- commercial_route is an AMCE-only route flag (Ama Dablam, Everest, Cho Oyu, Manaslu, plus 2 Lhotse rows) and is blank for all 2,235 rows before 2005. Write 'AMCE commercial route', not 'commercial expedition'. In 'not commercial_route' rules, blank rows are lumped together with 'no'.
- hired_staff, no_hired_staff and oxygen_used are realised during the climb. Any rule using them (main-3, ablations-2, ablations-4, ablations-6, ablations-8, eras-8) should carry a leakage caveat. Missing hired_staff passes negated tests (53 Everest rows in ablations-4).
- H3 transfer comparison: the in-era scores are 10-fold CV, while the cross-era score tests a model trained on the whole other era. Compare them loosely. Rule stability across folds (rule_stability.csv), the tail-sweep rule sets and the XGBoost importances were not checked against the book; for the tail-sweep rule sets I only searched for winter.
- Most data splits have no significance test, and several groups are tiny (eras-10 n=2, eras-1 n=16, eras-2 n=22, eras-4 n=15). Report them as descriptive. Join raw tables on (expid, year), because EXPIDs repeat across centuries.
- Scratch scripts for this adjudication are in /tmp/claude-0/s/660257959911/scratchpad/expert/adjudicator/ (check.py, check2.py, check3.py). My pandas re-implementation of full__all reproduces its 68.3% training accuracy.
