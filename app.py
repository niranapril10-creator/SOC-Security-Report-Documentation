import streamlit as st
import pandas as pd
import plotly.express as px
import os

# Page Configuration
st.set_page_config(
    page_title="SOC Security Investigation Dashboard",
    page_icon="🛡️",
    layout="wide"
)

# Dashboard Title
st.title("🛡️ SOC Security Investigation Dashboard")
st.caption("Security Monitoring | Alert Analysis | IOC Investigation")

st.info("Training environment: All security records are simulated.")

# Load datasets
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_data(filename):
    path = os.path.join(BASE_DIR, "datasets", filename)
    return pd.read_csv(path)

events = load_data("security_events.csv")
alerts = load_data("alerts.csv")
iocs = load_data("ioc_data.csv")

# Sidebar
st.sidebar.title("SOC Navigation")

menu = st.sidebar.radio(
    "Select Module",
    [
        "Overview",
        "Security Events",
        "Alert Analysis",
        "IOC Investigation",
        "Incident Timeline",
        "Risk Assessment",
        "Incident Response"
    ]
)

# Overview
if menu == "Overview":

    st.header("Security Operations Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Events", len(events))
    col2.metric("Total Alerts", len(alerts))
    col3.metric("Critical Alerts", len(alerts[alerts["Severity"] == "Critical"]))
    col4.metric("Total IOCs", len(iocs))

    st.subheader("Security Event Severity")

    severity_counts = events["Severity"].value_counts().reset_index()
    severity_counts.columns = ["Severity", "Count"]

    fig = px.pie(
        severity_counts,
        names="Severity",
        values="Count",
        title="Security Event Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Recent Security Events")
    st.dataframe(events.tail(10), use_container_width=True)

# Security Events
elif menu == "Security Events":

    st.header("Security Event Monitoring")

    severity = st.selectbox(
        "Filter by Severity",
        ["All", "Critical", "High", "Medium", "Low"]
    )

    filtered = events.copy()

    if severity != "All":
        filtered = filtered[filtered["Severity"] == severity]

    st.dataframe(filtered, use_container_width=True)

    st.metric("Matching Events", len(filtered))

# Alert Analysis
elif menu == "Alert Analysis":

    st.header("SOC Alert Analysis")

    fig = px.bar(
        alerts,
        x="Alert_Name",
        color="Severity",
        title="Security Alerts by Category"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Alert Records")
    st.dataframe(alerts, use_container_width=True)

    st.subheader("Alert Status Distribution")

    status_counts = alerts["Status"].value_counts().reset_index()
    status_counts.columns = ["Status", "Count"]

    fig2 = px.pie(
        status_counts,
        names="Status",
        values="Count"
    )

    st.plotly_chart(fig2, use_container_width=True)

# IOC Investigation
elif menu == "IOC Investigation":

    st.header("Indicators of Compromise Investigation")

    st.dataframe(iocs, use_container_width=True)

    st.subheader("IOC Severity Distribution")

    fig = px.bar(
        iocs,
        x="IOC_Type",
        color="Severity",
        title="IOC Classification"
    )

    st.plotly_chart(fig, use_container_width=True)

# Incident Timeline
elif menu == "Incident Timeline":

    st.header("Security Incident Timeline")

    timeline = events.copy()

    timeline["Timestamp"] = pd.to_datetime(timeline["Timestamp"])

    timeline = timeline.sort_values("Timestamp")

    st.dataframe(
        timeline[
            ["Timestamp", "Event_ID", "Event_Type",
             "Source_IP", "Severity", "Description"]
        ],
        use_container_width=True
    )

    fig = px.scatter(
        timeline,
        x="Timestamp",
        y="Severity",
        color="Event_Type",
        hover_data=["Source_IP", "Description"],
        title="Security Event Timeline"
    )

    st.plotly_chart(fig, use_container_width=True)

# Risk Assessment
elif menu == "Risk Assessment":

    st.header("Security Risk Assessment")

    risk_counts = alerts["Severity"].value_counts().reset_index()
    risk_counts.columns = ["Severity", "Alert_Count"]

    st.dataframe(risk_counts, use_container_width=True)

    fig = px.bar(
        risk_counts,
        x="Severity",
        y="Alert_Count",
        color="Severity",
        title="Risk Severity Analysis"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Recommended Security Actions")

    st.markdown("""
    - Critical: Investigate immediately and isolate affected systems
      when compromise is confirmed.
    - High: Investigate suspicious authentication and network activity.
    - Medium: Review repeated failures and unusual traffic.
    - Low: Continue monitoring routine activity.
    """)


    # Incident Response
elif menu == "Incident Response":

    st.header("Incident Response & Remediation")

    st.subheader("Incident Response Lifecycle")

    response_steps = [
        "1. Identification",
        "2. Containment",
        "3. Eradication",
        "4. Recovery",
        "5. Prevention"
    ]

    for step in response_steps:
        st.success(step)

    st.subheader("Recommended Security Actions")

    response_data = pd.DataFrame({
        "Security Incident": [
            "Brute Force Attempt",
            "Malware Detection",
            "Suspicious Network Activity",
            "Suspicious File Execution",
            "Repeated Login Failure"
        ],
        "Severity": [
            "Critical",
            "Critical",
            "High",
            "High",
            "Medium"
        ],
        "Recommended Action": [
            "Enable MFA and review account activity",
            "Investigate endpoint and quarantine confirmed threats",
            "Review firewall and network logs",
            "Investigate suspicious files and processes",
            "Review authentication records"
        ]
    })

    st.dataframe(
        response_data,
        use_container_width=True
    )

    st.subheader("Security Improvement Recommendations")

    st.markdown("""
    - Enable Multi-Factor Authentication.
    - Implement strong password policies.
    - Monitor suspicious login attempts.
    - Maintain updated endpoint protection.
    - Configure firewall security rules.
    - Perform regular security audits.
    - Maintain secure system backups.
    """)