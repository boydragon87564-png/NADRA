import streamlit as st
import pandas as pd


# PAGE CONFIGURATION
# ---------------------------------------

st.set_page_config(
    page_title="Dashboard | NADRA SmartAssist",
    page_icon="🏛️",
    layout="wide"
)


# ---------------------------------------
# LOAD DATA
# ---------------------------------------

@st.cache_data
def load_data():
    return pd.read_csv("data/centres.csv")


data = load_data()


# ---------------------------------------
# PROFESSIONAL DESIGN
# ---------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #F5F8FC;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
}

.brand {
    font-size: 25px;
    font-weight: 800;
    color: #123B70;
}

.brand span {
    color: #1479E8;
}

.hero {
    background: linear-gradient(115deg, #103D73, #1479E8);
    padding: 35px;
    border-radius: 17px;
    color: white;
    margin: 20px 0;
}

.hero h1 {
    color: white;
    font-size: 32px;
}

.hero p {
    color: #E6F1FF;
}

.section-title {
    color: #173B68;
    font-size: 22px;
    font-weight: 750;
    margin-top: 20px;
    margin-bottom: 15px;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------------
# HEADER
# ---------------------------------------

st.markdown(
    '<div class="brand">NADRA <span>SmartAssist</span></div>',
    unsafe_allow_html=True
)

st.caption("SMART DIGITAL SERVICE INFORMATION SYSTEM")


# ---------------------------------------
# WELCOME SECTION
# ---------------------------------------

st.markdown("""
<div class="hero">
    <h1>Service Information Dashboard</h1>
    <p>
        Explore sample service availability information
        across supported registration centres.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------------------------------
# DASHBOARD FILTER
# ---------------------------------------

st.markdown(
    '<div class="section-title">Overview</div>',
    unsafe_allow_html=True
)

selected_city = st.selectbox(
    "Select a City",
    ["All Cities", "Karachi", "Hyderabad", "Jamshoro"]
)


if selected_city == "All Cities":

    dashboard_data = data.copy()

else:

    dashboard_data = data[
        data["City"] == selected_city
    ].copy()


# ---------------------------------------
# CALCULATE STATISTICS
# ---------------------------------------

total_services = len(dashboard_data)

available_services = len(
    dashboard_data[
        dashboard_data["Service_Status"] == "Available"
    ]
)

unavailable_services = len(
    dashboard_data[
        dashboard_data["Service_Status"] == "Unavailable"
    ]
)

total_staff = dashboard_data["Available_Staff"].sum()

total_counters = dashboard_data["Active_Counters"].sum()


# ---------------------------------------
# DISPLAY METRICS
# ---------------------------------------

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Records", total_services)

col2.metric("Available Services", available_services)

col3.metric("Unavailable Services", unavailable_services)

col4.metric("Available Staff", int(total_staff))


st.metric("Total Active Counters", int(total_counters))


# ---------------------------------------
# SERVICE RECORDS
# ---------------------------------------

st.markdown(
    '<div class="section-title">Centre Service Records</div>',
    unsafe_allow_html=True
)

st.dataframe(
    dashboard_data[
        [
            "Centre_Name",
            "City",
            "Service_Name",
            "Service_Status",
            "Active_Counters",
            "Available_Staff",
            "Queue_Count",
            "Estimated_Wait"
        ]
    ],
    use_container_width=True,
    hide_index=True
)


# ---------------------------------------
# DISCLAIMER
# ---------------------------------------

st.info(
    "Educational prototype using fictional sample data. "
    "This is not an official NADRA service or live availability system."
)
