"""Write the results as a Markdown report."""
from collections import Counter

from .evaluate import FAILED, NO_LINK, NOT_REUSABLE, NOT_TESTED, PARTIAL, REUSE

STATUSES = [REUSE, PARTIAL, NOT_REUSABLE, FAILED, NOT_TESTED]


def table(headers, rows):
    lines = ["| " + " | ".join(headers) + " |", "|" + " --- |" * len(headers)]
    lines += ["| " + " | ".join(str(c).replace("|", "\\|").replace("\n", " ") for c in row) + " |" for row in rows]
    return lines + [""]


def summary(rows, assessments):
    """Count links by framework. A link joins one test to one requirement."""
    body, total = [], Counter()
    for assessment in assessments:
        counts = Counter(r["status"] for r in rows if r["assessment"] is assessment and r["status"] != NO_LINK)
        total += counts
        body.append([assessment["name"], sum(counts.values())] + [counts[s] for s in STATUSES])
    body.append(["**Total**", sum(total.values())] + [total[s] for s in STATUSES])
    return table(["Assessment", "Links"] + [s.capitalize() for s in STATUSES], body)


def render(company, controls, assessments, rows):
    linked = [r for r in rows if r["status"] != NO_LINK]
    tested = {r["control"]["id"] for r in linked if r["status"] != NOT_TESTED}
    reused = sum(r["status"] == REUSE for r in linked)
    lines = ["# Test reuse report", "", f"**Company:** {company}", "",
             f"**{len(tested)} tests** were run. On paper, the control library makes **{len(linked)} links** to requirements "
             f"across {len(assessments)} assessments. The results fully support **{reused}** of those links.", "",
             "REUSE means the result can be used as evidence. It does not mean the requirement is met.", "",
             "## Summary", ""]
    lines += summary(rows, assessments)
    lines += ["## By control", ""]
    body = []
    for control in controls:
        cells = [f"{r['link']['ref']}: {r['status']}" if r["link"] else NO_LINK
                 for r in rows if r["control"] is control]
        body.append([f"{control['id']} {control['title']}"] + cells)
    lines += table(["Control"] + [a["name"] for a in assessments], body)

    work = [(f"{r['control']['id']} {r['control']['title']}", f"{r['assessment']['name']}: {r['link']['ref']}",
             r["status"], "; ".join(r["reasons"])) for r in linked if r["reasons"]]
    if work:
        lines += ["## What stops reuse", ""] + table(["Control", "Requirement", "Result", "What to do"], work)
    for status, heading, note in (
            (FAILED, "Failed tests", "One failed test affects every framework that relies on it."),
            (NOT_TESTED, "Not tested", "There is no evidence for these requirements.")):
        found = {}
        for r in linked:
            if r["status"] == status:
                name = f"{r['control']['id']} {r['control']['title']}"
                found.setdefault(name, []).append(f"{r['assessment']['name']}: {r['link']['ref']}")
        if found:
            lines += [f"## {heading}", "", note, ""]
            lines += table(["Control", "Requirements affected"], [(k, "; ".join(v)) for k, v in found.items()])
    return "\n".join(lines).rstrip() + "\n"
