from __future__ import annotations
import pandas as pd
import streamlit as st
from core.security_utils import inspect_website
from core.report_utils import website_report

st.set_page_config(page_title="Website Safety Check", page_icon="🌐", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;700;800&family=Inter:wght@400;500;600&display=swap');
:root {
    --bg: #05080f;
    --panel: rgba(13, 20, 35, 0.7);
    --panel-border: rgba(255, 255, 255, 0.08);
    --primary: #00f2ff;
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
.small-host div[data-testid="metric-container"] label, .small-host div[data-testid="metric-container"] [data-testid="stMetricValue"] {font-size: .95rem !important;}
</style>
""", unsafe_allow_html=True)

st.title("Website Safety Check")
st.caption("Review a website for basic security protection such as HTTPS use, response headers, cookie safety, and unsafe form behavior.")

if "last_website_result" not in st.session_state:
    st.session_state.last_website_result = None

st.markdown('<div class="card">', unsafe_allow_html=True)
with st.form("scanner_form"):
    url = st.text_input("Website address", placeholder="example.com")
    submitted = st.form_submit_button("Check Website")
st.markdown('</div>', unsafe_allow_html=True)

if submitted and url:
    try:
        result = inspect_website(url)
        st.session_state.last_website_result = result
    except Exception as e:
        st.error(f"Could not complete the check: {e}")

result = st.session_state.last_website_result
if result:
    c1, c2, c3, c4 = st.columns([1,1,1,1.5])
    c1.metric("Safety score", result["Safety Score"])
    c2.metric("Status code", result["Status Code"])
    c3.metric("Findings", len(result["Findings"]))
    with c4:
        st.markdown('<div class="small-host">', unsafe_allow_html=True)
        st.metric("Website", result["Website"])
        st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Check results")
    st.write({"Checked URL": result["Checked URL"], "Server": result["Server"]})
    findings_df = pd.DataFrame(result["Findings"]) if result["Findings"] else pd.DataFrame([{"Severity":"Info", "Finding":"No obvious issue was detected by this lightweight check."}])
    st.dataframe(findings_df, use_container_width=True, hide_index=True)
    st.markdown('</div>', unsafe_allow_html=True)

    summary_rows = [
        ("Website", str(result["Website"])),
        ("Checked URL", str(result["Checked URL"])),
        ("Safety score", str(result["Safety Score"])),
        ("Status code", str(result["Status Code"])),
    ]
    table_rows = [["Severity", "Finding"]] + findings_df.astype(str).values.tolist()
    pdf = website_report(summary_rows, table_rows)
    st.download_button("Download website check report", data=pdf, file_name="website_safety_check_report.pdf", mime="application/pdf")
else:
    st.info("Scan a website first to generate and download a report.")
