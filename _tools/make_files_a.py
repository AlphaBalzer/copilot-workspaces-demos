"""Generate the fictional sample files for Demo A: Q4 account renewal."""
from pathlib import Path
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1] / "01-account-renewal" / "sample-files"
NAVY = RGBColor(0x13, 0x29, 0x4B)
BLUE = RGBColor(0x1F, 0x5F, 0x9E)
GREY = RGBColor(0x55, 0x5F, 0x6D)
FICTION = ("Fictional demo file. Fabrikam, Contoso Freight and every person, figure "
           "and email in this document are invented for the Copilot Workspaces demo kit.")


# ---------- Word helpers ----------
def new_doc():
    d = Document()
    for s in d.sections:
        s.left_margin = s.right_margin = Cm(2.2)
        s.top_margin = s.bottom_margin = Cm(2)
    st = d.styles["Normal"]
    st.font.name = "Segoe UI"
    st.font.size = Pt(10.5)
    for name, size in (("Heading 1", 18), ("Heading 2", 13), ("Heading 3", 11)):
        h = d.styles[name]
        h.font.name = "Segoe UI Semibold"
        h.font.size = Pt(size)
        h.font.color.rgb = NAVY
        h.font.bold = False
    return d


def banner(d, kicker, title, meta):
    p = d.add_paragraph()
    r = p.add_run(kicker.upper())
    r.font.name = "Consolas"; r.font.size = Pt(9); r.font.color.rgb = BLUE; r.bold = True
    d.add_heading(title, level=1)
    p = d.add_paragraph()
    r = p.add_run(meta)
    r.font.size = Pt(9.5); r.font.color.rgb = GREY
    p = d.add_paragraph()
    r = p.add_run(FICTION)
    r.italic = True; r.font.size = Pt(8.5); r.font.color.rgb = GREY


def table(d, header, rows, widths=None):
    t = d.add_table(rows=1, cols=len(header))
    t.style = "Light Grid Accent 1"
    for i, h in enumerate(header):
        c = t.rows[0].cells[i]
        c.text = ""
        run = c.paragraphs[0].add_run(h)
        run.bold = True; run.font.size = Pt(9.5)
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ""
            run = cells[i].paragraphs[0].add_run(str(v))
            run.font.size = Pt(9.5)
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Cm(w)
    d.add_paragraph()
    return t


def email(d, header_lines, body_lines):
    for line in header_lines:
        p = d.add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        k, v = line.split(":", 1)
        r = p.add_run(k + ":"); r.bold = True; r.font.size = Pt(9.5)
        r = p.add_run(v); r.font.size = Pt(9.5)
    for line in body_lines:
        p = d.add_paragraph(line)
        p.paragraph_format.left_indent = Cm(0.6)
        for r in p.runs:
            r.font.size = Pt(10)
    d.add_paragraph()


def bullets(d, items):
    for it in items:
        d.add_paragraph(it, style="List Bullet")


