# Test Once, Comply Many

A case study and a small tool that check when one control test can support several security frameworks, and when it can't.

**Start here:** [read the case study](CASE_STUDY.md). A made-up company links 12 controls to 47 requirements in NIST 800-53, ISO 27001, SOC 2 and PCI DSS. It tested 11 of them, and only 24 links hold up.

## What the tool checks

A mapping shows that two requirements cover the same topic. For each one, the tool also asks:

| Question | If not |
| --- | --- |
| Did the test cover the systems in scope? | Partial or not reusable |
| Does the evidence fit the assessment's dates? | Partial or not reusable |
| Does the control meet the framework's own limit? | Not reusable |
| Was any extra evidence collected? | Partial |

It then lists what to fix, and shows every framework affected by a failed test.

## Try it

You need Python 3.9 or later. There is nothing to install.

```bash
python3 -m reuse_checker sample/as_found.json
```

To try your own data, copy that file and change the assessments and results. Don't publish real test results.

| Exit code | Meaning |
| --- | --- |
| 0 | Every link can be reused |
| 1 | At least one link cannot be fully reused |
| 2 | The input has an error |

## Where the mappings come from

The library in [controls.json](controls.json) has 12 controls. Each mapping has a `basis`:

| Basis | Meaning |
| --- | --- |
| `primary` | The NIST 800-53 Rev. 5 control that the library control is built on. |
| `crosswalk` | ISO 27001:2022 pairs from NIST's crosswalk, read through [Open Security Architecture](https://opensecurityarchitecture.org/frameworks/iso-27001-2022). |
| `third-party` | SOC 2 pairs from [Open Security Architecture's own analysis](https://opensecurityarchitecture.org/frameworks/soc2-tsc), not from the AICPA. |
| `standard` | Requirement number and limit checked against the text of PCI DSS v4.0.1. The choice to link it is mine. |
| `judgment` | My own mapping. |

Some links also list extra evidence under `also_needed`. For PCI DSS, it comes from the standard. For ISO 27001 and SOC 2, it is my judgment.

Requirements are described in my own words. Use the official documents for the exact text.

## Limits

- `REUSE` means the result can be used as evidence. It does not mean the requirement is met.
- SOC 2 A1.3 applies only if the report covers Availability.
- Each control has one mapping per framework. Real control libraries have many.
- ISO 27001, NIST 800-53 and SOC 2 mostly leave limits to the company, so only PCI DSS limits are built in.
- The 365-day evidence age is an assumption in the sample. Agree the real figure with your assessor.
- "Six months" is treated as 184 days, "three months" as 92 and "one month" as 30.

## Run the tests

```bash
python3 -m unittest
```
