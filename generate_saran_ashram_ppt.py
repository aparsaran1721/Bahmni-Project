import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# Initialize presentation with Widescreen 16:9
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Color Palette
NAVY = RGBColor(15, 23, 42)         # #0f172a - Main headers & primary text
TEAL = RGBColor(13, 148, 136)       # #0d9488 - Accent bars, subheaders, borders
ORANGE = RGBColor(217, 119, 6)      # #d97706 - Radha Soami header title
SLATE_DARK = RGBColor(51, 65, 85)   # #334155 - Body text & subtitles
SLATE_LIGHT = RGBColor(226, 232, 240)# #e2e8f0 - Box borders & dividers
BG_LIGHT = RGBColor(248, 250, 252)  # #f8fafc - Background shading for boxes
WHITE = RGBColor(255, 255, 255)

def add_header(slide, top_label, title_text, subtitle_text=None):
    # Top small label
    tb_top = slide.shapes.add_textbox(Inches(0.6), Inches(0.4), Inches(12.133), Inches(0.3))
    tf_top = tb_top.text_frame
    tf_top.word_wrap = True
    p_top = tf_top.paragraphs[0]
    p_top.text = top_label.upper()
    p_top.font.size = Pt(11)
    p_top.font.bold = True
    p_top.font.color.rgb = TEAL

    # Main Title
    tb_title = slide.shapes.add_textbox(Inches(0.6), Inches(0.65), Inches(12.133), Inches(0.6))
    tf_title = tb_title.text_frame
    tf_title.word_wrap = True
    p_title = tf_title.paragraphs[0]
    p_title.text = title_text
    p_title.font.size = Pt(26)
    p_title.font.bold = True
    p_title.font.color.rgb = NAVY

    # Teal horizontal divider bar under title
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(1.3), Inches(12.133), Inches(0.04))
    line.fill.solid()
    line.fill.fore_color.rgb = TEAL
    line.line.color.rgb = TEAL

    # Optional Subtitle
    if subtitle_text:
        tb_sub = slide.shapes.add_textbox(Inches(0.6), Inches(1.4), Inches(12.133), Inches(0.6))
        tf_sub = tb_sub.text_frame
        tf_sub.word_wrap = True
        p_sub = tf_sub.paragraphs[0]
        p_sub.text = subtitle_text
        p_sub.font.size = Pt(13)
        p_sub.font.color.rgb = SLATE_DARK

def add_footer(slide, current_slide, total_slides=13):
    tb = slide.shapes.add_textbox(Inches(0.6), Inches(7.05), Inches(12.133), Inches(0.35))
    tf = tb.text_frame
    p = tf.paragraphs[0]
    p.text = f"Saran Ashram Hospital Proposal | 13 July 2026                                                                                            Slide {current_slide} of {total_slides}"
    p.font.size = Pt(10)
    p.font.color.rgb = SLATE_DARK

def add_card(slide, left, top, width, height, title, lines, border_color=TEAL, bg_color=WHITE, title_color=NAVY, title_size=13, body_size=11):
    # Outer Rounded Rectangle Box
    box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    box.fill.solid()
    box.fill.fore_color.rgb = bg_color
    box.line.color.rgb = border_color
    box.line.width = Pt(1.5)

    # Text inside box
    tb = slide.shapes.add_textbox(left + Inches(0.12), top + Inches(0.1), width - Inches(0.24), height - Inches(0.2))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(title_size)
    p.font.bold = True
    p.font.color.rgb = title_color
    p.space_after = Pt(4)

    for line in lines:
        p_line = tf.add_paragraph()
        p_line.text = line
        p_line.font.size = Pt(body_size)
        p_line.font.color.rgb = SLATE_DARK
        p_line.space_after = Pt(2)
    return box

# ==========================================
# SLIDE 1: Title Slide
# ==========================================
slide1 = prs.slides.add_slide(prs.slide_layouts[6])

