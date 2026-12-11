import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from pathlib import Path
from analysis import load_data, overall_metrics, top3_agreement, group_error

st.set_page_config(page_title="SprintIQ Analytics", page_icon="🏃", layout="wide")
st.title("🏃 SprintIQ | Athletics AI Analytics")
st.caption("Analytics layer for sprint timing, ranking agreement and model-condition monitoring.")

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "sprintiq_demo_data.csv"
df = load_data(DATA_PATH)

st.warning("DEMO MODE: this dashboard currently uses synthetic data. Results are illustrative, not measured performance of your department's camera.")

with st.sidebar:
    st.header("Filters")
    distances = st.multiselect("Race distance (m)", sorted(df.distance_m.unique()), default=sorted(df.distance_m.unique()))
    lighting = st.multiselect("Lighting", sorted(df.lighting.unique()), default=sorted(df.lighting.unique()))
    venues = st.multiselect("Venue", sorted(df.venue.unique()), default=sorted(df.venue.unique()))

f = df[df.distance_m.isin(distances) & df.lighting.isin(lighting) & df.venue.isin(venues)].copy()
if f.empty:
    st.info("No records match these filters. Select at least one option in each filter.")
    st.stop()

m = overall_metrics(f)
top3 = top3_agreement(f)
c1,c2,c3,c4,c5 = st.columns(5)
c1.metric("Athlete-race records", f"{m['records']:,}")
c2.metric("Races", f"{m['races']:,}")
c3.metric("Timing MAE", f"{m['MAE_s']:.3f} s")
c4.metric("Timing RMSE", f"{m['RMSE_s']:.3f} s")
c5.metric("Top-3 set agreement", f"{top3:.1f}%")

tab1, tab2, tab3, tab4 = st.tabs(["Overview", "Model evaluation", "Error investigation", "Athlete analytics"])

with tab1:
    st.subheader("AI timing vs reference timing")
    fig = px.scatter(f, x="actual_time_s", y="ai_time_s", color="distance_m",
                     hover_data=["race_id","athlete_id","lighting","occlusion"],
                     labels={"actual_time_s":"Reference time (s)","ai_time_s":"AI time (s)","distance_m":"Distance"})
    lo = min(f.actual_time_s.min(), f.ai_time_s.min())
    hi = max(f.actual_time_s.max(), f.ai_time_s.max())
    fig.add_shape(type="line", x0=lo, y0=lo, x1=hi, y1=hi, line=dict(dash="dash"))
    st.plotly_chart(fig, use_container_width=True)
    st.subheader("Timing error distribution")
    st.plotly_chart(px.histogram(f, x="timing_error_s", nbins=35, color="distance_m",
                                 labels={"timing_error_s":"AI - reference (seconds)"}), use_container_width=True)

with tab2:
    st.subheader("Ranking agreement")
    rank_match = (f.actual_rank == f.ai_rank).mean()*100
    a,b = st.columns(2)
    a.metric("Exact athlete rank match", f"{rank_match:.1f}%")
    b.metric("Top-3 set agreement", f"{top3:.1f}%")
    st.caption("Top-3 set agreement checks whether the same three athletes appear in the top three; it does not require the exact order.")
    st.dataframe(f[["race_id","athlete_id","actual_rank","ai_rank","actual_time_s","ai_time_s","timing_error_s"]].head(30), use_container_width=True)

with tab3:
    st.subheader("Where does timing error increase?")
    for col in ["lighting","occlusion","camera_angle","distance_m"]:
        st.markdown(f"**Error by {col.replace('_',' ').title()}**")
        summary = group_error(f, col)
        st.dataframe(summary, hide_index=True, use_container_width=True)
        st.plotly_chart(px.bar(summary, x=col, y="MAE_s", color=col,
                               labels={"MAE_s":"Mean absolute error (s)"}), use_container_width=True)
    if "tracking_confidence" in f:
        st.plotly_chart(px.scatter(f, x="tracking_confidence", y="absolute_error_s",
                                   color="occlusion", trendline="ols",
                                   labels={"tracking_confidence":"Tracking confidence","absolute_error_s":"Absolute timing error (s)"}),
                        use_container_width=True)

with tab4:
    st.subheader("Athlete split-time profile")
    athlete = st.selectbox("Select athlete", sorted(f.athlete_id.unique()))
    a = f[f.athlete_id == athlete].sort_values("race_date")
    st.metric("Races in filtered sample", len(a))
    split_cols = [c for c in ["split_1_s","split_2_s","split_3_s"] if c in a]
    if split_cols:
        splits = a[["race_id"]+split_cols].melt(id_vars="race_id", var_name="race_section", value_name="split_time_s")
        st.plotly_chart(px.line(splits, x="race_id", y="split_time_s", color="race_section", markers=True), use_container_width=True)
    st.dataframe(a[["race_id","race_date","distance_m","actual_time_s","actual_rank","split_1_s","split_2_s","split_3_s"]], use_container_width=True)

st.download_button("Download filtered data (CSV)", f.to_csv(index=False).encode("utf-8"),
                   file_name="sprintiq_filtered_data.csv", mime="text/csv")
