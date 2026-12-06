#!/usr/bin/env python3
"""Generate a one-page ATS-friendly resume PDF for Saloni Gupta."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer,
                                HRFlowable, ListFlowable, ListItem)

DARK = HexColor("#1a1a1a")
GREY = HexColor("#333333")
RULE = HexColor("#999999")

LINKBLUE = HexColor("#1a4f7a")

# ---------------------------------------------------------------- styles
base = dict(fontName="Helvetica", textColor=DARK)
s_name = ParagraphStyle("name", fontName="Helvetica-Bold", fontSize=17,
                        leading=20, textColor=DARK, alignment=TA_CENTER)
s_title = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=11,
                         leading=13, textColor=GREY, alignment=TA_CENTER)
s_contact = ParagraphStyle("contact", fontSize=9.5, leading=12,
                           alignment=TA_CENTER, fontName="Helvetica",
                           textColor=GREY)
s_section = ParagraphStyle("section", fontName="Helvetica-Bold", fontSize=10.5,
                           leading=13, textColor=DARK, spaceBefore=5)
s_body = ParagraphStyle("body", fontSize=9.5, leading=12.2, **base)
s_entry = ParagraphStyle("entry", parent=s_body,
                         fontName="Helvetica-Bold", spaceBefore=2)
s_bullet = ParagraphStyle("bullet", parent=s_body, leftIndent=12,
                          bulletIndent=2, spaceBefore=1)

story = []

# ---------------------------------------------------------------- header
story.append(Paragraph("SALONI GUPTA", s_name))
story.append(Paragraph("Flutter Developer", s_title))
story.append(Spacer(1, 2))
story.append(Paragraph(
    "Deoria, India &nbsp;|&nbsp; +91 8052029585 &nbsp;|&nbsp; "
    "salonigupta8052@gmail.com", s_contact))
story.append(Paragraph(
    '<link href="https://www.linkedin.com/in/saloni-gupta-3b2323265/" '
    'color="#1a4f7a">linkedin.com/in/saloni-gupta-3b2323265</link> '
    '&nbsp;|&nbsp; '
    '<link href="https://github.com/github5888" '
    'color="#1a4f7a">github.com/github5888</link> '
    '&nbsp;|&nbsp; '
    '<link href="https://leetcode.com/u/Saloni_10dec/" '
    'color="#1a4f7a">leetcode.com/u/Saloni_10dec</link>', s_contact))

def section(title):
    story.append(Spacer(1, 4))
    story.append(Paragraph(title.upper(), s_section))
    story.append(HRFlowable(width="100%", thickness=0.7, color=RULE,
                            spaceBefore=1, spaceAfter=3))

def bullets(items):
    lf = ListFlowable(
        [ListItem(Paragraph(t, s_bullet)) for t in items],
        bulletType="bullet", bulletFontSize=7, bulletOffsetY=-1,
        leftIndent=6)
    story.append(lf)

# ---------------------------------------------------------------- summary
section("Professional Summary")
story.append(Paragraph(
    "Flutter Developer with <b>6 months of completed industry experience</b> "
    "(5 June 2026 &ndash; 4 December 2026) building and shipping production "
    "Android apps end-to-end &mdash; from UI development to Firebase backend "
    "integration to Google Play Store publishing. B.Tech in Computer Science "
    "(2026, CGPA 7.96) with a Flutter Developer internship at Bharat Expert "
    "Gen Technologies (BharatNext), Lucknow, and a Java Full Stack internship "
    "at Wipro. Strong foundation in OOP, Dart, Java, Python, SQL, and Git, "
    "with hands-on exposure to Docker, Kubernetes, and AWS.", s_body))

# ---------------------------------------------------------------- skills
section("Technical Skills")
skills = [
    ("Mobile: ", "Flutter, Dart, Kotlin, Jetpack Compose, Android App Development, Google ML Kit"),
    ("Backend &amp; Cloud: ", "Firebase (Authentication, Firestore, FCM), Flask, AWS, Docker, Kubernetes"),
    ("Languages: ", "Java, Python, SQL, Dart, JavaScript"),
    ("Web: ", "HTML, CSS, JavaScript"),
    ("Tools &amp; Platforms: ", "Google Play Console Publishing, Git/GitHub, Razorpay, TFLite, Microsoft Excel"),
]
for label, rest in skills:
    story.append(Paragraph(f"<b>{label}</b>{rest}", s_body))

# ---------------------------------------------------------------- experience
section("Professional Experience")
story.append(Paragraph(
    "<b>Flutter Developer Intern</b> &ndash; Bharat Expert Gen Technologies "
    "Pvt. Ltd. (BharatNext), Lucknow", s_entry))
story.append(Paragraph(
    "<b>Jun 2026 &ndash; Dec 2026 (6 months)</b>", s_bullet))
bullets([
    "Built and shipped production Flutter applications end-to-end, from UI "
    "development to backend integration and release.",
    "Implemented Firebase integration (Authentication, Firestore, Cloud "
    "Messaging) for real-time data and secure user management.",
    "Handled the Google Play Store publishing workflow, including app "
    "signing configuration and release management.",
])

# ---------------------------------------------------------------- projects
section("Projects")
projects = [
    ("NovaCare | Healthcare App (Flutter, Firebase, Razorpay, FCM) | 2026", [
        "Built a healthcare app with Firebase Authentication, Firestore, and "
        "Razorpay payment integration; implemented OTP-based phone login, "
        "Google Sign-In, and push notifications via Firebase Cloud Messaging.",
        "Added dynamic, admin-controlled discount banners and dark mode; "
        "in final testing ahead of Play Store launch.",
    ]),
    ("Agency Bazaar CRM | Android CRM App (Flutter, WebView, Firebase) | 2026", [
        "Developed a CRM Android app for managing agency operations with a "
        "Firebase backend, full client onboarding, and custom branding.",
        "Configured demo credential access; in final testing ahead of Play "
        "Store launch.",
    ]),
    ("Smart Attendance System | SaaS Attendance App (Flutter, Firebase, "
     "Google ML Kit) | 2026", [
        "Building a face-recognition based attendance app using Google ML Kit "
        "and MobileFaceNet TFLite, with GPS geofencing and leave management.",
        "Implementing role-based access (Employee/Manager/Admin/SuperAdmin) "
        "and a multi-tenant company architecture with payroll management.",
    ]),
]
for title, items in projects:
    story.append(Paragraph(title, s_entry))
    bullets(items)

# ---------------------------------------------------------------- education
section("Education")
edu = [
    "Bachelor of Technology (B.Tech) &ndash; Computer Science &amp; "
    "Information Technology | KIET Group of Institutions, Ghaziabad | "
    "CGPA: 7.96 | Nov 2022 &ndash; May 2026",
    "Class XII (85%) | Deoria Senior Secondary School, Deoria | 2021 &ndash; 2022",
    "Class X (90.6%) | Saraswati Balika Vidya Mandir, Deoria | 2019 &ndash; 2020",
]
for e in edu:
    story.append(Paragraph(e, s_bullet))

# ---------------------------------------------------------------- certs
section("Certifications")
certs = [
    "AI Practitioner | Global Certification, AWS | Feb 2026",
    "Java Training | Wipro TalentNext Program | Jul 2025 &ndash; Oct 2025",
    "Welcome to ServiceNow | Micro-certification, ServiceNow | Apr 2025",
]
for c in certs:
    story.append(Paragraph(c, s_bullet))

# ---------------------------------------------------------------- build
doc = SimpleDocTemplate(
    "/home/user/Ai/Saloni_Gupta_Resume.pdf",
    pagesize=A4,
    leftMargin=0.55 * inch, rightMargin=0.55 * inch,
    topMargin=0.5 * inch, bottomMargin=0.45 * inch,
    title="Saloni Gupta - Flutter Developer Resume",
    author="Saloni Gupta",
    subject="Flutter Developer Resume",
    keywords="Flutter, Dart, Firebase, Android, Java, Python, SQL, Resume")
doc.build(story)
print("PDF generated.")
