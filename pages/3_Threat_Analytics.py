from __future__ import annotations
import plotly.express as px
import streamlit as st
from core.demo_data import alerts_feed
from core.report_utils import analytics_report

st.set_page_config(page_title="Detailed Reports", page_icon="📊", layout="wide")
alerts = alerts_feed(60)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;700;800&family=Inter:wght@400;500;600&display=swap');
html, body, [data-testid="stAppViewContainer"] {background: linear-gradient(180deg, #0b1220 0%, #0f1726 100%) !important; color:#edf3ff;}
.block-container {padding-top: 3rem !important; max-width: 1480px; padding-bottom:2rem;}
.card {background: linear-gradient(180deg, rgba(19,28,46,.96), rgba(16,24,39,.96)); border:1px solid rgba(255,255,255,.07); border-radius: 22px; padding: 1.2rem 1.25rem; margin-bottom:1rem; box-shadow:0 18px 50px rgba(0,0,0,.24);}
h1,h2,h3 {font-family:'Plus Jakarta Sans', sans-serif !important;}
</style>
""", unsafe_allow_html=True)

st.title("Detailed Reports")
st.caption("Explore issue severity, affected systems, and the latest activity in a business-friendly reporting view.")

c1, c2 = st.columns(2, gap="large")
with c1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    sev = alerts["severity"].value_counts().reset_index()
    sev.columns = ["severity","count"]
    fig = px.pie(sev, names="severity", values="count", color="severity", color_discrete_map={"Low":"#4f8cff","Medium":"#f6ad55","High":"#ff6b81","Critical":"#7c5cff"}, hole=.55)
    fig.update_layout(height=360, paper_bgcolor='rgba(0,0,0,0)', font_color='#edf3ff')
    st.plotly_chart(fig, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
with c2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    top_assets = alerts.groupby("asset", as_index=False).agg(average_score=("score","mean")).sort_values("average_score", ascending=False)
    fig2 = px.bar(top_assets, x="asset", y="average_score", color="average_score", color_continuous_scale=["#4f8cff", "#7c5cff"])
    fig2.update_layout(height=360, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color='#edf3ff', coloraxis_showscale=False)
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="card">', unsafe_allow_html=True)
st.dataframe(alerts, use_container_width=True, hide_index=True)
st.markdown('</div>', unsafe_allow_html=True)

summary_rows = [
    ("Total issue records", str(len(alerts))),
    ("Critical issues", str(int((alerts['severity'] == 'Critical').sum()))),
    ("High issues", str(int((alerts['severity'] == 'High').sum()))),
    ("Average response score", f"{int(alerts['score'].mean())}/100"),
]
table_rows = [["Time", "Event", "Severity", "Asset", "Status", "Score", "Owner"]] + alerts.astype(str).head(25).values.tolist()
pdf = analytics_report(summary_rows, table_rows)
st.download_button("Download detailed analytics report", data=pdf, file_name="detailed_analytics_report.pdf", mime="application/pdf")
