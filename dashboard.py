import streamlit as st
import pandas as pd

data = {
    "Time": ["10:00", "10:05", "10:10", "10:15", "10:20"],
    "Source_IP": ["192.168.1.10", "10.0.0.5", "172.16.1.4", "10.0.0.5", "192.168.1.20"],
    "Event_Type": ["Failed Login", "Malware Alert", "Port Scan", "Failed Login", "Firewall Block"],
    "Severity": ["High", "Critical", "Medium", "High", "Low"],
    "Status": ["Open", "Open", "Investigating", "Open", "Closed"]
}
df = pd.DataFrame(data)

st.title("SIEM Security Monitoring Dashboard")

st.subheader("Security Events")
st.dataframe(df)

st.subheader("Severity Count")
severity_count = df["Severity"].value_counts()
st.bar_chart(severity_count)

st.subheader("Event Type Count")
event_count = df["Event_Type"].value_counts()
st.bar_chart(event_count)

critical_alerts = df[df["Severity"] == "Critical"]

st.subheader("Critical Alerts")
st.dataframe(critical_alerts)