import pyarrow.parquet as pq, pandas as pd, hashlib

SRC = "lichess_month.parquet"
f = pq.ParquetFile(SRC)
wanted = ["Event","Site","White","Black","Result","WhiteElo","BlackElo",
          "WhiteRatingDiff","BlackRatingDiff","UTCDate","UTCTime",
          "TimeControl","Termination"]
cols = [c for c in wanted if c in f.schema.names]
print("Columns in file:", f.schema.names)

parts = []
for batch in f.iter_batches(batch_size=200_000, columns=cols):
    d = batch.to_pandas()
    d = d[d["Event"].str.contains("tournament", case=False, na=False)]
    if len(d):
        parts.append(d)

if not parts:
    raise SystemExit("No tournament games in this file. Download a LATER month and retry.")

df = pd.concat(parts, ignore_index=True)
counts = df["Event"].value_counts()
print("\nTop tournaments (Event, games):")
print(counts.head(15).to_string())

keep = counts[counts >= 40].head(12).index
df = df[df["Event"].isin(keep)].copy()

def anon(name):
    return "P" + hashlib.sha256(str(name).encode()).hexdigest()[:8]

for col in ["White", "Black"]:
    df[col] = df[col].map(anon)

df.to_csv("lichess_sample.csv", index=False)
print("\nSaved lichess_sample.csv | rows:", len(df),
      "| tournaments:", df["Event"].nunique(),
      "| players:", pd.concat([df["White"], df["Black"]]).nunique())
print(df.head())
