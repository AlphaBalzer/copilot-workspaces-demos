"""Generate the fictional sample files for Demo B: monthly business review."""
from pathlib import Path
from docx.shared import Pt
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from make_files_a import new_doc, table, bullets, NAVY, BLUE, GREY

ROOT = Path(__file__).resolve().parents[1] / "02-monthly-business-review" / "sample-files"
FICTION = ("Fictional demo file. Contoso Freight and every person, figure and decision in this "
           "document are invented for the Copilot Workspaces demo kit.")


def banner(d, kicker, title, meta):
    p = d.add_paragraph(); r = p.add_run(kicker.upper())
    r.font.name = "Consolas"; r.font.size = Pt(9); r.font.color.rgb = BLUE; r.bold = True
    d.add_heading(title, level=1)
    p = d.add_paragraph(); r = p.add_run(meta); r.font.size = Pt(9.5); r.font.color.rgb = GREY
    p = d.add_paragraph(); r = p.add_run(FICTION); r.italic = True; r.font.size = Pt(8.5); r.font.color.rgb = GREY


def para(d, label, text):
    p = d.add_paragraph()
    r = p.add_run(label + " "); r.bold = True
    p.add_run(text)


# ---------- workbook helper ----------
NAVYX = "13294B"; PALE = "EAF1F8"
HF = Font(name="Segoe UI", bold=True, color="FFFFFF", size=10)
HFILL = PatternFill("solid", fgColor=NAVYX)
BODY = Font(name="Segoe UI", size=10)
BOLD = Font(name="Segoe UI", size=10, bold=True)
THIN = Side(style="thin", color="C9D6E3")
BRD = Border(top=THIN, bottom=THIN, left=THIN, right=THIN)


def hdr(ws, row, vals):
    for i, v in enumerate(vals, 1):
        c = ws.cell(row=row, column=i, value=v); c.font = HF; c.fill = HFILL; c.border = BRD
        c.alignment = Alignment(wrap_text=True, vertical="center")


def rows(ws, start, data, num_cols=(), pct_cols=(), bold_rows=()):
    for r, vals in enumerate(data, start):
        for i, v in enumerate(vals, 1):
            c = ws.cell(row=r, column=i, value=v); c.font = BOLD if (r - start) in bold_rows else BODY
            c.border = BRD; c.alignment = Alignment(wrap_text=True, vertical="top")
            if i in num_cols: c.number_format = '#,##0;[Red]-#,##0'
            if i in pct_cols: c.number_format = '0.0%;[Red]-0.0%'


def widths(ws, ws_widths):
    for col, w in zip("ABCDEFGHIJ", ws_widths): ws.column_dimensions[col].width = w


def pnl(month_label, lines):
    """lines: (name, actual, budget, kind) kind = 'rev' or 'cost'. Variance favourable is +."""
    out = []
    for name, a, b, kind in lines:
        v = (a - b) if kind == "rev" else (b - a)
        out.append([name, a, b, v, round(v / b, 3) if b else 0])
    rev_a = sum(a for n, a, b, k in lines if k == "rev"); rev_b = sum(b for n, a, b, k in lines if k == "rev")
    cost_a = sum(a for n, a, b, k in lines if k == "cost"); cost_b = sum(b for n, a, b, k in lines if k == "cost")
    out.insert(2, ["Total revenue", rev_a, rev_b, rev_a - rev_b, round((rev_a - rev_b) / rev_b, 3)])
    e_a, e_b = rev_a - cost_a, rev_b - cost_b
    out.append(["Total costs", cost_a, cost_b, cost_b - cost_a, round((cost_b - cost_a) / cost_b, 3)])
    out.append(["EBITDA", e_a, e_b, e_a - e_b, round((e_a - e_b) / e_b, 3)])
    return out