# Radha Soami Title
tb = slide1.shapes.add_textbox(Inches(1.0), Inches(1.1), Inches(11.333), Inches(0.8))
tf = tb.text_frame
p = tf.paragraphs[0]
p.text = "RA-DHA-SVA-AA-MI"
p.font.size = Pt(32)
p.font.bold = True
p.font.color.rgb = ORANGE
p.alignment = PP_ALIGN.CENTER

# Subtitle 1
tb = slide1.shapes.add_textbox(Inches(1.0), Inches(1.9), Inches(11.333), Inches(0.4))
tf = tb.text_frame
p = tf.paragraphs[0]
p.text = "HOSPITAL MODERNIZATION PROPOSAL"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = TEAL
p.alignment = PP_ALIGN.CENTER

# Main Title
tb = slide1.shapes.add_textbox(Inches(1.0), Inches(2.4), Inches(11.333), Inches(1.0))
tf = tb.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "Smart Hospital Transformation"
p.font.size = Pt(44)
p.font.bold = True
p.font.color.rgb = NAVY
p.alignment = PP_ALIGN.CENTER

# Subtitle 2
tb = slide1.shapes.add_textbox(Inches(1.5), Inches(3.45), Inches(10.333), Inches(0.8))
tf = tb.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "Transitioning Saran Ashram Hospital from Manual Registers to an Integrated Digital Ecosystem"
p.font.size = Pt(18)
p.font.color.rgb = SLATE_DARK
p.alignment = PP_ALIGN.CENTER

# Presented To / By
tb = slide1.shapes.add_textbox(Inches(2.0), Inches(4.8), Inches(9.333), Inches(1.4))
tf = tb.text_frame
p1 = tf.paragraphs[0]
p1.text = "Presented to: Saran Ashram Doctor's Team"
p1.font.size = Pt(16)
p1.font.bold = True
p1.font.color.rgb = NAVY
p1.alignment = PP_ALIGN.CENTER
p1.space_after = Pt(12)

p2 = tf.add_paragraph()
p2.text = "Presented by: Mr. Vishal Aswani and Mr. Apar Saran"
p2.font.size = Pt(16)
p2.font.color.rgb = SLATE_DARK
p2.alignment = PP_ALIGN.CENTER

add_footer(slide1, 1)

# ==========================================
# SLIDE 2: Presentation Index
# ==========================================
slide2 = prs.slides.add_slide(prs.slide_layouts[6])
add_header(slide2, "PRESENTATION INDEX", "Executive Agenda & Table of Contents")

left_col = Inches(0.6)
right_col = Inches(6.8)
card_w = Inches(5.9)
card_h = Inches(1.05)

items_left = [
    ("Slide 03 | Current Hospital Patient Journey", ["Exact operational workflow & revisit loop analysis"]),
    ("Slide 04 | The Proposed Solution: Unified Healthcare Platform", ["Centralized, paperless, and real-time hospital care"]),
    ("Slide 05 | Scope for Enhancement I: Registration & Front Desk", ["Standalone systems vs. unified digital patient profiles"]),
    ("Slide 06 | Scope for Enhancement II: OPD Waiting & Patient Flow", ["Waiting room experience & structured time-slot calling"])
]

items_right = [
    ("Slide 07 | Scope for Enhancement III: Clinical Care & EMR", ["Individual practice records vs. instant longitudinal timelines"]),
    ("Slide 08 | Scope for Enhancement IV: Prescribing & Pharmacy", ["Clinical parcha workflow vs. electronic prescribing & stock sync"]),
    ("Slide 09 | Proposed Smart Hospital Workflow (To-Be Journey)", ["Streamlined integrated digital patient flow"]),
    ("Slide 10 | Underlying Technology Stack & Architecture", ["OpenEMR, OpenMRS, Odoo ERP & Secure Database Infrastructure"])
]

