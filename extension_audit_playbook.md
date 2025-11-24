# Extension Audit Playbook

Use this checklist whenever you need to identify and remove suspicious browser extensions. Adjust it to match the browser you are auditing.

## 1. Preparation

1. Confirm which browser(s) are in scope and note their version numbers.
2. Ensure you have permission to modify installed extensions for the user profile.
3. Create a restore point or export bookmarks/settings if policy requires it.
4. Open the browser's extension/add-on manager:
   - Chrome/Edge: `chrome://extensions`
   - Firefox: `about:addons`

## 2. Inventory Extensions

1. Toggle "Developer Mode" (Chrome/Edge) to expose ID, version, and source.
2. Export or screenshot the full list for evidence.
3. Capture these data points for each extension:
   - Name, ID, version
   - Installed date & source (web store, unpacked, enterprise policy)
   - Permissions requested
   - User/business justification

Log the details into the report template (see `reports/suspicious_extensions_report.md`).

## 3. Risk Assessment

1. Check web store ratings/reviews and note red flags (poor ratings, recent complaints).
2. Search for CVEs or threat intel mentioning the extension.
3. Inspect permissions (e.g., `"Read and change all your data on all websites"` is high risk).
4. Identify anomalies:
   - Duplicate functionality
   - Unpublished publisher or unknown source
   - Recently sideloaded unpacked extensions
5. Prioritize findings:
   - **Critical**: confirmed malicious, credential theft, crypto-miners.
   - **High**: over-privileged, suspicious network activity.
   - **Medium**: unused or outdated with known vulnerabilities.
   - **Low**: redundant but benign.

## 4. Remediation

1. Disable the extension first to test user impact.
2. Remove the extension entirely if it is malicious or unnecessary.
3. For enterprise-managed extensions, escalate through MDM/admin console.
4. Clear browser cache if the extension injected scripts.
5. Restart the browser and verify performance improvement.

## 5. Documentation & Handoff

1. Update the report with remediation actions, timestamps, and operator initials.
2. Capture before/after screenshots (store outside of this repo if sensitive).
3. Summarize the outcome and residual risks.
4. Answer the interview/reflection prompts:
   - How do malicious extensions harm users?
   - Which indicators would you watch for in the future?

## 6. Optional Enhancements

- Automate inventory exports using browser policies or management APIs.
- Integrate VirusTotal / CRXcavator scoring.
- Schedule periodic reviews and diff the extension list for unexpected installs.

