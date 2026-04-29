from __future__ import annotations
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from core.demo_data import packet_stream, alerts_feed, posture_metrics, control_status, risk_trend, analyst_queue, recent_activity
from core.report_utils import home_report

st.set_page_config(page_title="Home Page", page_icon="🛡️", layout="wide", initial_sidebar_state="expanded")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"kind": "critical", "text": "A high-priority access issue was blocked on the remote access gateway.", "id": "m1"},
        {"kind": "info", "text": "New network activity data was loaded for review.", "id": "m2"},
    ]
if "closed_messages" not in st.session_state:
    st.session_state.closed_messages = set()

packets = packet_stream()
alerts = alerts_feed()
metrics = posture_metrics()
controls = control_status()
trend = risk_trend()
queue = analyst_queue()
activity = recent_activity()

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

:root {
    --bg: #05080f;
    --panel: rgba(13, 20, 35, 0.7);
    --panel-border: rgba(255, 255, 255, 0.08);
    --primary: #00f2ff; /* Cyber Cyan */
    --accent: #7000ff;  /* Neon Purple */
    --success: #00ffaa;
    --warning: #ffb800;
    --danger: #ff0055;
    --text: #e2e8f0;
    --muted: #8492a6;
    --radius: 24px;
    --glass: blur(12px);
}