# ---------- 1. Call notes ----------
def call_notes():
    d = new_doc()
    banner(d, "Fabrikam  /  Account notes  /  Contoso Freight",
           "Contoso Freight renewal: call notes and emails",
           "Account owner: Maya Reyes, Account Manager  |  Renewal date: 31 January 2027  |  "
           "Kept by: Maya Reyes  |  Last updated: 27 November 2026")

    d.add_heading("How to read these notes", level=2)
    d.add_paragraph(
        "Notes from each call are written up the same day. Emails from Contoso are pasted in full "
        "underneath the call they relate to. Anything said on a call is verbal only until Contoso "
        "confirms it by email or in a signed document.")

    d.add_heading("People", level=2)
    table(d, ["Name", "Company", "Role in the renewal"], [
        ["Hannah Moore", "Contoso Freight", "Chief Financial Officer. Signs the renewal."],
        ["Daniel Brooks", "Contoso Freight", "Procurement Lead. Owns the commercial terms."],
        ["Grace Liu", "Contoso Freight", "Senior Legal Counsel. Reviews contract clauses."],
        ["Luis Ortega", "Contoso Freight", "Head of Fleet Operations. Main user of FieldOps."],
        ["Maya Reyes", "Fabrikam", "Account Manager. Owns the renewal."],
        ["Sam Okafor", "Fabrikam", "Finance Business Partner. Approves pricing and payment terms."],
        ["Priya Nair", "Fabrikam", "Deal Desk Analyst. Prepares the order form."],
        ["Tom Becker", "Fabrikam", "Services Lead. Owns onboarding and training days."],
    ], widths=[3.5, 3.5, 9.5])

    # 12 Nov
    d.add_heading("Call 1: 12 November 2026, renewal kick-off", level=2)
    d.add_paragraph("Attendees: Daniel Brooks, Luis Ortega (Contoso); Maya Reyes (Fabrikam). 45 minutes, Teams.")
    bullets(d, [
        "Contoso opens a new depot in Brisbane (Eagle Farm) in March 2027 and needs about 150 more "
        "technician seats. Luis wants 1,350 seats in total from 1 February 2027.",
        "Daniel said list price is fine if it stays at or below AUD 44 per seat per month. Proposal v2 "
        "was AUD 45.",
        "Luis asked for on-site training at the new depot before go-live. Maya said Fabrikam usually "
        "includes two days.",
        "Daniel asked for a revised proposal with 1,350 seats. Maya to send v3 by 17 November.",
    ])
    d.add_paragraph("Email received after the call:")
    email(d, [
        "From: Daniel Brooks <daniel.brooks@contosofreight.example>",
        "To: Maya Reyes <maya.reyes@fabrikam.example>",
        "Date: 14 November 2026, 09:12",
        "Subject: RE: FieldOps renewal - seats and rate",
    ], [
        "Hi Maya,",
        "Following Thursday's call, we confirm 1,350 named seats for the renewal from 1 February 2027. "
        "We also accept the AUD 44.00 per seat per month list rate. Please reflect both in v3.",
        "Other terms to follow once Hannah and Grace have reviewed.",
        "Regards, Daniel",
    ])

    # 19 Nov
    d.add_heading("Call 2: 19 November 2026, commercial terms on proposal v3", level=2)
    d.add_paragraph("Attendees: Hannah Moore, Daniel Brooks (Contoso); Maya Reyes, Sam Okafor (Fabrikam). 60 minutes, Teams.")
    bullets(d, [
        "Term length: Hannah prefers 24 months, not the 36 months in v3. She wants to retender the "
        "field-service platform alongside the ERP project in 2029. No decision on the call.",
        "Multi-year discount: Maya explained that the 7% discount in v3 applies only to a 36-month "
        "term. Hannah said \"7% is the right number\" but did not commit to the term. Sam reminded "
        "everyone that a 24-month term would carry 3%.",
        "Payment terms: Daniel asked for 45-day payment terms to match Contoso's new accounts "
        "payable cycle. Sam said Fabrikam's standard is 30 days and he would need to approve any "
        "change. Not agreed.",
        "Premium Support (AUD 2,400 per month): Hannah does not want it. Daniel to confirm by email.",
        "Annual price uplift: Grace is reviewing clause 7.2 (uplift capped at 4% a year).",
        "Training: Luis (by message during the call) asked for three on-site days instead of two "
        "because the Brisbane depot runs two shifts. Maya to check with Tom Becker.",
    ])

    d.add_paragraph("Emails received after the call:")
    email(d, [
        "From: Grace Liu <grace.liu@contosofreight.example>",
        "To: Maya Reyes <maya.reyes@fabrikam.example>",
        "Cc: Daniel Brooks <daniel.brooks@contosofreight.example>",
        "Date: 21 November 2026, 16:40",
        "Subject: FieldOps renewal - clause 7.2",
    ], [
        "Maya,",
        "Contoso accepts clause 7.2 as drafted in proposal v3: annual price uplift linked to CPI and "
        "capped at 4% per year for the term of the renewal.",
        "Grace",
    ])
    email(d, [
        "From: Daniel Brooks <daniel.brooks@contosofreight.example>",
        "To: Maya Reyes <maya.reyes@fabrikam.example>",
        "Date: 21 November 2026, 17:05",
        "Subject: RE: FieldOps renewal - Premium Support",
    ], [
        "Maya, as discussed, Contoso will not take the Premium Support add-on. Please remove it from "
        "the order form. Standard support is sufficient.",
        "Daniel",
    ])

    # 26 Nov
    d.add_heading("Email thread: 26 November 2026, discount", level=2)
    email(d, [
        "From: Daniel Brooks <daniel.brooks@contosofreight.example>",
        "To: Maya Reyes <maya.reyes@fabrikam.example>",
        "Date: 26 November 2026, 11:30",
        "Subject: RE: FieldOps renewal - discount",
    ], [
        "Hi Maya,",
        "Thanks for the summary. The 7% discount looks good and I've noted it in our approval pack "
        "for Hannah. We still need to settle the term length before anything goes to the board.",
        "Daniel",
    ])
    p = d.add_paragraph()
    r = p.add_run("Maya's note: ")
    r.bold = True
    p.add_run("Daniel has put 7% in Contoso's internal approval pack. The 7% depends on a 36-month "
              "term, and the term is not settled.")

    d.add_heading("Next call", level=2)
    d.add_paragraph("Renewal call with Hannah Moore and Daniel Brooks: 10 December 2026, 10:00 AEST. "
                    "Goal: settle term length, payment terms and training days.")
    d.save(ROOT / "Contoso Freight - Call notes.docx")


