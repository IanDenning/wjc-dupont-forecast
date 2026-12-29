# Will Landon DuPont Break a World Juniors Scoring Record for 17-Year-Old Defensemen?

**By Ian Denning, December 29, 2026**

## The short answer

As long as Canada does not have an early exit, probably. The tournament scoring record for a 17-year-old Canadian defenseman belongs to Ryan Ellis at 7 points. (The record for a Canadian defenseman of any age is 13, set by Zayne Parekh at the 2026 tournament, when he was 19.) If Canada plays 7 games (Gold/Bronze medal game), my model gives DuPont a 75% chance to tie or pass Ellis's 7 points, and a 59% chance to pass him. Based on his 4 points through two games, my model also expects him to finish with about 8.5. Nothing is a sure thing, but I'd like to think that it's a good bet.

Although 4 points in two games against Latvia and Switzerland seems like child's play for a projected first-overall pick, DuPont's already in rare air. Since 2000, there have been 118 individual tournaments by defensemen 17 or younger, and only 8 of them had 4 or more points in the *entire* tournament.

<a href="charts/chart1_dots.png"><img src="charts/chart1_dots.png" alt="Dot chart of points per tournament for World Juniors defensemen 17 or under, with Dahlin, Ellis and Juolevi labeled" width="750"></a>

*Figure 1. Points per tournament, World Juniors defensemen 17 or under, 2000-2026. Data: QuantHockey, NHL.*

## Introduction

**Why DuPont, and why now?** He's 17, he's on Team Canada, he's projected to go first in the 2027 draft, and he was the 9th player overall in CHL history, third defenseman, and the first defenseman (and second player overall, after Connor Bedard) in Western Hockey League (WHL) history to be granted exceptional status. Of course I'm going to build a model centered around him after two games!

Two names have set the bar for DuPont to raise. We know Ryan Ellis had 7 points in 2009, which is the most by a 17-year-old Canadian defenseman (he was 17 when the 2009 tournament started). But the other name is Olli Juolevi, who had 9 points on that absolutely stacked Finnish team in 2016. For DuPont, 9 is the number to beat, as that is the most by any 17-year-old defenseman since 2000.

**Question 1:** Among World Juniors defensemen since 2000, how are age, draft position and country related to scoring?

**Question 2:** If Canada plays 7 games, how many points will DuPont finish with, and will he catch Ellis or Juolevi?

**Table 1. World Juniors defensemen 17 or under with 4+ points in a tournament, 2000-2026**

| Player | Country | Year | Games | Goals | Assists | Points | Draft pick | NHL games |
| :-- | :-- | --: | --: | --: | --: | --: | --: | --: |
| Olli Juolevi | Finland | 2016 | 7 | 0 | 9 | 9 | 5 | 41 |
| Ryan Ellis | Canada | 2009 | 6 | 1 | 6 | 7 | 11 | 566 |
| Rasmus Dahlin | Sweden | 2018 | 7 | 0 | 6 | 6 | 1 | 616 |
| Simon Nemec | Slovakia | 2021 | 5 | 0 | 4 | 4 | 2 | 189 |
| Keaton Verhoeff | Canada | 2026 | 5 | 0 | 4 | 4 | 9 | 0 |
| Adam Larsson | Sweden | 2010 | 6 | 1 | 3 | 4 | 4 | 1,043 |
| Erik Johnson | United States | 2006 | 7 | 1 | 3 | 4 | 1 | 1,023 |
| Ville Pokka | Finland | 2012 | 7 | 1 | 3 | 4 | 34 | 0 |

## Data

The stats come from QuantHockey and the draft picks from the NHL's API. They cover nearly every defenseman who played in the World Juniors from 2000 to 2026: 1,991 rows, one per player per tournament. I left out the cancelled December 2021 event and anyone who never got into a game.

**Decision 1: which players?** I could have stuck with that 118 figure from earlier, but I decided to keep every age instead. Not only does this give the model more data to learn from, but age now becomes something it can measure.

**Decision 2: what about players with no draft pick?** They're placed in their own group, "undrafted". One note is that there were two 17-year-olds from last year's (2026) tournament, Emil Saaby Jakobsen and Filip Kovalcik, who don't have a draft pick yet. Even though they could still be drafted, for now, they are labeled as undrafted.

