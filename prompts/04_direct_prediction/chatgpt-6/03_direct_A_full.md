# Direct prediction, version A (full data)

Model: ChatGPT-6 (chatgpt.com, Temporary Chat)
Date: 2026-12-17
New conversation. Prompts = input_A_full_part1.txt then input_A_full_part2.txt.

## Prompt part 1

You are predicting football match results before kick-off. Leagues: E0 = English Premier League, F1 = Ligue 1, SP1 = La Liga, D1 = Bundesliga, I1 = Serie A. For each test row, predict the full-time result: H = home win, D = draw, A = away win.
Rules: do not search the web, do not write or run code. Use only the table and general football knowledge.
Columns: month = month of the match; *_rest_days = days since the team's previous match; *_prior_matches = matches the team played earlier in our data; *_points_last5 = average points per match over the last 5 matches (3 win, 1 draw, 0 loss); *_goal_difference_last5 = average goals scored minus conceded per match over the last 5 matches. NA = no history yet.
Answer with ONLY a CSV with the header row_id,prediction and one line per test row. No explanation.

Labeled examples from an earlier season (result is the true outcome):
Div,HomeTeam,AwayTeam,month,home_rest_days,home_prior_matches,home_points_last5,home_goal_difference_last5,away_rest_days,away_prior_matches,away_points_last5,away_goal_difference_last5,result
F1,Monaco,Reims,1,24.0,311,1.8,0.0,24.0,235,1.2,-0.6,A
F1,Reims,Strasbourg,12,5.0,231,1.4,-0.6,6.0,229,0.6,-0.8,H
E0,Brentford,Man United,3,14.0,105,0.2,-1.0,21.0,332,1.8,0.2,D
D1,Dortmund,Wolfsburg,9,7.0,276,1.8,0.6,7.0,276,1.8,0.2,H
I1,Udinese,Napoli,5,8.0,338,0.4,-0.6,8.0,338,1.0,-0.4,D
E0,Everton,Aston Villa,1,15.0,324,1.2,-0.4,15.0,210,2.0,0.4,D
D1,Ein Frankfurt,Darmstadt,8,85.0,272,1.6,0.4,2283.0,68,1.4,0.2,H
I1,Genoa,Cagliari,4,10.0,299,1.2,0.0,10.0,261,1.2,0.0,H
E0,Everton,Sheffield United,5,8.0,340,2.0,-0.2,7.0,112,0.0,-2.6,H
SP1,Villarreal,Celta,12,3.0,321,0.8,-1.2,4.0,321,1.2,0.0,H
SP1,Celta,Granada,12,5.0,320,0.8,-0.2,5.0,206,0.4,-1.0,H
I1,Inter,Bologna,10,7.0,311,2.4,2.4,6.0,311,1.8,0.8,D
E0,Man City,Brentford,2,3.0,328,2.6,1.4,3.0,100,1.2,-0.6,H
E0,Brighton,Liverpool,10,8.0,235,1.8,-0.2,8.0,311,2.4,1.4,D
E0,Newcastle,Bournemouth,2,7.0,290,1.4,0.0,7.0,251,0.4,-1.6,D
I1,Sassuolo,Cagliari,5,7.0,340,0.8,-1.4,8.0,264,0.6,-1.4,A
F1,Rennes,Monaco,12,6.0,308,0.8,-0.6,6.0,308,1.4,-0.2,A
I1,Lecce,Fiorentina,2,5.0,98,0.2,-1.2,5.0,325,1.4,0.0,H
D1,Mainz,Bayern Munich,10,15.0,279,0.2,-2.0,13.0,279,2.2,2.2,A
E0,Everton,Liverpool,4,3.0,337,1.4,-0.8,3.0,337,2.0,0.8,H
E0,West Ham,Tottenham,4,3.0,334,1.6,0.6,3.0,333,1.8,0.6,D
I1,Frosinone,Cagliari,1,6.0,96,0.0,-2.0,7.0,248,1.0,-0.4,H
D1,Dortmund,M'gladbach,11,14.0,283,1.4,-0.4,15.0,283,1.6,0.6,H
D1,Stuttgart,Werder Bremen,12,7.0,216,1.8,0.4,7.0,250,1.0,-0.4,H
I1,Napoli,Fiorentina,10,8.0,311,1.6,1.2,6.0,311,2.0,0.4,A
E0,Tottenham,Everton,12,8.0,321,1.4,0.6,7.0,321,2.4,1.0,H
I1,Juventus,Empoli,1,6.0,325,3.0,1.8,6.0,211,0.8,-0.6,D
SP1,Barcelona,Betis,9,13.0,308,2.0,0.6,14.0,308,1.6,0.0,H
F1,Marseille,Lens,4,4.0,324,0.4,-1.2,8.0,144,0.8,-0.6,H
F1,Toulouse,Strasbourg,4,7.0,245,1.8,0.8,7.0,244,1.4,0.0,D
F1,Strasbourg,Clermont,11,7.0,227,0.8,-0.8,9.0,85,0.8,-0.4,D
F1,Lyon,Lille,11,14.0,305,1.0,-0.4,14.0,306,1.8,0.6,A
I1,Fiorentina,Napoli,5,4.0,339,2.0,1.2,6.0,340,0.6,-0.6,D
I1,Monza,Napoli,4,8.0,68,1.8,0.0,8.0,334,1.6,0.6,A
SP1,Ath Bilbao,Cadiz,9,13.0,308,1.6,0.4,15.0,118,1.6,0.2,H
I1,Frosinone,Udinese,5,7.0,113,1.6,-0.2,7.0,341,1.2,0.2,A
SP1,Ath Bilbao,Vallecano,12,5.0,318,1.6,0.2,7.0,166,1.2,0.0,H
D1,Ein Frankfurt,Bochum,2,7.0,292,2.0,0.2,7.0,88,1.0,-1.0,D
F1,Marseille,Nice,4,3.0,323,0.8,-0.8,5.0,323,1.4,0.6,D
I1,Milan,Napoli,2,8.0,327,2.6,1.4,7.0,326,1.6,-0.2,H