# ---------- 2. Previous brief ----------
def previous_brief():
    d = new_doc()
    banner(d, "Fabrikam  /  Renewal brief  /  Contoso Freight",
           "Renewal brief: Contoso Freight (20 November 2026)",
           "Prepared by: Maya Reyes  |  Written after call 2 on 19 November  |  "
           "Not checked by finance")

    d.add_heading("Summary", level=2)
    d.add_paragraph(
        "Contoso Freight renews FieldOps Cloud on 1 February 2027 and grows from 1,200 to 1,350 seats "
        "for the new Brisbane depot. The call on 19 November went well. Most terms are agreed and we "
        "expect signature before Christmas.")

    d.add_heading("Terms", level=2)
    table(d, ["Term", "Position", "Status"], [
        ["Seat count", "1,350 named seats from 1 Feb 2027", "Accepted"],
        ["List price", "AUD 44.00 per seat per month", "Accepted"],
        ["Term length", "36 months", "Agreed in principle"],
        ["Multi-year discount", "7%", "Accepted"],
        ["Annual price uplift", "CPI, capped at 4% a year (clause 7.2)", "With Contoso legal"],
        ["Payment terms", "30 days", "Agreed"],
        ["Premium Support", "AUD 2,400 per month", "Under discussion"],
        ["On-site training", "2 days at Brisbane depot, no charge", "Agreed"],
    ], widths=[4, 7.5, 5])

    d.add_heading("Next steps", level=2)
    bullets(d, [
        "Send order form draft to Daniel Brooks.",
        "Confirm Premium Support with Hannah.",
        "Book training dates with Luis Ortega.",
    ])
    d.save(ROOT / "Contoso Freight - Previous renewal brief (20 Nov).docx")