**Table 2. World Juniors defensemen, 2000-2026 (1,991 player-tournaments)**

| Per tournament | Mean | SD | Min | Max |
| :-- | --: | --: | --: | --: |
| Points | 1.64 | 1.92 | 0.00 | 13.00 |
| Games | 5.89 | 1.15 | 1.00 | 7.00 |
| Points per game | 0.27 | 0.30 | 0.00 | 2.00 |
| Age | 18.57 | 0.62 | 16.00 | 19.00 |

Before any modeling, I took a quick look at simple scoring rates, i.e. points-per-game. Unsurprisingly, older players score more, high draft picks score more, and Canada leads every country.

**Table 3. Scoring by age, World Juniors defensemen, 2000-2026**

| Age | Player-tournaments | Games | Points | Points per game |
| :-- | --: | --: | --: | --: |
| 16 | 13 | 76 | 10 | 0.13 |
| 17 | 105 | 578 | 128 | 0.22 |
| 18 | 598 | 3,516 | 941 | 0.27 |
| 19 | 1,275 | 7,552 | 2,193 | 0.29 |

**Table 4. Scoring by draft position, World Juniors defensemen, 2000-2026**

| Draft pick | Player-tournaments | Games | Points | Points per game |
| :-- | --: | --: | --: | --: |
| 1-5 | 53 | 325 | 195 | 0.60 |
| 6-15 | 118 | 735 | 381 | 0.52 |
| 16-32 | 151 | 923 | 362 | 0.39 |
| 33-100 | 343 | 2,110 | 839 | 0.40 |
| 101+ | 310 | 1,907 | 543 | 0.28 |
| Undrafted | 1,016 | 5,722 | 952 | 0.17 |

**Table 5. Scoring by country, World Juniors defensemen, 2000-2026**

| Country | Player-tournaments | Games | Points | Points per game |
| :-- | --: | --: | --: | --: |
| Canada | 195 | 1,201 | 513 | 0.43 |
| United States | 195 | 1,209 | 458 | 0.38 |
| Sweden | 193 | 1,209 | 453 | 0.37 |
| Finland | 194 | 1,198 | 379 | 0.32 |
| Russia | 170 | 1,108 | 354 | 0.32 |
| Czechia | 196 | 1,141 | 330 | 0.29 |
| Slovakia | 205 | 1,109 | 232 | 0.21 |
| Switzerland | 193 | 1,059 | 224 | 0.21 |
| Latvia | 82 | 434 | 85 | 0.20 |
| Germany | 115 | 622 | 85 | 0.14 |
| Denmark | 59 | 314 | 41 | 0.13 |
| Kazakhstan | 54 | 324 | 39 | 0.12 |
| Belarus | 51 | 300 | 30 | 0.10 |

*Countries with at least 50 player-tournaments.*

**Table 6. Share of each country's World Juniors defensemen who were top-15 picks, 2000-2026**

| Country | Top-15 picks |
| :-- | --: |
| Canada | 37% |
| United States | 21% |
| Sweden | 11% |
| Finland | 6% |
| Czechia | 5% |
| Russia | 3% |
| Other countries | 1% |

## Methods

**Decision 3: What kind of model should be used?** I always love a good old linear regression model; however, that is not the most appropriate model to choose for this scenario. It's due to the fact that points are counts, and they can't go below zero. A linear model doesn't know that, meaning that it can predict *negative* points, which for this case is impossible, as a player can't score negative points. In fact, mine predicted negative points for 47 of the 1,991 rows. So the candidate models are Poisson and Negative Binomial.

**Decision 4: how do I handle games played?** Every team is guaranteed at least 4 games in the tournament, but then every game after that (if you make knockout stages) is not guaranteed. To account for this, the model is predicting points per game, so a 4-game tournament can be fairly compared with a 7-game one.

**Decision 5: which count model?** Poisson is the default starting point, but the one thing to be aware of is that Poisson Regression assumes the variance equals the mean. In our data the variance (3.68) was more than double the mean (1.64). Because of this, a second model needed to be built, i.e. a negative binomial, which allows for that extra spread.

**Decision 6: how do I test it?** Any model needs its training data and its testing data. To put it simply, I "hid" one whole tournament at a time. Then I would train the model on all the data from the un-hidden tournaments, and then try to predict the hidden tournament. That allows us to see how good the model is at predicting a real-life outcome.

