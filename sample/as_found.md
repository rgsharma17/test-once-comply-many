# Test reuse report

**Company:** Harborline Pay (fictional)

**11 tests** were run. On paper, the control library makes **47 links** to requirements across 4 assessments. The results fully support **24** of those links.

REUSE means the result can be used as evidence. It does not mean the requirement is met.

## Summary

| Assessment | Links | Reuse | Partial | Not reusable | Failed | Not tested |
| --- | --- | --- | --- | --- | --- | --- |
| NIST 800-53 self-assessment | 12 | 9 | 0 | 1 | 1 | 1 |
| ISO 27001:2022 audit | 12 | 8 | 1 | 1 | 1 | 1 |
| SOC 2 Type 2 report | 12 | 6 | 3 | 1 | 1 | 1 |
| PCI DSS 4.0.1 assessment | 11 | 1 | 2 | 6 | 1 | 1 |
| **Total** | 47 | 24 | 6 | 9 | 4 | 4 |

## By control

| Control | NIST 800-53 self-assessment | ISO 27001:2022 audit | SOC 2 Type 2 report | PCI DSS 4.0.1 assessment |
| --- | --- | --- | --- | --- |
| TC-01 Multi-factor authentication | IA-2: REUSE | A.8.5: REUSE | CC6.1: PARTIAL | 8.4.2: NOT REUSABLE |
| TC-02 User access review | AC-2: REUSE | A.5.18: REUSE | CC6.3: REUSE | 7.2.4: NOT REUSABLE |
| TC-03 Leaver access removal | PS-4: FAILED | A.5.18: FAILED | CC6.2: FAILED | 8.2.5: FAILED |
| TC-04 Password settings | IA-5: REUSE | A.5.17: REUSE | CC6.1: PARTIAL | 8.3.6: NOT REUSABLE |
| TC-05 Critical patching | SI-2: REUSE | A.8.8: REUSE | CC7.1: REUSE | 6.3.3: NOT REUSABLE |
| TC-06 Internal vulnerability scans | RA-5: REUSE | A.8.8: REUSE | CC7.1: REUSE | 11.3.1: REUSE |
| TC-07 Security log review | AU-6: REUSE | A.8.15: PARTIAL | CC7.2: REUSE | 10.4.1: NOT REUSABLE |
| TC-08 Change approval | CM-3: REUSE | A.8.32: REUSE | CC8.1: REUSE | 6.5.1: PARTIAL |
| TC-09 Backup restore test | CP-9: REUSE | A.8.13: REUSE | A1.3: PARTIAL | - |
| TC-10 Incident response exercise | IR-3: NOT REUSABLE | A.5.24: NOT REUSABLE | CC7.4: NOT REUSABLE | 12.10.2: NOT REUSABLE |
| TC-11 Security awareness training | AT-2: REUSE | A.6.3: REUSE | CC1.4: REUSE | 12.6.3: PARTIAL |
| TC-12 Supplier security review | SR-6: NOT TESTED | A.5.22: NOT TESTED | CC9.2: NOT TESTED | 12.8.4: NOT TESTED |

## What stops reuse

| Control | Requirement | Result | What to do |
| --- | --- | --- | --- |
| TC-01 Multi-factor authentication | SOC 2 Type 2 report: CC6.1 | PARTIAL | evidence covers only 2026-08-12; test the whole period 2025-10-01 to 2026-09-30 |
| TC-01 Multi-factor authentication | PCI DSS 4.0.1 assessment: 8.4.2 | NOT REUSABLE | extend the test to: cardholder |
| TC-02 User access review | PCI DSS 4.0.1 assessment: 7.2.4 | NOT REUSABLE | tighten the control: the framework expects reviews at least every six months, and the result is 365 |
| TC-04 Password settings | SOC 2 Type 2 report: CC6.1 | PARTIAL | evidence covers only 2026-08-12; test the whole period 2025-10-01 to 2026-09-30 |
| TC-04 Password settings | PCI DSS 4.0.1 assessment: 8.3.6 | NOT REUSABLE | tighten the control: the framework expects at least 12 characters, and the result is 10 |
| TC-05 Critical patching | PCI DSS 4.0.1 assessment: 6.3.3 | NOT REUSABLE | tighten the control: the framework expects critical patches within one month, and the result is 45 |
| TC-07 Security log review | ISO 27001:2022 audit: A.8.15 | PARTIAL | extend the test to: corporate |
| TC-07 Security log review | PCI DSS 4.0.1 assessment: 10.4.1 | NOT REUSABLE | tighten the control: the framework expects reviews at least daily, and the result is 7 |
| TC-08 Change approval | PCI DSS 4.0.1 assessment: 6.5.1 | PARTIAL | also collect the reason, security impact, testing and back-out steps for each sampled change |
| TC-09 Backup restore test | SOC 2 Type 2 report: A1.3 | PARTIAL | also collect a test of the wider recovery plan, not only a backup restore |
| TC-10 Incident response exercise | NIST 800-53 self-assessment: IR-3 | NOT REUSABLE | evidence from 2025-06-15 is too old; repeat on or after 2025-10-20 |
| TC-10 Incident response exercise | ISO 27001:2022 audit: A.5.24 | NOT REUSABLE | evidence from 2025-06-15 is too old; repeat on or after 2025-10-20; also collect the approved incident plan, with roles and procedures |
| TC-10 Incident response exercise | SOC 2 Type 2 report: CC7.4 | NOT REUSABLE | evidence is outside the period 2025-10-01 to 2026-09-30 |
| TC-10 Incident response exercise | PCI DSS 4.0.1 assessment: 12.10.2 | NOT REUSABLE | evidence from 2025-06-15 is too old; repeat on or after 2025-11-16; also collect coverage of every plan element listed in 12.10.1 |
| TC-11 Security awareness training | PCI DSS 4.0.1 assessment: 12.6.3 | PARTIAL | also collect yearly policy acknowledgment, and use of more than one training method |

## Failed tests

One failed test affects every framework that relies on it.

| Control | Requirements affected |
| --- | --- |
| TC-03 Leaver access removal | NIST 800-53 self-assessment: PS-4; ISO 27001:2022 audit: A.5.18; SOC 2 Type 2 report: CC6.2; PCI DSS 4.0.1 assessment: 8.2.5 |

## Not tested

There is no evidence for these requirements.

| Control | Requirements affected |
| --- | --- |
| TC-12 Supplier security review | NIST 800-53 self-assessment: SR-6; ISO 27001:2022 audit: A.5.22; SOC 2 Type 2 report: CC9.2; PCI DSS 4.0.1 assessment: 12.8.4 |
