
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

prs = Presentation()
prs.slide_width = Inches(13.33)
prs.slide_height = Inches(7.5)

BLUE = RGBColor(20, 121, 232)
DARK = RGBColor(35, 48, 65)
GREY = RGBColor(100, 112, 128)
WHITE = RGBColor(255, 255, 255)
LIGHT = RGBColor(245, 248, 252)

def add_background(slide):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = LIGHT

def add_text(slide, text, x, y, w, h, size=22,
             color=DARK, bold=False, align=None):
    box = slide.shapes.add_textbox(
        Inches(x), Inches(y), Inches(w), Inches(h)
    )
    frame = box.text_frame
    frame.word_wrap = True
    frame.margin_left = Inches(0.08)
    frame.margin_right = Inches(0.08)
    frame.vertical_anchor = MSO_ANCHOR.MIDDLE

    p = frame.paragraphs[0]
    p.text = text
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color

    if align is not None:
        p.alignment = align

    return box

def add_slide(title, subtitle=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_background(slide)

    add_text(slide, title, 0.7, 0.35, 12, 0.65,
             29, BLUE, True)

    if subtitle:
        add_text(slide, subtitle, 0.75, 1.05, 11.8, 0.5,
                 14, GREY)

    # Decorative blue line
    shape = slide.shapes.add_shape(
        1, Inches(0.75), Inches(1.65),
        Inches(1.2), Inches(0.06)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = BLUE
    shape.line.fill.background()

    return slide

def add_bullets(slide, items, x=1, y=2.0,
                width=11.2, size=21):
    for i, item in enumerate(items):
        add_text(
            slide, "•  " + item,
            x, y + i * 0.72, width, 0.58,
            size, DARK
        )

# SLIDE 1
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_background(slide)

add_text(
    slide, "NADRA SmartAssist",
    1, 1.65, 11.3, 0.9,
    38, BLUE, True, PP_ALIGN.CENTER
)

add_text(
    slide,
    "AI-Powered Service Information and Availability Prototype",
    1.2, 2.65, 10.9, 0.7,
    20, DARK, False, PP_ALIGN.CENTER
)

add_text(
    slide,
    "AI for Everyone | Capstone Project",
    1, 3.55, 11.3, 0.5,
    17, GREY, False, PP_ALIGN.CENTER
)

add_text(
    slide,
    "Team Leader: Dua Arshad\n"
    "Research Lead: Zamzam\n"
    "AI Development Lead: Rozina\n"
    "Testing & Documentation Lead: Moatter",
    2, 4.5, 9.3, 1.5,
    16, DARK, False, PP_ALIGN.CENTER
)

# SLIDE 2
slide = add_slide(
    "The Real-World Problem",
    "Why does service information accessibility matter?"
)

add_bullets(slide, [
    "People may need to enquire about services before visiting a centre.",
    "Finding relevant service information can take time.",
    "Users may not know which service information they need.",
    "A simple digital assistant can make sample information easier to explore."
])

# SLIDE 3
slide = add_slide(
    "Project Objectives",
    "What does NADRA SmartAssist aim to achieve?"
)

add_bullets(slide, [
    "Build a user-friendly service information application.",
    "Recognize selected service requests using machine learning.",
    "Display sample service availability and centre information.",
    "Test the prototype and improve its performance.",
    "Demonstrate responsible and transparent AI use."
])

# SLIDE 4
slide = add_slide(
    "Our Proposed AI Solution",
    "A machine-learning-based service information assistant"
)

add_bullets(slide, [
    "Users enter questions in natural language.",
    "The ML model recognizes CNIC Renewal, B-Form or FRC.",
    "The application retrieves matching records from a CSV dataset.",
    "Results are displayed through an interactive Streamlit interface.",
    "The assistant supports follow-up questions about cities."
])

# SLIDE 5
slide = add_slide(
    "System Architecture & Workflow",
    "How does the application work?"
)

workflow = [
    ("1. INPUT", "User question"),
    ("2. AI", "TF-IDF vectorization"),
    ("3. MATCH", "Cosine similarity"),
    ("4. DATA", "CSV record retrieval"),
    ("5. OUTPUT", "Information displayed")
]

for i, (heading, detail) in enumerate(workflow):
    x = 0.65 + i * 2.55

    shape = slide.shapes.add_shape(
        5, Inches(x), Inches(2.6),
        Inches(2.2), Inches(1.5)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = WHITE
    shape.line.color.rgb = BLUE

    add_text(slide, heading, x + 0.1, 2.8,
             2.0, 0.4, 17, BLUE, True,
             PP_ALIGN.CENTER)

    add_text(slide, detail, x + 0.1, 3.3,
             2.0, 0.6, 14, DARK, False,
             PP_ALIGN.CENTER)

    if i < 4:
        add_text(slide, "→", x + 2.2, 3.0,
                 0.35, 0.5, 24, BLUE, True,
                 PP_ALIGN.CENTER)

add_text(
    slide,
    "Human verification is required before relying on important information.",
    1, 5.0, 11.3, 0.6, 16, GREY, False,
    PP_ALIGN.CENTER
)

# SLIDE 6
slide = add_slide(
    "Technologies Used",
    "Tools selected for development"
)

add_bullets(slide, [
    "Python — Main programming language.",
    "Streamlit — Interactive web application.",
    "Scikit-learn — TF-IDF and cosine similarity.",
    "Pandas — Dataset management and processing.",
    "Visual Studio Code — Development environment."
])

# SLIDE 7
slide = add_slide(
    "Live Prototype Demonstration",
    "Explore the working application"
)

add_bullets(slide, [
    "Dashboard — View sample service statistics.",
    "Find a Service — Search by service and city.",
    "NADRA Centres — Explore sample centre records.",
    "AI Assistant — Ask questions using natural language.",
    "About Project — Review the project's purpose and limitations."
])

add_text(
    slide,
    "DEMO: Open the application and demonstrate a service query.",
    1, 6.0, 11.2, 0.55, 17, BLUE, True,
    PP_ALIGN.CENTER
)

# SLIDE 8
slide = add_slide(
    "Testing & Evaluation",
    "Preliminary machine-learning model results"
)

add_text(slide, "71.43%", 1.3, 2.25, 4.2, 1.0,
         34, GREY, True, PP_ALIGN.CENTER)

add_text(slide, "Initial accuracy", 1.3, 3.25,
         4.2, 0.5, 17, DARK, False, PP_ALIGN.CENTER)

add_text(slide, "85.71%", 7.5, 2.25, 4.2, 1.0,
         34, BLUE, True, PP_ALIGN.CENTER)

add_text(slide, "Improved accuracy", 7.5, 3.25,
         4.2, 0.5, 17, DARK, False, PP_ALIGN.CENTER)

add_text(
    slide,
    "6 correct predictions out of 7 test cases.\n"
    "One test case remains incorrect. A larger test set is needed.",
    1.5, 4.4, 10.3, 1.0, 18, DARK, False,
    PP_ALIGN.CENTER
)

# SLIDE 9
slide = add_slide(
    "Conclusion & Future Improvements",
    "Where can this project go next?"
)

add_bullets(slide, [
    "Demonstrates machine learning for service request recognition.",
    "Makes fictional sample information easier to explore.",
    "Future work: larger datasets and improved language recognition.",
    "Future work: multilingual support and authorized integrations.",
    "Transparency, privacy and human verification remain essential."
], size=19)

add_text(
    slide,
    "Thank You!",
    1, 6.15, 11.3, 0.65,
    27, BLUE, True, PP_ALIGN.CENTER
)

# Save presentation
prs.save("NADRA_SmartAssist_Final_Presentation.pptx")

print("Presentation generated successfully!")
print("File: NADRA_SmartAssist_Final_Presentation.pptx")
