# MAE Results History

Mean absolute error in PPR Fantasy points, by prediction season

**Bolded = best model that season.**

### Original WR Baseline projections

*2024*
Linear Regression: 46.59
Random Forest: 49.13
Baseline : 51.54

Notes: Trained on 2021 > 2022 and 2022 > 2023, tested on 2023 > 2024. Only had volume features at the time.

### Completed WR only model

*2020*
Baseline: 45.40 
Linear: 46.00
Ridge: 46.28 
Random Forest: 46.54 
XGBoost: 46.28 
Ensemble: **45.18**

*2021*
Baseline: 47.54 
Linear: 45.99 
Ridge: **45.98** 
Random Forest: 47.27 
XGBoost: 47.85 
Ensemble: 46.33

*2022*
Baseline: 40.73 
Linear: 40.89 
Ridge: 40.50
Random Forest: 40.50
XGBoost: 40.17
Ensemble: **39.77**

*2023*
Baseline: 38.78
Linear: 38.78
Ridge: 39.02
Random Forest: 39.91
XGBoost: 38.12
Ensemble: **37.93**

*2024*
Baseline: 48.10
Linear: 42.40
Ridge: **42.36**
Random Forest: 44.52
XGBoost: 44.32
Ensemble: 42.71

Notes: The Linear+XGBoost ensemble wins outright in 3 of 5 seasons; Ridge Regression wins the other 2. Between the two, one of them is the best or second-best performer in every season tested. Random Forest, the model this project started with, never wins a single season once evaluated head-to-head.

### Initial WR + RB + TE model

*2020*
Linear Regression MAE: 33.74
Ridge Regression MAE: 34.24
Baseline MAE: 36.37
Random Forest MAE: 33.93
XGBoost MAE: 33.08
Ensemble MAE: **32.67**

*2021*
Linear Regression MAE: 36.3
Ridge Regression MAE: **31.93**
Baseline MAE: 32.61
Random Forest MAE: 32.99
XGBoost MAE: 32.52
Ensemble MAE: 33.09

*2022*
Linear Regression MAE: 31.54
Ridge Regression MAE: 28.85
Baseline MAE: **26.63**
Random Forest MAE: 29.1
XGBoost MAE: 30.17
Ensemble MAE: 30.18

*2023*
Linear Regression MAE: 28.98
Ridge Regression MAE: 28.83
Baseline MAE: 28.56
Random Forest MAE: 29.65
XGBoost MAE: 28.8
Ensemble MAE: **27.79**

*2024*
Linear Regression MAE: 31.19
Ridge Regression MAE: 31.2
Baseline MAE: 32.41
Random Forest MAE: 31.38
XGBoost MAE: **30.18**
Ensemble MAE: 30.6

Notes: Verified that there was some slight leakage causing significantly improved MAEs in this section. 

### Debugged and cleaned WR + RB + TE model Pre final model development
Predicting: 2020 | Position: WR
Training: (159, 21)
Testing: (169, 21)
Baseline MAE: 45.4
Linear Regression MAE: 48.63
Ridge Regression MAE: 47.81
Random Forest MAE: 46.89
XGBoost MAE: 46.12
Ensemble MAE: 46.27
Best model this season: Baseline (MAE: 45.4 )

Predicting: 2020 | Position: RB
Training: (107, 21)
Testing: (114, 21)
Baseline MAE: 55.76
Linear Regression MAE: 54.2
Ridge Regression MAE: 53.55
Random Forest MAE: 54.97
XGBoost MAE: 55.94
Ensemble MAE: 52.63
Best model this season: Ensemble (MAE: 52.63 )

Predicting: 2020 | Position: TE
Training: (91, 21)
Testing: (95, 21)
Baseline MAE: 36.37
Linear Regression MAE: 33.74
Ridge Regression MAE: 34.24
Random Forest MAE: 33.93
XGBoost MAE: 33.08
Ensemble MAE: 32.67
Best model this season: Ensemble (MAE: 32.67 )

Predicting: 2021 | Position: WR
Training: (328, 21)
Testing: (187, 21)
Baseline MAE: 47.54
Linear Regression MAE: 46.73
Ridge Regression MAE: 45.56
Random Forest MAE: 46.85
XGBoost MAE: 47.44
Ensemble MAE: 46.16
Best model this season: Ridge Regression (MAE: 45.56 )

Predicting: 2021 | Position: RB
Training: (221, 21)
Testing: (123, 21)
Baseline MAE: 49.78
Linear Regression MAE: 51.05
Ridge Regression MAE: 47.01
Random Forest MAE: 47.55
XGBoost MAE: 48.7
Ensemble MAE: 48.54
Best model this season: Ridge Regression (MAE: 47.01 )

Predicting: 2021 | Position: TE
Training: (186, 21)
Testing: (97, 21)
Baseline MAE: 32.61
Linear Regression MAE: 36.3
Ridge Regression MAE: 31.93
Random Forest MAE: 32.99
XGBoost MAE: 32.52
Ensemble MAE: 33.09
Best model this season: Ridge Regression (MAE: 31.93 )

Predicting: 2022 | Position: WR
Training: (515, 21)
Testing: (186, 21)
Baseline MAE: 40.73
Linear Regression MAE: 40.31
Ridge Regression MAE: 40.09
Random Forest MAE: 41.02
XGBoost MAE: 40.45
Ensemble MAE: 39.66
Best model this season: Ensemble (MAE: 39.66 )

Predicting: 2022 | Position: RB
Training: (344, 21)
Testing: (120, 21)
Baseline MAE: 51.15
Linear Regression MAE: 51.1
Ridge Regression MAE: 50.13
Random Forest MAE: 51.77
XGBoost MAE: 51.94
Ensemble MAE: 49.94
Best model this season: Ensemble (MAE: 49.94 )

Predicting: 2022 | Position: TE
Training: (283, 21)
Testing: (99, 21)
Baseline MAE: 26.63
Linear Regression MAE: 31.54
Ridge Regression MAE: 28.85
Random Forest MAE: 29.1
XGBoost MAE: 30.17
Ensemble MAE: 30.18
Best model this season: Baseline (MAE: 26.63 )

Predicting: 2023 | Position: WR
Training: (701, 21)
Testing: (167, 21)
Baseline MAE: 38.78
Linear Regression MAE: 40.9
Ridge Regression MAE: 40.52
Random Forest MAE: 40.29
XGBoost MAE: 39.11
Ensemble MAE: 39.42
Best model this season: Baseline (MAE: 38.78 )

Predicting: 2023 | Position: RB
Training: (464, 21)
Testing: (114, 21)
Baseline MAE: 54.89
Linear Regression MAE: 51.82
Ridge Regression MAE: 51.7
Random Forest MAE: 51.98
XGBoost MAE: 49.02
Ensemble MAE: 50.06
Best model this season: XGBoost (MAE: 49.02 )

Predicting: 2023 | Position: TE
Training: (382, 21)
Testing: (95, 21)
Baseline MAE: 28.56
Linear Regression MAE: 28.98
Ridge Regression MAE: 28.83
Random Forest MAE: 29.65
XGBoost MAE: 28.8
Ensemble MAE: 27.79
Best model this season: Ensemble (MAE: 27.79 )

Predicting: 2024 | Position: WR
Training: (868, 21)
Testing: (173, 21)
Baseline MAE: 48.1
Linear Regression MAE: 43.21
Ridge Regression MAE: 43.18
Random Forest MAE: 44.81
XGBoost MAE: 44.13
Ensemble MAE: 42.94
Best model this season: Ensemble (MAE: 42.94 )

Predicting: 2024 | Position: RB
Training: (578, 21)
Testing: (108, 21)
Baseline MAE: 49.07
Linear Regression MAE: 51.57
Ridge Regression MAE: 51.12
Random Forest MAE: 48.53
XGBoost MAE: 47.5
Ensemble MAE: 48.67
Best model this season: XGBoost (MAE: 47.5 )

Predicting: 2024 | Position: TE
Training: (477, 21)
Testing: (95, 21)
Baseline MAE: 32.41
Linear Regression MAE: 31.19
Ridge Regression MAE: 31.2
Random Forest MAE: 31.38
XGBoost MAE: 30.18
Ensemble MAE: 30.6
Best model this season: XGBoost (MAE: 30.18 )

Notes: Giant variance in MAE between positions, unlikely to be leakage though, because RB is so much higher than WR on average. TE is eyebrow-raisingly low, though...

### Final WR + RB + TE model pre XGBoost tuning experimentation
    season position  linear_mae  ridge_mae  baseline_mae  random_forest_mae  xgboost_mae  ensemble_mae     best_model   best_mae
0     2020       WR   49.604254  48.019791     45.403905          46.800519    46.653796     46.913399       Baseline  45.403905
1     2020       RB   55.605055  53.518050     55.762281          55.066591    54.604642     52.937667       Ensemble  52.937667
2     2020       TE   34.595364  34.223247     36.367368          33.856725    33.367862     32.787292       Ensemble  32.787292
3     2021       WR   46.240402  46.111259     47.539144          46.406968    46.922000     45.443553       Ensemble  45.443553
4     2021       RB   51.715816  48.512364     49.783415          48.412203    48.909700     48.610417  Random Forest  48.412203
5     2021       TE   37.918337  32.858874     32.614227          32.552982    32.839628     34.446079  Random Forest  32.552982
6     2022       WR   41.318066  40.690437     40.732366          40.125708    39.627826     39.612640       Ensemble  39.612640
7     2022       RB   51.325907  50.308100     51.147667          51.773021    51.358877     49.488339       Ensemble  49.488339
8     2022       TE   31.714421  28.976261     26.632121          29.189591    30.198041     30.124323       Baseline  26.632121
9     2023       WR   40.037082  39.552255     38.779521          39.102153    38.725367     38.602560       Ensemble  38.602560
10    2023       RB   51.894595  51.565047     54.893684          50.433916    47.810402     49.013085        XGBoost  47.810402
11    2023       TE   30.115058  29.549170     28.555579          29.338762    29.021176     28.211070       Ensemble  28.211070
12    2024       WR   42.952164  43.088732     48.095607          43.629428    44.295629     42.793026       Ensemble  42.793026
13    2024       RB   52.286312  51.942118     49.070185          46.425231    46.044560     48.503517        XGBoost  46.044560
14    2024       TE   31.065786  30.717415     32.407158          31.480033    29.604682     29.910521        XGBoost  29.604682