for i, (t, lines) in enumerate(items_left):
    add_card(slide2, left_col, Inches(1.6 + i*1.25), card_w, card_h, t, lines, border_color=TEAL, title_size=13, body_size=11)

for i, (t, lines) in enumerate(items_right):
    add_card(slide2, right_col, Inches(1.6 + i*1.25), card_w, card_h, t, lines, border_color=TEAL, title_size=13, body_size=11)

add_footer(slide2, 2)

# ==========================================
# SLIDE 3: Current Hospital Patient Journey
# ==========================================
slide3 = prs.slides.add_slide(prs.slide_layouts[6])
add_header(slide3, "SARAN ASHRAM HOSPITAL • CURRENT OPERATIONAL ANALYSIS", "Current Hospital Patient Journey")

c_w = Inches(2.85)
c_h = Inches(1.45)
top_y1 = Inches(1.5)
top_y2 = Inches(3.2)
top_y3 = Inches(4.9)

# Row 1 (01 to 04)
add_card(slide3, Inches(0.6), top_y1, c_w, c_h, "01. Front Desk Check-In & Registers", ["• Patient details logged in reception computer.", "• Departments maintain physical registers."], SLATE_LIGHT, title_size=11, body_size=9.5)
add_card(slide3, Inches(3.7), top_y1, c_w, c_h, "02. Printed Card Issuance", ["• Reception desk issues printed physical card.", "• Patient carries printed slip to OPD section."], SLATE_LIGHT, title_size=11, body_size=9.5)
add_card(slide3, Inches(6.8), top_y1, c_w, c_h, "03. OPD Pre-Consultation Waiting", ["• Arrives at consultation area outside cabin.", "• Patients wait without knowing turn order."], SLATE_LIGHT, title_size=11, body_size=9.5)
add_card(slide3, Inches(9.9), top_y1, c_w, c_h, "04. Staff-Assisted Calling", ["• Co-worker steps outside to call patient name.", "• Patient enters room upon verbal call."], SLATE_LIGHT, title_size=11, body_size=9.5)

# Row 2 (08 to 05 Right to Left visual alignment in PDF)
add_card(slide3, Inches(0.6), top_y2, c_w, c_h, "08. Handwritten Parcha", ["• Doctor writes diagnosis/medicines on paper.", "• Patient receives separate prescription slip."], SLATE_LIGHT, title_size=11, body_size=9.5)
add_card(slide3, Inches(3.7), top_y2, c_w, c_h, "07. Physical Lab Report Review", ["• Doctor inspects physical sheets from labs.", "• Reports reviewed in hand without sync."], SLATE_LIGHT, title_size=11, body_size=9.5)
add_card(slide3, Inches(6.8), top_y2, c_w, c_h, "06. Reviewing External Care", ["• Outside treatments explained verbally.", "• Doctors rely on older paper slips brought."], SLATE_LIGHT, title_size=11, body_size=9.5)
add_card(slide3, Inches(9.9), top_y2, c_w, c_h, "05. Consultation & Past Inquiry", ["• Evaluates patient without digital log.", "• Verbal inquiry about previous medications."], SLATE_LIGHT, title_size=11, body_size=9.5)

# Row 3 (09, 10, Revisit Cycle)
add_card(slide3, Inches(0.6), top_y3, c_w, c_h, "09. Pharmacy Dispensing", ["• Presents handwritten slip at pharmacy counter.", "• Pharmacist dispenses & logs stock manually."], SLATE_LIGHT, title_size=11, body_size=9.5)
add_card(slide3, Inches(3.7), top_y3, c_w, c_h, "10. Patient Departure", ["• Collects medicines & completes hospital visit.", "• Proceeds to revisit cycle for future visits."], SLATE_LIGHT, title_size=11, body_size=9.5)

# Revisit Cycle banner
add_card(slide3, Inches(6.8), top_y3, Inches(5.95), c_h, "REVISIT CYCLE", ["• Patient has to repeat the same process from Starting when he visits again."], TEAL, BG_LIGHT, title_size=12, body_size=11)

