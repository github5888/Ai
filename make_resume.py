#!/usr/bin/env python3
"""Generate a one-page, full-height, ATS-friendly resume PDF for Saloni Gupta."""
import sys

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer,
                                HRFlowable, ListFlowable, ListItem)
import pypdfium2 as pdfium

DARK = HexColor("#1a1a1a")
GREY = HexColor("#333333")
RULE = HexColor("#8a8a8a")
LINKBLUE = HexColor("#1a4f7a")

LINKS = [
    ("LinkedIn", "https://www.linkedin.com/in/saloni-gupta-3b2323265/"),
    ("GitHub", "https://github.com/github5888"),
    ("LeetCode", "https://leetcode.com/u/Saloni_10dec/"),
]

OUT = "/home/user/Ai/Saloni_Gupta_Resume.pdf"


def build(knob, out_path):
    """knob: 0 (compact) .. 3 (airy). Higher = bigger leading & spacing."""
    body_size = 10.3
    body_leading = 13.0 + 0.6 * knob
    sec_before = 7 + 2.2 * knob
    bullet_before = 1.2 + 0.9 * knob

    s_name = ParagraphStyle("name", fontName="Helvetica-Bold", fontSize=19.5,
                            leading=23, textColor=DARK, alignment=TA_CENTER)
    s_title = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=12,
                             leading=14.5, textColor=GREY, alignment=TA_CENTER)
    s_contact = ParagraphStyle("contact", fontSize=10, leading=12.5,
                               alignment=TA_CENTER, fontName="Helvetica",
                               textColor=GREY)
    s_section = ParagraphStyle("section", fontName="Helvetica-Bold",
                               fontSize=11.5, leading=14, textColor=DARK,
                               spaceBefore=sec_before)
    s_body = ParagraphStyle("body", fontName="Helvetica", fontSize=body_size,
                            leading=body_leading, textColor=DARK)
    s_entry = ParagraphStyle("entry", parent=s_body,
                             fontName="Helvetica-Bold", spaceBefore=2.5)
    s_bullet = ParagraphStyle("bullet", parent=s_body, leftIndent=14,
                              bulletIndent=3, spaceBefore=bullet_before)

    story = [Paragraph("SALONI GUPTA", s_name),
             Paragraph("Flutter Developer", s_title),
             Spacer(1, 3),
             Paragraph("Deoria, India &nbsp;|&nbsp; +91 8052029585 "
                       "&nbsp;|&nbsp; salonigupta8052@gmail.com", s_contact),
             Paragraph(" &nbsp;|&nbsp; ".join(
                 '<link href="%s"><font color="#1a4f7a">%s</font></link>'
                 % (url, name) for name, url in LINKS), s_contact)]

    def section(title):
        story.append(Paragraph(title.upper(), s_section))
        story.append(HRFlowable(width="100%", thickness=0.9, color=RULE,
                                spaceBefore=1.5, spaceAfter=4))

    def bullets(items):
        story.append(ListFlowable(
            [ListItem(Paragraph(t, s_bullet)) for t in items],
            bulletType="bullet", bulletFontSize=body_size,
            bulletOffsetY=-1.5, leftIndent=8))

    section("Professional Summary")
    story.append(Paragraph(
        "Flutter Developer with <b>6 months of completed industry "
        "experience</b> (5 June 2026 &ndash; 4 December 2026) building and "
        "shipping production Android apps end-to-end &mdash; from UI "
        "development to Firebase backend integration to Google Play Store "
        "publishing. B.Tech in Computer Science (2026, CGPA 7.96) with a "
        "Flutter Developer internship at Bharat Expert Gen Technologies "
        "(BharatNext), Lucknow, and a Java Full Stack internship at Wipro. "
        "Strong foundation in OOP, Dart, Java, Python, SQL, and Git, with "
        "hands-on exposure to Docker, Kubernetes, and AWS.", s_body))

    section("Technical Skills")
    for label, rest in [
        ("Mobile: ", "Flutter, Dart, Kotlin, Jetpack Compose, Android App "
                     "Development, Google ML Kit"),
        ("Backend &amp; Cloud: ", "Firebase (Authentication, Firestore, FCM), "
                                  "Flask, AWS, Docker, Kubernetes"),
        ("Languages &amp; Web: ", "Java, Python, SQL, Dart, JavaScript, "
                                  "HTML, CSS"),
        ("Tools &amp; Platforms: ", "Google Play Console Publishing, "
                                    "Git/GitHub, Razorpay, TFLite, "
                                    "Microsoft Excel"),
    ]:
        story.append(Paragraph(f"<b>{label}</b>{rest}", s_body))

    section("Professional Experience")
    story.append(Paragraph(
        "<b>Flutter Developer Intern</b> &ndash; Bharat Expert Gen "
        "Technologies Pvt. Ltd. (BharatNext), Lucknow", s_entry))
    story.append(Paragraph(
        "<b>Jun 2026 &ndash; Dec 2026 (6 months)</b>", s_bullet))
    bullets([
        "Built and shipped production Flutter applications end-to-end, from "
        "UI development to backend integration and release.",
        "Implemented Firebase integration (Authentication, Firestore, Cloud "
        "Messaging) for real-time data and secure user management.",
        "Handled the Google Play Store publishing workflow, including app "
        "signing configuration and release management.",
    ])

    section("Projects")
    for title, items in [
        ("NovaCare | Healthcare App (Flutter, Firebase, Razorpay, FCM) | 2026", [
            "Built a healthcare app with Firebase Authentication, Firestore, "
            "and Razorpay payments; implemented OTP-based phone login, "
            "Google Sign-In, and push notifications via FCM.",
            "Added dynamic, admin-controlled discount banners and dark mode; "
            "in final testing ahead of Play Store launch.",
        ]),
        ("Agency Bazaar CRM | Android CRM App (Flutter, WebView, Firebase) "
         "| 2026", [
            "Developed a CRM Android app for managing agency operations with "
            "a Firebase backend, full client onboarding, and custom branding.",
            "Configured demo credential access; in final testing ahead of "
            "Play Store launch.",
        ]),
        ("Smart Attendance System | SaaS Attendance App (Flutter, Firebase, "
         "Google ML Kit) | 2026", [
            "Building a face-recognition attendance app using Google ML Kit "
            "and MobileFaceNet TFLite, with GPS geofencing and leave "
            "management.",
            "Implementing role-based access (Employee/Manager/Admin/"
            "SuperAdmin) and a multi-tenant architecture with payroll "
            "management.",
        ]),
    ]:
        story.append(Paragraph(title, s_entry))
        bullets(items)

    section("Education")
    for e in [
        "Bachelor of Technology (B.Tech) &ndash; Computer Science &amp; "
        "Information Technology | KIET Group of Institutions, Ghaziabad | "
        "<b>CGPA: 7.96</b> | Nov 2022 &ndash; May 2026",
        "Class XII (85%) | Deoria Senior Secondary School, Deoria | "
        "2021 &ndash; 2022",
        "Class X (90.6%) | Saraswati Balika Vidya Mandir, Deoria | "
        "2019 &ndash; 2020",
    ]:
        story.append(Paragraph(e, s_bullet))

    section("Certifications")
    for c in [
        "<b>AI Practitioner</b> | Global Certification, AWS | Feb 2026",
        "<b>Java Training</b> | Wipro TalentNext Program | "
        "Jul 2025 &ndash; Oct 2025",
        "<b>Welcome to ServiceNow</b> | Micro-certification, ServiceNow | "
        "Apr 2025",
    ]:
        story.append(Paragraph(c, s_bullet))

    doc = SimpleDocTemplate(
        out_path, pagesize=A4,
        leftMargin=0.5 * inch, rightMargin=0.5 * inch,
        topMargin=0.45 * inch, bottomMargin=0.4 * inch,
        title="Saloni Gupta - Flutter Developer Resume",
        author="Saloni Gupta", subject="Flutter Developer Resume",
        keywords="Flutter, Dart, Firebase, Android, Java, Python, SQL, Resume")
    doc.build(story)


def measure(path):
    pdf = pdfium.PdfDocument(path)
    pages = len(pdf)
    img = pdf[0].render(scale=1.0).to_pil().convert("L")
    w, h = img.size
    px = img.load()
    last_dark = 0
    for y in range(h - 1, -1, -1):
        if any(px[x, y] < 190 for x in range(0, w, 4)):
            last_dark = y
            break
    return pages, last_dark / h


# auto-fit: raise knob until page is nicely filled, back off if it spills
for knob in [3.0, 2.75, 2.5, 2.25, 2.0, 1.75, 1.5, 1.25, 1.0, 0.75, 0.5,
             0.25, 0.0]:
    build(knob, OUT)
    pages, fill = measure(OUT)
    if pages == 1:
        print(f"knob={knob}  pages=1  fill={fill:.0%}")
        if fill >= 0.90:
            break
    else:
        print(f"knob={knob}  pages={pages} (too long, reducing)")
