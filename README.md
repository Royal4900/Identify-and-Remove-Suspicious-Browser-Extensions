# Cyber Security 

## Identify and Remove Suspicious Browser Extensions

This mini project walks through Task 7 of the internship brief: spotting and removing potentially harmful browser extensions. It structures the work into a simple playbook plus a sample investigation report so you can document what you find on any workstation.

### Contents

- `README.md` – project overview and workflow.
- `docs/extension_audit_playbook.md` – detailed checklist and guidance.
- `reports/suspicious_extensions_report.md` – template + sample findings.

### Quick Start

1. Follow the checklist in `docs/extension_audit_playbook.md` on the target browser (Chrome, Firefox, Edge, etc.).
2. Log every extension you review in `reports/suspicious_extensions_report.md`.
3. Remove or disable the flagged extensions directly in the browser, then update the report with remediation details.
4. Archive the completed report with screenshots/logs as needed.

### Tools You Need

- Any modern web browser with access to its extension/add-on manager.
- Optional: vendor documentation or community reputation sites (Chrome Web Store, Mozilla Add-ons, VirusTotal, etc.).

### Outcome

By following this repository you will:

- Maintain an auditable record of all installed extensions.
- Explain why specific extensions are considered risky.
- Track the remediation actions taken (disable/remove/update).
- Answer the interview prompts included in the internship guide.

Feel free to extend the report template or add automation (for example, scripts that export Chrome extension inventories) as you iterate on the task. Contributions are welcome.