Test rows T001 to T100:
row_id,Div,HomeTeam,AwayTeam,month,home_rest_days,home_prior_matches,home_points_last5,home_goal_difference_last5,away_rest_days,away_prior_matches,away_points_last5,away_goal_difference_last5
T001,E0,Aston Villa,Arsenal,8,7.0,229,1.0,-1.0,7.0,343,3.0,1.6
T002,I1,Parma,Milan,8,7.0,115,0.2,-1.8,7.0,343,1.2,0.4
T003,E0,Bournemouth,Newcastle,8,8.0,267,0.8,-0.4,8.0,305,2.0,1.0
T004,SP1,Villarreal,Celta,8,3.0,344,1.8,0.4,3.0,344,2.6,1.0
T005,I1,Inter,Atalanta,8,6.0,344,1.8,1.4,5.0,344,1.8,1.4
T006,F1,Brest,St Etienne,8,6.0,178,1.0,-0.6,7.0,258,0.2,-1.2
T007,I1,Lecce,Cagliari,8,7.0,116,0.2,-2.0,5.0,268,1.0,-0.6
T008,E0,Chelsea,Crystal Palace,9,7.0,344,2.4,1.0,8.0,344,1.8,1.6
T009,I1,Juventus,Roma,9,6.0,344,2.2,1.6,7.0,344,0.8,-0.4
T010,D1,Holstein Kiel,Bayern Munich,9,14.0,2,0.0,-1.5,13.0,308,1.8,0.2
T011,E0,Aston Villa,Everton,9,14.0,231,1.4,-1.0,14.0,345,0.6,-1.6
T012,F1,Marseille,Nice,9,14.0,331,2.0,1.2,13.0,331,1.0,0.2
T013,I1,Milan,Venezia,9,14.0,345,0.6,-0.6,15.0,41,0.6,-0.6
T014,E0,Wolves,Newcastle,9,15.0,231,0.2,-2.0,14.0,307,2.0,0.6
T015,I1,Juventus,Napoli,9,7.0,346,2.2,1.6,6.0,346,2.0,1.0
T016,I1,Inter,Milan,9,7.0,346,1.8,1.2,8.0,346,1.2,0.6
T017,SP1,Betis,Mallorca,9,5.0,347,1.6,0.2,6.0,158,1.4,0.0
T018,E0,Everton,Crystal Palace,9,7.0,347,0.2,-1.8,7.0,347,0.6,-0.6
T019,D1,Holstein Kiel,Ein Frankfurt,9,8.0,4,0.2,-2.0,8.0,310,2.0,0.6
T020,I1,Empoli,Fiorentina,9,9.0,233,1.8,0.6,7.0,347,1.2,0.0
T021,SP1,Leganes,Valencia,10,6.0,160,0.4,-1.0,6.0,350,1.0,-0.8
T022,D1,Werder Bremen,Freiburg,10,6.0,277,1.6,-0.6,7.0,277,1.8,0.2
T023,E0,Leicester,Bournemouth,10,7.0,310,0.4,-0.8,5.0,272,1.4,-0.2
T024,I1,Inter,Torino,10,7.0,348,2.0,1.2,6.0,348,2.0,0.4
T025,F1,Toulouse,Angers,10,15.0,259,0.6,-0.8,16.0,301,0.6,-1.0
T026,I1,Roma,Inter,10,14.0,349,1.8,0.8,15.0,349,2.0,1.0
T027,I1,Torino,Como,10,5.0,350,0.8,-0.4,6.0,8,1.6,0.0
T028,D1,Werder Bremen,Leverkusen,10,6.0,279,1.8,-0.4,7.0,313,2.2,1.0
T029,SP1,Vallecano,Alaves,10,6.0,200,1.2,0.0,8.0,276,0.6,-1.2
T030,SP1,Las Palmas,Girona,10,5.0,162,0.8,-0.6,7.0,162,1.0,-0.4
T031,I1,Venezia,Udinese,10,3.0,47,0.8,-0.4,5.0,351,1.2,-0.4
T032,D1,Ein Frankfurt,Bochum,11,6.0,314,1.6,0.6,6.0,110,0.2,-2.2
T033,E0,Southampton,Everton,11,7.0,313,0.2,-1.2,7.0,351,1.8,0.6
T034,F1,Nantes,Marseille,11,7.0,337,0.6,-0.8,7.0,337,1.4,0.4
T035,I1,Parma,Genoa,11,5.0,124,0.8,-0.2,4.0,314,0.2,-2.2
T036,D1,Mainz,Dortmund,11,6.0,315,1.0,-0.2,7.0,315,1.8,0.4
T037,E0,Brentford,Bournemouth,11,5.0,124,1.4,0.2,7.0,276,2.0,0.8
T038,F1,Lens,Nantes,11,7.0,158,1.0,-0.2,6.0,338,0.4,-1.0
T039,F1,St Etienne,Montpellier,11,13.0,267,1.2,-0.2,13.0,339,0.6,-1.8
T040,SP1,Girona,Espanol,11,13.0,165,1.8,0.2,20.0,278,0.6,-1.4
T041,E0,Crystal Palace,Newcastle,11,7.0,354,1.0,-0.4,5.0,316,1.2,-0.2
T042,D1,Bochum,Werder Bremen,12,7.0,114,0.2,-2.6,7.0,284,1.0,-0.6
T043,E0,Fulham,Arsenal,12,3.0,166,2.0,0.4,4.0,356,2.0,1.4
T044,SP1,Getafe,Espanol,12,8.0,319,0.8,-0.4,9.0,280,0.6,-1.6
T045,E0,Arsenal,Everton,12,6.0,357,2.2,1.6,10.0,356,1.0,-0.2
T046,E0,Southampton,Tottenham,12,8.0,319,0.2,-1.6,7.0,357,0.8,0.2
T047,I1,Verona,Milan,12,5.0,282,0.6,-2.0,5.0,357,1.2,0.4
T048,D1,Leverkusen,Freiburg,12,7.0,320,2.6,1.4,8.0,286,1.6,-0.2
T049,E0,Brentford,Nott'm Forest,12,6.0,130,1.4,0.4,7.0,92,1.8,-0.6
T050,I1,Inter,Como,12,7.0,357,2.6,2.8,8.0,16,1.2,0.0
T051,E0,Southampton,West Ham,12,4.0,321,0.4,-2.0,5.0,359,1.0,-0.8
T052,I1,Milan,Roma,12,9.0,358,1.6,0.6,7.0,359,1.2,0.6
T053,D1,Heidenheim,Union Berlin,1,20.0,49,0.0,-2.6,21.0,185,0.0,-1.6
T054,D1,Hoffenheim,Wolfsburg,1,21.0,321,1.0,-0.4,20.0,321,1.8,0.6
T055,D1,RB Leipzig,Werder Bremen,1,23.0,287,1.2,-1.2,22.0,287,2.0,1.0
T056,F1,Rennes,Brest,1,7.0,345,1.2,0.8,7.0,193,1.8,0.4
T057,SP1,Real Madrid,Las Palmas,1,16.0,361,2.0,1.0,7.0,171,2.0,0.4
T058,D1,Mainz,Stuttgart,1,6.0,324,1.8,0.6,7.0,256,2.4,1.4
T059,F1,Lens,Angers,1,8.0,166,1.4,0.2,7.0,312,1.8,0.2
T060,SP1,Vallecano,Girona,1,7.0,210,1.4,0.2,8.0,172,1.2,-0.2
T061,SP1,Ath Bilbao,Leganes,1,7.0,362,2.6,1.0,8.0,172,1.4,-0.8
T062,I1,Parma,Lecce,1,5.0,136,1.0,-0.2,5.0,136,0.8,-1.4
T063,SP1,Getafe,Sevilla,2,6.0,325,1.4,0.4,7.0,363,1.6,0.0
T064,F1,Angers,Le Havre,2,7.0,313,1.8,0.6,7.0,53,0.2,-1.8
T065,SP1,Valencia,Celta,2,7.0,363,1.0,-1.2,6.0,363,0.8,-0.2
T066,SP1,Real Madrid,Ath Madrid,2,7.0,364,2.4,1.6,7.0,364,2.0,0.6
T067,F1,Auxerre,Toulouse,2,8.0,58,0.4,-1.2,7.0,272,1.0,-0.2
T068,I1,Cagliari,Parma,2,6.0,289,1.4,0.2,9.0,137,0.4,-0.8
T069,SP1,Celta,Osasuna,2,6.0,366,1.0,-0.2,6.0,252,1.4,0.2
T070,SP1,Las Palmas,Barcelona,2,6.0,176,0.2,-1.4,5.0,366,2.6,2.2
T071,F1,Nice,Montpellier,2,7.0,350,2.0,1.0,7.0,350,1.2,-1.0
T072,SP1,Getafe,Betis,2,9.0,328,2.2,1.0,7.0,366,1.4,0.2
T073,E0,Crystal Palace,Aston Villa,2,3.0,368,1.8,0.8,3.0,255,1.2,-0.2
T074,I1,Bologna,Milan,2,5.0,367,1.6,0.2,5.0,367,2.0,0.6
T075,SP1,Betis,Real Madrid,3,6.0,367,2.0,0.8,6.0,367,1.6,0.8
T076,I1,Juventus,Verona,3,8.0,368,2.4,1.0,8.0,292,1.4,-0.8
T077,E0,Tottenham,Bournemouth,3,11.0,369,1.8,0.8,12.0,293,1.2,0.6
T078,D1,Union Berlin,Bayern Munich,3,6.0,195,1.2,-0.6,7.0,331,2.0,1.6
T079,SP1,Osasuna,Getafe,3,14.0,254,1.2,0.0,7.0,331,1.8,0.2
T080,F1,Reims,Marseille,3,13.0,278,0.2,-1.4,13.0,354,1.2,0.0
T081,E0,Arsenal,Fulham,4,16.0,371,1.6,0.4,16.0,181,1.8,0.2
T082,D1,Bochum,Stuttgart,4,8.0,129,0.8,-0.8,7.0,265,0.4,-0.8
T083,D1,Werder Bremen,Ein Frankfurt,4,7.0,299,1.2,-0.6,7.0,333,1.2,-1.0
T084,D1,St Pauli,M'gladbach,4,8.0,27,0.8,-0.8,8.0,333,1.8,0.2
T085,I1,Atalanta,Lazio,4,7.0,372,1.4,1.2,6.0,372,1.2,-0.8
T086,D1,M'gladbach,Freiburg,4,6.0,334,2.0,0.8,7.0,300,0.6,-0.8
T087,D1,Leverkusen,Union Berlin,4,7.0,334,2.4,1.0,6.0,198,2.0,0.4
T088,D1,Bochum,Augsburg,4,7.0,130,0.6,-1.6,8.0,334,1.6,0.0
T089,SP1,Espanol,Getafe,4,6.0,296,1.6,1.0,6.0,335,1.8,0.6
T090,D1,Heidenheim,Bayern Munich,4,6.0,63,1.4,-0.2,7.0,335,1.6,0.4
T091,F1,Nantes,Paris SG,4,4.0,357,1.2,-0.2,3.0,356,3.0,2.4
T092,D1,Stuttgart,Heidenheim,4,6.0,268,0.8,0.2,6.0,64,1.2,-1.0
T093,D1,Wolfsburg,Freiburg,4,7.0,336,0.2,-0.8,7.0,302,1.4,-0.4
T094,D1,Ein Frankfurt,RB Leipzig,4,6.0,336,2.0,0.8,7.0,302,2.0,0.8
T095,D1,Werder Bremen,St Pauli,4,8.0,302,2.4,1.0,7.0,30,1.6,0.2
T096,F1,Angers,Lille,4,7.0,324,0.6,-1.0,7.0,358,1.8,0.4
T097,F1,Nantes,Angers,5,7.0,359,1.0,-0.2,7.0,325,0.6,-1.0
T098,I1,Empoli,Lazio,5,7.0,262,0.6,-0.8,6.0,376,1.8,0.6
T099,SP1,Las Palmas,Vallecano,5,6.0,186,1.2,-0.2,7.0,224,0.8,-1.6
T100,D1,Stuttgart,Augsburg,5,8.0,270,1.4,0.6,7.0,338,0.8,-1.0