# ---------- 3. Round 2 call notes ----------
def round2():
    d = new_doc()
    banner(d, "Fabrikam  /  Account notes  /  Contoso Freight",
           "Contoso Freight renewal: call 3 and follow-up emails",
           "Added after the renewal call  |  Kept by: Maya Reyes  |  Last updated: 11 December 2026")
    d.add_heading("Call 3: 10 December 2026, renewal call", level=2)
    d.add_paragraph("Attendees: Hannah Moore, Daniel Brooks (Contoso); Maya Reyes, Sam Okafor, Tom Becker (Fabrikam). 50 minutes, Teams.")
    bullets(d, [
        "Term length: Hannah agreed to 36 months after Fabrikam added a break clause at month 24 "
        "if the ERP retender changes Contoso's platform needs. Hannah to confirm by email.",
        "Multi-year discount: with a 36-month term, 7% applies.",
        "Training: Tom confirmed three on-site days at Eagle Farm in the week of 1 March 2027 at no "
        "charge. Daniel to confirm by email.",
        "Payment terms: Daniel still needs 45 days. Sam has not decided and needs to check the "
        "cash-flow impact. Sam to give an answer by 18 December.",
    ])
    d.add_paragraph("Emails received after the call:")
    email(d, [
        "From: Hannah Moore <hannah.moore@contosofreight.example>",
        "To: Maya Reyes <maya.reyes@fabrikam.example>",
        "Cc: Daniel Brooks <daniel.brooks@contosofreight.example>",
        "Date: 11 December 2026, 08:55",
        "Subject: FieldOps renewal - term",
    ], [
        "Maya, we confirm a 36-month term from 1 February 2027 at the 7% multi-year discount, with the "
        "month-24 break clause as discussed. Hannah",
    ])
    email(d, [
        "From: Daniel Brooks <daniel.brooks@contosofreight.example>",
        "To: Maya Reyes <maya.reyes@fabrikam.example>",
        "Date: 11 December 2026, 10:20",
        "Subject: RE: FieldOps renewal - training",
    ], [
        "Confirming three on-site training days at Eagle Farm, week of 1 March 2027, at no charge. "
        "Payment terms are the last item for us. We need 45 days. Daniel",
    ])
    d.save(ROOT / "round-2" / "Contoso Freight - Call notes 10 Dec.docx")


