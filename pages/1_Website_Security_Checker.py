from __future__ import annotations
import pandas as pd
import streamlit as st
from core.security_utils import inspect_website
from core.report_utils import website_report

st.set_page_config(page_title="Website Safety Check", page_icon="🌐", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@600;700;800&family=Inter:wght@400;500;600&display=swap');
html, body, [data-testid="stAppViewContainer"] {background: linear-gradient(180deg, #0b1220 0%, #0f1726 100%) !important; color:#edf3ff;}
.block-container {padding-top: 3rem !important; max-width: 1480px; padding-bottom:2rem;}
.card {background: linear-gradient(180deg, rgba(19,28,46,.96), rgba(16,24,39,.96)); border:1px solid rgba(255,255,255,.07); border-radius: 22px; padding: 1.2rem 1.25rem; margin-bottom:1rem; box-shadow:0 18px 50px rgba(0,0,0,.24);}
h1,h2,h3 {font-family:'Plus Jakarta Sans', sans-serif !important;}
.small-host div[data-testid="metric-container"] label, .small-host div[data-testid="metric-container"] [data-testid="stMetricValue"] {font-size: .95rem !important;}
.small-host div[data-testid="stMetricValue"] {white-space: normal !important; overflow-wrap: anywhere !important;}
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
