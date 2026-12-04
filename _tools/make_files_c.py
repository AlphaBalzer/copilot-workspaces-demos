"""Generate the fictional sample files for Demo C: contract exception review."""
from pathlib import Path
from docx.shared import Pt, Cm
from make_files_a import new_doc, table, BLUE, GREY, NAVY

ROOT = Path(__file__).resolve().parents[1] / "03-contract-exception-review" / "sample-files"
FICTION = ("Fictional demo file. Contoso Freight, Northwind Energy and every person, clause and figure in this "
           "document are invented for the Copilot Workspaces demo kit. This is not legal advice or a usable contract.")


def banner(d, kicker, title, meta):
    p = d.add_paragraph(); r = p.add_run(kicker.upper())
    r.font.name = "Consolas"; r.font.size = Pt(9); r.font.color.rgb = BLUE; r.bold = True
    d.add_heading(title, level=1)
    p = d.add_paragraph(); r = p.add_run(meta); r.font.size = Pt(9.5); r.font.color.rgb = GREY
    p = d.add_paragraph(); r = p.add_run(FICTION); r.italic = True; r.font.size = Pt(8.5); r.font.color.rgb = GREY


def clause(d, num, heading, text):
    p = d.add_paragraph()
    r = p.add_run(f"{num}  {heading}"); r.bold = True; r.font.color.rgb = NAVY
    p.paragraph_format.space_after = Pt(2)
    p = d.add_paragraph(text); p.paragraph_format.left_indent = Cm(1.0)


def playbook():
    d = new_doc()
    banner(d, "Contoso Freight  /  Legal  /  Clause playbook",
           "Approved clause playbook: fuel supply agreements",
           "Owner: Grace Liu, Senior Legal Counsel  |  Version 4, approved 1 July 2026  |  Applies to all diesel supply agreements")
    d.add_heading("How to use this playbook", level=2)
    d.add_paragraph("Compare each clause in a supplier's draft with the approved position. If the wording differs, "
                    "check whether it is within the acceptable fallback. Only the person named in 'Who can accept' "
                    "may agree a fallback. Anything outside the fallback is an exception and must go to counsel.")
    table(d, ["Clause", "Topic", "Approved position", "Acceptable fallback", "Who can accept the fallback", "Escalate to counsel if"], [
        ["4.1", "Price", "Terminal Gate Price on the day of delivery, less at least AUD 0.03 per litre", "None", "-", "Discount below AUD 0.03 per litre"],
        ["4.2", "Price cap", "Fixed cap for the whole Initial Term. Supplier has no right to change it.", "None", "-", "Any right for the supplier to change the cap"],
        ["5.1", "Minimum purchase", "No minimum purchase. Forecasts are not binding.", "Take-or-pay of up to 80% of Forecast Volume, with a business reason from procurement", "Commercial Counsel", "Take-or-pay above 80%, or no business reason"],
        ["5.2", "Forecast Volume", "As agreed by procurement", "-", "Procurement Lead", "-"],
        ["8.3", "Payment terms", "45 days from the end of the month of invoice", "30 days from invoice date", "Procurement Lead", "Less than 30 days"],
        ["9.4", "Delivery window", "Delivery within a 2-hour window agreed with each depot", "Up to a 3-hour window, with Fleet Operations' agreement", "Procurement Lead", "Window longer than 3 hours"],
        ["11.1", "Supplier liability cap", "At least AUD 10,000,000", "At least AUD 5,000,000", "Senior Legal Counsel only", "Cap below AUD 5,000,000"],
        ["11.2", "Contaminated fuel", "Claims for contaminated or off-specification fuel are not capped", "None", "-", "Any cap on these claims"],
        ["12.1", "Insurance", "Product liability insurance of at least AUD 20,000,000", "None", "-", "Lower cover"],
        ["14.1", "Initial Term", "12 months", "24 months", "Commercial Counsel", "Longer than 24 months"],
        ["14.2", "Renewal", "No automatic renewal", "Renewal only if Contoso opts in, in writing, at least 90 days before the term ends", "Commercial Counsel", "Any automatic renewal, including renewal unless notice is given"],
        ["17.1", "Governing law", "Queensland", "New South Wales or Victoria", "Commercial Counsel", "Any other law"],
    ], widths=[1.1, 2.2, 4.0, 3.8, 2.4, 3.3])
    d.save(ROOT / "Contoso Freight - Clause playbook (fuel supply).docx")