add_footer(slide3, 3)

# ==========================================
# SLIDE 4: Proposed Solution: Unified Healthcare Platform
# ==========================================
slide4 = prs.slides.add_slide(prs.slide_layouts[6])
add_header(slide4, "STRATEGIC SOLUTION OVERVIEW", "The Proposed Solution: Unified Healthcare Platform", 
           "We propose transforming Saran Ashram Hospital into a connected digital healthcare ecosystem. By integrating our specialized healthcare modules, patient data captured at registration flows seamlessly to Doctor cabins, OPD scheduled consultations, and the Pharmacy counter in real-time.")

w4 = Inches(5.9)
h4 = Inches(2.2)
add_card(slide4, Inches(0.6), Inches(2.2), w4, h4, "Centralized Patient Profile", ["• One unique digital Patient ID stores demographics, visit history, prescriptions, and lab results for lifetime electronic access."], TEAL, title_size=15, body_size=12)
add_card(slide4, Inches(6.8), Inches(2.2), w4, h4, "Paperless EMR Consultations", ["• Doctors digitally record vitals, diagnoses, and prescribe medicines electronically, completely eliminating handwriting errors."], TEAL, title_size=15, body_size=12)
add_card(slide4, Inches(0.6), Inches(4.65), w4, h4, "Automated Pharmacy Sync", ["• Prescriptions route instantly to the pharmacist's computer for rapid one-click dispensing, inventory tracking, and billing."], TEAL, title_size=15, body_size=12)
add_card(slide4, Inches(6.8), Inches(4.65), w4, h4, "Scheduled OPD Consultation", ["• Patients receive scheduled appointment time slots and arrive calmly for consultation without standing in crowded lines."], TEAL, title_size=15, body_size=12)

add_footer(slide4, 4)

# ==========================================
# HELPER FOR SCOPE COMPARISON SLIDES (Slides 5, 6, 7, 8)
# ==========================================
def create_comparison_slide(slide_num, top_label, title, rows):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, top_label, title)
    
    # Headers
    tb_curr = slide.shapes.add_textbox(Inches(0.6), Inches(1.4), Inches(5.6), Inches(0.35))
    tb_curr.text_frame.paragraphs[0].text = "CURRENT SITUATION"
    tb_curr.text_frame.paragraphs[0].font.bold = True
    tb_curr.text_frame.paragraphs[0].font.size = Pt(12)
    tb_curr.text_frame.paragraphs[0].font.color.rgb = SLATE_DARK
    tb_curr.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    tb_prop = slide.shapes.add_textbox(Inches(7.1), Inches(1.4), Inches(5.6), Inches(0.35))
    tb_prop.text_frame.paragraphs[0].text = "PROPOSED SOLUTION"
    tb_prop.text_frame.paragraphs[0].font.bold = True
    tb_prop.text_frame.paragraphs[0].font.size = Pt(12)
    tb_prop.text_frame.paragraphs[0].font.color.rgb = TEAL
    tb_prop.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    y_start = Inches(1.8)
    row_h = Inches(1.15)
    
    for i, (curr_t, curr_b, prop_t, prop_b) in enumerate(rows):
        y = y_start + i * Inches(1.25)
        # Left Box
        add_card(slide, Inches(0.6), y, Inches(5.6), row_h, curr_t, [curr_b], SLATE_LIGHT, WHITE, NAVY, title_size=12, body_size=10.5)
        
        # Arrow icon
        tb_arr = slide.shapes.add_textbox(Inches(6.3), y + Inches(0.3), Inches(0.7), Inches(0.5))
        p_arr = tb_arr.text_frame.paragraphs[0]
        p_arr.text = "➡"
        p_arr.font.size = Pt(22)
        p_arr.font.color.rgb = TEAL
        p_arr.alignment = PP_ALIGN.CENTER
        
        # Right Box
        add_card(slide, Inches(7.1), y, Inches(5.6), row_h, prop_t, [prop_b], TEAL, BG_LIGHT, NAVY, title_size=12, body_size=10.5)
        
    add_footer(slide, slide_num)