# ---------- 4. Pricing proposal v3 ----------
def pricing():
    wb = Workbook()
    navy = "13294B"; blue = "1F5F9E"; pale = "EAF1F8"
    hfont = Font(name="Segoe UI", bold=True, color="FFFFFF", size=10)
    hfill = PatternFill("solid", fgColor=navy)
    body = Font(name="Segoe UI", size=10)
    thin = Side(style="thin", color="C9D6E3")
    border = Border(top=thin, bottom=thin, left=thin, right=thin)

    def header(ws, row, values):
        for i, v in enumerate(values, 1):
            c = ws.cell(row=row, column=i, value=v)
            c.font = hfont; c.fill = hfill; c.border = border
            c.alignment = Alignment(vertical="center", wrap_text=True)

    def rowvals(ws, row, values, money_cols=(), pct_cols=()):
        for i, v in enumerate(values, 1):
            c = ws.cell(row=row, column=i, value=v)
            c.font = body; c.border = border
            c.alignment = Alignment(vertical="top", wrap_text=True)
            if i in money_cols:
                c.number_format = '"AUD "#,##0.00'
            if i in pct_cols:
                c.number_format = '0%'

    # Cover
    ws = wb.active; ws.title = "Cover"
    ws["A1"] = "Fabrikam pricing proposal v3: Contoso Freight renewal"
    ws["A1"].font = Font(name="Segoe UI Semibold", size=16, color=navy)
    meta = [
        ("Customer", "Contoso Freight Pty Ltd"),
        ("Product", "Fabrikam FieldOps Cloud"),
        ("Version", "v3"),
        ("Issued", "17 November 2026"),
        ("Valid until", "31 December 2026"),
        ("Prepared by", "Maya Reyes, Account Manager"),
        ("Approved by", "Sam Okafor, Finance Business Partner"),
        ("Renewal start", "1 February 2027"),
        ("Currency", "AUD, excluding GST"),
    ]
    for i, (k, v) in enumerate(meta, 3):
        ws.cell(row=i, column=1, value=k).font = Font(name="Segoe UI", bold=True, size=10, color=navy)
        ws.cell(row=i, column=2, value=v).font = body
    ws.cell(row=13, column=1, value="Status of every term in this proposal is 'Proposed' until Contoso confirms it in writing.").font = Font(name="Segoe UI", italic=True, size=10, color=blue)
    ws.cell(row=15, column=1, value=FICTION).font = Font(name="Segoe UI", italic=True, size=9, color="777777")
    ws.column_dimensions["A"].width = 22; ws.column_dimensions["B"].width = 48

    # Line items
    ws = wb.create_sheet("Line items")
    header(ws, 1, ["Line", "Item", "Quantity", "Unit price (AUD / month)", "Months per year", "Annual amount (AUD)", "Notes"])
    rowvals(ws, 2, [1, "FieldOps Cloud named seat", 1350, 44, 12, 712800, "List rate. Was AUD 45.00 in v2."], money_cols=(4, 6))
    rowvals(ws, 3, [2, "Multi-year discount (7%)", None, None, None, -49896, "Applies only to a 36-month term. A 24-month term carries 3%. See Terms T4."], money_cols=(4, 6))
    rowvals(ws, 4, [3, "Premium Support add-on (optional)", 1, 2400, 12, 28800, "Optional. Not included in the subtotal."], money_cols=(4, 6))
    rowvals(ws, 5, [4, "On-site training day, Brisbane depot", 2, 3200, None, 0, "Two days included at no charge (value AUD 6,400). See Terms T8."], money_cols=(4, 6))
    rowvals(ws, 7, [None, "Annual subtotal, excluding optional items", None, None, None, 662904, ""], money_cols=(6,))
    ws.cell(row=7, column=2).font = Font(name="Segoe UI", bold=True, size=10)
    ws.cell(row=7, column=6).font = Font(name="Segoe UI", bold=True, size=10)
    for col, w in zip("ABCDEFG", (6, 38, 10, 14, 10, 18, 52)):
        ws.column_dimensions[col].width = w

    # Terms
    ws = wb.create_sheet("Terms")
    header(ws, 1, ["ID", "Term", "Proposed in v3", "Fabrikam standard", "Conditions", "Status", "Finance approval needed"])
    terms = [
        ["T1", "Seat count", "1,350 named seats from 1 Feb 2027", "-", "-", "Proposed", "No"],
        ["T2", "Term length", "36 months", "36 months", "-", "Proposed", "No"],
        ["T3", "List price", "AUD 44.00 per seat per month", "AUD 46.00", "-", "Proposed", "Yes (approved for v3)"],
        ["T4", "Multi-year discount", "7%", "5%", "Only with a 36-month term (T2). 24 months = 3%.", "Proposed", "Yes (approved for v3)"],
        ["T5", "Annual price uplift (clause 7.2)", "CPI, capped at 4% a year", "CPI, capped at 5%", "-", "Proposed", "Yes (approved for v3)"],
        ["T6", "Payment terms", "30 days from invoice", "30 days", "Any change needs Sam Okafor's approval.", "Proposed", "Yes"],
        ["T7", "Premium Support add-on", "AUD 2,400 per month (optional)", "Optional", "-", "Proposed", "No"],
        ["T8", "On-site training", "2 days at Brisbane depot, no charge", "1 day", "Extra days AUD 3,200 each unless Services Lead waives.", "Proposed", "No"],
    ]
    for r, t in enumerate(terms, 2):
        rowvals(ws, r, t)
        ws.cell(row=r, column=6).fill = PatternFill("solid", fgColor=pale)
    for col, w in zip("ABCDEFG", (5, 28, 34, 18, 44, 12, 22)):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "A2"

    # Version history
    ws = wb.create_sheet("Version history")
    header(ws, 1, ["Version", "Issued", "Seats", "List price (AUD)", "Discount", "Change"])
    hist = [
        ["v1", "28 Oct 2026", 1200, 46, 0.05, "First renewal proposal at current seat count."],
        ["v2", "7 Nov 2026", 1300, 45, 0.06, "Seats for Brisbane depot estimate. Lower list price."],
        ["v3", "17 Nov 2026", 1350, 44, 0.07, "Seats confirmed by Luis Ortega. 7% only with 36 months. Clause 7.2 cap lowered to 4%."],
    ]
    for r, h in enumerate(hist, 2):
        rowvals(ws, r, h, money_cols=(4,), pct_cols=(5,))
    for col, w in zip("ABCDEF", (9, 14, 8, 16, 10, 70)):
        ws.column_dimensions[col].width = w

    wb.save(ROOT / "Contoso Freight - Pricing proposal v3.xlsx")


if __name__ == "__main__":
    (ROOT / "round-2").mkdir(parents=True, exist_ok=True)
    call_notes(); previous_brief(); round2(); pricing()
    for p in sorted(ROOT.rglob("*.*")):
        print(p.relative_to(ROOT), p.stat().st_size)

