# Professional Security Operations Dashboard

A professional advanced SOC-style dashboard built with Python and Streamlit.

## What is included
- Clean modern dashboard layout with better spacing and rounded panels
- Fixed page top spacing so titles and content are not cut
- Business-friendly titles instead of heavy technical wording
- Main overview page with health status, issue progress, network review, team workload, and current issue list
- Website safety checker with real header and HTTPS inspection
- Secure file center with real encryption and fixed decryption flow
- Detailed reporting page with charts and tables

## Project structure
- `app.py` - Main dashboard overview
- `pages/1_Website_Security_Checker.py` - Website safety check
- `pages/2_Secure_File_Encryption.py` - File encryption and decryption
- `pages/3_Threat_Analytics.py` - Detailed reports
- `core/demo_data.py` - Demo monitoring and reporting data
- `core/security_utils.py` - Real website checking and cryptography helpers
- `.streamlit/config.toml` - Streamlit theme setup
- `requirements.txt` - Required libraries

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Important note
Packet monitoring and incident analytics use demo data for dashboard presentation. Website checks and file encryption/decryption are real working features.