# Slide 5: Front Desk & Registration
create_comparison_slide(5, "OPPORTUNITIES FOR SYSTEM INTEGRATION", "Scope for Enhancement I: Front Desk & Registration", [
    ("Standalone Desktop Systems", "Existing reception computers operate independently without syncing patient data across wings.",
     "Integrated Departmental Connectivity", "Patient registration details link instantly with Doctor OPD and Pharmacy screens."),
    ("Departmental Physical Registers", "Dedicated hospital staff maintain handwritten logs across different clinical departments.",
     "Streamlined Paperless Data Sharing", "Digital record transfer relieves staff from maintaining repetitive handwritten entries."),
    ("Printed Physical Registration Slips", "Patients receive a printed paper card to carry along to their consultation room.",
     "Permanent Unique Hospital ID (UHID)", "Assigned once at registration, this unique ID links across all departments for seamless verification."),
    ("Repetitive Demographic Verification", "Patient details must be re-entered or verified manually on every repeat hospital visit.",
     "Instant Revisit Recognition", "Repeat patients are recognized immediately via their UHID, speeding up check-in.")
])

# Slide 6: OPD Waiting & Patient Flow
create_comparison_slide(6, "PATIENT EXPERIENCE & QUEUE MANAGEMENT", "Scope for Enhancement II: OPD Waiting & Patient Flow", [
    ("Open Walk-In Consultation Arrival", "Patients arrive directly outside doctor cabins without a scheduled consultation time slot.",
     "Structured Time-Slot Scheduling", "Scheduled appointment windows allow patients to arrive calmly shortly before their slot."),
    ("Peak Morning Hallway Crowding", "High walk-in volume during morning peak hours naturally leads to hallway crowding.",
     "Spacious & Orderly Seating Flow", "Scheduled time slots distribute patient arrival evenly, maintaining a quiet waiting area."),
    ("Manual Turn Coordination", "Dedicated hospital staff coordinate consultation turns manually outside cabin doors.",
     "Smooth Time-Based Cabin Entry", "Patients enter the cabin smoothly when their scheduled slot begins, ensuring dignity."),
    ("Uncertain Consultation Waiting Time", "Patients wait outside without visibility into their scheduled turn progression.",
     "Predictable Consultation Schedule", "Patients and attendants know their exact time slot, eliminating waiting anxiety.")
])

# Slide 7: Clinical Consultation & EMR
create_comparison_slide(7, "CLINICAL EXCELLENCE & RECORD CONTINUITY", "Scope for Enhancement III: Clinical Consultation & EMR", [
    ("Individual Consultation Assessment", "Doctors dedicate careful attention to evaluating each patient without centralized records.",
     "Complete Patient Profile Access", "Doctor opens complete consultation history, past diagnoses, and clinical notes in one click."),
    ("Verbal Medical History Inquiry", "Doctors consult verbally with patients regarding previous treatments and sensitivities.",
     "Structured Clinical Context", "Organized clinical timeline displays patient vitals, lab reports, and ongoing treatments clearly."),
    ("Separate Paper Prescriptions", "Doctors write treatment advice and prescribed medicines manually on paper slips.",
     "Paperless E-Prescribing System", "Doctors generate paperless digital prescriptions that route directly to the pharmacy."),
    ("Patient-Carried Historical Records", "Patients bring older paper slips from home to share previous medical treatments.",
     "Secure Lifetime Medical Database", "Eliminates dependency on physical slips, ensuring permanent longitudinal care continuity.")
])