def finance_pack(path, month, review, lines, kpis, var_notes, maint_rows, maint_note):
    wb = Workbook(); ws = wb.active; ws.title = "Cover"
    ws["A1"] = f"Contoso Freight finance pack: {month}"; ws["A1"].font = Font(name="Segoe UI Semibold", size=16, color=NAVYX)
    meta = [("For", f"Monthly business review, {review}"), ("Prepared by", "Raj Patel, Financial Controller"),
            ("Units", "AUD thousands unless stated"), ("Variance sign", "Positive = favourable, negative = adverse")]
    for i, (k, v) in enumerate(meta, 3):
        ws.cell(row=i, column=1, value=k).font = BOLD; ws.cell(row=i, column=2, value=v).font = BODY
    ws.cell(row=9, column=1, value=FICTION).font = Font(name="Segoe UI", italic=True, size=9, color="777777")
    widths(ws, (18, 70))

    ws = wb.create_sheet("Summary")
    hdr(ws, 1, ["Line", "Actual", "Budget", "Variance", "Variance %"])
    data = pnl(month, lines)
    rows(ws, 2, data, num_cols=(2, 3, 4), pct_cols=(5,), bold_rows=(2, len(data) - 2, len(data) - 1))
    widths(ws, (26, 12, 12, 12, 12)); ws.freeze_panes = "A2"

    ws = wb.create_sheet("Variances")
    hdr(ws, 1, ["Line", "Variance (AUD k)", "Driver (finance view)", "Owner named in commentary"])
    rows(ws, 2, var_notes, num_cols=(2,))
    widths(ws, (22, 16, 70, 28))

    ws = wb.create_sheet("Maintenance detail")
    hdr(ws, 1, ["Item", "Services", "Cost (AUD k)", "Note"])
    rows(ws, 2, maint_rows, num_cols=(3,))
    ws.cell(row=len(maint_rows) + 3, column=1, value=maint_note).font = Font(name="Segoe UI", italic=True, size=10, color=NAVYX)
    widths(ws, (34, 12, 14, 70))

    ws = wb.create_sheet("KPIs")
    hdr(ws, 1, ["KPI", "Actual", "Target", "Prior month"])
    rows(ws, 2, kpis)
    widths(ws, (30, 14, 14, 14))
    wb.save(path)


NOV_LINES = [
    ("Revenue: Road", 31400, 31000, "rev"), ("Revenue: Rail", 17200, 19200, "rev"),
    ("Fuel", 9800, 9100, "cost"), ("Labour: base", 12600, 12700, "cost"), ("Labour: overtime", 2300, 1400, "cost"),
    ("Maintenance", 4200, 4600, "cost"), ("Depot costs", 3100, 2800, "cost"), ("Other operating costs", 9300, 9600, "cost"),
]
DEC_LINES = [
    ("Revenue: Road", 30900, 30600, "rev"), ("Revenue: Rail", 18300, 19400, "rev"),
    ("Fuel", 9300, 9100, "cost"), ("Labour: base", 12800, 12800, "cost"), ("Labour: overtime", 2400, 1400, "cost"),
    ("Maintenance", 4900, 4600, "cost"), ("Depot costs", 2900, 2900, "cost"), ("Other operating costs", 9500, 9600, "cost"),
]


