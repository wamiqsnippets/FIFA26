import pandas as pd

df = pd.read_csv("data/players_data_cleaned.csv")

df["MVP_Score"] = (
    4 * df["Gls"]
    + 3 * df["Ast"]
    + 1.5 * df["xG"]
)

"""top_players = df.nlargest(20, "MVP_Score")
top_players.to_csv("data/top_players.csv",index=False)

print(df["Nation"].unique()[:20])
"""
team_rankings = (
    df.groupby("Nation")
      .agg({
          "Gls":"sum",
          "Ast":"sum",
          "xG":"sum"
      })
)

print(team_rankings.head(10))
team_rankings.to_csv("data/team_rankings.csv", index=False)
team_rankings["team_score"] = (
    3 * team_rankings["Gls"]
    + 2 * team_rankings["Ast"]
    + team_rankings["xG"]
)
team_rankings = team_rankings.sort_values(by="team_score", ascending=False)
team_rankings.to_csv("data/team_rankings.csv", index=False)