**Assumptions.** One of the more tedious parts about statistics, but there are really three assumptions here that matter the most:
- *Overdispersion* (the extra spread): handled by the negative binomial.
- *Independence:* not fully met. Not only are players on the same teams/lines, but they can score points on the same goals. Additionally, some players appear more than once, as they played in multiple tournaments.
- *Calibration* (do the odds match reality?): checked below.

**Software.** Python, with pandas for the data and statsmodels for the models.

## Model 1: Poisson

Each multiplier compares a player's scoring rate with a baseline.

Our baseline for this model was a Canadian, picked in the top 5, in the 2000s.

To interpret relative to our baseline, this means that a multiplier of 0.74 means 26% less scoring. When looking at the coefficients and p-values of the other variables, draft position and age stand out right away.

**Table 7. Poisson model of scoring rate, World Juniors defensemen, 2000-2026**

| Predictor | Multiplier | 95% interval | p-value |
| :-- | --: | --: | --: |
| **Age** |  |  |  |
| Each extra year | 1.31 | 1.23 to 1.39 | <0.001 |
| **Draft position** |  |  |  |
| Picks 6-15 (vs. 1-5) | 0.74 | 0.62 to 0.89 | <0.001 |
| Picks 16-32 (vs. 1-5) | 0.53 | 0.44 to 0.63 | <0.001 |
| Picks 33-100 (vs. 1-5) | 0.51 | 0.43 to 0.60 | <0.001 |
| Picks 101+ (vs. 1-5) | 0.36 | 0.30 to 0.43 | <0.001 |
| Undrafted (vs. 1-5) | 0.23 | 0.19 to 0.27 | <0.001 |
| **Country** |  |  |  |
| United States (vs. Canada) | 1.02 | 0.90 to 1.16 | 0.766 |
| Sweden (vs. Canada) | 1.21 | 1.06 to 1.38 | 0.004 |
| Finland (vs. Canada) | 1.14 | 0.99 to 1.32 | 0.068 |
| Russia (vs. Canada) | 1.40 | 1.20 to 1.62 | <0.001 |
| Czechia (vs. Canada) | 1.20 | 1.03 to 1.39 | 0.018 |
| Other countries (vs. Canada) | 0.94 | 0.81 to 1.08 | 0.370 |
| **Decade** |  |  |  |
| 2010s (vs. 2000s) | 1.18 | 1.09 to 1.28 | <0.001 |
| 2020s (vs. 2000s) | 1.35 | 1.24 to 1.48 | <0.001 |

*AIC: 6,569. Sample size: 1,991 player-tournaments.*

## Model 2: Negative binomial

Everything in this model is the same as the Poisson model, except for one extra number: `alpha`, which measures the extra spread.

**Table 8. Negative binomial model of scoring rate, World Juniors defensemen, 2000-2026**

| Predictor | Multiplier | 95% interval | p-value |
| :-- | --: | --: | --: |
| **Age** |  |  |  |
| Each extra year | 1.32 | 1.22 to 1.43 | <0.001 |
| **Draft position** |  |  |  |
| Picks 6-15 (vs. 1-5) | 0.75 | 0.58 to 0.96 | 0.025 |
| Picks 16-32 (vs. 1-5) | 0.52 | 0.40 to 0.67 | <0.001 |
| Picks 33-100 (vs. 1-5) | 0.52 | 0.41 to 0.65 | <0.001 |
| Picks 101+ (vs. 1-5) | 0.36 | 0.28 to 0.46 | <0.001 |
| Undrafted (vs. 1-5) | 0.23 | 0.18 to 0.30 | <0.001 |
| **Country** |  |  |  |
| United States (vs. Canada) | 1.00 | 0.84 to 1.18 | 0.957 |
| Sweden (vs. Canada) | 1.20 | 1.01 to 1.44 | 0.044 |
| Finland (vs. Canada) | 1.13 | 0.93 to 1.37 | 0.208 |
| Russia (vs. Canada) | 1.38 | 1.13 to 1.68 | 0.001 |
| Czechia (vs. Canada) | 1.15 | 0.95 to 1.40 | 0.155 |
| Other countries (vs. Canada) | 0.90 | 0.75 to 1.08 | 0.249 |
| **Decade** |  |  |  |
| 2010s (vs. 2000s) | 1.17 | 1.05 to 1.30 | 0.003 |
| 2020s (vs. 2000s) | 1.33 | 1.19 to 1.49 | <0.001 |

