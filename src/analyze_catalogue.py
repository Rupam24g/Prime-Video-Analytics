"""Summarise a synthetic or user-supplied catalogue CSV."""
import argparse
from pathlib import Path
import pandas as pd

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--input",type=Path,required=True)
    p.add_argument("--output-dir",type=Path,default=Path("outputs"))
    a=p.parse_args()
    d=pd.read_csv(a.input)
    required={"synthetic_id","content_type","release_year","genre","language","runtime_minutes_or_seasons"}
    missing=required-set(d.columns)
    if missing: raise ValueError(f"Missing columns: {sorted(missing)}")
    a.output_dir.mkdir(parents=True,exist_ok=True)
    d["release_year"]=pd.to_numeric(d["release_year"],errors="coerce")
    for col in ["content_type","genre","language"]:
        d[col]=d[col].fillna("Unknown")
    d.groupby(["content_type","genre"]).size().rename("title_count").reset_index().to_csv(a.output_dir/"type_genre.csv",index=False)
    d.groupby("release_year").size().rename("title_count").reset_index().to_csv(a.output_dir/"release_year.csv",index=False)
    d.groupby("language").size().rename("title_count").reset_index().to_csv(a.output_dir/"language.csv",index=False)
    quality=pd.DataFrame({"column":d.columns,"missing_count":[int(d[c].isna().sum()) for c in d.columns]})
    quality.to_csv(a.output_dir/"data_quality.csv",index=False)
    print({"rows":len(d),"unique_ids":int(d["synthetic_id"].nunique()),"genres":int(d["genre"].nunique())})
    print(f"Outputs written to {a.output_dir}")
if __name__=="__main__": main()