# Slide 8: Prescribing & Pharmacy Dispensing
create_comparison_slide(8, "PHARMACY AUTOMATION & ACCOUNTS SYNC", "Scope for Enhancement IV: Prescribing & Pharmacy Dispensing", [
    ("Physical Slip (Parchi) Transfer", "Patient carries physical paper prescription slip from Doctor cabin to Pharmacy counter.",
     "Direct Electronic Prescription Routing", "Prescriptions route electronically; pharmacy staff view medicines and prepare them directly."),
    ("Manual Counter Calculation & Billing", "Pharmacy staff manually calculate medicine totals and prepare paper bills at the counter.",
     "Automated GST-Compliant Invoicing", "System generates automated, transparent digital invoices instantly upon dispensing."),
    ("Handwritten Store & Sales Registers", "Pharmacists update physical inventory registers and daily sales ledgers manually by hand.",
     "Integrated Store & Account Management", "Digital system manages daily sales, store ledgers, and revenue accounting automatically."),
    ("Periodic Physical Stock Auditing", "Stock auditing requires laborious physical counting of medicine batches and expiry dates.",
     "Real-Time Audit & Stock Control", "Automated real-time stock deduction prevents leakage and ensures tamper-proof audit trails.")
])

# ==========================================
# SLIDE 9: Proposed Smart Hospital Workflow (To-Be Journey)
# ==========================================
slide9 = prs.slides.add_slide(prs.slide_layouts[6])
add_header(slide9, "SARAN ASHRAM HOSPITAL • MODERNIZED FUTURE WORKFLOW", "Proposed Smart Hospital Workflow (To-Be Journey)")

add_card(slide9, Inches(0.6), top_y1, c_w, c_h, "01. Fast Digital Check-In", ["• Patient arrives; UHID looked up instantly.", "• Digital check-in links details across wings."], TEAL, title_size=11, body_size=9.5)
add_card(slide9, Inches(3.7), top_y1, c_w, c_h, "02. Appointment Slot Assignment", ["• Receives structured slot & cabin number.", "• Eliminates duplicate register entries."], TEAL, title_size=11, body_size=9.5)
add_card(slide9, Inches(6.8), top_y1, c_w, c_h, "03. Scheduled Arrival & Seating", ["• Arrives at OPD seating shortly before slot.", "• Time guidance prevents hallway queues."], TEAL, title_size=11, body_size=9.5)
add_card(slide9, Inches(9.9), top_y1, c_w, c_h, "04. Orderly Cabin Consultation", ["• Enters designated cabin at scheduled time.", "• Calm entry ensures dignified consultation."], TEAL, title_size=11, body_size=9.5)

add_card(slide9, Inches(0.6), top_y2, c_w, c_h, "08. Standardized Digital Prescribing", ["• Doctor generates clear digital E-Parcha.", "• Standardized dosage routes to pharmacy."], TEAL, title_size=11, body_size=9.5)
add_card(slide9, Inches(3.7), top_y2, c_w, c_h, "07. Real-Time Diagnostic Access", ["• Laboratory test results available directly.", "• Rapid & informed clinical decision-making."], TEAL, title_size=11, body_size=9.5)
add_card(slide9, Inches(6.8), top_y2, c_w, c_h, "06. Integrated Clinical Evaluation", ["• Full visibility of past treatment progress.", "• Diagnostic trends & notes clearly organized."], TEAL, title_size=11, body_size=9.5)
add_card(slide9, Inches(9.9), top_y2, c_w, c_h, "05. Complete Patient Profile Access", ["• Doctor opens digital file with full history.", "• Prescriptions/notes load instantly."], TEAL, title_size=11, body_size=9.5)

add_card(slide9, Inches(0.6), top_y3, c_w, c_h, "09. Streamlined Pharmacy Dispensing", ["• Pharmacist accesses E-Parcha prior to arrival.", "• Medicines dispensed with automated stock."], TEAL, title_size=11, body_size=9.5)
add_card(slide9, Inches(3.7), top_y3, c_w, c_h, "10. Seamless Departure & Continuity", ["• Departs smoothly with digital summary.", "• Records stored securely in database."], TEAL, title_size=11, body_size=9.5)