## Answer part 1

row_id,prediction
T001,A
T002,A
T003,A
T004,A
T005,D
T006,H
T007,A
T008,H
T009,H
T010,A
T011,H
T012,H
T013,H
T014,A
T015,H
T016,H
T017,H
T018,D
T019,A
T020,H
T021,A
T022,D
T023,A
T024,H
T025,D
T026,D
T027,A
T028,A
T029,H
T030,A
T031,A
T032,H
T033,A
T034,A
T035,H
T036,A
T037,D
T038,H
T039,H
T040,H
T041,D
T042,A
T043,A
T044,H
T045,H
T046,A
T047,A
T048,H
T049,D
T050,H
T051,A
T052,H
T053,D
T054,A
T055,A
T056,D
T057,H
T058,D
T059,D
T060,H
T061,H
T062,H
T063,D
T064,H
T065,H
T066,H
T067,A
T068,H
T069,A
T070,A
T071,H
T072,H
T073,H
T074,A
T075,A
T076,H
T077,H
T078,A
T079,A
T080,A
T081,H
T082,A
T083,H
T084,A
T085,H
T086,H
T087,H
T088,A
T089,D
T090,A
T091,A
T092,H
T093,A
T094,D
T095,H
T096,A
T097,H
T098,A
T099,H
T100,H

