import pandas as pd
import plotly.express as px
import streamlit as st

from src.generate_data import generate
from src.metrics import REQUIRED, breakdown, csat, detractor_themes, monthly, nps, nps_margin

st.set_page_config(page_title="Customer satisfaction and NPS", layout="wide")
COLORS = {"Detractors": "#C0362C", "Passives": "#D9A400", "Promoters": "#1F7A6D"}
st.title("Customer satisfaction and NPS")

upload = st.sidebar.file_uploader("Upload survey CSV (optional)", type="csv")
if upload:
    df = pd.read_csv(upload)
    missing = REQUIRED - set(df.columns)
    if missing:
        st.error(f"Add these columns and upload again: {', '.join(sorted(missing))}")
        st.stop()
    df["response_date"] = pd.to_datetime(df.response_date)
else:
    df = generate()
    st.caption("Showing synthetic sample data.")

for col in ["segment", "region", "channel", "product"]:
    options = sorted(df[col].dropna().unique())
    df = df[df[col].isin(st.sidebar.multiselect(col.title(), options, default=options))]
if df.empty:
    st.info("No responses match. Select at least one value in each filter.")
    st.stop()

a, b, c, d = st.columns(4)
a.metric("NPS", f"{nps(df.nps_score):.1f}", help=f"95% margin ±{nps_margin(df.nps_score):.1f}")
b.metric("CSAT", f"{csat(df.csat_score):.1f}%")
c.metric("Responses", f"{len(df):,}")
d.metric("Median resolution", f"{df.resolution_hours.median():.1f} h")

group = pd.cut(df.nps_score, [-1, 6, 8, 10], labels=list(COLORS))
mix = (100 * group.value_counts(normalize=True, sort=False)).rename_axis("Group").reset_index(name="Share")
fig = px.bar(mix.assign(y=""), x="Share", y="y", color="Group", orientation="h",
             color_discrete_map=COLORS, text_auto=".0f", height=170)
fig.update_layout(yaxis_title=None, xaxis_title="% of responses", legend_title=None, margin=dict(t=10, b=10))
st.plotly_chart(fig)

left, right = st.columns(2)
trend = monthly(df)
left.subheader("Monthly trend")
left.plotly_chart(px.line(trend, markers=True, color_discrete_sequence=["#1F7A6D", "#3B5BA5"]))
right.subheader("What detractors mention")
right.plotly_chart(px.bar(detractor_themes(df), orientation="h", color_discrete_sequence=["#C0362C"])
                   .update_layout(showlegend=False, yaxis_autorange="reversed"))

st.subheader("Where to act")
dim = st.selectbox("Compare by", ["region", "product", "segment", "channel"])
st.dataframe(breakdown(df, dim), hide_index=True)
st.download_button("Download filtered data", df.to_csv(index=False), "filtered_responses.csv")
