# Case study: when does "test once, comply many" work?

**In short:** a made-up payments company linked 12 controls to 47 requirements across four security assessments. It tested 11 of those controls, and only 24 links held up. Redesigning the tests and adding the missing one raised that to 43.

Harborline Pay is fictional, and so are its results. The framework thresholds are real.

## The problem

Harborline Pay faces four assessments: NIST 800-53, ISO 27001, SOC 2 Type 2 and PCI DSS. Each one asks about access reviews, patching, logging and similar topics. Testing the same control four times wastes effort, so the company built one control library and mapped each control to all four frameworks.

The mapping was reasonable. The mistake was treating a mapping as proof. A mapping says two requirements cover the same topic. It doesn't say that one test satisfies both.

## What the check found

Each test result was compared with what every framework needs:

| Assessment | Links | Reuse | Partial | Not reusable | Failed | Not tested |
| --- | --- | --- | --- | --- | --- | --- |
| NIST 800-53 self-assessment | 12 | 9 | 0 | 1 | 1 | 1 |
| ISO 27001:2022 audit | 12 | 8 | 1 | 1 | 1 | 1 |
| SOC 2 Type 2 report | 12 | 6 | 3 | 1 | 1 | 1 |
| PCI DSS 4.0.1 assessment | 11 | 1 | 2 | 6 | 1 | 1 |
| **Total** | 47 | 24 | 6 | 9 | 4 | 4 |

PCI DSS had the most trouble: only 1 of its 11 links could be fully reused. There were five reasons, across all four frameworks:

| Reason | Example |
| --- | --- |
| **Limits differ** | Access was reviewed yearly. PCI DSS 7.2.4 expects at least every six months. |
| **Systems differ** | MFA was tested on production and corporate systems, but not the cardholder systems PCI DSS covers. |
| **Dates differ** | Password settings were checked on one day. SOC 2 Type 2 looks at the whole period. |
| **Evidence is too old** | The incident exercise took place before every assessment's window. |
| **One framework asks for more** | Change approvals were sampled, but PCI DSS 6.5.1 also asks about security impact and back-out steps. |

## What changed

Harborline Pay redesigned the tests before the next cycle:

1. **Use the strictest limit.** Reviewing access every six months satisfies PCI DSS and the frameworks that set no number.
2. **Test all the systems at once.** Each sample covers production, corporate and cardholder systems where they are in scope.
3. **Test across the period.** Ongoing controls are sampled over the full SOC 2 period instead of on one day.
4. **Collect the extras together.** The evidence request includes everything each framework needs. For example, the backup restore is now part of a wider recovery plan test, which SOC 2 A1.3 looks for.
5. **Fill the gap.** Supplier reviews had not been tested at all, so they were added.

The strictest limit isn't always the right choice. Daily log review across every system may cost more than it saves. A company can also keep the stricter rule for cardholder systems and test those separately.

## The result

| Assessment | Links | Reuse | Partial | Not reusable | Failed | Not tested |
| --- | --- | --- | --- | --- | --- | --- |
| NIST 800-53 self-assessment | 12 | 11 | 0 | 0 | 1 | 0 |
| ISO 27001:2022 audit | 12 | 11 | 0 | 0 | 1 | 0 |
| SOC 2 Type 2 report | 12 | 11 | 0 | 0 | 1 | 0 |
| PCI DSS 4.0.1 assessment | 11 | 10 | 0 | 0 | 1 | 0 |
| **Total** | 47 | 43 | 0 | 0 | 4 | 0 |

One more test was run, and 19 more links held up. The four that remain all come from one failed test: access for people who left was not removed on time.

That is the other side of reuse. A shared control that passes helps four assessments. A shared control that fails hurts all four, so shared controls deserve the most attention.

## Lessons

- A mapping shows where to look for reuse. It doesn't prove reuse.
- Check scope, dates, limits and extra evidence before relying on a shared test.
- Design tests for the strictest framework first. Adding evidence later is harder.
- Report shared failures once, but show every framework they affect.

## Limits of this case study

- The company and results were invented to show common problems. The improvement is an illustration, not a benchmark.
- It counts links, not hours or cost saved.
- Reusable evidence doesn't mean a requirement is met. Most requirements need more than one control, and the assessor decides what to accept.

See the full reports: [as found](sample/as_found.md) and [redesigned](sample/redesigned.md).