## Prompt part 2

Continue with the next rows, same rules, same format (row_id,prediction only):

Test rows T101 to T200:
row_id,Div,HomeTeam,AwayTeam,month,home_rest_days,home_prior_matches,home_points_last5,home_goal_difference_last5,away_rest_days,away_prior_matches,away_points_last5,away_goal_difference_last5
T101,D1,Ein Frankfurt,St Pauli,5,7.0,338,1.6,1.0,8.0,32,1.2,0.0
T102,SP1,Barcelona,Real Madrid,5,8.0,376,2.6,0.8,7.0,376,2.4,0.6
T103,SP1,Real Madrid,Mallorca,5,3.0,377,2.4,0.6,4.0,187,1.4,0.2
T104,SP1,Getafe,Ath Bilbao,5,5.0,339,0.0,-1.6,4.0,377,2.0,0.6
T105,SP1,Vallecano,Betis,5,6.0,225,1.4,-0.6,4.0,377,2.0,1.2
T106,F1,Strasbourg,Le Havre,5,7.0,284,1.6,0.4,7.0,67,0.8,-1.2
T107,E0,Man City,Bournemouth,5,10.0,378,2.6,1.4,10.0,302,1.6,0.2
T108,SP1,Vallecano,Mallorca,5,6.0,227,2.0,0.0,6.0,189,0.6,-0.6
T109,SP1,Alaves,Osasuna,5,6.0,303,2.0,0.4,6.0,265,2.0,0.6
T110,E0,Wolves,Man City,8,83.0,266,0.8,-0.4,83.0,380,2.6,1.2
T111,SP1,Valencia,Sociedad,8,85.0,380,1.4,0.4,84.0,380,0.8,-1.2
T112,E0,Newcastle,Liverpool,8,9.0,343,1.0,0.0,10.0,381,1.0,-0.2
T113,SP1,Sevilla,Getafe,8,8.0,381,0.6,-1.0,8.0,343,1.2,-0.6
T114,SP1,Celta,Betis,8,4.0,382,1.4,-0.2,5.0,382,1.2,-0.4
T115,I1,Cremonese,Sassuolo,8,6.0,39,1.2,-0.8,6.0,343,0.8,-0.8
T116,D1,Hoffenheim,Ein Frankfurt,8,7.0,341,1.0,-0.8,7.0,341,2.2,1.8
T117,E0,Wolves,Everton,8,7.0,268,0.2,-1.8,6.0,382,2.4,1.2
T118,SP1,Girona,Sevilla,8,6.0,192,0.6,-2.2,5.0,382,0.6,-1.0
T119,D1,Dortmund,Wolfsburg,9,8.0,343,2.6,2.0,8.0,343,1.8,0.6
T120,F1,Paris SG,Auxerre,9,5.0,366,2.4,1.2,6.0,77,1.2,-0.4
T121,I1,Pisa,Fiorentina,9,6.0,4,0.2,-0.8,7.0,384,1.0,-0.4
T122,SP1,Betis,Osasuna,9,9.0,386,1.6,0.4,3.0,272,1.4,0.2
T123,I1,Parma,Lecce,10,5.0,157,1.0,-0.6,6.0,157,0.4,-1.2
T124,D1,Hamburg,Mainz,10,7.0,107,1.0,-1.2,8.0,345,0.8,-0.2
T125,E0,Burnley,Leeds,10,13.0,273,0.2,-1.4,14.0,121,1.0,0.0
T126,SP1,Ath Madrid,Osasuna,10,13.0,388,2.2,1.2,15.0,274,1.4,0.0
T127,E0,Liverpool,Man United,10,15.0,387,1.8,0.2,15.0,387,1.8,-0.2
T128,E0,Chelsea,Sunderland,10,7.0,388,1.4,0.2,7.0,84,1.6,0.2
T129,I1,Cremonese,Atalanta,10,5.0,45,0.8,-0.6,6.0,387,1.8,1.2
T130,F1,Angers,Lorient,10,8.0,336,0.4,-1.6,7.0,232,1.0,-0.8
T131,F1,Lyon,Strasbourg,10,8.0,370,1.2,-0.4,9.0,293,2.0,1.2
T132,F1,Nantes,Monaco,10,5.0,371,1.2,-0.2,4.0,371,1.6,0.4
T133,D1,Mainz,Werder Bremen,11,6.0,348,0.6,-1.0,8.0,314,1.4,-1.0
T134,SP1,Elche,Sociedad,11,5.0,125,0.8,-0.8,6.0,391,1.4,0.0
T135,E0,Everton,Fulham,11,5.0,390,1.0,-0.8,7.0,200,0.6,-0.6
T136,E0,Sunderland,Arsenal,11,5.0,86,2.0,0.4,7.0,390,3.0,1.4
T137,F1,Metz,Nice,11,7.0,225,1.2,-1.6,8.0,373,2.0,0.6
T138,D1,Dortmund,Stuttgart,11,14.0,350,1.6,0.2,13.0,282,2.4,0.8
T139,E0,Bournemouth,West Ham,11,13.0,315,1.4,-0.4,14.0,391,1.2,-0.4
T140,E0,Wolves,Crystal Palace,11,14.0,277,0.2,-1.8,13.0,391,1.0,0.0
T141,I1,Udinese,Bologna,11,13.0,391,1.4,-0.4,13.0,391,2.2,1.2
T142,I1,Cremonese,Roma,11,16.0,49,1.0,0.0,14.0,391,1.8,0.4
T143,SP1,Levante,Ath Bilbao,11,8.0,241,0.2,-1.4,7.0,393,0.8,-1.0
T144,SP1,Sociedad,Villarreal,11,8.0,393,2.2,0.8,8.0,393,2.6,1.8
T145,E0,Arsenal,Brentford,12,3.0,393,2.2,1.2,4.0,165,1.8,0.4
T146,E0,Leeds,Chelsea,12,4.0,127,0.6,-1.2,3.0,393,2.0,1.0
T147,D1,Wolfsburg,Union Berlin,12,6.0,352,0.8,-0.6,7.0,216,1.0,-0.2
T148,D1,Heidenheim,Freiburg,12,7.0,80,0.8,-2.0,6.0,318,1.4,-0.2
T149,SP1,Betis,Barcelona,12,6.0,394,1.6,0.6,4.0,395,3.0,2.4
T150,E0,Arsenal,Wolves,12,7.0,395,1.6,0.8,5.0,281,0.0,-2.0
T151,SP1,Mallorca,Elche,12,8.0,205,1.0,-0.6,6.0,129,1.0,0.0
T152,SP1,Alaves,Real Madrid,12,8.0,319,1.2,-0.4,7.0,396,1.2,0.2
T153,I1,Roma,Como,12,8.0,394,1.2,0.2,9.0,52,1.6,0.4
T154,D1,RB Leipzig,Leverkusen,12,8.0,320,1.4,0.8,7.0,354,1.8,1.4
T155,E0,Brighton,Sunderland,12,7.0,320,1.4,0.0,6.0,92,1.4,-0.4
T156,I1,Pisa,Juventus,12,6.0,16,0.4,-0.8,7.0,396,2.0,0.4
T157,SP1,Osasuna,Ath Bilbao,1,14.0,283,1.4,0.2,12.0,398,1.2,-0.6
T158,I1,Atalanta,Torino,1,3.0,399,2.4,0.8,3.0,399,1.8,0.6
T159,E0,Chelsea,Brentford,1,10.0,401,0.6,-0.4,10.0,173,2.6,2.0
T160,F1,Angers,Marseille,1,13.0,345,1.8,0.6,13.0,379,1.4,0.4
T161,F1,Nantes,Paris FC,1,14.0,379,0.8,-1.0,14.0,17,0.4,-1.2
T162,E0,West Ham,Sunderland,1,7.0,402,0.8,-0.8,7.0,98,1.2,-0.4
T163,D1,Freiburg,FC Koln,1,7.0,324,1.6,0.0,8.0,290,0.8,-0.8
T164,I1,Cagliari,Verona,1,7.0,326,1.4,-0.4,5.0,326,0.4,-0.8
T165,SP1,Getafe,Celta,2,6.0,363,0.4,-1.2,7.0,401,2.0,1.0
T166,E0,Leeds,Nott'm Forest,2,6.0,138,1.0,-0.8,5.0,138,1.6,0.2
T167,D1,Heidenheim,Hamburg,2,6.0,88,0.4,-1.0,7.0,121,0.8,-0.2
T168,F1,Le Havre,Strasbourg,2,9.0,88,1.0,-0.2,7.0,305,1.6,0.6
T169,I1,Roma,Cagliari,2,7.0,403,2.0,1.0,9.0,327,2.0,0.6
T170,E0,Chelsea,Leeds,2,3.0,405,2.4,1.2,4.0,139,1.4,-0.4
T171,SP1,Espanol,Celta,2,5.0,327,0.2,-1.4,8.0,403,1.4,0.2
T172,SP1,Real Madrid,Sociedad,2,6.0,403,3.0,2.2,7.0,403,2.6,1.2
T173,SP1,Levante,Valencia,2,7.0,250,1.0,-0.6,7.0,403,1.4,-0.2
T174,D1,Wolfsburg,Augsburg,2,6.0,362,0.4,-0.8,6.0,362,2.0,0.2
T175,D1,Wolfsburg,Hamburg,3,6.0,364,0.2,-1.4,3.0,126,1.4,0.2
T176,I1,Juventus,Pisa,3,6.0,407,1.0,0.0,5.0,27,0.2,-1.0
T177,D1,St Pauli,Ein Frankfurt,3,8.0,58,1.8,-0.4,7.0,364,1.4,0.4
T178,SP1,Valencia,Alaves,3,7.0,406,1.2,-0.2,9.0,330,1.0,-0.6
T179,E0,Aston Villa,West Ham,3,7.0,296,0.8,-1.2,8.0,410,1.2,-0.4
T180,SP1,Celta,Alaves,3,7.0,408,1.6,0.4,9.0,332,0.6,-0.6
T181,D1,Hoffenheim,Mainz,4,15.0,367,1.0,-0.8,13.0,367,1.8,0.6
T182,D1,Ein Frankfurt,FC Koln,4,14.0,367,1.4,0.2,15.0,299,0.6,-0.6
T183,F1,Monaco,Marseille,4,14.0,389,3.0,1.6,14.0,389,1.8,0.0
T184,SP1,Getafe,Ath Bilbao,4,15.0,371,1.8,0.4,14.0,409,1.4,-0.4
T185,I1,Juventus,Genoa,4,16.0,410,1.6,0.6,17.0,372,1.8,0.4
T186,F1,Lyon,Lorient,4,7.0,390,0.6,-0.4,7.0,252,1.2,0.0
T187,D1,Wolfsburg,M'gladbach,4,7.0,370,0.8,-0.8,6.0,370,1.2,0.2
T188,I1,Parma,Pisa,4,7.0,185,1.0,-0.8,6.0,33,0.6,-1.6
T189,F1,Le Havre,Metz,4,8.0,98,0.8,-0.2,7.0,244,0.4,-1.0
T190,I1,Fiorentina,Sassuolo,4,6.0,413,2.2,1.0,9.0,375,1.4,0.0
T191,SP1,Girona,Mallorca,5,6.0,223,0.8,-0.4,6.0,223,1.4,0.4
T192,E0,Everton,Man City,5,9.0,414,0.8,-0.2,12.0,413,2.2,1.0
T193,D1,Wolfsburg,Bayern Munich,5,6.0,372,1.0,-0.6,7.0,372,2.6,1.8
T194,D1,Hoffenheim,Werder Bremen,5,7.0,372,1.6,0.2,7.0,338,0.8,-0.6
T195,E0,Fulham,Bournemouth,5,7.0,225,1.4,-0.4,6.0,339,2.2,1.0
T196,SP1,Sevilla,Espanol,5,5.0,414,1.2,-0.4,6.0,338,0.4,-1.2
T197,SP1,Osasuna,Ath Madrid,5,4.0,301,0.8,-0.4,3.0,415,1.2,0.0
T198,SP1,Betis,Elche,5,3.0,415,1.8,0.8,3.0,149,2.0,0.2
T199,SP1,Ath Madrid,Girona,5,5.0,416,1.8,0.4,3.0,226,0.4,-0.6
T200,I1,Bologna,Inter,5,6.0,417,1.4,-0.4,6.0,417,2.2,1.6