/* Global Container */
html, body, [data-testid="stAppViewContainer"] {
    background: radial-gradient(circle at 50% -20%, #1a2a4a 0%, #05080f 80%) !important;
    color: var(--text);
}

[data-testid="stHeader"] {
    background: rgba(5, 8, 15, 0.8) !important;
    backdrop-filter: var(--glass);
}

.block-container {
    padding-top: 2rem !important;
    max-width: 1440px;
}

/* Sidebar Styling */
[data-testid="stSidebar"] {
    background: rgba(8, 12, 21, 0.95) !important;
    border-right: 1px solid var(--panel-border);
}

/* Typography */
h1, h2, h3, .title-font {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    letter-spacing: -0.02em;
}

p, span, label, div {
    font-family: 'Inter', sans-serif;
}

code {
    font-family: 'JetBrains Mono', monospace !important;
}

/* Custom UI Components */
.hero {
    background: linear-gradient(135deg, rgba(0, 242, 255, 0.05), rgba(112, 0, 255, 0.05));
    border: 1px solid var(--panel-border);
    border-radius: var(--radius);
    padding: 2rem;
    backdrop-filter: var(--glass);
    margin-bottom: 1.5rem;
    position: relative;
    overflow: hidden;
}

.hero::after {
    content: '';
    position: absolute;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: conic-gradient(from 0deg, transparent, rgba(0, 242, 255, 0.1), transparent 30%);
    animation: rotate 10s linear infinite;
    pointer-events: none;
}

@keyframes rotate {
    100% { transform: rotate(360deg); }
}

.hero h1 {
    font-size: 2.8rem;
    font-weight: 800;
    background: linear-gradient(to right, #fff, var(--primary));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.5rem;
}

.panel {
    background: var(--panel);
    border: 1px solid var(--panel-border);
    border-radius: var(--radius);
    backdrop-filter: var(--glass);
    padding: 1.5rem;
    margin-bottom: 1.5rem;
    transition: transform 0.3s ease, border-color 0.3s ease;
}

.panel:hover {
    border-color: rgba(0, 242, 255, 0.2);
}

.kpi-wrap {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 20px;
    margin-bottom: 1.5rem;
}

.kpi {
    background: rgba(18, 28, 48, 0.5);
    border: 1px solid var(--panel-border);
    border-radius: 20px;
    padding: 1.5rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    position: relative;
}

.kpi:hover {
    transform: translateY(-5px);
    background: rgba(25, 40, 68, 0.6);
    border-color: var(--primary);
    box-shadow: 0 10px 30px -10px rgba(0, 242, 255, 0.3);
}

.kpi .value {
    font-size: 2.5rem;
    font-weight: 800;
    color: #fff;
    line-height: 1;
}

.kpi .label {
    font-size: 0.9rem;
    font-weight: 700;
    color: var(--primary);
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin-top: 1rem;
}

.kpi .hint {
    font-size: 0.8rem;
    color: var(--muted);
    margin-top: 0.2rem;
}

.notice-box {
    padding: 1rem 1.25rem;
    border-radius: 16px;
    margin-bottom: 1rem;
    border: 1px solid transparent;
    display: flex;
    align-items: center;
    gap: 1rem;
    animation: slideIn 0.5s ease-out;
}

@keyframes slideIn {
    from { transform: translateX(-20px); opacity: 0; }
    to { transform: translateX(0); opacity: 1; }
}

.notice-box.info {
    background: rgba(0, 242, 255, 0.1);
    border-color: rgba(0, 242, 255, 0.2);
    color: var(--primary);
}

.notice-box.critical {
    background: rgba(255, 0, 85, 0.1);
    border-color: rgba(255, 0, 85, 0.2);
    color: var(--danger);
    box-shadow: 0 0 15px rgba(255, 0, 85, 0.15);
}

.section-title {
    font-size: 1.25rem;
    font-weight: 800;
    margin-bottom: 0.5rem;
    color: #fff;
    display: flex;
    align-items: center;
    gap: 10px;
}

.section-title::before {
    content: '';
    width: 4px;
    height: 20px;
    background: var(--primary);
    border-radius: 10px;
}

.small-muted {
    color: var(--muted);
    font-size: 0.9rem;
    margin-bottom: 1.5rem;
}

/* Custom Table/Dataframe Styling */
[data-testid="stDataFrame"] {
    background: transparent !important;
}

.stButton>button {
    border-radius: 12px !important;
    background: var(--panel) !important;
    border: 1px solid var(--panel-border) !important;
    color: var(--text) !important;
    transition: all 0.3s ease !important;
}

.stButton>button:hover {
    border-color: var(--primary) !important;
    color: var(--primary) !important;
    box-shadow: 0 0 15px rgba(0, 242, 255, 0.2) !important;
}

@media (max-width: 1100px) { .kpi-wrap { grid-template-columns: repeat(2, 1fr); } }
@media (max-width: 640px) { .kpi-wrap { grid-template-columns: 1fr; } }
</style>
""", unsafe_allow_html=True)

for msg in st.session_state.messages[:3]:
    if msg["id"] in st.session_state.closed_messages:
        continue
    cols = st.columns([20,1])
    with cols[0]:
        st.markdown(f'<div class="notice-box {msg["kind"]}"><span>{msg["text"]}</span></div>', unsafe_allow_html=True)
    with cols[1]:
        if st.button("✕", key=msg["id"]):
            st.session_state.closed_messages.add(msg["id"])
            st.rerun()

st.markdown("""
<div class="hero">
  <h1>Cyber Intelligence Hub</h1>
  <p>Real-time security operations center dashboard. Monitor global threats, inspect network anomalies, and secure critical infrastructure from a unified command interface.</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("Navigation & Filters")
    severity_filter = st.multiselect("Issue priority", ["Low", "Medium", "High", "Critical"], default=["Medium", "High", "Critical"])
    protocol_filter = st.multiselect("Network type", sorted(packets["protocol"].unique()), default=sorted(packets["protocol"].unique()))
    st.markdown("---")
    st.caption("Use the pages on the left to open the website checker, secure file center, and detailed reports.")

filtered_alerts = alerts[alerts["severity"].isin(severity_filter)] if severity_filter else alerts.copy()
filtered_packets = packets[packets["protocol"].isin(protocol_filter)] if protocol_filter else packets.copy()
priority_open = filtered_alerts[(filtered_alerts["severity"].isin(["High","Critical"])) & (filtered_alerts["status"] != "Closed")]
avg_score = int(filtered_alerts['score'].mean()) if len(filtered_alerts) else 0
protected_pct = int(metrics['value'].mean())

kpi_html = f'''
<div class="kpi-wrap">
  <div class="kpi"><div class="value">{len(priority_open)}</div><div class="label">Open important issues</div><div class="hint">Needs fast attention</div></div>
  <div class="kpi"><div class="value">{int(filtered_packets['suspicious'].sum())}</div><div class="label">Suspicious network events</div><div class="hint">Based on current packet review</div></div>
  <div class="kpi"><div class="value">{avg_score}/100</div><div class="label">Average response score</div><div class="hint">Across visible issues</div></div>
  <div class="kpi"><div class="value">{protected_pct}%</div><div class="label">Protected systems</div><div class="hint">Overall safety posture</div></div>
</div>
'''
st.markdown(kpi_html, unsafe_allow_html=True)

r1, r2 = st.columns([1.3, 1], gap="large")
with r1:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Security Posture Index</div><div class="small-muted">Real-time health status of decentralized systems, assets, and software endpoints.</div>', unsafe_allow_html=True)
    fig = px.bar(metrics, x="title", y="value", color="title", text="value", color_discrete_sequence=["#00f2ff", "#00ffaa", "#7000ff", "#ffb800"])
    fig.update_layout(height=320, showlegend=False, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', margin=dict(l=10,r=10,t=10,b=10), xaxis_title=None, yaxis_title=None, font_color='#e2e8f0')
    fig.update_traces(textposition='outside', marker_line_color='rgba(255,255,255,0.1)', marker_line_width=1)
    st.plotly_chart(fig, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
with r2:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Threat Mitigation Trend</div><div class="small-muted">Weekly telemetry of identified risks versus neutralized threats.</div>', unsafe_allow_html=True)
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(x=trend['day'], y=trend['Open Cases'], mode='lines+markers', name='Active Threats', line=dict(color='#ff0055', width=4), marker=dict(size=8, line=dict(width=2, color='rgba(255,255,255,0.5)'))))
    fig2.add_trace(go.Scatter(x=trend['day'], y=trend['Resolved Cases'], mode='lines+markers', name='Neutralized', line=dict(color='#00ffaa', width=4), marker=dict(size=8, line=dict(width=2, color='rgba(255,255,255,0.5)'))))
    fig2.update_layout(height=320, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', margin=dict(l=10,r=10,t=10,b=10), font_color='#e2e8f0', legend=dict(orientation='h', y=1.12, x=0), xaxis_title=None, yaxis_title=None)
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

m1, m2, m3 = st.columns([1.2, 1.1, 1], gap="large")
with m1:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Network Telemetry Analysis</div><div class="small-muted">Real-time packet flow and ingress/egress size distribution.</div>', unsafe_allow_html=True)
    p = filtered_packets.copy()
    p['minute'] = p['timestamp'].dt.strftime('%H:%M')
    timeline = p.groupby('minute', as_index=False).agg(total_packets=('source_ip','count'), average_size=('packet_size','mean'))
    fig3 = go.Figure()
    fig3.add_trace(go.Scatter(x=timeline['minute'], y=timeline['total_packets'], mode='lines', name='Traffic Flow', line=dict(color='#00f2ff', width=4), fill='tozeroy', fillcolor='rgba(0,242,255,.1)'))
    fig3.add_trace(go.Scatter(x=timeline['minute'], y=timeline['average_size'], mode='lines', name='Avg Payload', yaxis='y2', line=dict(color='#7000ff', width=2, dash='dot')))
    fig3.update_layout(height=350, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', margin=dict(l=10,r=10,t=10,b=10), font_color='#e2e8f0', yaxis=dict(title='Packets'), yaxis2=dict(title='Bytes', overlaying='y', side='right'), legend=dict(orientation='h', y=1.12, x=0))
    st.plotly_chart(fig3, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
with m2:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Anomaly Distribution</div><div class="small-muted">Breakdown of security incidents by category and frequency.</div>', unsafe_allow_html=True)
    category = filtered_alerts['event'].value_counts().reset_index()
    category.columns = ['event','count']
    fig4 = px.bar(category, x='event', y='count', color='event', color_discrete_sequence=['#00f2ff','#7000ff','#00ffaa','#ffb800','#ff0055'])
    fig4.update_layout(height=350, showlegend=False, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', margin=dict(l=10,r=10,t=10,b=10), font_color='#e2e8f0', xaxis_title=None, yaxis_title=None)
    st.plotly_chart(fig4, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
with m3:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Team workload</div><div class="small-muted">Current case ownership and response speed for the analyst team.</div>', unsafe_allow_html=True)
    st.dataframe(queue, use_container_width=True, hide_index=True)
    st.markdown('</div>', unsafe_allow_html=True)

d1, d2 = st.columns([1.2, 1], gap="large")
with d1:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Protection checklist</div><div class="small-muted">A business-friendly overview of controls across servers, users, and applications.</div>', unsafe_allow_html=True)
    st.dataframe(controls, use_container_width=True, hide_index=True)
    st.markdown('</div>', unsafe_allow_html=True)
with d2:
    st.markdown('<div class="panel">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Recent updates</div><div class="small-muted">Important changes and actions completed by the security team.</div>', unsafe_allow_html=True)
    st.dataframe(activity, use_container_width=True, hide_index=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="panel">', unsafe_allow_html=True)
st.markdown('<div class="section-title">Current issue list</div><div class="small-muted">Review live issues with priority, ownership, and current status.</div>', unsafe_allow_html=True)
issue_table = filtered_alerts[["time","event","severity","asset","status","score","owner"]]
st.dataframe(issue_table, use_container_width=True, hide_index=True)
st.markdown('</div>', unsafe_allow_html=True)

summary_rows = [
    ("Open important issues", str(len(priority_open))),
    ("Suspicious network events", str(int(filtered_packets['suspicious'].sum()))),
    ("Average response score", f"{avg_score}/100"),
    ("Protected systems", f"{protected_pct}%"),
]
table_rows = [["Time", "Event", "Severity", "Asset", "Status", "Score", "Owner"]] + issue_table.astype(str).head(20).values.tolist()
pdf = home_report(summary_rows, table_rows)
st.download_button("Download home page summary report", data=pdf, file_name="home_page_summary_report.pdf", mime="application/pdf")
