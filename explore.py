import pandas as pd
df=pd.read_csv("data/players_data-2024_2025.csv")
top10 = df.nlargest(10, 'Gls')
print(top10[['Player', 'Squad', 'Gls']])

