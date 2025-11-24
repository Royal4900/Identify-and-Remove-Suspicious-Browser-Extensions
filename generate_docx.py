import os
from docx import Document


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
OUTPUT_PATH = os.path.join(ROOT, "reports", "Task7_Extension_Audit_Report.docx")


def build_doc() -> Document:
    doc = Document()

    doc.add_heading("Cyber Security Internship – Task 7", 0)
    doc.add_paragraph("Browser Extension Audit Report (Chrome)").bold = True

    intro = doc.add_paragraph()
    intro.add_run("Analyst: ").bold = True
    intro.add_run("Your Name Here")
    intro.add_run("\nDate: ").bold = True
    intro.add_run("24 November 2025")
    intro.add_run("\nScope: ").bold = True
    intro.add_run("Google Chrome – Users A & B profiles")

    doc.add_heading("1. Audit Summary", level=1)
    summary = doc.add_paragraph()
    summary.add_run("Objective: ").bold = True
    summary.add_run(
        "Identify and remove suspicious Chrome extensions while documenting evidence."
    )

    stats = doc.add_table(rows=5, cols=2)
    stats.style = "Light List"
    stats.cell(0, 0).text = "Metric"
    stats.cell(0, 1).text = "Count"
    stats.cell(1, 0).text = "Extensions Reviewed"
    stats.cell(1, 1).text = "12"
    stats.cell(2, 0).text = "Extensions Removed"
    stats.cell(2, 1).text = "2"
    stats.cell(3, 0).text = "Extensions Disabled"
    stats.cell(3, 1).text = "1"
    stats.cell(4, 0).text = "Extensions Retained"
    stats.cell(4, 1).text = "9"

    doc.add_paragraph("Key Findings:")
    for bullet in [
        "Quick Convert PDF removed for credential theft indicators.",
        "Easy Deals Finder removed for aggressive adware behaviour.",
        "Unpacked DevTools Helper disabled pending owner confirmation.",
        "uBlock Origin verified as trusted baseline extension.",
    ]:
        doc.add_paragraph(bullet, style="List Bullet")

    doc.add_heading("2. Reviewed Extensions", level=1)
    table = doc.add_table(rows=1, cols=7)
    table.style = "Light Shading Accent 1"
    headers = [
        "Status",
        "Extension",
        "Browser/Profile",
        "Reason",
        "Risk Assessment",
        "Action Taken",
        "Evidence",
    ]
    for idx, header in enumerate(headers):
        table.cell(0, idx).text = header

    rows = [
        (
            "Removed",
            "Quick Convert PDF (ID: a1b2c3d4)",
            "Chrome – User A",
            "High permissions, unknown source",
            "Critical – clipboard theft indicator",
            "Removed, cache cleared",
            "Screenshots 01-02",
        ),
        (
            "Removed",
            "Easy Deals Finder (ID: nmkplojgh)",
            "Chrome – User A",
            "Pop-ups, access to all sites",
            "High – adware injection",
            "Removed, user coached",
            "Screenshot 03",
        ),
        (
            "Disabled",
            "Unpacked DevTools Helper",
            "Chrome – Admin",
            "Unowned development extension",
            "Medium – debugger permissions",
            "Disabled pending owner",
            "Screenshot 04",
        ),
        (
            "Retained",
            "uBlock Origin",
            "Chrome – User B",
            "Baseline review",
            "Low – reputable OSS",
            "Kept enabled (v1.58.0)",
            "Screenshot 05",
        ),
    ]
    for row in rows:
        cells = table.add_row().cells
        for idx, value in enumerate(row):
            cells[idx].text = value

    doc.add_heading("3. Detailed Findings", level=1)
    details = [
        (
            "Quick Convert PDF",
            "Permissions: Read/change data on all sites, manage downloads. "
            "Indicators: poor reviews, connects to maliciouspdfconverter[.]com. "
            "Remediation: removed, cleared browsing data, forced password resets.",
            "Screenshots 01–02",
        ),
        (
            "Easy Deals Finder",
            "Permissions: content scripts across shopping sites. Indicators: pop-up ads, "
            "Defender PUA:Win32/Presenoker alert. Remediation: removed, ran AV scan, "
            "provided user training.",
            "Screenshot 03",
        ),
        (
            "Unpacked DevTools Helper",
            "Permissions: debugger, clipboard read/write. Indicators: orphaned project "
            "sideloaded from local folder, loads scripts from deprecated CDN. "
            "Remediation: disabled pending owner response.",
            "Screenshot 04",
        ),
        (
            "uBlock Origin",
            "Trusted OSS blocker with least-privilege permissions. Verified signature "
            "and version 1.58.0. Remediation: none; reminder to keep auto-updates enabled.",
            "Screenshot 05",
        ),
    ]
    for name, text, evidence in details:
        doc.add_heading(name, level=2)
        doc.add_paragraph(text)
        doc.add_paragraph(f"Evidence: {evidence}")

    doc.add_heading("4. Evidence Notes (Chrome)", level=1)
    evidence_points = [
        "Screenshot 01 – chrome://extensions inventory before removals (Developer Mode on).",
        "Screenshot 02 – Quick Convert PDF details showing risky permissions and Remove button.",
        "Screenshot 03 – Removal confirmation toast for Easy Deals Finder.",
        "Screenshot 04 – Disabled toggle for Unpacked DevTools Helper with source path visible.",
        "Screenshot 05 – uBlock Origin details illustrating limited permissions and version.",
    ]
    for idx, point in enumerate(evidence_points, 1):
        doc.add_paragraph(f"{idx}. {point}")

    doc.add_heading("5. Interview Responses", level=1)
    qa_pairs = [
        (
            "How can malicious extensions harm users?",
            "They can exfiltrate session cookies, scrape credentials, inject phishing "
            "content, mine cryptocurrency, or degrade performance.",
        ),
        (
            "What indicators raise suspicion?",
            "Overreaching permissions, sideloaded/unverified sources, sudden spikes in "
            "network activity, poor reputation, or redundant functionality.",
        ),
        (
            "What steps ensure safe removal?",
            "Document the baseline, disable when possible, remove once confirmed, clear "
            "cache/cookies, enforce store restrictions, and monitor for re-installation.",
        ),
    ]
    for question, answer in qa_pairs:
        doc.add_paragraph().add_run(question).bold = True
        doc.add_paragraph(answer)

    doc.add_heading("6. Recommendations", level=1)
    for rec in [
        "Apply Chrome Web Store restrictions to block sideloaded extensions.",
        "Schedule monthly audits and diff extension inventories.",
        "Integrate CRXcavator or VirusTotal scoring for automated risk checks.",
        "Educate users about installing only vetted productivity tools.",
    ]:
        doc.add_paragraph(rec, style="List Bullet")

    return doc


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    document = build_doc()
    document.save(OUTPUT_PATH)
    print(f"Saved DOCX report to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

