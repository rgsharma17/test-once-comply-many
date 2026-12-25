"""Decide where each test result can be reused.

A result supports a requirement only if it covers the right systems and dates,
meets the framework's own limits, and leaves out nothing the framework asks for.
"""
from datetime import date, timedelta

REUSE, PARTIAL, NOT_REUSABLE = "REUSE", "PARTIAL", "NOT REUSABLE"
FAILED, NOT_TESTED, NO_LINK = "FAILED", "NOT TESTED", "-"


def load_company(data, controls):
    """Check the company file and turn its dates into date objects."""
    known = {c["id"]: c for c in controls}
    frameworks = {f for c in controls for f in c["maps"]}
    assessments, results = [], {}
    for item in data["assessments"]:
        item = dict(item)
        if item["id"] not in frameworks:
            raise ValueError(f"unknown framework {item['id']}")
        if item["id"] in {a["id"] for a in assessments}:
            raise ValueError(f"{item['id']} is listed twice")
        if not item["scope"]:
            raise ValueError(f"{item['id']} has no scope")
        dates = ("period_start", "period_end") if "period_start" in item else ("date",)
        for key in dates:
            item[key] = date.fromisoformat(item[key])
        if len(dates) == 2 and item["period_start"] > item["period_end"]:
            raise ValueError(f"{item['id']} period ends before it starts")
        if len(dates) == 1 and not item["max_age_days"] >= 0:
            raise ValueError(f"{item['id']} needs max_age_days of 0 or more")
        assessments.append(item)
    for item in data["results"]:
        item = dict(item)
        name = item["control"]
        if name not in known:
            raise ValueError(f"unknown control {name}")
        if name in results:
            raise ValueError(f"{name} has more than one result")
        if item["result"] not in ("pass", "fail"):
            raise ValueError(f"{name} result must be pass or fail")
        for framework in item.get("also_covers", []):
            if "also_needed" not in known[name]["maps"].get(framework, {}):
                raise ValueError(f"{name} has nothing extra to cover for {framework}")
        for key in ("evidence_start", "evidence_end"):
            item[key] = date.fromisoformat(item[key])
        if item["evidence_start"] > item["evidence_end"]:
            raise ValueError(f"{name} evidence ends before it starts")
        results[name] = item
    return assessments, results


def check_scope(result, assessment):
    missing = [s for s in assessment["scope"] if s not in result["scope"]]
    if not missing:
        return None
    status = NOT_REUSABLE if len(missing) == len(assessment["scope"]) else PARTIAL
    return status, f"extend the test to: {', '.join(missing)}"


def check_dates(control, result, assessment):
    start, end = result["evidence_start"], result["evidence_end"]
    if "date" in assessment:
        if end > assessment["date"]:
            return NOT_REUSABLE, f"evidence is dated after the assessment on {assessment['date']}"
        oldest = assessment["date"] - timedelta(days=assessment["max_age_days"])
        if end < oldest:
            return NOT_REUSABLE, f"evidence from {end} is too old; repeat on or after {oldest}"
        return None
    first, last = assessment["period_start"], assessment["period_end"]
    if end < first or start > last:
        return NOT_REUSABLE, f"evidence is outside the period {first} to {last}"
    if control["kind"] == "ongoing" and (start > first or end < last):
        covered = f"only {start}" if start == end else f"{start} to {end}"
        return PARTIAL, f"evidence covers {covered}; test the whole period {first} to {last}"
    return None


def check_limit(link, result):
    limit = link.get("limit")
    if not limit:
        return None
    actual = result.get("values", {}).get(limit["value"])
    if actual is None:
        return NOT_REUSABLE, f"record {limit['value']}; the framework expects {limit['text']}"
    if actual > limit.get("max", actual) or actual < limit.get("min", actual):
        return NOT_REUSABLE, f"tighten the control: the framework expects {limit['text']}, and the result is {actual}"
    return None


def check_extra(link, result, framework):
    if "also_needed" in link and framework not in result.get("also_covers", []):
        return PARTIAL, f"also collect {link['also_needed']}"
    return None


def evaluate(controls, assessments, results):
    rows = []
    for control in controls:
        for assessment in assessments:
            link = control["maps"].get(assessment["id"])
            result = results.get(control["id"])
            row = {"control": control, "assessment": assessment, "link": link, "reasons": []}
            if not link:
                row["status"] = NO_LINK
            elif not result:
                row["status"] = NOT_TESTED
            elif result["result"] == "fail":
                row["status"] = FAILED
            else:
                problems = [p for p in (
                    check_scope(result, assessment), check_dates(control, result, assessment),
                    check_limit(link, result), check_extra(link, result, assessment["id"])) if p]
                found = {status for status, _ in problems}
                row["status"] = (NOT_REUSABLE if NOT_REUSABLE in found else PARTIAL if found else REUSE)
                row["reasons"] = [reason for _, reason in problems]
            rows.append(row)
    return rows