## Answer part 2

row_id,prediction
T101,H
T102,H
T103,H
T104,A
T105,A
T106,H
T107,H
T108,H
T109,D
T110,A
T111,H
T112,D
T113,A
T114,H
T115,D
T116,A
T117,A
T118,D
T119,H
T120,H
T121,A
T122,H
T123,H
T124,D
T125,D
T126,H
T127,H
T128,H
T129,A
T130,A
T131,A
T132,A
T133,D
T134,A
T135,H
T136,A
T137,A
T138,A
T139,H
T140,A
T141,A
T142,A
T143,A
T144,A
T145,H
T146,A
T147,D
T148,A
T149,A
T150,H
T151,D
T152,A
T153,D
T154,A
T155,H
T156,A
T157,H
T158,H
T159,A
T160,H
T161,H
T162,A
T163,H
T164,H
T165,A
T166,A
T167,D
T168,A
T169,H
T170,H
T171,A
T172,H
T173,A
T174,A
T175,A
T176,H
T177,A
T178,H
T179,H
T180,H
T181,A
T182,H
T183,H
T184,H
T185,H
T186,A
T187,A
T188,H
T189,H
T190,H
T191,A
T192,A
T193,A
T194,H
T195,A
T196,H
T197,A
T198,H
T199,H
T200,A

