import streamlit as st

st.set_page_config(
    page_title="Community Maintenance",
    page_icon="🏢",
    layout="wide"
)

st.title("🏢 Community Maintenance Portal")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Flats", "240")

with col2:
    st.metric("Pending Dues", "₹1,25,000")

with col3:
    st.metric("Open Complaints", "18")

with col4:
    st.metric("Collection", "₹8,50,000")

st.divider()

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Maintenance Collection")
    chart_data = {
        "Jan": 7.5,
        "Feb": 8.0,
        "Mar": 8.4,
        "Apr": 8.6
    }
    st.bar_chart(chart_data)

with col2:
    st.subheader("Recent Activity")
    st.info("Flat A103 paid maintenance")
    st.info("Water leakage complaint raised")
    st.info("Visitor approved")