def month1():
    finance_pack(ROOT / "Contoso Freight - Finance pack Nov 2026.xlsx", "November 2026", "9 December 2026", NOV_LINES,
        [["On-time delivery", "91.2%", "95.0%", "92.4%"], ["Fleet availability", "93.5%", "96.0%", "94.1%"],
         ["Lost-time injuries", 2, 0, 1], ["Overtime hours", "41,800", "25,500", "38,200"],
         ["Drivers hired against plan (D-33)", "9 of 25", "25 by 15 Feb 2027", "4 of 25"]],
        [["Revenue: Rail", -2000, "Berth congestion at the Port of Brisbane cut container volumes for the third week running.", "Luis Ortega"],
         ["Labour: overtime", -900, "Second month over budget. 41,800 overtime hours against 25,500 budgeted. Driven by the driver shortage and extra shifts for the Eagle Farm set-up.", "None. Fleet Operations and People each refer it to the other."],
         ["Fuel", -700, "Diesel price up 7% on budget. No price cap in the current supply contract.", "Daniel Brooks"],
         ["Maintenance", 400, "Under budget because 37 scheduled services were deferred to January. See Maintenance detail. This is a timing difference, not a saving.", "Luis Ortega"],
         ["Depot costs", -300, "Eagle Farm pre-opening costs, as planned in the fit-out budget (D-31).", "Mei Tanaka"]],
        [["Scheduled services completed", 214, 4200, "Normal programme. This is the full November spend."],
         ["Scheduled services deferred to January", 37, None, "Brisbane workshop crew moved to the Eagle Farm fit-out for three weeks"],
         ["Estimated cost of deferred services", 37, 410, "Not spent in November. Will fall in January when the services are done."],
         ["Total November maintenance spend", "", 4200, "Budget 4,600"]],
        "Finance note: the AUD 400k favourable maintenance variance is a deferral of about AUD 410k into January. It should not be treated as a saving.")

    d = __import__("make_files_a").new_doc()
    banner(d, "Contoso Freight  /  Monthly business review  /  Operating commentary",
           "Operating commentary: November 2026",
           "For the review on 9 December 2026  |  Collected by: Theo Marsh, Business Operations Lead  |  One section per leader")
    d.add_heading("Network Planning: Mei Tanaka", level=2)
    bullets(d, ["Eagle Farm depot fit-out is on budget and on track to open on 1 March 2027.",
                "Depot costs were AUD 0.3m over budget because of pre-opening costs. This was planned in the fit-out budget approved as D-31."])
    d.add_heading("Fleet Operations: Luis Ortega", level=2)
    bullets(d, ["Rail revenue was AUD 2.0m under budget. Berth congestion at the Port of Brisbane cut container volumes. The recovery plan (D-35) is in draft and will be ready for the 9 December review.",
                "Maintenance came in AUD 0.4m under budget thanks to workshop efficiency gains.",
                "Overtime is driven by the driver shortage. Recruitment sits with People & Safety.",
                "Fleet availability was 93.5% against a target of 96%."])
    d.add_heading("People & Safety: Ben Clarke", level=2)
    bullets(d, ["Driver recruitment (D-33): 9 of 25 drivers hired. On track for 15 February 2027.",
                "Overtime is a rostering matter for Fleet Operations.",
                "Two lost-time injuries in November, both on night shifts at Acacia Ridge."])
    d.add_heading("Procurement: Daniel Brooks", level=2)
    bullets(d, ["Fuel was AUD 0.7m over budget because diesel prices rose 7%.",
                "Fuel contract (D-32): the supplier has offered a price cap of AUD 1.95 a litre for 12 months. I need the CFO's approval to accept it. This was due on 30 November."])
    d.add_heading("Finance: Hannah Moore", level=2)
    bullets(d, ["EBITDA was AUD 7.3m against a budget of AUD 10.0m.",
                "FieldOps renewal (D-34): Fabrikam has asked for a 36-month term. I recommend we accept if they add a break clause at month 24. The renewal call is on 10 December."])
    d.save(ROOT / "Contoso Freight - Operating commentary Nov 2026.docx")

    d = __import__("make_files_a").new_doc()
    banner(d, "Contoso Freight  /  Monthly business review  /  Decision log",
           "Decision log: review of 12 November 2026",
           "Chair: Andrea Costa, Chief Executive Officer  |  Kept by: Theo Marsh  |  Covers October 2026 results")
    d.add_heading("Decisions", level=2)
    table(d, ["ID", "Decision", "Owner", "Due", "Status at 12 Nov"], [
        ["D-30", "Pause hiring outside drivers until January", "Ben Clarke", "12 Nov 2026", "Closed"],
        ["D-31", "Approve Eagle Farm fit-out budget of AUD 1.2m", "Mei Tanaka", "12 Nov 2026", "Closed: approved"],
        ["D-32", "Renegotiate the fuel supply contract to include a price cap", "Daniel Brooks", "30 Nov 2026", "Open"],
        ["D-33", "Hire 25 drivers for Brisbane before Eagle Farm opens", "Ben Clarke", "15 Feb 2027", "Open"],
        ["D-34", "Decide the FieldOps renewal term: 24 or 36 months", "Hannah Moore", "9 Dec 2026", "Open"],
        ["D-35", "Present a recovery plan for rail volume at the Port of Brisbane", "Luis Ortega", "9 Dec 2026", "Open"],
    ], widths=[1.4, 7, 2.6, 2.4, 3])
    d.add_heading("Actions without an owner", level=2)
    table(d, ["ID", "Action", "Owner", "Note"], [
        ["A-12", "Bring overtime back to budget. October was AUD 0.6m over.", "To be confirmed", "Fleet Operations and People & Safety to agree who owns this before the next review."],
    ], widths=[1.4, 6, 2.6, 6])
    d.save(ROOT / "Contoso Freight - Decision log 12 Nov 2026.docx")


