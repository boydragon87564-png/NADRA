
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer,
    Table, TableStyle, PageBreak
)

file_name = "NADRA_SmartAssist_Technical_Report.pdf"

doc = SimpleDocTemplate(
    file_name,
    pagesize=A4,
    rightMargin=55,
    leftMargin=55,
    topMargin=55,
    bottomMargin=55
)

styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name="ProjectTitle",
    parent=styles["Title"],
    fontSize=23,
    leading=30,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#1479E8"),
    spaceAfter=18
))

styles.add(ParagraphStyle(
    name="SectionHeading",
    parent=styles["Heading2"],
    textColor=colors.HexColor("#1479E8"),
    spaceBefore=14,
    spaceAfter=8
))

styles.add(ParagraphStyle(
    name="BodyCustom",
    parent=styles["BodyText"],
    fontSize=10,
    leading=16,
    spaceAfter=8
))

story = []

def heading(text):
    story.append(Paragraph(text, styles["SectionHeading"]))

def paragraph(text):
    story.append(Paragraph(text, styles["BodyCustom"]))

# TITLE PAGE
story.append(Spacer(1, 1.1 * inch))
story.append(Paragraph(
    "NADRA SmartAssist",
    styles["ProjectTitle"]
))
story.append(Paragraph(
    "AI-Powered Service Information and Availability Prototype",
    styles["Heading2"]
))
story.append(Spacer(1, 0.4 * inch))

paragraph(
    "<b>Project Category:</b> AI for Everyone Capstone Project"
)
paragraph("<b>Team Leader:</b> Dua Arshad")
paragraph("<b>Research Lead:</b> Zamzam")
paragraph("<b>AI Development Lead:</b> Rozina")
paragraph("<b>Testing and Documentation Lead:</b> Moatter")
paragraph("<b>Submission Date:</b> 9 December 2026")

story.append(Spacer(1, 0.5 * inch))
paragraph(
    "<b>Important Notice:</b> This is an independent educational "
    "prototype. It is not an official NADRA product and is not "
    "connected to NADRA systems or live centre databases."
)

story.append(PageBreak())

# 1. PROBLEM STATEMENT
heading("1. Problem Statement")
paragraph(
    "Citizens may need to identify which services are available "
    "at a service centre before visiting it. Finding relevant "
    "service information can involve searching through different "
    "sources or making enquiries. This project explores how an "
    "AI-assisted information system could make sample service "
    "information easier to access."
)

# 2. PROJECT OBJECTIVES
heading("2. Project Objectives")
paragraph(
    "The main objectives of NADRA SmartAssist are:"
)
paragraph(
    "• Develop a simple digital interface for exploring service information.<br/>"
    "• Use a machine-learning model to recognize selected service requests.<br/>"
    "• Display sample centre and service availability records.<br/>"
    "• Test the prototype and identify areas for improvement."
)

# 3. PROPOSED SOLUTION
heading("3. Proposed AI Solution")
paragraph(
    "NADRA SmartAssist is a Python-based educational prototype "
    "with a Streamlit interface. It allows users to explore "
    "fictional service records for CNIC Renewal, B-Form and FRC "
    "across Karachi, Hyderabad and Jamshoro."
)
paragraph(
    "The assistant uses TF-IDF text vectorization and cosine "
    "similarity to compare a user's question with prepared "
    "training examples. It identifies the closest matching "
    "service and retrieves the corresponding information "
    "from a structured CSV dataset."
)

# 4. SYSTEM WORKFLOW
heading("4. System Workflow")
workflow = [
    ["Stage", "Description"],
    ["Input", "User enters a service-related question."],
    ["AI Processing", "TF-IDF converts text into numerical features."],
    ["Matching", "Cosine similarity identifies the closest service request."],
    ["Data Retrieval", "The application searches the sample CSV dataset."],
    ["Output", "Streamlit displays the matching service information."],
    ["Human Check", "Users must verify information through official channels."]
]

table = Table(workflow, colWidths=[1.35 * inch, 4.5 * inch])
table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1479E8")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.lightgrey),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("PADDING", (0, 0), (-1, -1), 8),
]))
story.append(table)

# 5. TECHNOLOGIES
heading("5. Tools and Technologies")
paragraph(
    "<b>Python:</b> Main programming language.<br/>"
    "<b>Streamlit:</b> Web application interface.<br/>"
    "<b>Scikit-learn:</b> TF-IDF vectorization and cosine similarity.<br/>"
    "<b>Pandas:</b> Dataset loading and processing.<br/>"
    "<b>ReportLab:</b> PDF report generation.<br/>"
    "<b>Visual Studio Code:</b> Development environment."
)

# 6. DEVELOPMENT
heading("6. Prototype Development")
paragraph(
    "The application was developed as a multipage Streamlit "
    "project. Its main sections include a Dashboard, Find a "
    "Service, NADRA Centres, AI Assistant and About Project page."
)
paragraph(
    "A fictional CSV dataset stores centre names, cities, "
    "services, sample availability status, counters, staff, "
    "queue counts and estimated waiting times. The chatbot "
    "also supports follow-up messages by remembering the "
    "pending service and selected city during a conversation."
)

# 7. TESTING
heading("7. Testing and Evaluation")
paragraph(
    "The AI model was evaluated using seven test questions. "
    "After adding more training examples, the recorded result "
    "increased from 5 correct predictions out of 7 to 6 correct "
    "predictions out of 7."
)

test_data = [
    ["Metric", "Result"],
    ["Total test cases", "7"],
    ["Correct predictions", "6"],
    ["Incorrect predictions", "1"],
    ["Preliminary accuracy", "85.71%"]
]

test_table = Table(test_data, colWidths=[3 * inch, 2.5 * inch])
test_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1479E8")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.lightgrey),
    ("PADDING", (0, 0), (-1, -1), 8),
]))
story.append(test_table)

paragraph(
    "The accuracy is preliminary because the evaluation uses "
    "a small test set. More varied test questions are needed "
    "before drawing conclusions about real-world performance."
)

# 8. LIMITATIONS
heading("8. Limitations")
paragraph(
    "• The dataset contains fictional demonstration records.<br/>"
    "• The application is not connected to NADRA's live systems.<br/>"
    "• It does not verify actual staff attendance or live queues.<br/>"
    "• It does not issue official tokens or appointments.<br/>"
    "• The machine-learning model may misunderstand unfamiliar questions."
)

# 9. ETHICS AND PRIVACY
heading("9. Responsible AI, Ethics and Privacy")
paragraph(
    "The prototype uses fictional sample data and does not "
    "require real CNIC numbers, personal phone numbers or "
    "private staff information. Users should verify important "
    "information through official sources. Human oversight "
    "remains necessary, and the system must not be presented "
    "as an official government service."
)

# 10. IMPACT AND FUTURE IMPROVEMENTS
heading("10. Expected Impact and Future Improvements")
paragraph(
    "The prototype demonstrates how machine learning and "
    "structured data can make service information easier to "
    "explore. Future versions could use a larger verified "
    "dataset, improved language recognition, multilingual "
    "support, accessibility improvements and authorized "
    "integration with official information systems, if permitted."
)

# 11. CONCLUSION
heading("11. Conclusion")
paragraph(
    "NADRA SmartAssist demonstrates a basic AI-assisted "
    "approach to recognizing service-related questions and "
    "retrieving structured information. The prototype provides "
    "a foundation for further testing and improvement while "
    "highlighting the importance of data accuracy, privacy, "
    "transparency and human verification."
)

doc.build(story)

print("Technical report generated successfully!")
print("File:", file_name)
