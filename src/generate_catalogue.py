"""Generate clearly synthetic streaming-catalogue records."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd

GENRES = ["Drama","Comedy","Action","Thriller","Documentary","Family","Romance","Sci-Fi","Animation","Crime"]
LANGUAGES = ["English","Hindi","Tamil","Telugu","Spanish","French","Japanese","Korean"]
COUNTRIES = ["India","United States","United Kingdom","Japan","South Korea","Canada","Australia"]

def generate(rows: int, seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    years = rng.integers(1980, 2027, rows)
    types = rng.choice(["Movie","TV Show"], rows, p=[0.72,0.28])
    runtime = np.where(types == "Movie", rng.integers(75, 181, rows), rng.integers(1, 9, rows))
    df = pd.DataFrame({
        "synthetic_id": [f"SYN{i:05d}" for i in range(1, rows+1)],
        "title": [f"Sample Title {i:05d}" for i in range(1, rows+1)],
        "content_type": types,
        "release_year": years,
        "genre": rng.choice(GENRES, rows),
        "language": rng.choice(LANGUAGES, rows),
        "production_country": rng.choice(COUNTRIES, rows),
        "runtime_minutes_or_seasons": runtime,
        "synthetic_rating": rng.choice(["U","U/A 7+","U/A 13+","A","Unrated"], rows),
    })
    # Introduce controlled missingness to support data-quality exercises.
    if rows:
        missing_idx = rng.choice(rows, size=max(1, rows // 30), replace=False)
        df.loc[missing_idx, "language"] = pd.NA
    return df

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--rows",type=int,default=500)
    p.add_argument("--output",type=Path,default=Path("data/processed/catalogue.csv"))
    p.add_argument("--seed",type=int,default=17)
    a=p.parse_args()
    if a.rows < 1: p.error("--rows must be positive")
    a.output.parent.mkdir(parents=True,exist_ok=True)
    generate(a.rows,a.seed).to_csv(a.output,index=False)
    print(f"Wrote {a.rows} synthetic records to {a.output}")
if __name__=="__main__": main()
