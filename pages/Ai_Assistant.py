
import streamlit as st
import pandas as pd

from ai_model import predict_service


# ---------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------

st.set_page_config(
    page_title="AI Assistant | NADRA SmartAssist",
    page_icon="🤖",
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
# SESSION MEMORY
# ---------------------------------------

if "assistant_messages" not in st.session_state:
    st.session_state.assistant_messages = []

if "assistant_city" not in st.session_state:
    st.session_state.assistant_city = None


# ---------------------------------------
# CITY IDENTIFICATION
# ---------------------------------------

def find_city(question):

    question = question.lower()

    for city in data["City"].unique():

        if city.lower() in question:
            return city

    return None


# ---------------------------------------
# GENERATE RESPONSE
# ---------------------------------------

def generate_response(question):

    service, similarity = predict_service(question)

    detected_city = find_city(question)

    # Remember city from current question

    if detected_city:
        st.session_state.assistant_city = detected_city

    city = st.session_state.assistant_city

    # Check service

    if service is None:

        return (
            "I couldn't identify the requested service. "
            "Please ask about CNIC Renewal, B-Form or FRC."
        )

    # Check city

    if city is None:

        return (
            f"I identified your service as **{service}**. "
            "Which city would you like information about? "
            "Supported cities are Karachi, Hyderabad and Jamshoro."
        )

    # Find matching record

    results = data[
        (data["Service_Name"] == service) &
        (data["City"].str.lower() == city.lower())
    ]

    if results.empty:

        return (
            f"I couldn't find a sample record for "
            f"**{service}** in **{city}**."
        )

    record = results.iloc[0]

    response = f"""
### {record['Centre_Name']}

| Information | Details |
|---|---|
| City | {record['City']} |
| Service | {record['Service_Name']} |
| Status | **{record['Service_Status']}** |
| Active Counters | {record['Active_Counters']} |
| Available Staff | {record['Available_Staff']} |
| Queue Count | {record['Queue_Count']} |
| Estimated Wait | {record['Estimated_Wait']} |

**Last Updated:** {record['Last_Updated']}

**Service recognition similarity:** {similarity:.3f}

*Note: These are fictional demonstration records, not live NADRA information.*
"""

    return response


# ---------------------------------------
# PAGE DESIGN
# ---------------------------------------

st.title("🤖 AI Assistant")

st.caption(
    "Your conversational assistant for exploring sample NADRA service information."
)

st.info(
    "You can ask questions naturally. "
    "For example: 'Can I renew my CNIC in Karachi?'"
)

st.divider()


# ---------------------------------------
# DISPLAY CHAT HISTORY
# ---------------------------------------

for message in st.session_state.assistant_messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# ---------------------------------------
# CHAT INPUT
# ---------------------------------------

question = st.chat_input(
    "Ask SmartAssist a question..."
)

if question:

    st.session_state.assistant_messages.append({
        "role": "user",
        "content": question
    })

    answer = generate_response(question)

    st.session_state.assistant_messages.append({
        "role": "assistant",
        "content": answer
    })

    st.rerun()


# ---------------------------------------
# SIDEBAR OPTIONS
# ---------------------------------------

with st.sidebar:

    st.markdown("### Assistant Settings")

    if st.session_state.assistant_city:

        st.success(
            f"Remembered city: {st.session_state.assistant_city}"
        )

    else:

        st.caption("No city selected yet.")

    if st.button("Clear Conversation", use_container_width=True):

        st.session_state.assistant_messages = []

        st.session_state.assistant_city = None

        st.rerun()


# ---------------------------------------
# FOOTER
# ---------------------------------------

st.divider()

st.caption(
    "NADRA SmartAssist | AI Assistant | Educational Prototype"
)
