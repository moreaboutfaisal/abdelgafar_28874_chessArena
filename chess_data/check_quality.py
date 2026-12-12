import pandas as pd

df = pd.read_csv("lichess_sample.csv", dtype=str)
print("Rows:", len(df))
print("Columns:", df.columns.tolist())

print("\n--- Missing values per column ---")
print(df.isna().sum().to_string())

print("\n--- Duplicate rows ---")
print(df.duplicated().sum())
print("Duplicate game links (Site):", df["Site"].duplicated().sum())

for col in ["Result", "Termination", "TimeControl"]:
    print(f"\n--- {col} (values) ---")
    print(df[col].value_counts(dropna=False).head(10).to_string())

for col in ["WhiteElo", "BlackElo", "WhiteRatingDiff", "BlackRatingDiff"]:
    s = pd.to_numeric(df[col], errors="coerce")
    print(f"\n{col}: min={s.min()}, max={s.max()}, non-numeric/missing={s.isna().sum()}")

d = pd.to_datetime(df["UTCDate"], errors="coerce")
print("\nUTCDate range:", d.min(), "to", d.max(), "| unparseable:", d.isna().sum())
print("UTCTime missing:", df["UTCTime"].isna().sum())

print("\nUnique players:", pd.concat([df["White"], df["Black"]]).nunique())
print("Games where a player plays themselves:", (df["White"] == df["Black"]).sum())
print("Distinct tournaments (Event):", df["Event"].nunique())

print("\n--- Games and players per tournament ---")
g = df.groupby("Event").agg(games=("Site", "count"))
g["players"] = [pd.concat([df[df.Event == e]["White"], df[df.Event == e]["Black"]]).nunique() for e in g.index]
print(g.to_string())
