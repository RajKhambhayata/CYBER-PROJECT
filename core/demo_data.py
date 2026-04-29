from __future__ import annotations
import random
from datetime import datetime, timedelta
import pandas as pd
import numpy as np

SEED = 42
random.seed(SEED)
np.random.seed(SEED)

ATTACK_TYPES = ["Login Abuse", "Port Scan", "Malware Beacon", "Suspicious DNS", "Privilege Misuse", "Data Exfiltration"]
SEVERITIES = ["Low", "Medium", "High", "Critical"]
PROTOCOLS = ["TCP", "UDP", "ICMP", "HTTP", "HTTPS", "DNS"]
ASSETS = ["Email Service", "Finance System", "Employee Portal", "Remote Access Gateway", "Customer API", "Engineering Node"]
ANALYSTS = ["Aarav", "Mira", "Rohan", "Siya", "Kabir"]


def packet_stream(rows: int = 240) -> pd.DataFrame:
    base = datetime.now() - timedelta(minutes=rows)
    data = []
    for i in range(rows):
        ts = base + timedelta(minutes=i)
        proto = random.choice(PROTOCOLS)
        size = max(64, int(np.random.normal(780, 220)))
        anomaly = 1 if random.random() < 0.14 else 0
        data.append({
            "timestamp": ts,
            "source_ip": f"192.168.{random.randint(1,20)}.{random.randint(2,254)}",
            "destination_ip": f"10.0.{random.randint(1,9)}.{random.randint(2,254)}",
            "source_port": random.randint(1000, 65000),
            "destination_port": random.choice([22, 53, 80, 123, 443, 8080, 3306, 3389]),
            "protocol": proto,
            "packet_size": size,
            "suspicious": anomaly,
        })
    return pd.DataFrame(data)


def alerts_feed(rows: int = 40) -> pd.DataFrame:
    now = datetime.now()
    out = []
    for i in range(rows):
        sev = random.choices(SEVERITIES, weights=[0.28, 0.34, 0.24, 0.14])[0]
        out.append({
            "time": now - timedelta(minutes=i * random.randint(2, 7)),
            "event": random.choice(ATTACK_TYPES),
            "severity": sev,
            "asset": random.choice(ASSETS),
            "status": random.choice(["New", "In Review", "Contained", "Closed"]),
            "score": random.randint(20, 98),
            "owner": random.choice(ANALYSTS),
        })
    return pd.DataFrame(out).sort_values("time", ascending=False).reset_index(drop=True)


def posture_metrics() -> pd.DataFrame:
    return pd.DataFrame([
        {"title": "Device Security", "value": 88},
        {"title": "Service Safety", "value": 81},
        {"title": "Software Health", "value": 84},
        {"title": "Response Readiness", "value": 78},
    ])


def control_status() -> pd.DataFrame:
    rows = [
        ("Application allow list", "Healthy", "Healthy", "Watch"),
        ("Patch updates", "Healthy", "Healthy", "Needs work"),
        ("Daily backup", "Healthy", "Healthy", "Healthy"),
        ("Multi-factor sign-in", "Needs work", "Healthy", "Healthy"),
        ("Admin access review", "Needs work", "Needs work", "Healthy"),
        ("Device hardening", "Healthy", "Healthy", "Needs work"),
    ]
    return pd.DataFrame(rows, columns=["Control", "Servers", "Users", "Apps"])


def risk_trend() -> pd.DataFrame:
    labels = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    open_cases = [14, 18, 16, 21, 17, 11, 9]
    resolved = [8, 10, 12, 11, 15, 13, 10]
    return pd.DataFrame({"day": labels, "Open Cases": open_cases, "Resolved Cases": resolved})


def analyst_queue() -> pd.DataFrame:
    return pd.DataFrame([
        {"Analyst": "Mira", "Assigned Cases": 7, "Avg Response": "11 min", "Priority Work": "Finance System"},
        {"Analyst": "Rohan", "Assigned Cases": 5, "Avg Response": "14 min", "Priority Work": "Remote Access Gateway"},
        {"Analyst": "Siya", "Assigned Cases": 4, "Avg Response": "9 min", "Priority Work": "Employee Portal"},
        {"Analyst": "Kabir", "Assigned Cases": 6, "Avg Response": "13 min", "Priority Work": "Customer API"},
    ])


def recent_activity() -> pd.DataFrame:
    return pd.DataFrame([
        {"Time": "21:05", "Update": "High-risk login abuse blocked", "Area": "Remote Access Gateway"},
        {"Time": "20:58", "Update": "Web check completed for company site", "Area": "Website Review"},
        {"Time": "20:51", "Update": "Encrypted evidence package generated", "Area": "Secure File Center"},
        {"Time": "20:44", "Update": "Malware beacon traffic reduced after rule update", "Area": "Network Monitoring"},
    ])