Average best MAE by position:
position
TE    29.957630
WR    42.371137
RB    48.938634

OVERALL BEST MODEL
Best model by average MAE: ensemble_mae
Average MAE:         41.16
linear_mae           43.226
ridge_mae            41.976
baseline_mae         42.519
random_forest_mae    41.640
xgboost_mae          41.332
ensemble_mae         41.160

Notes: Apologies for the formattings inconsistencies. This section is much better organized and readable so will stick with this from here. No major differences from previous section, tight end still concerns me but as of now haven't found whatever problem there may be.

### XGBoost tuned WR + RB TE model


    season position  linear_mae  ridge_mae  baseline_mae  random_forest_mae  xgboost_mae  ensemble_mae best_model   best_mae
0     2020       WR   49.604254  48.019791     45.403905          46.800519    46.230264     46.513892   Baseline  45.403905
1     2020       RB   55.605055  53.518050     55.762281          55.066591    53.514429     51.260676   Ensemble  51.260676
2     2020       TE   34.595364  34.223247     36.367368          33.856725    33.367862     32.787292   Ensemble  32.787292
3     2021       WR   46.240402  46.111259     47.539144          46.406968    46.773460     45.561395   Ensemble  45.561395
4     2021       RB   51.715816  48.512364     49.783415          48.412203    47.089194     47.619270    XGBoost  47.089194
5     2021       TE   37.918337  32.858874     32.614227          32.552982    32.312382     33.787647    XGBoost  32.312382
6     2022       WR   41.318066  40.690437     40.732366          40.125708    38.230013     38.563552    XGBoost  38.230013
7     2022       RB   51.325907  50.308100     51.147667          51.773021    48.257496     48.713047    XGBoost  48.257496
8     2022       TE   31.714421  28.976261     26.632121          29.189591    28.634698     29.668113   Baseline  26.632121
9     2023       WR   40.037082  39.552255     38.779521          39.102153    37.124396     37.846787    XGBoost  37.124396
10    2023       RB   51.894595  51.565047     54.893684          50.433916    46.257852     48.260625    XGBoost  46.257852
11    2023       TE   30.115058  29.549170     28.555579          29.338762    27.729491     28.285886    XGBoost  27.729491
12    2024       WR   42.952164  43.088732     48.095607          43.629428    43.678498     42.586953   Ensemble  42.586953
13    2024       RB   52.286312  51.942118     49.070185          46.425231    43.953228     47.285598    XGBoost  43.953228
14    2024       TE   31.065786  30.717415     32.407158          31.480033    29.474697     29.812345    XGBoost  29.474697

Average best MAE by position:
position
TE    29.787197
WR    41.781333
RB    47.363689

Best model by average MAE: xgboost_mae
Average MAE: 40.18
linear_mae           43.226
ridge_mae            41.976
baseline_mae         42.519
random_forest_mae    41.640
xgboost_mae          40.175
ensemble_mae         40.570

Notes: Tuning had a HUGE EFFECT ON MAES!!!!! XGBoost and Ensemble now win 14 out of 15 times, the only loss coming to Baseline in 2022 on TEs, where XGBoost still came in second. The best model is now officially XGBoost, cutting its MAE down by a full point from the previous results. 

### QB + Age features improvements

Training rows: 1041
Training rows: 686
Training rows: 572
Training rows: 361
Features: 26

    season position  linear_mae  ridge_mae  baseline_mae  random_forest_mae  xgboost_mae  ensemble_mae        best_model   best_mae
0     2020       WR   49.520337  45.327286     45.403905          46.691976    46.230405     46.600084  Ridge Regression  45.327286
1     2020       RB   55.448935  51.778477     55.762281          55.176590    55.349810     52.565451  Ridge Regression  51.778477
2     2020       TE   32.810815  34.319804     36.367368          33.687930    33.585338     32.547398          Ensemble  32.547398
3     2020       QB  106.096948  86.993221     70.256842          76.178568    78.170176     87.627749          Baseline  70.256842
4     2021       WR   46.034130  45.394616     47.539144          46.597065    47.224642     45.717051  Ridge Regression  45.394616
5     2021       RB   50.354137  47.956251     49.783415          48.583137    53.129342     49.745701  Ridge Regression  47.956251
6     2021       TE   38.953992  34.563589     32.614227          32.738832    32.789547     34.755523          Baseline  32.614227
7     2021       QB   73.322330  66.987339     59.607869          63.521048    63.354216     65.872072          Baseline  59.607869
8     2022       WR   42.085094  41.415258     40.732366          40.132822    40.599090     40.117529          Ensemble  40.117529
9     2022       RB   52.422892  48.881438     51.147667          50.773081    49.186270     49.157782  Ridge Regression  48.881438
10    2022       TE   30.848821  26.952041     26.632121          29.143579    29.378979     29.372011          Baseline  26.632121
11    2022       QB   64.017701  61.412117     56.990746          66.019506    73.287498     65.345426          Baseline  56.990746
12    2023       WR   40.038129  38.949029     38.779521          39.085441    37.674430     37.963731           XGBoost  37.674430
13    2023       RB   51.549063  50.100551     54.893684          50.188279    48.640778     49.508237           XGBoost  48.640778
14    2023       TE   30.033715  28.737031     28.555579          29.284715    29.230358     28.879728          Baseline  28.555579

Average best MAE by position:
position
TE    30.109219
WR    42.289130
RB    48.771130
QB    64.269126

### 1999–2025 data, 20-season walk-forward backtest + 2025 holdout

Data: nflverse weekly stats 1999–2025. Each season from 2005 to 2024 is predicted using only earlier seasons (20 test seasons per position). 2025 is held out and tested once at the end.
Final model: unweighted average of Linear + Ridge + XGBoost ("Final ensemble" / ens_three_mae).

Training rows (outcome seasons before 2025):
WR: 3834
RB: 2660
TE: 2160
Features: WR 10, RB 11, TE 11, QB 11

Seasons where the final ensemble beat the baseline (lower MAE), 2005–2024:
WR: 19 of 20 (avg MAE 44.94 vs baseline 48.72), only loss 2022
RB: 19 of 20 (avg MAE 49.25 vs baseline 53.43), only loss 2005
TE: 18 of 20 (avg MAE 29.48 vs baseline 31.91), losses 2007, 2022
QB: 13 of 20 (avg MAE 60.39 vs baseline 61.79), losses 2009, 2010, 2012–2015, 2018

Average MAE across all 80 season-position rows:
linear_mae           46.100
ridge_mae            46.152
baseline_mae         48.964
random_forest_mae    47.480
xgboost_mae          47.123
ensemble_mae         46.115   (Linear + XGBoost)
ens_lin_ridge_mae    46.119
ens_three_mae        46.016   (final: Linear + Ridge + XGBoost)

Best single model count (out of 80): Linear 24, Ensemble 18, Ridge 16, XGBoost 9, Baseline 8, Random Forest 5

WR by season:
 season  baseline_mae  linear_mae  ridge_mae  random_forest_mae  xgboost_mae  ensemble_mae  ens_three_mae        best_model
   2005         50.79       48.13      48.15              49.44        49.66         48.62          48.39 Linear Regression
   2006         50.69       44.99      44.85              46.04        46.69         45.20          44.99  Ridge Regression
   2007         52.87       49.47      49.50              49.46        49.91         49.54          49.48     Random Forest
   2008         51.02       46.11      46.13              47.57        48.39         46.27          46.06 Linear Regression
   2009         45.86       42.16      42.17              43.91        44.92         43.10          42.68 Linear Regression
   2010         46.58       41.18      41.18              43.37        42.43         41.28          41.13  Ridge Regression
   2011         48.39       47.11      47.11              48.37        47.38         47.11          47.09          Ensemble
   2012         52.88       47.25      47.25              48.04        47.43         47.07          47.10          Ensemble
   2013         53.37       50.03      50.03              51.95        51.05         50.27          50.14 Linear Regression
   2014         54.26       49.16      49.16              49.30        49.03         48.95          48.99          Ensemble
   2015         52.93       47.39      47.39              48.50        48.26         47.57          47.40 Linear Regression
   2016         52.62       46.60      46.60              47.59        47.75         46.44          46.39          Ensemble
   2017         45.95       40.05      40.05              42.32        42.13         40.62          40.36  Ridge Regression
   2018         46.83       42.59      42.59              43.76        44.75         43.53          43.16 Linear Regression
   2019         48.58       45.05      45.05              43.74        43.85         44.01          44.28     Random Forest
   2020         45.40       42.87      42.87              43.78        43.23         42.68          42.67          Ensemble
   2021         47.54       45.25      45.26              46.45        45.31         45.00          45.02          Ensemble
   2022         40.73       41.06      41.06              42.15        41.32         40.96          40.91          Baseline
   2023         38.85       38.58      38.58              39.13        39.18         38.84          38.76 Linear Regression
   2024         48.33       43.59      43.59              45.27        44.41         43.90          43.75 Linear Regression