add_card(slide9, Inches(6.8), top_y3, Inches(5.95), c_h, "SEAMLESS REVISIT CONTINUITY", ["• Upon repeat visit, patient's complete medical history loads instantly without repetitive verification."], TEAL, BG_LIGHT, title_size=12, body_size=11)

add_footer(slide9, 9)

# ==========================================
# SLIDE 10: Underlying Technology Stack & Architecture
# ==========================================
slide10 = prs.slides.add_slide(prs.slide_layouts[6])
add_header(slide10, "PLATFORM TECHNOLOGIES & RELIABILITY", "Underlying Technology Stack & System Architecture")

add_card(slide10, Inches(0.6), Inches(1.5), Inches(12.133), Inches(1.6), "Bahmni EMR & Hospital Management System (Core Unified Distribution Platform)", [
    "• About Bahmni: Internationally proven open-source Hospital Management System (HMS) designed to digitize end-to-end hospital operations smoothly in low-resource environments.",
    "• Unified Ecosystem: Acts as an orchestrator that integrates OpenMRS (Clinical Care), Odoo ERP (Pharmacy & Billing), and OpenEMR/Lab into one synchronized system with a single login."
], TEAL, BG_LIGHT, title_size=14, body_size=11.5)

add_card(slide10, Inches(0.6), Inches(3.3), Inches(5.9), Inches(1.75), "OpenEMR / Core Engine", [
    "• Primary Electronic Medical Record (EMR) framework governing standardized hospital workflows.",
    "• Manages patient demographics, registration protocols, and secure administrative access."
], TEAL, title_size=13, body_size=11)

add_card(slide10, Inches(6.8), Inches(3.3), Inches(5.9), Inches(1.75), "OpenMRS / Clinical Care", [
    "• World-class medical record system powering the Doctor's consultation workspace.",
    "• Provides the 360° patient medical timeline, international ICD diagnosis coding, and electronic prescribing."
], TEAL, title_size=13, body_size=11)

add_card(slide10, Inches(0.6), Inches(5.2), Inches(5.9), Inches(1.75), "Odoo ERP / Pharmacy & Billing", [
    "• Enterprise resource planning engine driving pharmacy inventory and hospital billing.",
    "• Automates stock deductions, batch/expiry tracking, supply chain, and GST-compliant invoicing."
], TEAL, title_size=13, body_size=11)

add_card(slide10, Inches(6.8), Inches(5.2), Inches(5.9), Inches(1.75), "Database & Data Security", [
    "• Robust relational database architecture (MySQL/PostgreSQL) ensuring high data integrity.",
    "• 100% hospital data ownership, automated daily backups, and role-based privacy control."
], TEAL, title_size=13, body_size=11)

add_footer(slide10, 10)

# ==========================================
# SLIDE 11: Strategic Advantages & Value
# ==========================================
slide11 = prs.slides.add_slide(prs.slide_layouts[6])
add_header(slide11, "EXECUTIVE SUMMARY & KEY TAKEAWAYS", "Strategic Advantages & Value for Saran Ashram Hospital")

bars = [
    ("End of Hospital Queue Culture:", "By implementing scheduled doctor appointments, patients know exactly when to reach the cabin. This completely removes waiting lines and hallway overcrowding outside cabins."),
    ("Faster Patient Processing:", "Eliminating manual handwriting, paper slip transfer, and register entries drastically shortens patient turnaround times from admission to the billing counter."),
    ("Complete Elimination of Register-Work:", "No physical paper registers required in Reception, OPD, Doctor cabins, or Pharmacy, significantly reducing staff administrative overhead."),
    ("Accurate Clinical Decision-Making:", "Doctors provide better, safer medical care with instant digital access to longitudinal patient histories, past medications, and chronic allergies."),
    ("Zero Inventory Pilferage & Revenue Leakage:", "Automated real-time stock tracking prevents pharmacy inventory leaks, alerts on low medicines, and maintains tamper-proof financial billing audits.")
]