*AIC: 6,368. Sample size: 1,991 player-tournaments. Alpha: 0.317.*

AIC is a number that measures model fit, and it doesn't really have a meaning on its own, unless you are comparing one model's AIC to another model's AIC. A lower AIC is better, and the negative binomial wins easily: 6,368 to 6,569.

Although the multipliers barely moved, the intervals did get wider. Wider intervals aren't a goal in themselves, but they are a more honest picture of the uncertainty. In layman's terms, the Poisson model was too confident in its own results. For instance, the Poisson model found a "statistically significant" edge for Czechia over Canada (p = 0.018). Looking at the coefficient, the Poisson model estimated that after controlling for other variables, Czech defensemen had a scoring rate that was 20% greater than Canadian defensemen. The Czechs are good and it is plausible, but once the model allows for the extra spread, there isn't enough evidence to say the edge is real (p = 0.155).

## So how can we trust what a model is telling us?

It's actually quite simple: compare a full model (with all predictors) to a simple/parsimonious model. In this case I compared our full model to a simple one that gave every defenseman the average scoring rate. On tournaments that it hadn't seen, the full model missed by 1.21 points per player, whereas the simple model missed by 1.38. For players who were 17 years old or younger, the full model missed by 0.82, while the simple model missed by 1.13.

Overall this means that the predictors in our model are explaining something.

One important and sad caveat: For the 27 players who are most similar to DuPont (17 or younger, Top-15 picks), it was 1.47 to 1.55, barely better.... womp womp.

**Table 9. Average miss in points, World Juniors defensemen in tournaments the model hadn't seen**

| Group | Player-tournaments | Simple model | Full model |
| :-- | --: | --: | --: |
| Everyone | 1,991 | 1.38 | 1.21 |
| 17 and under | 118 | 1.13 | 0.82 |
| 17 and under, top-15 picks | 27 | 1.55 | 1.47 |

Another thing that I checked for was overfitting and the good news is that we don't have to worry about that! The average miss on training data was 1.20, and for testing data it was 1.21.

Since we are forecasting odds, they need to be correct, as well. The model expected that 59 defensemen would reach 7 or more points, and 53 did.

<a href="charts/chart3_calibration.png"><img src="charts/chart3_calibration.png" alt="Bar chart comparing how many defensemen the model predicted would reach each point total with how many did" width="750"></a>

*Figure 2. Predicted vs. actual number of World Juniors defensemen reaching each point total, 2000-2026. Data: QuantHockey, NHL.*

## The forecast

**Decision 7: how much do two games count?** Before the tournament started, the model expected DuPont to be at 0.53 points per game. Right now he's sitting at 2 points per game. Obviously going all in on either number would be ill-advised. So I blended them. Think of the model as giving DuPont a head start of about 6 imaginary games at the pace it expected, which is about 3.2 points. Why 6? It comes from how much similar players vary. If they varied more, the model's expectation would count for fewer games. Then I add his 2 real games and 4 real points. That's about 7.2 points in 8 games, or 0.89 points per game the rest of the way. His hot start pulls the number up, but two games can't take over completely.

<a href="charts/chart2_forecast.png"><img src="charts/chart2_forecast.png" alt="Bar chart of the chance of each final point total for DuPont, with Ellis at 7 points and Juolevi at 9 marked" width="750"></a>

*Figure 3. Landon DuPont's chances of each final point total, if Canada plays 7 games. Data: QuantHockey, NHL.*

Canada only plays 7 games if it wins its quarterfinal. If it loses, DuPont gets 5 games, his average drops to 6.7 points, and his chance of catching Ellis falls to 47%.

**Table 10. Landon DuPont's forecast for final points, through 2 games**

| Final points | Canada plays 7 games | Canada loses the quarterfinal (5 games) |
| :-- | --: | --: |
| Average | 8.5 | 6.7 |
| 7+ (ties or passes Ellis) | 75% | 47% |
| 8+ | 59% | 29% |
| 9+ (ties or passes Juolevi) | 44% | 16% |
| 10+ | 31% | 8% |

## Discussion

