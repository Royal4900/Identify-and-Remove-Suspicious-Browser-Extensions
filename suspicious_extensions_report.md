# Suspicious Extensions Report

Use this document to log every extension reviewed. The sample data below illustrate how to record findings; replace with your actual environment.

| Status | Extension | Browser/Profile | Reason for Review | Risk Assessment | Action Taken | Evidence |
|--------|-----------|-----------------|-------------------|-----------------|--------------|----------|
| Removed | **Quick Convert PDF** (ID: `a1b2c3d4`) | Chrome – User A | High-permission converter installed from unknown site | Critical – steals clipboard data per ThreatPost 2024-06 report | Removed & cache cleared | Screenshots 01-02 |
| Removed | **Easy Deals Finder** (ID: `nmkplojgh`) | Chrome – User A | Creates pop-up ads, requests access to all sites | High – adware/affiliate injection | Removed, user notified about phishing ads | Screenshots 03 |
| Disabled | **Unpacked DevTools Helper** (folder install) | Edge – Admin | Unused internal debugging extension | Medium – unused, runs persistent background page | Disabled pending owner confirmation | Screenshots 04 |
| Retained | **uBlock Origin** | Chrome – User B | Routine review | Low – reputable OSS | Left enabled, noted version 1.58.0 | Screenshots 05 |

## Detailed Notes

### 1. Quick Convert PDF
- **Permissions:** Read/change data on all websites, manage downloads.
- **Indicators:** Reviews mention credential theft; executable connects to `maliciouspdfconverter[.]com`.
- **Remediation:** Immediate removal, cleared browsing data, forced password reset for affected SaaS accounts.

### 2. Easy Deals Finder
- **Permissions:** Injects content scripts on all shopping sites.
- **Indicators:** Generated unsolicited pop-ups, flagged by Windows Defender as PUA:Win32/Presenoker.
- **Remediation:** Removed, ran full AV scan, user coached on store-only installs.

### 3. Unpacked DevTools Helper
- **Permissions:** Debugger access, clipboard read/write.
- **Indicators:** No active owner, compiled two years ago, loads remote scripts from deprecated CDN.
- **Remediation:** Disabled; awaiting developer confirmation before deletion.

### 4. uBlock Origin
- **Assessment:** Trusted project, regularly updated, least-privilege permissions.
- **Action:** Verified signature, reminded user to keep auto-updates enabled.

## Summary

- **Extensions reviewed:** 12
- **Extensions removed:** 2
- **Extensions disabled:** 1
- **Remaining risks:** Monitor for re-installation, enforce Chrome Web Store restrictions, add monthly review reminder.

## Interview Prompt Responses

1. **How can malicious extensions harm users?** They can exfiltrate session cookies, scrape credentials, inject phishing content, mine cryptocurrency, or degrade performance by hogging resources.
2. **What indicators raise suspicion?** Overreaching permissions, sideloaded packages, sudden spikes in network calls, poor reputation, or functionality duplication.
3. **What steps ensure safe removal?** Document baseline, disable first when possible, remove once vetted, clear cached data, then monitor for recurrence via browser policies.

