
import streamlit as st
import pandas as pd


st.set_page_config(
    page_title="Find a Service | NADRA SmartAssist",
    page_icon="🔎",
    layout="wide"
)


# Load sample data

@st.cache_data
def load_data():
    return pd.read_csv("data/centres.csv")


data = load_data()


# Page heading

st.title("🔎 Find a Service")

st.write(
    "Select a service and city to explore sample centre availability."
)

st.divider()


# Search controls

col1, col2 = st.columns(2)

with col1:

    selected_service = st.selectbox(
        "Select Service",
        ["CNIC Renewal", "B-Form", "FRC"]
    )

with col2:

    selected_city = st.selectbox(
        "Select City",
        ["Karachi", "Hyderabad", "Jamshoro"]
    )


# Search action

if st.button("Search Availability", type="primary"):

    results = data[
        (data["Service_Name"] == selected_service) &
        (data["City"] == selected_city)
    ]

    st.subheader("Search Results")

    if results.empty:

        st.warning(
            "No sample record found for this service and city."
        )

    else:

        for _, record in results.iterrows():

            st.markdown(f"### {record['Centre_Name']}")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Service Status",
                record["Service_Status"]
            )

            col2.metric(
                "Available Staff",
                int(record["Available_Staff"])
            )

            col3.metric(
                "Waiting Time",
                record["Estimated_Wait"]
            )

            st.write(
                f"**Active Counters:** {record['Active_Counters']}"
            )

            st.write(
                f"**Queue Count:** {record['Queue_Count']}"
            )

            st.caption(
                f"Last Updated: {record['Last_Updated']}"
            )

            st.divider()

        st.info(
            "These are fictional demonstration records, "
            "not live NADRA information."
        )
