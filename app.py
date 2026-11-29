import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Catalogue Analytics",layout="wide")
st.title("Streaming Catalogue Analytics")
st.caption("Independent portfolio dashboard. Generated data is synthetic—not Prime Video internal data.")
path=Path("data/processed/catalogue.csv")
uploaded=st.file_uploader("Upload catalogue CSV",type=["csv"])
if uploaded is not None:
    df=pd.read_csv(uploaded)
elif path.exists():
    df=pd.read_csv(path)
else:
    st.info("Generate a sample dataset first: python src/generate_catalogue.py")
    st.stop()
required={"content_type","release_year","genre","language"}
if not required.issubset(df.columns):
    st.error(f"CSV must contain: {', '.join(sorted(required))}")
    st.stop()
for c in ["content_type","genre","language"]:
    df[c]=df[c].fillna("Unknown").astype(str)
a,b,c=st.columns(3)
a.metric("Catalogue records",f"{len(df):,}")
b.metric("Genres",df["genre"].nunique())
c.metric("Content types",df["content_type"].nunique())
g1,g2=st.columns(2)
with g1:
    st.plotly_chart(px.bar(df.groupby("genre").size().reset_index(name="titles").sort_values("titles",ascending=False),x="genre",y="titles",title="Records by genre"),use_container_width=True)
with g2:
    st.plotly_chart(px.histogram(df,x="release_year",color="content_type",title="Release-year distribution"),use_container_width=True)
st.subheader("Data preview")
st.dataframe(df.head(100),use_container_width=True)
st.download_button("Download filtered source",df.to_csv(index=False).encode("utf-8"),"catalogue_export.csv","text/csv")
