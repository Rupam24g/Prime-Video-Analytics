"""Summarise catalogue data while preserving original data-quality signals."""
import argparse
from pathlib import Path
import pandas as pd

REQUIRED = {"synthetic_id", "content_type", "release_year", "genre", "language", "runtime_minutes_or_seasons"}

def analyze(input_path: Path, output_dir: Path) -> dict:
    raw = pd.read_csv(input_path)
    missing = REQUIRED - set(raw.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    output_dir.mkdir(parents=True, exist_ok=True)

    # Capture missingness BEFORE replacing null categories for reporting.
    quality = pd.DataFrame({
        "column": raw.columns,
        "missing_count": [int(raw[c].isna().sum()) for c in raw.columns],
        "missing_pct": [round(float(raw[c].isna().mean() * 100), 2) for c in raw.columns],
    })
    quality.to_csv(output_dir / "data_quality.csv", index=False)

    d = raw.copy()
    d["release_year"] = pd.to_numeric(d["release_year"], errors="coerce")
    # Keep original missingness report, but make chart categories readable.
    for col in ["content_type", "genre", "language"]:
        d[col] = d[col].fillna("Unknown").astype("string")

    d.groupby(["content_type", "genre"], dropna=False).size().rename("title_count").reset_index().to_csv(
        output_dir / "type_genre.csv", index=False
    )
    d.groupby("release_year", dropna=False).size().rename("title_count").reset_index().to_csv(
        output_dir / "release_year.csv", index=False
    )
    d.groupby("language", dropna=False).size().rename("title_count").reset_index().to_csv(
        output_dir / "language.csv", index=False
    )
    summary = {
        "records": int(len(d)),
        "unique_ids": int(d["synthetic_id"].nunique()),
        "genres_including_unknown": int(d["genre"].nunique()),
        "missing_language": int(raw["language"].isna().sum()),
        "missing_release_year": int(raw["release_year"].isna().sum()),
    }
    pd.Series(summary, name="value").to_csv(output_dir / "summary.csv", header=True)
    return summary

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", type=Path, required=True)
    p.add_argument("--output-dir", type=Path, default=Path("outputs"))
    a = p.parse_args()
    print(analyze(a.input, a.output_dir))
    print(f"Outputs written to {a.output_dir}")

if __name__ == "__main__":
    main()
