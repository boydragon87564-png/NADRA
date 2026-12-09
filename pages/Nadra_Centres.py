
import streamlit as st
import pandas as pd


st.set_page_config(
    page_title="NADRA Centres | SmartAssist",
    page_icon="🏢",
    layout="wide"
)


# Load sample data

@st.cache_data
def load_data():
    return pd.read_csv("data/centres.csv")


data = load_data()


# Page heading

st.title("🏢 NADRA Centres")

st.write(
    "Explore supported registration centres "
    "and their sample service information."
)

st.divider()


# Centre selection

centre_info = data[
    ["Centre_ID", "Centre_Name", "City"]
].drop_duplicates()

selected_centre = st.selectbox(
    "Select Registration Centre",
    centre_info["Centre_Name"].tolist()
)


# Get centre information

record = centre_info[
    centre_info["Centre_Name"] == selected_centre
].iloc[0]

centre_id = record["Centre_ID"]
centre_city = record["City"]

centre_services = data[
    data["Centre_ID"] == centre_id
]


# Centre information

st.subheader(selected_centre)

col1, col2 = st.columns(2)

with col1:

    st.markdown("### Centre Information")

    st.write("**Centre ID:**", centre_id)

    st.write("**City:**", centre_city)

    st.write("**Data Type:** Fictional Demo Records")


with col2:

    st.markdown("### Centre Statistics")

    st.metric(
        "Listed Services",
        len(centre_services)
    )

    available = len(
        centre_services[
            centre_services["Service_Status"] == "Available"
        ]
    )

    st.metric(
        "Available Services",
        available
    )


# Services table

st.divider()

st.subheader("Services at This Centre")

st.dataframe(
    centre_services[
        [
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


st.info(
    "All centre information is fictional sample data "
    "created for this educational prototype. "
    "It does not represent actual NADRA operations."
)