(best_model only compares the six single models / Linear + XGBoost ensemble; ens_three_mae is the final model's column.)

*2025 holdout*
position  n_players  baseline_mae  linear_mae  ridge_mae  xgboost_mae  final_ensemble_mae
      WR        178         42.60       38.45      38.45        38.65               38.27
      RB        108         44.73       45.75      45.73        47.50               45.91
      TE        105         30.67       26.14      26.08        27.44               26.23
      QB         63         64.96       60.23      60.23        64.84               60.97

Notes (written by Claude while cleaning up the code, Dec 2026): The code cleanup did not change any numbers; the backtest table matched the pre-cleanup run exactly. With 20 seasons of testing, the final ensemble has the lowest average MAE of every approach, and it beats the baseline in 19 of 20 WR and RB seasons. On the 2025 holdout it beats the baseline for WR, TE, and QB but not RB (45.91 vs 44.73). QB remains the weakest position: the baseline wins 7 of 20 seasons. Linear and Ridge are nearly identical in most seasons, so Ridge's alpha search is usually picking a very small penalty.

# Feature Importance History

Initial note: Feature importance is model-specific, not a property of the data alone. It describes how a particular model used each feature, so it should come from a model that's actually part of the deployed pipeline. I actually used Random Forest for this early on, back when it was still assumed to be the best-performing model, but once the head-to-head validation showed otherwise, importance was recomputed from XGBoost, since XGBoost is one of the two models in the deployed ensemble. As the project develops further, this may shift away from XGBoost as well.

### Original WR only model > XGBoost

previous_fantasy_points    0.332
receiving_yards            0.211
fantasy_points_per_game    0.084
receptions                 0.081
receptions_per_game        0.047
yards_per_game             0.044
targets_per_game           0.032
targets                    0.030
target_share               0.029
receiving_tds              0.027
age                        0.020

Initial analysis: previous fantasy points and receiving yards dominate, together accounting for over half the model's decision-making. This makes sense because this is largely a proxy for "how good was this player recently." Two differences from the earlier Random Forest ranking are worth noting: receptions ranks noticeably higher here (0.081 vs. 0.039 in RF), and age ranks noticeably lower (0.020 vs. 0.053). This leads me to believe that different model types can weigh the same features substantially differently even when trained on identical data. target share, added specifically to capture opportunity independent of pace/volume, landed in the middle of the pack and didn't meaningfully move validation MAE on its own, suggesting the model has probably hit a ceiling on what stat-based features can add.

### Debugged and cleaned WR + RB + TE model Pre final model development > XGBoost

WR feature importance:
                     feature  importance
8    previous_fantasy_points    0.345076
2            receiving_yards    0.176738
12   fantasy_points_per_game    0.079194
1                 receptions    0.066666
6        receptions_per_game    0.042197
7   receiving_yards_per_game    0.033356
14              target_share    0.027196
0                    targets    0.026964
5           targets_per_game    0.026134
3              receiving_tds    0.023954
13                       age    0.018127
9                 catch_rate    0.016577
10          yards_per_target    0.016287
11       yards_per_reception    0.015079
17                   carries    0.014979
18    rushing_yards_per_game    0.014843
15             rushing_yards    0.013277
19      rushing_tds_per_game    0.012477
20          carries_per_game    0.012385
16               rushing_tds    0.009565

RB feature importance:
                     feature  importance
12   fantasy_points_per_game    0.255068
15             rushing_yards    0.163844
8    previous_fantasy_points    0.145921
1                 receptions    0.044989
2            receiving_yards    0.039622
14              target_share    0.031049
13                       age    0.028382
18    rushing_yards_per_game    0.027571
17                   carries    0.025507
7   receiving_yards_per_game    0.024174
6        receptions_per_game    0.024067
5           targets_per_game    0.024046
9                 catch_rate    0.021079
11       yards_per_reception    0.020858
20          carries_per_game    0.020337
4                      games    0.019549
19      rushing_tds_per_game    0.019541
10          yards_per_target    0.018933
3              receiving_tds    0.018053
16               rushing_tds    0.014853

TE feature importance:
                     feature  importance
8    previous_fantasy_points    0.234933
0                    targets    0.140943
2            receiving_yards    0.106733
12   fantasy_points_per_game    0.105958
14              target_share    0.063279
1                 receptions    0.044540
5           targets_per_game    0.040667
18    rushing_yards_per_game    0.034460
10          yards_per_target    0.031747
7   receiving_yards_per_game    0.030338
6        receptions_per_game    0.027178
17                   carries    0.025011
9                 catch_rate    0.021823
11       yards_per_reception    0.018362
20          carries_per_game    0.017790
13                       age    0.016404
15             rushing_yards    0.013899
4                      games    0.013016
3              receiving_tds    0.012917
16               rushing_tds    0.000000

Notes: I really want to switch this from XGBoost to an auto-selected model because this is pretty presumptive for now. Also, there are a lot of near-negligible features happening, and I think the high levels of redundancy I have included in my features has spurred that. We'll see!

### Final WR + RB + TE model pre XGBoost tuning experimentation

WR feature importance:
                 feature  importance
 previous_fantasy_points    0.268278
         receiving_yards    0.171867
              receptions    0.124114
 fantasy_points_per_game    0.088632
     receptions_per_game    0.029588
receiving_yards_per_game    0.029016
        targets_per_game    0.026607
            prev_2yr_avg    0.023161
            target_share    0.021400
                 targets    0.020139
           receiving_tds    0.018141
                     age    0.017455
              catch_rate    0.015956
   fantasy_points_change    0.015845
         post_30_decline    0.014985
    rushing_tds_per_game    0.013762
     yards_per_reception    0.013368
  rushing_yards_per_game    0.013027
        yards_per_target    0.012975
        carries_per_game    0.011949

RB feature importance:
                 feature  importance
 fantasy_points_per_game    0.265248
 previous_fantasy_points    0.133970
           rushing_yards    0.107215
              receptions    0.037295
         receiving_yards    0.034383
  rushing_yards_per_game    0.029863
            target_share    0.027190
             rushing_tds    0.025242
        targets_per_game    0.024572
                 carries    0.024013
                     age    0.024007
            prev_2yr_avg    0.023713
         post_30_decline    0.023230
   fantasy_points_change    0.021668
                   games    0.021074
     receptions_per_game    0.020823
        yards_per_target    0.019561
               age_curve    0.019395
        carries_per_game    0.019279
receiving_yards_per_game    0.019123

TE feature importance:
                 feature  importance
 previous_fantasy_points    0.190684
        targets_per_game    0.145299
         receiving_yards    0.111058
                 targets    0.109881
 fantasy_points_per_game    0.081043
            target_share    0.042446
              receptions    0.032723
        carries_per_game    0.029770
receiving_yards_per_game    0.029436
           rushing_yards    0.024493
            prev_2yr_avg    0.023642
  rushing_yards_per_game    0.023275
        yards_per_target    0.022398
     yards_per_reception    0.016504
                 carries    0.016307
                   games    0.016296
              catch_rate    0.016171
                     age    0.015521
           receiving_tds    0.015446
   fantasy_points_change    0.014511

Notes: Same as before honestly. I should investigate the discrepancies between importance in features such as fantasy points per game and previous fantasy points between positions, since those are all very high importance features.

### FINAL FINAL WR + RB + TE model

WR feature importance:
                 feature  importance
 previous_fantasy_points    0.270523
         receiving_yards    0.256169
              receptions    0.050756
            prev_2yr_avg    0.029608
        targets_per_game    0.027298
receiving_yards_per_game    0.025420
           receiving_tds    0.024926
 fantasy_points_per_game    0.024400
         post_30_decline    0.022834
   fantasy_points_change    0.022096
                     age    0.021971
            target_share    0.020570
     receptions_per_game    0.018697
              catch_rate    0.018508
        carries_per_game    0.017784
    rushing_tds_per_game    0.016683
  rushing_yards_per_game    0.015653
     yards_per_reception    0.015401
             rushing_tds    0.014659
               age_curve    0.014223

RB feature importance:
                 feature  importance
 fantasy_points_per_game    0.185196
           rushing_yards    0.177952
 previous_fantasy_points    0.112888
         receiving_yards    0.047366
                 targets    0.032772
              receptions    0.032283
receiving_yards_per_game    0.030645
            target_share    0.030572
                 carries    0.029197
                     age    0.028542
        yards_per_target    0.028331
        targets_per_game    0.026692
  rushing_yards_per_game    0.024837
   fantasy_points_change    0.023323
              catch_rate    0.022996
             rushing_tds    0.020590
            prev_2yr_avg    0.020457
        carries_per_game    0.020102
               age_curve    0.019895
                   games    0.019254

TE feature importance:
                 feature  importance
                 targets    0.186112
 previous_fantasy_points    0.151175
 fantasy_points_per_game    0.111144
        targets_per_game    0.102255
         receiving_yards    0.075610
receiving_yards_per_game    0.058897
            target_share    0.054504
            prev_2yr_avg    0.032780
        yards_per_target    0.028245
           rushing_yards    0.023711
              catch_rate    0.023034
  rushing_yards_per_game    0.021885
              receptions    0.019740
                 carries    0.016973
     receptions_per_game    0.015587
               age_curve    0.015571
                   games    0.014791
     yards_per_reception    0.013897
                     age    0.012073
   fantasy_points_change    0.011303
   
Notes: Huge changes to all positions. Top to bottom, the model appears to be favoring age features to a greater extent than it did before. For TEs, Targets becomes the first volume stat to appear at the top of one of these lists. For RBs, top-end features' percentages seem to have dropped to favor volume stats, in particular rushing yards. WRs didn't have the same top-end features dropping, but receiving yards importance was bumped up by 8 percentage points.

### 1999–2025 data, final 3-model ensemble > XGBoost

Best params for final model (by average inner-validation MAE over 2005–2024):
WR: {'max_depth': 4, 'learning_rate': 0.1, 'reg_lambda': 1.0}
RB: {'max_depth': 5, 'learning_rate': 0.05, 'reg_lambda': 1.0}
TE: {'max_depth': 4, 'learning_rate': 0.05, 'reg_lambda': 0.5}
QB: {'max_depth': 3, 'learning_rate': 0.1, 'reg_lambda': 5.0}

WR feature importance:
 fantasy_points_per_game    0.503
 previous_fantasy_points    0.182
receiving_yards_per_game    0.106
            prev_2yr_avg    0.041
       post_peak_decline    0.040
   fantasy_points_change    0.031
               age_curve    0.028
            target_share    0.024
                   games    0.024
           receiving_tds    0.022

RB feature importance:
fantasy_points_per_game    0.396
previous_fantasy_points    0.222
      post_peak_decline    0.063
 rushing_yards_per_game    0.051
           prev_2yr_avg    0.043
       carries_per_game    0.041
  fantasy_points_change    0.040
              age_curve    0.039
                  games    0.038
           target_share    0.037
          receiving_tds    0.031

TE feature importance:
 previous_fantasy_points    0.352
receiving_yards_per_game    0.220
 fantasy_points_per_game    0.157
            prev_2yr_avg    0.043
                   games    0.038
               age_curve    0.035
        targets_per_game    0.035
       post_peak_decline    0.034
            target_share    0.032
   fantasy_points_change    0.030
           receiving_tds    0.024

QB feature importance:
previous_fantasy_points    0.514
fantasy_points_per_game    0.120
           prev_2yr_avg    0.064
 passing_yards_per_game    0.052
      post_peak_decline    0.045
                  games    0.042
   passing_tds_per_game    0.038
              age_curve    0.035
  fantasy_points_change    0.033
       carries_per_game    0.030
 rushing_yards_per_game    0.027

Notes (Claude, Dec 2026): With games added as a feature, per-game production overtakes season totals for WR and RB, which makes sense because it separates "good but injured" from "healthy but mediocre."

# Projection History

### Debugged and cleaned WR + RB + TE model pre final model development
Top 10 WR Projections for 2025
     player_name  games  targets  receptions  receiving_yards  fantasy_points_ppr       age  projected_fantasy_points
   Ja'Marr Chase     17      175         127             1708              403.00 24.835044                275.433533
Justin Jefferson     17      154         103             1533              317.48 25.544148                274.811646
      Puka Nacua     11      106          79              990              206.60 23.592060                264.218689
Brian Thomas Jr.     17      133          87             1282              284.00 22.231348                263.394623
    Drake London     17      158         100             1271              280.80 23.438741                262.450439
     Tee Higgins     12      109          73              911              222.10 25.952088                245.815887
      A.J. Brown     13       97          67             1079              216.90 27.504449                244.695190
     CeeDee Lamb     15      152         101             1194              263.40 25.733060                243.011658
   Davante Adams     14      141          85             1063              241.30 32.019165                234.972305
   Ladd McConkey     16      112          82             1149              240.90 23.137577                227.379623

Top 10 RB Projections for 2025
player_name  games  targets  receptions  receiving_yards  fantasy_points_ppr       age  projected_fantasy_points
      Jahmyr Gibbs     17       63          52              517               362.9 22.784394                245.141296
       Chase Brown     16       65          54              360               255.0 24.780287                239.530273
     De'Von Achane     17       87          78              592               299.9 23.216975                231.351868
       Josh Jacobs     17       43          36              342               293.1 26.885695                223.897171
    Kyren Williams     16       40          34              182               272.1 24.347707                221.317490
        James Cook     16       38          32              258               266.7 25.267625                221.310104
       Breece Hall     16       76          57              483               240.9 23.586585                217.814499
Kenneth Walker III     11       53          46              299               181.2 24.197125                217.068863
      Alvin Kamara     14       89          68              543               265.3 29.437372                215.895416
         Joe Mixon     14       52          36              309               240.5 28.438056                215.797409

Top 10 TE Projections for 2025
  player_name  games  targets  receptions  receiving_yards  fantasy_points_ppr       age  projected_fantasy_points
 Trey McBride     16      147         111             1146               243.8 25.108830                186.707169
 Brock Bowers     17      153         112             1194               262.7 22.050650                180.943726
  Sam LaPorta     16       83          60              726               174.6 23.967146                175.692444
George Kittle     15       94          78             1106               236.6 31.227926                170.571930
  Jonnu Smith     17      111          88              884               222.3 29.360712                158.447586
   Cade Otton     14       87          59              600               140.6 25.713895                148.609238
 Tucker Kraft     17       70          50              707               163.3 24.158795                143.311371
   Kyle Pitts     17       74          47              602               131.2 24.235455                134.558624
  David Njoku     11       97          64              505               148.5 28.476386                133.231583
 Travis Kelce     16      133          97              823               195.4 35.238877                130.694077

Notes: I believe that in general these projections are skewing lower than they should be, especially when it comes to running backs. Keep in mind these projections are for the 2025 season (last year at the time of writing this). That said, these are by far the most fathomable projections that the model has produced thus far. All quality players (Even Kyle Pitts) that have legitimate fantasy upside. 
Some notable exclusions that I would like to investigate: No Saquon Barkley after a 2000 yard, 360ish point season in the top 10 is deeply disturbing, as well as no Bijan Robinson in spite of Gibbs being the #1 RB, no Derrick Henry (Though I suspect it's age playing a major factor for him, given the model doesn't know how to account for unicorn longevity), no hyper-consistent Amon-Ra St Brown, no Malik Nabers after a nuclear rookie season, and there might be some TEs I'm forgetting. 

### WR + RB + TE model pre XGBoost tuning experimentation

Top 20 WR Projections for 2025
        player_name  games  targets  receptions  receiving_yards  fantasy_points_ppr       age  projected_fantasy_points
   Justin Jefferson     17      154         103             1533              317.48 25.544148                251.698074
      Ja'Marr Chase     17      175         127             1708              403.00 24.835044                242.588943
   Brian Thomas Jr.     17      133          87             1282              284.00 22.231348                239.644180
       Drake London     17      158         100             1271              280.80 23.438741                229.553696
      Ladd McConkey     16      112          82             1149              240.90 23.137577                228.451782
 Jaxon Smith-Njigba     17      137         100             1130              253.00 22.877481                227.196030
        Tee Higgins     12      109          73              911              222.10 25.952088                227.123322
        CeeDee Lamb     15      152         101             1194              263.40 25.733060                222.337494
  Amon-Ra St. Brown     17      141         115             1263              316.18 25.188227                221.796951
     Jordan Addison     15       99          63              875              212.50 22.926762                219.452728
         A.J. Brown     13       97          67             1079              216.90 27.504449                219.281113
         Puka Nacua     11      106          79              990              206.60 23.592060                217.592514
       Nico Collins     12       99          68             1006              210.60 25.787817                207.907974
       Malik Nabers     15      170         109             1204              273.60 21.429158                206.586685
Marvin Harrison Jr.     17      116          62              885              196.50 22.390144                205.628372
   Jameson Williams     15       91          58             1001              212.20 23.767283                201.942413
     Garrett Wilson     17      154         101             1104              251.90 24.443532                201.652420
      Davante Adams     14      141          85             1063              241.30 32.019165                201.035950
      DeVonta Smith     13       89          68              833              199.40 26.130048                198.585556
     Jauan Jennings     15      113          77              975              210.50 27.477070                197.737732

Top 20 RB Projections for 2025
       player_name  games  targets  carries  rushing_yards  fantasy_points_ppr       age  projected_fantasy_points
      Jahmyr Gibbs     17       63      250           1412              362.90 22.784394                248.082718
       Chase Brown     16       65      229            990              255.00 24.780287                243.126160
     De'Von Achane     17       87      203            907              299.90 23.216975                242.012054
    Kyren Williams     16       40      316           1299              272.10 24.347707                238.535248
        James Cook     16       38      207           1009              266.70 25.267625                237.330124
      Alvin Kamara     14       89      228            950              265.30 29.437372                235.716141
   Jonathan Taylor     14       31      303           1431              244.70 25.949350                228.318314
    Bijan Robinson     17       72      304           1456              341.70 22.918549                228.215332
      James Conner     16       55      236           1094              253.80 29.659138                227.495575
       Josh Jacobs     17       43      301           1329              293.10 26.885695                221.311646
       Breece Hall     16       76      209            876              240.90 23.586585                216.941254
     Chuba Hubbard     15       54      250           1195              241.60 25.557837                216.564041
      Bucky Irving     17       52      207           1122              244.40 22.368241                214.153397
         Joe Mixon     14       52      245           1016              240.50 28.438056                213.904877
Kenneth Walker III     11       53      153            573              181.20 24.197125                213.257050
      J.K. Dobbins     13       38      195            905              191.80 26.039699                192.356491
     Derrick Henry     17       22      325           1921              336.40 30.989733                189.519684
  David Montgomery     14       38      185            775              221.72 27.567420                189.162842
       Aaron Jones     17       62      255           1138              241.60 30.080767                188.427856
    Saquon Barkley     16       43      345           2005              355.30 27.890486                186.680817

Top 20 TE Projections for 2025
   player_name  games  targets  receptions  receiving_yards  fantasy_points_ppr       age  projected_fantasy_points
  Brock Bowers     17      153         112             1194               262.7 22.050650                200.567825
   Sam LaPorta     16       83          60              726               174.6 23.967146                177.948547
  Trey McBride     16      147         111             1146               243.8 25.108830                177.450256
 George Kittle     15       94          78             1106               236.6 31.227926                175.999374
   Jonnu Smith     17      111          88              884               222.3 29.360712                166.600311
  Tucker Kraft     17       70          50              707               163.3 24.158795                140.523651
    Cade Otton     14       87          59              600               140.6 25.713895                124.133263
    Kyle Pitts     17       74          47              602               131.2 24.235455                123.951538
Pat Freiermuth     17       78          65              653               170.3 26.184805                120.829964
  Mark Andrews     17       69          55              673               188.8 29.319644                120.651009
  Travis Kelce     16      133          97              823               195.4 35.238877                114.072823
  Mike Gesicki     16       83          65              665               141.5 29.245722                109.138313
     Zach Ertz     17       91          66              654               177.4 34.140999                107.323540
  Hunter Henry     16       97          66              674               145.4 30.067077                106.843742
  Chig Okonkwo     16       70          52              479               113.6 25.314168                103.233177
     Noah Gray     16       49          40              437               113.3 25.672827                 99.236000
   David Njoku     11       97          64              505               148.5 28.476386                 96.172234
 Juwan Johnson     15       66          50              548               122.8 28.298426                 95.594429
Dalton Kincaid     13       75          44              448               100.8 25.204654                 94.766457
 Isaiah Likely     15       58          42              477               123.7 24.703628                 89.938690

Notes: Moved to top 20 to get a better picture. These rankings generally feels like a substantial improvement. Addition and improvement of age features do a better job of rewarding consistency while recognizing the possibility of young players having breakout seasons, which can be seen in players like Bijan Robinson, Brock Bowers, Brian Thomas Jr., and Jahmyr Gibbs having high predictions.

### XGBoost tuned model

Top 20 WR Projections for 2025
        player_name  games  targets  receptions  receiving_yards  fantasy_points_ppr       age  projected_fantasy_points
   Justin Jefferson     17      154         103             1533              317.48 25.544148                269.051697
   Brian Thomas Jr.     17      133          87             1282              284.00 22.231348                249.782776
      Ja'Marr Chase     17      175         127             1708              403.00 24.835044                247.929794
      Ladd McConkey     16      112          82             1149              240.90 23.137577                242.723099
         Puka Nacua     11      106          79              990              206.60 23.592060                242.370117
 Jaxon Smith-Njigba     17      137         100             1130              253.00 22.877481                241.645584
       Drake London     17      158         100             1271              280.80 23.438741                241.094131
        CeeDee Lamb     15      152         101             1194              263.40 25.733060                233.331192
     Jordan Addison     15       99          63              875              212.50 22.926762                225.483093
        Tee Higgins     12      109          73              911              222.10 25.952088                224.914459
  Amon-Ra St. Brown     17      141         115             1263              316.18 25.188227                221.891174
         A.J. Brown     13       97          67             1079              216.90 27.504449                216.742264
      Davante Adams     14      141          85             1063              241.30 32.019165                215.604568
Marvin Harrison Jr.     17      116          62              885              196.50 22.390144                204.327866
   Jameson Williams     15       91          58             1001              212.20 23.767283                204.118774
       Nico Collins     12       99          68             1006              210.60 25.787817                204.095093
        Jerry Jeudy     17      145          90             1229              240.90 25.689254                202.473297
      DeVonta Smith     13       89          68              833              199.40 26.130048                201.638916
     Jauan Jennings     15      113          77              975              210.50 27.477070                198.335266
     Garrett Wilson     17      154         101             1104              251.90 24.443532                193.527054

Top 20 RB Projections for 2025
       player_name  games  targets  carries  rushing_yards  fantasy_points_ppr       age  projected_fantasy_points
      Jahmyr Gibbs     17       63      250           1412               362.9 22.784394                254.070816
     De'Von Achane     17       87      203            907               299.9 23.216975                243.156525
       Chase Brown     16       65      229            990               255.0 24.780287                240.900925
      James Conner     16       55      236           1094               253.8 29.659138                235.259689
      Alvin Kamara     14       89      228            950               265.3 29.437372                235.202789
       Josh Jacobs     17       43      301           1329               293.1 26.885695                235.000076
    Bijan Robinson     17       72      304           1456               341.7 22.918549                229.153122
Kenneth Walker III     11       53      153            573               181.2 24.197125                225.678040
    Kyren Williams     16       40      316           1299               272.1 24.347707                222.930099
        James Cook     16       38      207           1009               266.7 25.267625                221.701492
      Bucky Irving     17       52      207           1122               244.4 22.368241                220.723526
       Breece Hall     16       76      209            876               240.9 23.586585                217.876007
     Chuba Hubbard     15       54      250           1195               241.6 25.557837                216.511978
   Jonathan Taylor     14       31      303           1431               244.7 25.949350                210.813110
         Joe Mixon     14       52      245           1016               240.5 28.438056                207.140472
     Derrick Henry     17       22      325           1921               336.4 30.989733                190.972794
    Saquon Barkley     16       43      345           2005               355.3 27.890486                190.476898
      J.K. Dobbins     13       38      195            905               191.8 26.039699                187.058167
     D'Andre Swift     17       52      253            959               214.5 25.963039                185.649277
       Aaron Jones     17       62      255           1138               241.6 30.080767                184.474411

Top 20 TE Projections for 2025
   player_name  games  targets  receptions  receiving_yards  fantasy_points_ppr       age  projected_fantasy_points
  Trey McBride     16      147         111             1146              243.80 25.108830                208.229553
  Brock Bowers     17      153         112             1194              262.70 22.050650                207.608200
 George Kittle     15       94          78             1106              236.60 31.227926                196.648727
   Jonnu Smith     17      111          88              884              222.30 29.360712                177.812256
   Sam LaPorta     16       83          60              726              174.60 23.967146                156.621536
  Travis Kelce     16      133          97              823              195.40 35.238877                138.655319
    Cade Otton     14       87          59              600              140.60 25.713895                133.709976
  Tucker Kraft     17       70          50              707              163.30 24.158795                133.135025
Pat Freiermuth     17       78          65              653              170.30 26.184805                127.742012
  Mark Andrews     17       69          55              673              188.80 29.319644                123.597000
  Hunter Henry     16       97          66              674              145.40 30.067077                123.546501
  Mike Gesicki     16       83          65              665              141.50 29.245722                118.720474
    Kyle Pitts     17       74          47              602              131.20 24.235455                118.720421
     Zach Ertz     17       91          66              654              177.40 34.140999                117.440819
   David Njoku     11       97          64              505              148.50 28.476386                115.825432
Dalton Kincaid     13       75          44              448              100.80 25.204654                106.470978
 Juwan Johnson     15       66          50              548              122.80 28.298426                102.048286
   Taysom Hill      8       31          23              187              102.34 34.357290                102.047668
Dallas Goedert     10       52          42              496              103.60 29.993155                100.313927
     Noah Gray     16       49          40              437              113.30 25.672827                 98.081116

Notes: Retuning massively shook up rankings! Model still seems to lean bearish on projections. These are the first results I've compared to a major model, in this case, ESPN's Mike Clay's 2025 Projection Guide (via https://g.espncdn.com/s/ffldraftkit/25/NFLDK2025_CS_ClayProjections2025.pdf). He projected 32 players to score over 252 fantasy points in 2025, while this model projects just 2 players to beat that mark. That said, these rankings are absolutely fathomable as far as the players included and their order. One glaring omission is Christian McCaffrey. I suspect the model is low on him due to having an injury-riddled 2024, playing in only four games. While some people do tend to avoid injured/injury-prone players when drafting fantasy teams, to exclude one of the all time great fantasy players at the back end of his prime seems like a major miscalculation.

### 1st QBs + Age feature improvements


Top 20 WR Projections for 2025
        player_name       age  breakout_flag  projected_fantasy_points
   Justin Jefferson 25.544148              1                328.523987
        CeeDee Lamb 25.733060              0                303.082153
         Puka Nacua 23.592060              0                294.279236
  Amon-Ra St. Brown 25.188227              0                286.256531
         A.J. Brown 27.504449              0                275.917877
      Ja'Marr Chase 24.835044              1                273.872009
      Davante Adams 32.019165              0                269.135040
        Tyreek Hill 30.836413              0                248.376068
         Mike Evans 31.362081              0                247.756546
     Jordan Addison 22.926762              0                247.441498
   Brian Thomas Jr. 22.231348              0                243.040237
      DeVonta Smith 26.130048              0                229.803772
       Drake London 23.438741              1                229.391190
      Ladd McConkey 23.137577              0                222.225037
           DJ Moore 27.715264              0                216.233246
        Tee Higgins 25.952088              1                213.685745
     Garrett Wilson 24.443532              1                203.331482
         DK Metcalf 27.047228              0                202.293365
Marvin Harrison Jr. 22.390144              0                201.522308
       Nico Collins 25.787817              1                195.713165

Top 20 RB Projections for 2025
       player_name       age  breakout_flag  projected_fantasy_points
      Jahmyr Gibbs 22.784394              1                225.197815
         Joe Mixon 28.438056              0                219.469162
Kenneth Walker III 24.197125              0                216.088959
       Josh Jacobs 26.885695              1                216.018982
      Alvin Kamara 29.437372              1                215.386963
     De'Von Achane 23.216975              1                214.259125
       Breece Hall 23.586585              1                208.840469
    Bijan Robinson 22.918549              1                207.623764
      Bucky Irving 22.368241              0                205.667221
      James Conner 29.659138              1                204.570511
       Chase Brown 24.780287              1                203.600433
     Chuba Hubbard 25.557837              1                194.403717
        James Cook 25.267625              1                192.846527
    Kyren Williams 24.347707              1                191.061081
  David Montgomery 27.567420              1                190.507217
   Jonathan Taylor 25.949350              1                184.374832
       Aaron Jones 30.080767              1                177.882401
    Saquon Barkley 27.890486              1                175.860413
     Derrick Henry 30.989733              1                175.472763
     D'Andre Swift 25.963039              0                173.088730

Top 20 TE Projections for 2025
   player_name       age  breakout_flag  projected_fantasy_points
 George Kittle 31.227926              1                206.995239
  Brock Bowers 22.050650              0                200.300507
   Sam LaPorta 23.967146              0                194.134583
  Trey McBride 25.108830              1                189.598129
   Jonnu Smith 29.360712              1                180.301682
  Tucker Kraft 24.158795              1                146.873886
    Cade Otton 25.713895              1                141.303711
  Hunter Henry 30.067077              1                133.350220
    Kyle Pitts 24.235455              0                132.862976
Pat Freiermuth 26.184805              1                131.158524
  Travis Kelce 35.238877              0                128.296204
  Mike Gesicki 29.245722              1                124.967491
  Mark Andrews 29.319644              1                122.995316
Dalton Kincaid 25.204654              0                121.741821
   David Njoku 28.476386              0                119.856888
   Evan Engram 30.329911              0                118.908951
T.J. Hockenson 27.496235              0                117.527672
   Taysom Hill 34.357290              0                112.269241
Dallas Goedert 29.993155              0                111.506630
     Noah Gray 25.672827              1                103.813660

Top 20 QB Projections for 2025
    player_name       age  breakout_flag  projected_fantasy_points
  Lamar Jackson 27.980835              1                365.554474
     Josh Allen 28.613279              0                348.502319
 Jayden Daniels 24.035592              0                333.158356
 Justin Herbert 26.811773              1                288.357452
     Jared Goff 30.214921              1                269.968353
    Jalen Hurts 26.401095              0                268.573700
Patrick Mahomes 29.289528              0                267.899780
         Bo Nix 24.848734              0                260.369904
     Joe Burrow 28.057495              1                255.945847
 Tua Tagovailoa 26.833676              0                252.433624
 Baker Mayfield 29.716632              1                238.536469
    Brock Purdy 25.013005              1                229.777649
 Caleb Williams 23.118412              0                224.004272
    C.J. Stroud 23.244353              0                210.411667
     Geno Smith 34.225873              0                207.242416
    Sam Darnold 27.572895              1                205.967636
     Drake Maye 22.338125              0                198.081833
  Justin Fields 25.826146              0                196.780182
    Jordan Love 26.162902              1                190.515152
   Kyler Murray 27.400411              1                190.391953

   Notes: Addition of improved breakout flags and age curves substantially increased the ceiling of the model, less glaring outliers in either direction from a pure projection standpoint

### 1999–2025 data, final 3-model ensemble (top 10 shown)

Top 10 WR Projections for 2025
       player_name   age  projected_fantasy_points
     Ja'Marr Chase  24.8                     289.3
      Malik Nabers  21.4                     261.0
  Justin Jefferson  25.5                     258.3
       CeeDee Lamb  25.7                     257.4
  Brian Thomas Jr.  22.2                     246.5
 Amon-Ra St. Brown  25.2                     246.1
        Puka Nacua  23.6                     229.0
     Ladd McConkey  23.1                     222.6
        A.J. Brown  27.5                     220.2
      Drake London  23.4                     219.0

Top 10 RB Projections for 2025
       player_name   age  projected_fantasy_points
    Saquon Barkley  27.9                     262.5
      Jahmyr Gibbs  22.8                     249.1
    Bijan Robinson  22.9                     241.2
     Derrick Henry  31.0                     233.7
      Bucky Irving  22.4                     227.8
   Jonathan Taylor  25.9                     213.6
     De'Von Achane  23.2                     211.7
        James Cook  25.3                     203.6
    Kyren Williams  24.3                     203.3
       Josh Jacobs  26.9                     200.5

Top 10 TE Projections for 2025
   player_name   age  projected_fantasy_points
  Brock Bowers  22.1                     236.9
 George Kittle  31.2                     205.8
  Trey McBride  25.1                     190.3
   Sam LaPorta  24.0                     174.4
  Travis Kelce  35.2                     159.0
  Mark Andrews  29.3                     148.5
   Jonnu Smith  29.4                     147.1
  Tucker Kraft  24.2                     138.2
Pat Freiermuth  26.2                     132.4
T.J. Hockenson  27.5                     130.5

Top 10 QB Projections for 2025
    player_name   age  projected_fantasy_points
     Josh Allen  28.6                     335.0
 Jayden Daniels  24.0                     316.3
  Lamar Jackson  28.0                     307.8
         Bo Nix  24.8                     285.3
     Joe Burrow  28.1                     284.7
    Jalen Hurts  26.4                     281.2
     Jared Goff  30.2                     272.9
Patrick Mahomes  29.3                     261.0
 Justin Herbert  26.8                     254.4
 Baker Mayfield  29.7                     242.3

Notes (Claude, Dec 2026): Several gaps flagged in earlier runs are closed here. Saquon Barkley is now the #1 RB, and Bijan Robinson, Derrick Henry, Amon-Ra St. Brown, and Malik Nabers are all in the top 10.

# Model Tuning

### XGBoost Tuning experiment
Created a hyperparameter tuner that used the 2024 validation split for tuning and tested varying values for max_depth, learning_rate, and reg_lambda.

Best params for final model (by position):
WR: {'max_depth': 4, 'learning_rate': np.float64(0.06999999999999999), 'reg_lambda': np.float64(2.5)}
RB: {'max_depth': 2, 'learning_rate': np.float64(0.072), 'reg_lambda': np.float64(2.5)}
TE: {'max_depth': 2, 'learning_rate': np.float64(0.06), 'reg_lambda': np.float64(1.6)}



Leakage bug and fix: I had it set up so that the XGBoost was trained on X_train, tried the parameteres, and then simply picked the lowest error on X_test and reported it. This allowed the model to study the answer sheet, so I split the historical training data into "inner training data" and "tuning/validation data," chose the XGBoost parameters using exclusively tuning data, retrained the selected model on the historical training data, and evaluated ONCE on X_test. Also realized I had hyperparameter tuning set up so that only TE results were displayed because of incorrect indentation/arranging, so fixed that. Here are the newer results without 

 season position  xgb_max_depth  xgb_learning_rate  xgb_reg_lambda  tuning_mae  test_mae
   2020       WR              3               0.05             5.0         inf 46.653796
   2020       RB              3               0.05             5.0         inf 54.604642
   2020       TE              3               0.05             5.0         inf 33.367862
   2021       WR              4               0.05             1.0   46.230264 46.850674
   2021       RB              2               0.01             1.0   53.514429 53.239185
   2021       TE              3               0.05             5.0   33.367862 32.839628
   2022       WR              5               0.05             1.0   46.773460 40.162209
   2022       RB              2               0.05             5.0   47.089194 49.108612
   2022       TE              4               0.05             0.5   32.312382 29.924386
   2023       WR              4               0.10             5.0   38.230013 41.170991
   2023       RB              2               0.10             1.0   48.257496 47.969374
   2023       TE              2               0.05             1.0   28.634698 29.408873
   2024       WR              2               0.05             0.5   37.124396 45.518589
   2024       RB              3               0.10             5.0   46.257852 46.891540
   2024       TE              2               0.10             0.5   27.729491 30.653546

Best params for final model:
WR: {'max_depth': 2, 'learning_rate': 0.05, 'reg_lambda': 0.5}
RB: {'max_depth': 3, 'learning_rate': 0.1, 'reg_lambda': 5.0}
TE: {'max_depth': 2, 'learning_rate': 0.1, 'reg_lambda': 0.5}

Notes: these results are far from perfect and much higher than previous results but the leakage is definitely fixed.

### Ridge Regression Tuning Experiment
Ridge model does already perform reasonably well, but experimenting with the alpha value to see if any improvements can be made.
Alpha value controls regularization strength. Lower = less regularized, higher = more regularized. 1.0 is the default that I have been using.
Tested on 0.01, 0.1, 1.0, 10.0, 100.0, 1000.0 but need to figure out how I am going to incorporate this without leaking because I found a leakage bug in the xgboost tuner that I need to fix
Switched from random folds to chronological folds

# Breakout Thresholds

### Initial notes
Created a "breakout threshold" some time ago to denote a significant uptick in a player's production from a fantasy perspective. Originally it was set to a constant of a 25 ppr point increase, but that was too low as well as inconsistent from position group to position group.
Solution was to test thresholds by position similar to age feature

### First Test
Breakout thresholds by position:
  WR: 93.22 PPR points
  RB: 111.82 PPR points
  TE: 70.83 PPR points
  QB: 143.4 PPR points

Notes: These thresholds seem really high at face value, I suspect a lot of it is due to turnover/role changes. In particular, the QB position sees an extremely high level of volatility based on role. As more work is done to improve on defining a specific player's role, I suppose that these scores will decrease some.

# Feature Auditing

### Initial notes
Added a feature engineering audit to help answer some questions about which features are contributing meaningfully, which are too redundant/noisy, whether highly correlated stats are being overused, and whether a feature is too sparse or constant to be useful
Includes calculations for missingness by feature, correlation to the target, zero-variance features, and highly correlated feature pairs

### First Test
FEATURE ENGINEERING AUDIT (WR)
Top features by absolute correlation to target:
                 feature  missing_rate  target_corr  abs_target_corr        std
 previous_fantasy_points           0.0     0.746213         0.746213  86.937924
         receiving_yards           0.0     0.742410         0.742410 402.600659
              receptions           0.0     0.728731         0.728731  30.682773
                 targets           0.0     0.727436         0.727436  45.839833
 fantasy_points_per_game           0.0     0.721702         0.721702   5.454367
receiving_yards_per_game           0.0     0.716445         0.716445  25.323994
     receptions_per_game           0.0     0.706850         0.706850   1.905531
        targets_per_game           0.0     0.702025         0.702025   2.807718
            target_share           0.0     0.700710         0.700710   0.079981
           receiving_tds           0.0     0.662195         0.662195   2.980783
            prev_2yr_avg           0.0     0.491384         0.491384  86.897966
                   games           0.0     0.455311         0.455311   4.764065
        yards_per_target           0.0     0.266021         0.266021   3.285021
              catch_rate           0.0     0.218259         0.218259   0.194956
     yards_per_reception           0.0     0.217827         0.217827   5.069518
           rushing_yards           0.0     0.184582         0.184582  30.093023
                 carries           0.0     0.174763         0.174763   4.626071
  rushing_yards_per_game           0.0     0.129727         0.129727   2.329186
             rushing_tds           0.0     0.122031         0.122031   0.453620
        carries_per_game           0.0     0.109651         0.109651   0.371616

Zero-variance or near-constant features:
None

Highly correlated feature pairs (> 0.9):
  receptions vs targets: 0.986
  receiving_yards vs targets: 0.968
  receiving_yards vs receptions: 0.967
  targets_per_game vs targets: 0.925
  targets_per_game vs receptions: 0.912
  receptions_per_game vs targets: 0.916
  receptions_per_game vs receptions: 0.936
  receptions_per_game vs receiving_yards: 0.902
  receptions_per_game vs targets_per_game: 0.976
  receiving_yards_per_game vs receiving_yards: 0.934
  receiving_yards_per_game vs targets_per_game: 0.949
  receiving_yards_per_game vs receptions_per_game: 0.952
  previous_fantasy_points vs targets: 0.972
  previous_fantasy_points vs receptions: 0.977
  previous_fantasy_points vs receiving_yards: 0.988
  previous_fantasy_points vs receptions_per_game: 0.912
  previous_fantasy_points vs receiving_yards_per_game: 0.920
  fantasy_points_per_game vs receptions: 0.904
  fantasy_points_per_game vs receiving_yards: 0.919
  fantasy_points_per_game vs targets_per_game: 0.952

FEATURE ENGINEERING AUDIT (RB)
Top features by absolute correlation to target:
                 feature  missing_rate  target_corr  abs_target_corr        std
 fantasy_points_per_game           0.0     0.672952         0.672952   5.828577
 previous_fantasy_points           0.0     0.671097         0.671097  89.852545
           rushing_yards           0.0     0.643696         0.643696 384.842885
                 carries           0.0     0.631823         0.631823  84.846118
  rushing_yards_per_game           0.0     0.621984         0.621984  25.713885
        carries_per_game           0.0     0.617457         0.617457   5.556518
                 targets           0.0     0.567314         0.567314  25.765413
            target_share           0.0     0.567197         0.567197   0.048689
              receptions           0.0     0.566651         0.566651  20.252275
        targets_per_game           0.0     0.560945         0.560945   1.664663
         receiving_yards           0.0     0.559055         0.559055 163.182102
             rushing_tds           0.0     0.557454         0.557454   3.614419
     receptions_per_game           0.0     0.556828         0.556828   1.319052
receiving_yards_per_game           0.0     0.542718         0.542718  10.851204
    rushing_tds_per_game           0.0     0.523388         0.523388   0.259797
                   games           0.0     0.414158         0.414158   4.680647
           receiving_tds           0.0     0.378854         0.378854   1.370492
            prev_2yr_avg           0.0     0.376548         0.376548  88.783852
           breakout_flag           0.0     0.200685         0.200685   0.204647
     yards_per_reception           0.0     0.188729         0.188729   3.369600

Zero-variance or near-constant features:
None

Highly correlated feature pairs (> 0.9):
  receptions vs targets: 0.993
  receiving_yards vs targets: 0.962
  receiving_yards vs receptions: 0.967
  targets_per_game vs targets: 0.932
  targets_per_game vs receptions: 0.925
  targets_per_game vs receiving_yards: 0.901
  receptions_per_game vs targets: 0.918
  receptions_per_game vs receptions: 0.928
  receptions_per_game vs receiving_yards: 0.902
  receptions_per_game vs targets_per_game: 0.986
  receiving_yards_per_game vs receiving_yards: 0.933
  receiving_yards_per_game vs targets_per_game: 0.944
  receiving_yards_per_game vs receptions_per_game: 0.954
  yards_per_reception vs yards_per_target: 0.946
  fantasy_points_per_game vs previous_fantasy_points: 0.932
  age_sq vs age: 0.997
  post_peak_decline vs age: 0.917
  post_peak_decline vs age_sq: 0.940
  target_share vs targets: 0.918
  target_share vs receptions: 0.910

FEATURE ENGINEERING AUDIT (TE)
Top features by absolute correlation to target:
                 feature  missing_rate  target_corr  abs_target_corr        std
 previous_fantasy_points           0.0     0.731917         0.731917  61.235569
         receiving_yards           0.0     0.724707         0.724707 267.128955
 fantasy_points_per_game           0.0     0.713790         0.713790   3.836460
                 targets           0.0     0.703879         0.703879  33.403081
receiving_yards_per_game           0.0     0.702461         0.702461  16.948629
              receptions           0.0     0.701103         0.701103  23.370433
            target_share           0.0     0.696918         0.696918   0.059291
        targets_per_game           0.0     0.689370         0.689370   2.055259
     receptions_per_game           0.0     0.686303         0.686303   1.446293
           receiving_tds           0.0     0.592985         0.592985   2.246336
            prev_2yr_avg           0.0     0.524199         0.524199  59.361319
                   games           0.0     0.505757         0.505757   4.680965
           breakout_flag           0.0     0.243837         0.243837   0.204620
     yards_per_reception           0.0     0.206687         0.206687   3.858128
        yards_per_target           0.0     0.177001         0.177001   2.939340
   fantasy_points_change           0.0     0.142263         0.142263  38.030531
  rushing_yards_per_game           0.0     0.133790         0.133790   2.666766
        carries_per_game           0.0     0.131879         0.131879   0.486109
                 carries           0.0     0.131670         0.131670   7.280590
             rushing_tds           0.0     0.129539         0.129539   0.541574

Zero-variance or near-constant features:
None

Highly correlated feature pairs (> 0.9):
  receptions vs targets: 0.990
  receiving_yards vs targets: 0.971
  receiving_yards vs receptions: 0.975
  targets_per_game vs targets: 0.930
  targets_per_game vs receptions: 0.918
  targets_per_game vs receiving_yards: 0.903
  receptions_per_game vs targets: 0.920
  receptions_per_game vs receptions: 0.932
  receptions_per_game vs receiving_yards: 0.911
  receptions_per_game vs targets_per_game: 0.979
  receiving_yards_per_game vs receiving_yards: 0.933
  receiving_yards_per_game vs targets_per_game: 0.948
  receiving_yards_per_game vs receptions_per_game: 0.960
  previous_fantasy_points vs targets: 0.963
  previous_fantasy_points vs receptions: 0.969
  previous_fantasy_points vs receiving_yards: 0.974
  fantasy_points_per_game vs receiving_yards: 0.905
  fantasy_points_per_game vs targets_per_game: 0.936
  fantasy_points_per_game vs receptions_per_game: 0.951
  fantasy_points_per_game vs receiving_yards_per_game: 0.961

FEATURE ENGINEERING AUDIT (QB)
Top features by absolute correlation to target:
                     feature  missing_rate  target_corr  abs_target_corr         std
     previous_fantasy_points           0.0     0.702357         0.702357  121.522978
                 passing_tds           0.0     0.662981         0.662981   11.871780
               passing_yards           0.0     0.651751         0.651751 1653.802768
         passing_completions           0.0     0.635853         0.635853  146.009655
            passing_attempts           0.0     0.631096         0.631096  220.870191
     fantasy_points_per_game           0.0     0.616340         0.616340    6.973386
        passing_tds_per_game           0.0     0.566411         0.566411    0.706977
                     carries           0.0     0.566159         0.566159   33.208214
      passing_yards_per_game           0.0     0.534763         0.534763   92.187439
               rushing_yards           0.0     0.498820         0.498820  193.171931
passing_completions_per_game           0.0     0.498804         0.498804    8.066650
                prev_2yr_avg           0.0     0.496450         0.496450  119.487597
   passing_attempts_per_game           0.0     0.471494         0.471494   12.228122
                 rushing_tds           0.0     0.465629         0.465629    2.327522
       passing_interceptions           0.0     0.441057         0.441057    5.189292
            carries_per_game           0.0     0.331087         0.331087    2.211942
        rushing_tds_per_game           0.0     0.327175         0.327175    0.188117
      rushing_yards_per_game           0.0     0.318058         0.318058   14.679825
                   age_curve           0.0    -0.198938         0.198938    0.221582
             prime_age_bonus           0.0    -0.117533         0.117533    0.429950

Zero-variance or near-constant features:
None

Highly correlated feature pairs (> 0.9):
  passing_tds vs passing_yards: 0.948
  passing_attempts vs passing_yards: 0.989
  passing_attempts vs passing_tds: 0.918
  passing_completions vs passing_yards: 0.992
  passing_completions vs passing_tds: 0.930
  passing_completions vs passing_attempts: 0.997
  passing_attempts_per_game vs passing_yards_per_game: 0.967
  passing_completions_per_game vs passing_yards_per_game: 0.976
  passing_completions_per_game vs passing_attempts_per_game: 0.989
  previous_fantasy_points vs passing_yards: 0.964
  previous_fantasy_points vs passing_tds: 0.961
  previous_fantasy_points vs passing_attempts: 0.947
  previous_fantasy_points vs passing_completions: 0.952
  fantasy_points_per_game vs passing_yards_per_game: 0.905
  fantasy_points_per_game vs passing_tds_per_game: 0.907
  rushing_yards vs carries: 0.957
  age_sq vs age: 0.996
  post_peak_decline vs age_sq: 0.931

  Notes: No features fell into the zero-variance or near-constant categories for any positions. Lots of high correlations as far as feature pairs though, especially when it comes to volume stats. Going to cut down on some of these, for example passing attempts and passing completions, in the hopes that it reduces noise without making the model weaker.

  ### Post Audit Pass 1

FEATURE ENGINEERING AUDIT (WR)
Top features by absolute correlation to target:
                 feature  missing_rate  target_corr  abs_target_corr       std
 previous_fantasy_points           0.0     0.746213         0.746213 86.937924
 fantasy_points_per_game           0.0     0.721702         0.721702  5.454367
receiving_yards_per_game           0.0     0.716445         0.716445 25.323994
     receptions_per_game           0.0     0.706850         0.706850  1.905531
        targets_per_game           0.0     0.702025         0.702025  2.807718
            target_share           0.0     0.700710         0.700710  0.079981
           receiving_tds           0.0     0.662195         0.662195  2.980783
            prev_2yr_avg           0.0     0.491384         0.491384 86.897966
        yards_per_target           0.0     0.266021         0.266021  3.285021
              catch_rate           0.0     0.218259         0.218259  0.194956
     yards_per_reception           0.0     0.217827         0.217827  5.069518
  rushing_yards_per_game           0.0     0.129727         0.129727  2.329186
        carries_per_game           0.0     0.109651         0.109651  0.371616
    rushing_tds_per_game           0.0     0.108549         0.108549  0.033495
   fantasy_points_change           0.0     0.102947         0.102947 50.009053
           breakout_flag           0.0     0.073853         0.073853  0.161861

Zero-variance or near-constant features:
None

Highly correlated feature pairs (> 0.9):
  receptions_per_game vs targets_per_game: 0.976
  receiving_yards_per_game vs targets_per_game: 0.949
  receiving_yards_per_game vs receptions_per_game: 0.952
  previous_fantasy_points vs receptions_per_game: 0.912
  previous_fantasy_points vs receiving_yards_per_game: 0.920
  fantasy_points_per_game vs targets_per_game: 0.952
  fantasy_points_per_game vs receptions_per_game: 0.965
  fantasy_points_per_game vs receiving_yards_per_game: 0.979
  fantasy_points_per_game vs previous_fantasy_points: 0.932
  target_share vs targets_per_game: 0.977
  target_share vs receptions_per_game: 0.953
  target_share vs receiving_yards_per_game: 0.934
  target_share vs fantasy_points_per_game: 0.937

FEATURE ENGINEERING AUDIT (RB)
Top features by absolute correlation to target:
                 feature  missing_rate  target_corr  abs_target_corr       std
 fantasy_points_per_game           0.0     0.672952         0.672952  5.828577
 previous_fantasy_points           0.0     0.671097         0.671097 89.852545
  rushing_yards_per_game           0.0     0.621984         0.621984 25.713885
        carries_per_game           0.0     0.617457         0.617457  5.556518
            target_share           0.0     0.567197         0.567197  0.048689
        targets_per_game           0.0     0.560945         0.560945  1.664663
     receptions_per_game           0.0     0.556828         0.556828  1.319052
receiving_yards_per_game           0.0     0.542718         0.542718 10.851204
    rushing_tds_per_game           0.0     0.523388         0.523388  0.259797
           receiving_tds           0.0     0.378854         0.378854  1.370492
            prev_2yr_avg           0.0     0.376548         0.376548 88.783852
           breakout_flag           0.0     0.200685         0.200685  0.204647
     yards_per_reception           0.0     0.188729         0.188729  3.369600
              catch_rate           0.0     0.161072         0.161072  0.251960
        yards_per_target           0.0     0.160321         0.160321  2.933416
   fantasy_points_change           0.0     0.095012         0.095012 60.028942

Zero-variance or near-constant features:
None

Highly correlated feature pairs (> 0.9):
  receptions_per_game vs targets_per_game: 0.986
  receiving_yards_per_game vs targets_per_game: 0.944
  receiving_yards_per_game vs receptions_per_game: 0.954
  yards_per_reception vs yards_per_target: 0.946
  fantasy_points_per_game vs previous_fantasy_points: 0.932
  target_share vs targets_per_game: 0.979
  target_share vs receptions_per_game: 0.964
  target_share vs receiving_yards_per_game: 0.927
  carries_per_game vs rushing_yards_per_game: 0.969

FEATURE ENGINEERING AUDIT (TE)
Top features by absolute correlation to target:
                 feature  missing_rate  target_corr  abs_target_corr       std
 previous_fantasy_points           0.0     0.731917         0.731917 61.235569
 fantasy_points_per_game           0.0     0.713790         0.713790  3.836460
receiving_yards_per_game           0.0     0.702461         0.702461 16.948629
            target_share           0.0     0.696918         0.696918  0.059291
        targets_per_game           0.0     0.689370         0.689370  2.055259
     receptions_per_game           0.0     0.686303         0.686303  1.446293
           receiving_tds           0.0     0.592985         0.592985  2.246336
            prev_2yr_avg           0.0     0.524199         0.524199 59.361319
           breakout_flag           0.0     0.243837         0.243837  0.204620
     yards_per_reception           0.0     0.206687         0.206687  3.858128
        yards_per_target           0.0     0.177001         0.177001  2.939340
   fantasy_points_change           0.0     0.142263         0.142263 38.030531
  rushing_yards_per_game           0.0     0.133790         0.133790  2.666766
        carries_per_game           0.0     0.131879         0.131879  0.486109
    rushing_tds_per_game           0.0     0.128243         0.128243  0.036046
              catch_rate           0.0     0.123313         0.123313  0.196874

Zero-variance or near-constant features:
None

Highly correlated feature pairs (> 0.9):
  receptions_per_game vs targets_per_game: 0.979
  receiving_yards_per_game vs targets_per_game: 0.948
  receiving_yards_per_game vs receptions_per_game: 0.960
  fantasy_points_per_game vs targets_per_game: 0.936
  fantasy_points_per_game vs receptions_per_game: 0.951
  fantasy_points_per_game vs receiving_yards_per_game: 0.961
  fantasy_points_per_game vs previous_fantasy_points: 0.930
  target_share vs targets_per_game: 0.976
  target_share vs receptions_per_game: 0.955
  target_share vs receiving_yards_per_game: 0.933
  target_share vs fantasy_points_per_game: 0.921
  rushing_tds_per_game vs rushing_yards_per_game: 0.928
  carries_per_game vs rushing_yards_per_game: 0.988
  carries_per_game vs rushing_tds_per_game: 0.940

FEATURE ENGINEERING AUDIT (QB)
Top features by absolute correlation to target:
                       feature  missing_rate  target_corr  abs_target_corr        std
       previous_fantasy_points           0.0     0.702357         0.702357 121.522978
       fantasy_points_per_game           0.0     0.616340         0.616340   6.973386
          passing_tds_per_game           0.0     0.566411         0.566411   0.706977
        passing_yards_per_game           0.0     0.534763         0.534763  92.187439
                  prev_2yr_avg           0.0     0.496450         0.496450 119.487597
              carries_per_game           0.0     0.331087         0.331087   2.211942
          rushing_tds_per_game           0.0     0.327175         0.327175   0.188117
        rushing_yards_per_game           0.0     0.318058         0.318058  14.679825
         fantasy_points_change           0.0     0.096631         0.096631  79.705453
                 breakout_flag           0.0     0.096281         0.096281   0.217961
passing_interceptions_per_game           0.0     0.085684         0.085684   0.410661

Zero-variance or near-constant features:
None

Highly correlated feature pairs (> 0.9):
  fantasy_points_per_game vs passing_yards_per_game: 0.905
  fantasy_points_per_game vs passing_tds_per_game: 0.907

### Post Audit Pass 2

FEATURE ENGINEERING AUDIT (WR)
Top features by absolute correlation to target:
                 feature  missing_rate  target_corr  abs_target_corr       std
 previous_fantasy_points           0.0     0.746213         0.746213 86.937924
 fantasy_points_per_game           0.0     0.721702         0.721702  5.454367
receiving_yards_per_game           0.0     0.716445         0.716445 25.323994
            target_share           0.0     0.700710         0.700710  0.079981
           receiving_tds           0.0     0.662195         0.662195  2.980783
            prev_2yr_avg           0.0     0.491384         0.491384 86.897966
   fantasy_points_change           0.0     0.102947         0.102947 50.009053
           breakout_flag           0.0     0.073853         0.073853  0.161861

Zero-variance or near-constant features:
None

Highly correlated feature pairs (> 0.9):
  target_share vs receiving_yards_per_game: 0.934
  previous_fantasy_points vs receiving_yards_per_game: 0.920
  fantasy_points_per_game vs receiving_yards_per_game: 0.979
  fantasy_points_per_game vs target_share: 0.937
  fantasy_points_per_game vs previous_fantasy_points: 0.932

FEATURE ENGINEERING AUDIT (RB)
Top features by absolute correlation to target:
                feature  missing_rate  target_corr  abs_target_corr       std
fantasy_points_per_game           0.0     0.672952         0.672952  5.828577
previous_fantasy_points           0.0     0.671097         0.671097 89.852545
 rushing_yards_per_game           0.0     0.621984         0.621984 25.713885
       carries_per_game           0.0     0.617457         0.617457  5.556518
           target_share           0.0     0.567197         0.567197  0.048689
          receiving_tds           0.0     0.378854         0.378854  1.370492
           prev_2yr_avg           0.0     0.376548         0.376548 88.783852
          breakout_flag           0.0     0.200685         0.200685  0.204647
  fantasy_points_change           0.0     0.095012         0.095012 60.028942

Zero-variance or near-constant features:
None

Highly correlated feature pairs (> 0.9):
  carries_per_game vs rushing_yards_per_game: 0.969
  fantasy_points_per_game vs previous_fantasy_points: 0.932

FEATURE ENGINEERING AUDIT (TE)
Top features by absolute correlation to target:
                 feature  missing_rate  target_corr  abs_target_corr       std
 previous_fantasy_points           0.0     0.731917         0.731917 61.235569
 fantasy_points_per_game           0.0     0.713790         0.713790  3.836460
receiving_yards_per_game           0.0     0.702461         0.702461 16.948629
            target_share           0.0     0.696918         0.696918  0.059291
        targets_per_game           0.0     0.689370         0.689370  2.055259
           receiving_tds           0.0     0.592985         0.592985  2.246336
            prev_2yr_avg           0.0     0.524199         0.524199 59.361319
           breakout_flag           0.0     0.243837         0.243837  0.204620
   fantasy_points_change           0.0     0.142263         0.142263 38.030531

Zero-variance or near-constant features:
None

Highly correlated feature pairs (> 0.9):
  targets_per_game vs receiving_yards_per_game: 0.948
  target_share vs receiving_yards_per_game: 0.933
  target_share vs targets_per_game: 0.976
  fantasy_points_per_game vs receiving_yards_per_game: 0.961
  fantasy_points_per_game vs targets_per_game: 0.936
  fantasy_points_per_game vs target_share: 0.921
  fantasy_points_per_game vs previous_fantasy_points: 0.930

FEATURE ENGINEERING AUDIT (QB)
Top features by absolute correlation to target:
                feature  missing_rate  target_corr  abs_target_corr        std
previous_fantasy_points           0.0     0.702357         0.702357 121.522978
fantasy_points_per_game           0.0     0.616340         0.616340   6.973386
   passing_tds_per_game           0.0     0.566411         0.566411   0.706977
 passing_yards_per_game           0.0     0.534763         0.534763  92.187439
           prev_2yr_avg           0.0     0.496450         0.496450 119.487597
       carries_per_game           0.0     0.331087         0.331087   2.211942
 rushing_yards_per_game           0.0     0.318058         0.318058  14.679825
  fantasy_points_change           0.0     0.096631         0.096631  79.705453
          breakout_flag           0.0     0.096281         0.096281   0.217961

Zero-variance or near-constant features:
None

Highly correlated feature pairs (> 0.9):
  fantasy_points_per_game vs passing_yards_per_game: 0.905
  fantasy_points_per_game vs passing_tds_per_game: 0.907

Notes: This is clearly the cleanest result yet, with the lowest redundancy while maintaining good predictiveness and no over-parameterizing. This feature list will be used for the time being although more changes could be made in the future.