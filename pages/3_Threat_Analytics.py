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
:root {
    --bg: #05080f;
    --panel: rgba(13, 20, 35, 0.7);
    --panel-border: rgba(255, 255, 255, 0.08);
    --primary: #00f2ff;
    --accent: #7000ff;
    --text: #e2e8f0;
    --glass: blur(12px);
    --radius: 24px;
}
html, body, [data-testid="stAppViewContainer"] {
    background: radial-gradient(circle at 50% -20%, #1a2a4a 0%, #05080f 80%) !important;
    color: var(--text);
}
.block-container {padding-top: 2rem !important; max-width: 1440px;}
.card {
    background: var(--panel);
    border: 1px solid var(--panel-border);
    border-radius: var(--radius);
    backdrop-filter: var(--glass);
    padding: 1.5rem;
    margin-bottom: 1.5rem;
}
h1,h2,h3 {font-family:'Plus Jakarta Sans', sans-serif !important; color: #fff;}
</style>
""", unsafe_allow_html=True)

st.title("Detailed Reports")
st.caption("Explore issue severity, affected systems, and the latest activity in a business-friendly reporting view.")

c1, c2 = st.columns(2, gap="large")
with c1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    sev = alerts["severity"].value_counts().reset_index()
    sev.columns = ["severity","count"]
    fig = px.pie(sev, names="severity", values="count", color="severity", color_discrete_map={"Low":"#00ffaa","Medium":"#00f2ff","High":"#7000ff","Critical":"#ff0055"}, hole=.55)
    fig.update_layout(height=360, paper_bgcolor='rgba(0,0,0,0)', font_color='#e2e8f0')
    st.plotly_chart(fig, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
with c2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    top_assets = alerts.groupby("asset", as_index=False).agg(average_score=("score","mean")).sort_values("average_score", ascending=False)
    fig2 = px.bar(top_assets, x="asset", y="average_score", color="average_score", color_continuous_scale=["#00f2ff", "#7000ff"])
    fig2.update_layout(height=360, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color='#e2e8f0', coloraxis_showscale=False)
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