for i, (head, body) in enumerate(bars):
    add_card(slide11, Inches(0.6), Inches(1.5 + i*1.08), Inches(12.133), Inches(0.95), head, [body], border_color=TEAL, bg_color=WHITE, title_size=13, body_size=11)

add_footer(slide11, 11)

# ==========================================
# SLIDE 12: Requirements & Expectations from Saran Ashram Team
# ==========================================
slide12 = prs.slides.add_slide(prs.slide_layouts[6])
add_header(slide12, "PREREQUISITES FOR DIGITAL ADOPTION", "Requirements & Expectations from Saran Ashram Team",
           "To successfully deploy and operate the Bahmni digital hospital ecosystem at Saran Ashram Hospital, active co-operation and infrastructure support from the hospital management and clinical team are essential.")

req_bars = [
    ("1. Clinical & Staff Commitment (Will to Adopt):", "Active willingness and commitment from doctors, nurses, and staff to adopt the digital ecosystem and transition smoothly from manual registers to screen-based entries."),
    ("2. Hardware Infrastructure Deployment:", "Provisioning of Desktop PCs/Laptops with receipt/barcode printers at Reception and Pharmacy, and Laptops/Tablets inside Doctor cabins for consultation entry."),
    ("3. Network & Power Continuity (24x7 Wi-Fi & UPS):", "Stable, high-speed 24x7 internet/Wi-Fi connectivity across all hospital wings, backed by UPS/Inverter power backup so clinical operations never halt during power cuts."),
    ("4. Dedicated Personnel for Training:", "Assigning dedicated personnel and staff from each hospital department available for structured, hands-on operational training on operating the complete system."),
    ("5. Close Clinical Collaboration & Workflow Setup:", "We want to work closely with doctors for their registrations, access permissions, roles, specialities, and exact OPD appointment timing inputs in the software—requiring their active co-operation.")
]

for i, (head, body) in enumerate(req_bars):
    add_card(slide12, Inches(0.6), Inches(2.1 + i*0.96), Inches(12.133), Inches(0.85), head, [body], border_color=TEAL, bg_color=BG_LIGHT, title_size=12.5, body_size=10.5)

add_footer(slide12, 12)

# ==========================================
# SLIDE 13: Q&A
# ==========================================
slide13 = prs.slides.add_slide(prs.slide_layouts[6])

# Big Q&A centered text
tb_qa = slide13.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(11.333), Inches(2.0))
tf_qa = tb_qa.text_frame
p_qa = tf_qa.paragraphs[0]
p_qa.text = "Q&A"
p_qa.font.size = Pt(80)
p_qa.font.bold = True
p_qa.font.color.rgb = NAVY
p_qa.alignment = PP_ALIGN.CENTER

# Subtitle under Q&A
tb_sub = slide13.shapes.add_textbox(Inches(1.5), Inches(4.3), Inches(10.333), Inches(1.0))
tf_sub = tb_sub.text_frame
p_s1 = tf_sub.paragraphs[0]
p_s1.text = "Open Forum & Doctor's Discussion"
p_s1.font.size = Pt(24)
p_s1.font.bold = True
p_s1.font.color.rgb = TEAL
p_s1.alignment = PP_ALIGN.CENTER
p_s1.space_after = Pt(10)

p_s2 = tf_sub.add_paragraph()
p_s2.text = "We welcome questions, workflow feedback, and clinical suggestions from the Saran Ashram Hospital Team."
p_s2.font.size = Pt(16)
p_s2.font.color.rgb = SLATE_DARK
p_s2.alignment = PP_ALIGN.CENTER

add_footer(slide13, 13)

# Save presentation
output_path = "D:/bahmni-custom-fix/Saran_Ashram_Hospital_Modernization_Proposal.pptx"
prs.save(output_path)
print("Successfully generated:", output_path)
