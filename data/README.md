# Data

The data isn't redistributed in this repo. It comes from:

- [QuantHockey](https://www.quanthockey.com/wjc-u20/en/seasons/wjc-u20-players-stats.html): World Juniors (U20) player statistics
- [NHL](https://records.nhl.com/draft/draft-picks): draft picks and NHL games played

The notebook expects this file here, with one row per player per tournament:

`data/wjc_u20_player_tournaments_1977_2026.csv`

It uses these columns:

| Column | What it is |
| :-- | :-- |
| `player_key` | Unique ID for each player |
| `player` | Player name |
| `role` | `skater` or `goalie` |
| `position` | `D` for defensemen |
| `country` | Three-letter country code, such as `CAN` |
| `tournament_year` | Year the tournament ended |
| `cancelled` | True for the cancelled December 2021 tournament |
| `age` | Age on December 31 of the season |
| `gp` | Games played |
| `goals` | Goals |
| `assists` | Assists |
| `points` | Points |
| `points_per_gp` | Points per game |
| `draft_pick` | Overall NHL draft pick, blank if there isn't one |
| `nhl_gp` | NHL games played |
