# Test reuse report

**Company:** Harborline Pay (fictional)

**12 tests** were run. On paper, the control library makes **47 links** to requirements across 4 assessments. The results fully support **43** of those links.

REUSE means the result can be used as evidence. It does not mean the requirement is met.

## Summary

| Assessment | Links | Reuse | Partial | Not reusable | Failed | Not tested |
| --- | --- | --- | --- | --- | --- | --- |
| NIST 800-53 self-assessment | 12 | 11 | 0 | 0 | 1 | 0 |
| ISO 27001:2022 audit | 12 | 11 | 0 | 0 | 1 | 0 |
| SOC 2 Type 2 report | 12 | 11 | 0 | 0 | 1 | 0 |
| PCI DSS 4.0.1 assessment | 11 | 10 | 0 | 0 | 1 | 0 |
| **Total** | 47 | 43 | 0 | 0 | 4 | 0 |

## By control

| Control | NIST 800-53 self-assessment | ISO 27001:2022 audit | SOC 2 Type 2 report | PCI DSS 4.0.1 assessment |
| --- | --- | --- | --- | --- |
| TC-01 Multi-factor authentication | IA-2: REUSE | A.8.5: REUSE | CC6.1: REUSE | 8.4.2: REUSE |
| TC-02 User access review | AC-2: REUSE | A.5.18: REUSE | CC6.3: REUSE | 7.2.4: REUSE |
| TC-03 Leaver access removal | PS-4: FAILED | A.5.18: FAILED | CC6.2: FAILED | 8.2.5: FAILED |
| TC-04 Password settings | IA-5: REUSE | A.5.17: REUSE | CC6.1: REUSE | 8.3.6: REUSE |
| TC-05 Critical patching | SI-2: REUSE | A.8.8: REUSE | CC7.1: REUSE | 6.3.3: REUSE |
| TC-06 Internal vulnerability scans | RA-5: REUSE | A.8.8: REUSE | CC7.1: REUSE | 11.3.1: REUSE |
| TC-07 Security log review | AU-6: REUSE | A.8.15: REUSE | CC7.2: REUSE | 10.4.1: REUSE |
| TC-08 Change approval | CM-3: REUSE | A.8.32: REUSE | CC8.1: REUSE | 6.5.1: REUSE |
| TC-09 Backup restore test | CP-9: REUSE | A.8.13: REUSE | A1.3: REUSE | - |
| TC-10 Incident response exercise | IR-3: REUSE | A.5.24: REUSE | CC7.4: REUSE | 12.10.2: REUSE |
| TC-11 Security awareness training | AT-2: REUSE | A.6.3: REUSE | CC1.4: REUSE | 12.6.3: REUSE |
| TC-12 Supplier security review | SR-6: REUSE | A.5.22: REUSE | CC9.2: REUSE | 12.8.4: REUSE |

## Failed tests

One failed test affects every framework that relies on it.

| Control | Requirements affected |
| --- | --- |
| TC-03 Leaver access removal | NIST 800-53 self-assessment: PS-4; ISO 27001:2022 audit: A.5.18; SOC 2 Type 2 report: CC6.2; PCI DSS 4.0.1 assessment: 8.2.5 |