V1 = {
    "4.1": ("Price", "The Price for each litre of diesel delivered is the Terminal Gate Price published on the day of delivery, less AUD 0.04 per litre."),
    "4.2": ("Price cap", "The Price shall not exceed AUD 1.95 per litre during the Initial Term, save that the Supplier may increase this cap by written notice where its supply costs increase by more than 5% in any quarter."),
    "5.1": ("Minimum purchase", "The Customer shall purchase at least 90% of the Forecast Volume in each quarter. If the Customer purchases less, the Customer shall pay the Supplier the Price for the shortfall."),
    "5.2": ("Forecast Volume", "The Forecast Volume is 14,000,000 litres per quarter."),
    "8.3": ("Payment", "The Customer shall pay each invoice within 30 days of the invoice date."),
    "9.4": ("Delivery window", "The Supplier shall deliver within a 2-hour window agreed in advance with each depot."),
    "11.1": ("Limitation of liability", "The Supplier's total liability under or in connection with this Agreement is limited to AUD 1,000,000."),
    "11.2": ("Claims covered by the limit", "The limit in clause 11.1 applies to all claims, including claims arising from contaminated or off-specification fuel."),
    "12.1": ("Insurance", "The Supplier shall hold product liability insurance of at least AUD 20,000,000 for the term of this Agreement."),
    "14.1": ("Initial Term", "This Agreement starts on 1 January 2027 and continues for 12 months (the Initial Term)."),
    "14.2": ("Renewal", "This Agreement renews automatically for successive 12-month terms unless either party gives at least 30 days' written notice before the end of the current term."),
    "17.1": ("Governing law", "This Agreement is governed by the laws of New South Wales."),
}
V2 = dict(V1)
V2.update({
    "4.2": ("Price cap", "The Price shall not exceed AUD 1.95 per litre during the Initial Term."),
    "5.1": ("Minimum purchase", "The Customer shall purchase at least 80% of the Forecast Volume in each quarter. If the Customer purchases less, the Customer shall pay the Supplier the Price for the shortfall."),
    "9.4": ("Delivery window", "The Supplier shall deliver within a 6-hour window agreed in advance with each depot."),
    "11.1": ("Limitation of liability", "The Supplier's total liability under or in connection with this Agreement is limited to AUD 5,000,000."),
    "14.2": ("Renewal", "This Agreement renews automatically for successive 12-month terms unless either party gives at least 90 days' written notice before the end of the current term."),
})


def agreement(path, version, date, cover):
    d = new_doc()
    banner(d, "Northwind Energy  /  Fuel supply agreement  /  " + version,
           f"Diesel supply agreement: Northwind Energy and Contoso Freight ({version})",
           f"Supplier's draft sent {date}  |  From: Tom Hale, Commercial Manager, Northwind Energy  |  To: Daniel Brooks, Procurement Lead, Contoso Freight")
    d.add_heading("Cover note from Northwind Energy", level=2)
    for line in cover:
        d.add_paragraph(line)
    d.add_heading("Parties", level=2)
    d.add_paragraph("Northwind Energy Pty Ltd (the Supplier) and Contoso Freight Pty Ltd (the Customer).")
    d.add_heading("Clauses", level=2)
    p = d.add_paragraph(); r = p.add_run("Clauses not shown below are the same as Contoso Freight's standard fuel supply template."); r.italic = True; r.font.color.rgb = GREY
    data = V1 if version == "redline v1" else V2
    sections = [("4", "Price", ["4.1", "4.2"]), ("5", "Volume", ["5.1", "5.2"]), ("8", "Invoicing and payment", ["8.3"]),
                ("9", "Delivery", ["9.4"]), ("11", "Liability", ["11.1", "11.2"]), ("12", "Insurance", ["12.1"]),
                ("14", "Term", ["14.1", "14.2"]), ("17", "General", ["17.1"])]
    for num, title, keys in sections:
        d.add_heading(f"{num}. {title}", level=3)
        for k in keys:
            h, t = data[k]
            clause(d, k, h, t)
    d.save(path)


if __name__ == "__main__":
    (ROOT / "round-2").mkdir(parents=True, exist_ok=True)
    playbook()
    agreement(ROOT / "Northwind Energy - Fuel supply agreement redline v1.docx", "redline v1", "27 November 2026", [
        "Daniel, please find our draft of the diesel supply agreement for 2027, based on your template with our changes. "
        "We have confirmed the AUD 1.95 per litre price cap you asked for. We look forward to signing before 20 December.",
        "Tom Hale"])
    agreement(ROOT / "round-2" / "Northwind Energy - Fuel supply agreement redline v2.docx", "redline v2", "11 December 2026", [
        "Daniel, thank you for Leila's comments. In this version we have changed clauses 4.2, 5.1, 11.1 and 14.2 in response. "
        "We have accepted your other positions. We would like to sign by 20 December.",
        "Tom Hale"])
    for p in sorted(ROOT.rglob("*.docx")):
        print(p.relative_to(ROOT), p.stat().st_size)