**Question 1: what goes with scoring?** Draft position is probably the predictor that matters (explains) the most. Picks 6-15 score 25% less than top-5 picks, and undrafted players score 77% less. Age is our other big predictor. Every extra year of age adds about 32%. Although Canada, as a nation, had the highest scoring rate out of any country, and 37% of its defensemen were top-15 picks (the most of any group), once you compare similar prospects their lead disappears.

**Question 2: will he catch them?** Probably, most likely, very high chance....yes? If Canada plays 7 games, the model has DuPont averaging 8.5 points. There's an 89% chance he lands between 5 and 12 (super useful, I know), and he has a 75% chance of scoring 7 or more. Finally, he has a 44% chance of scoring 9 or more, either tying or passing Juolevi.

**Limitations**
- Draft position is partly hindsight. Most 17-year-olds are drafted *after* this tournament, and a big World Juniors can lift a player's pick. DuPont is only *projected* to go first.
- For the 27 players most like him, the model barely beats a simple average.
- Two games is a small sample, and one was an 8-1 win over Latvia.
- The model doesn't know his ice time, power-play time, opponent quality, teammate quality, or league scoring this season (NCAA, CHL, SHL, etc.).
- Teammates' points are linked, so the p-values are a bit too small. For instance, Sweden's edge over Canada (p = 0.044) is borderline.

**What it means:** when a teenager starts hot, believe it a little, but remember how players like him usually finish.

**What I'd do next:** add league scoring from before the tournament, add ice time and power-play use, and build the same model for forwards, starting with Braeden Cootes.

**One last thing.** Catching Juolevi would be a great story, but it wouldn't promise DuPont an NHL career. He had 9 points at 17 on an absolutely stacked Finnish team, then went 5th overall, and only played 41 NHL games.

## Show Your Work

**Table 11. Summary of the DuPont forecast and the World Juniors defensemen model**

| Item | Answer |
| :-- | :-- |
| Question | If Canada plays 7 games, how many points will DuPont finish with, and how are age, draft position and country related to scoring? |
| Data | QuantHockey and NHL, World Juniors 2000-2026. 1,991 player-tournaments by defensemen. Left out: the cancelled December 2021 event and players with no games. |
| Model | Negative binomial regression: points ~ age + country group + draft group + decade, with games played as exposure. DuPont's games then update his rate. |
| Assumptions | Extra spread: handled (alpha = 0.32). Calibration: held up. Independence: not fully met, because teammates' points are linked. |
| Effect size | Forecast: 8.5 points (95% range 4 to 15). Each year of age: x1.32 (1.22 to 1.43). Undrafted vs. top 5: x0.23 (0.18 to 0.30). |
| Evidence | Age and undrafted: p <0.001. Sweden vs. Canada: p = 0.044. Average miss on unseen tournaments: 1.21 points, vs. 1.38 for a simple average. |
| Biggest limitation | For the 27 players most like DuPont, the model barely beats a simple average (1.47 vs. 1.55). |

## References

**Data**

Accessed December 29, 2026

- [QuantHockey](https://www.quanthockey.com/wjc-u20/en/seasons/wjc-u20-players-stats.html), U20 World Championship player statistics
- [NHL Records](https://records.nhl.com/draft/draft-picks), draft picks
- [IIHF](https://www.iihf.com/player/3140200/781), Landon DuPont's 2027 World Juniors statistics
- [theScore](https://www.thescore.com/news/3446937), Zayne Parekh's Canadian record
- [CHL](https://chl.ca/?p=197829), DuPont's exceptional status

**Software**

- [pandas](https://pandas.pydata.org/about/citing.html)
- [statsmodels](https://www.statsmodels.org/stable/index.html)
- [SciPy](https://scipy.org/citing-scipy)
- [matplotlib](https://matplotlib.org/stable/project/citing.html)

## Run it yourself

The article above is built from [`dupont_article.ipynb`](dupont_article.ipynb), which has all the code.

1. Install Python 3.13 and the packages: `pip install -r requirements.txt`
2. Add the World Juniors CSV to `data/`. It isn't included here: [`data/README.md`](data/README.md) lists the sources, the file name and the columns it needs.
3. Rebuild everything: `python3 export_article.py`

That reruns the notebook, redraws the charts, and rebuilds this page and `dupont_article.html`.

The code is under the [MIT License](LICENSE). The QuantHockey and NHL data isn't covered by it.
