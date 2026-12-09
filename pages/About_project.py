
import streamlit as st


# ---------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------

st.set_page_config(
    page_title="About Project | NADRA SmartAssist",
    page_icon="ℹ️",
    layout="wide"
)


# ---------------------------------------
# CUSTOM DESIGN
# ---------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #F5F8FC;
}

.block-container {
    max-width: 1150px;
    padding-top: 2rem;
}

.about-hero {
    background: linear-gradient(115deg, #103D73, #1479E8);
    padding: 35px;
    border-radius: 17px;
    color: white;
    margin: 20px 0;
}

.about-hero h1 {
    color: white;
    font-size: 32px;
}

.about-hero p {
    color: #E6F1FF;
    font-size: 15px;
}

.section-title {
    color: #173B68;
    font-size: 22px;
    font-weight: 750;
    margin-top: 25px;
    margin-bottom: 12px;
}

.about-card {
    background: white;
    border: 1px solid #E3EAF3;
    border-radius: 14px;
    padding: 20px;
    min-height: 125px;
}

.about-card h3 {
    color: #173B68;
    font-size: 17px;
}

.about-card p {
    color: #718096;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------------
# HEADER
# ---------------------------------------

st.title("ℹ️ About NADRA SmartAssist")

st.caption("Project Overview | NAVTTC AI for Everyone")


# ---------------------------------------
# HERO SECTION
# ---------------------------------------

st.markdown("""
<div class="about-hero">
    <h1>Technology for Smarter Service Information</h1>
    <p>
        NADRA SmartAssist is an educational prototype
        designed to help users explore sample registration
        service availability information through a
        machine-learning-based assistant.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------------------------------
# PROBLEM STATEMENT
# ---------------------------------------

st.markdown(
    '<div class="section-title">The Problem</div>',
    unsafe_allow_html=True
)

st.write("""
People visiting registration centres may need information
about available services, centre details and estimated
waiting times before making a visit.

Without convenient access to such information, they may
experience uncertainty and unnecessary inconvenience.
""")


# ---------------------------------------
# PROJECT OBJECTIVES
# ---------------------------------------

st.markdown(
    '<div class="section-title">Project Objectives</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown("""
    <div class="about-card">
        <h3>01. Service Information</h3>
        <p>Help users explore sample service availability records.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:

    st.markdown("""
    <div class="about-card">
        <h3>02. Intelligent Assistance</h3>
        <p>Recognize service-related questions using machine learning.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:

    st.markdown("""
    <div class="about-card">
        <h3>03. Better Accessibility</h3>
        <p>Provide an easy interface for exploring centre information.</p>
    </div>
    """, unsafe_allow_html=True)


# ---------------------------------------
# MAIN FEATURES
# ---------------------------------------

st.markdown(
    '<div class="section-title">Key Features</div>',
    unsafe_allow_html=True
)

features = [
    "Interactive service availability dashboard",
    "City-based service search",
    "Registration centre information",
    "Machine-learning-based service recognition",
    "Conversational assistant interface",
    "Sample queue and estimated waiting information"
]

for feature in features:

    st.markdown(f"- {feature}")


# ---------------------------------------
# TECHNOLOGY STACK
# ---------------------------------------

st.markdown(
    '<div class="section-title">Technology Stack</div>',
    unsafe_allow_html=True
)

tech_col1, tech_col2 = st.columns(2)

with tech_col1:

    st.markdown("**Python**")
    st.caption("Main programming language")

    st.markdown("**Streamlit**")
    st.caption("Web application interface")

    st.markdown("**Pandas**")
    st.caption("Sample data handling")


with tech_col2:

    st.markdown("**Scikit-learn**")
    st.caption("Text vectorization and similarity-based service recognition")

    st.markdown("**TF-IDF and Cosine Similarity**")
    st.caption("Techniques used to match user questions with supported services")

    st.markdown("**CSV**")
    st.caption("Storage of fictional demonstration records")


# ---------------------------------------
# PROJECT TEAM
# ---------------------------------------

st.markdown(
    '<div class="section-title">Project Team</div>',
    unsafe_allow_html=True
)

team = [
    ("Dua Arshad", "Team Leader"),
    ("Zamzam", "Research Lead"),
    ("Rozina", "AI Development Lead"),
    ("Moatter", "Testing & Documentation Lead")
]

for name, role in team:

    st.markdown(f"**{name}** — {role}")


# ---------------------------------------
# PROJECT LIMITATIONS
# ---------------------------------------

st.markdown(
    '<div class="section-title">Important Limitations</div>',
    unsafe_allow_html=True
)

st.warning("""
This is an educational prototype.

It uses fictional sample records and is not connected
to NADRA's official systems or internal databases.

It does not provide verified live staff availability,
real-time queue information, official appointments
or token issuance.
""")


# ---------------------------------------
# FOOTER
# ---------------------------------------

st.divider()

st.markdown(
    "<div style='text-align:center;color:#718096;font-size:12px;'>"
    "<b>NADRA SmartAssist</b><br>"
    "NAVTTC AI for Everyone | Capstone Project<br>"
    "Developed as an educational prototype"
    "</div>",
    unsafe_allow_html=True
)