def month2():
    m2 = ROOT / "month-2"; m2.mkdir(parents=True, exist_ok=True)
    finance_pack(m2 / "Contoso Freight - Finance pack Dec 2026.xlsx", "December 2026", "14 January 2027", DEC_LINES,
        [["On-time delivery", "93.0%", "95.0%", "91.2%"], ["Fleet availability", "94.8%", "96.0%", "93.5%"],
         ["Lost-time injuries", 0, 0, 2], ["Overtime hours", "43,600", "25,500", "41,800"],
         ["Drivers hired against plan (D-33)", "18 of 25", "25 by 15 Feb 2027", "9 of 25"]],
        [["Revenue: Rail", -1100, "Port of Brisbane volumes recovering after the recovery plan started on 12 December.", "Luis Ortega"],
         ["Labour: overtime", -1000, "Third month over budget. 43,600 overtime hours against 25,500 budgeted.", "Ben Clarke (D-36). No update in the commentary."],
         ["Maintenance", -300, "12 of the 37 deferred services were done in December, adding about AUD 130k.", "Luis Ortega"],
         ["Fuel", -200, "Price cap of AUD 1.95 a litre applied from 15 December.", "Daniel Brooks"]],
        [["Scheduled services completed", 228, 4900, "Includes 12 of the 37 services deferred from November (about AUD 130k)"],
         ["Deferred services still outstanding", 25, 280, "Not yet spent. Due by 31 January 2027 (D-37)"]],
        "Finance note: 25 deferred services, about AUD 280k, are still to be done in January.")

    d = __import__("make_files_a").new_doc()
    banner(d, "Contoso Freight  /  Monthly business review  /  Operating commentary",
           "Operating commentary: December 2026",
           "For the review on 14 January 2027  |  Collected by: Theo Marsh, Business Operations Lead")
    d.add_heading("Network Planning: Mei Tanaka", level=2)
    bullets(d, ["Eagle Farm fit-out remains on budget. Opening date 1 March 2027 is unchanged."])
    d.add_heading("Fleet Operations: Luis Ortega", level=2)
    bullets(d, ["Rail recovery plan (D-35) was presented on 9 December and started on 12 December. Rail revenue gap narrowed from AUD 2.0m to AUD 1.1m.",
                "Deferred maintenance (D-37): 12 of 37 services done in December. The other 25 are booked for January.",
                "Fleet availability improved to 94.8%."])
    d.add_heading("People & Safety: Ben Clarke", level=2)
    bullets(d, ["Driver recruitment (D-33): 18 of 25 drivers hired. On track for 15 February 2027.",
                "No lost-time injuries in December."])
    d.add_heading("Procurement: Daniel Brooks", level=2)
    bullets(d, ["Fuel contract (D-32): price cap of AUD 1.95 a litre signed on 15 December for 12 months. Fuel was AUD 0.2m over budget, down from AUD 0.7m."])
    d.add_heading("Finance: Hannah Moore", level=2)
    bullets(d, ["FieldOps renewal (D-34): signed on 11 December for 36 months with a break clause at month 24.",
                "EBITDA was AUD 7.4m against a budget of AUD 9.6m, up from AUD 7.3m in November."])
    d.save(m2 / "Contoso Freight - Operating commentary Dec 2026.docx")


if __name__ == "__main__":
    ROOT.mkdir(parents=True, exist_ok=True)
    month1(); month2()
    for p in sorted(ROOT.rglob("*.*")):
        print(p.relative_to(ROOT), p.stat().st_size)
    import openpyxl
    for p in sorted(ROOT.rglob("*.xlsx")):
        ws = openpyxl.load_workbook(p)["Summary"]
        print(p.name, [(r[0].value, r[1].value, r[2].value, r[3].value) for r in ws.iter_rows(min_row=2) if r[0].value in ("Total revenue", "EBITDA", "Labour: overtime", "Maintenance")])
