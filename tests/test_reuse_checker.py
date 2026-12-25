import copy
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path

from reuse_checker.__main__ import main
from reuse_checker.evaluate import evaluate, load_company
from reuse_checker.report import summary

ROOT = Path(__file__).resolve().parent.parent
CONTROLS = json.loads((ROOT / "controls.json").read_text())
REDESIGNED = json.loads((ROOT / "sample" / "redesigned.json").read_text())


def outcome(control, framework, **changes):
    """Change one result in the redesigned sample and return (status, reasons)."""
    data = copy.deepcopy(REDESIGNED)
    next(r for r in data["results"] if r["control"] == control).update(changes)
    assessments, results = load_company(data, CONTROLS)
    row, = (r for r in evaluate(CONTROLS, assessments, results)
            if r["control"]["id"] == control and r["assessment"]["id"] == framework)
    return row["status"], " ".join(row["reasons"])


def run_cli(*args):
    out, err = StringIO(), StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = main([str(a) for a in args])
    return code, out.getvalue(), err.getvalue()


class RulesTest(unittest.TestCase):
    def test_scope(self):
        self.assertEqual(outcome("TC-01", "iso")[0], "REUSE")
        self.assertEqual(outcome("TC-01", "iso", scope=["production"])[0], "PARTIAL")
        self.assertEqual(outcome("TC-01", "pci", scope=["production"])[0], "NOT REUSABLE")

    def test_ongoing_control_must_cover_the_whole_period(self):
        status, reason = outcome("TC-01", "soc2", evidence_start="2025-10-02")
        self.assertEqual(status, "PARTIAL")
        self.assertIn("whole period", reason)
        self.assertEqual(outcome("TC-01", "soc2", evidence_start="2024-01-01", evidence_end="2025-09-30")[0],
                         "NOT REUSABLE")

    def test_yearly_event_only_has_to_fall_in_the_period(self):
        for day, expected in (("2025-10-01", "REUSE"), ("2026-09-30", "REUSE"), ("2025-09-30", "NOT REUSABLE")):
            self.assertEqual(outcome("TC-09", "soc2", evidence_start=day, evidence_end=day)[0], expected, day)

    def test_evidence_age(self):
        for day, expected in (("2025-10-20", "REUSE"), ("2025-10-19", "NOT REUSABLE"),
                              ("2026-10-20", "REUSE"), ("2026-10-21", "NOT REUSABLE")):
            self.assertEqual(outcome("TC-09", "iso", evidence_start=day, evidence_end=day)[0], expected, day)

    def test_limits(self):
        self.assertEqual(outcome("TC-04", "pci", values={"minimum_length": 12})[0], "REUSE")
        self.assertEqual(outcome("TC-04", "pci", values={"minimum_length": 11})[0], "NOT REUSABLE")
        self.assertEqual(outcome("TC-05", "pci", values={"critical_patch_days": 31})[0], "NOT REUSABLE")
        self.assertEqual(outcome("TC-05", "iso", values={"critical_patch_days": 31})[0], "REUSE")
        self.assertIn("record minimum_length", outcome("TC-04", "pci", values={})[1])

    def test_extra_evidence(self):
        self.assertEqual(outcome("TC-08", "pci", also_covers=[])[0], "PARTIAL")

    def test_worst_problem_decides_and_all_reasons_are_kept(self):
        status, reasons = outcome("TC-12", "pci", also_covers=[], scope=["production"])
        self.assertEqual(status, "NOT REUSABLE")
        self.assertIn("extend the test", reasons)
        self.assertIn("also collect", reasons)

    def test_failure_reaches_every_framework(self):
        for framework in ("nist", "iso", "soc2", "pci"):
            self.assertEqual(outcome("TC-01", framework, result="fail")[0], "FAILED")


class InputTest(unittest.TestCase):
    def rejected(self, change):
        data = copy.deepcopy(REDESIGNED)
        change(data)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "company.json"
            path.write_text(json.dumps(data))
            code, out, err = run_cli(path)
        self.assertEqual((code, out), (2, ""))
        self.assertIn("error:", err)

    def test_bad_input_is_rejected(self):
        self.rejected(lambda d: d["results"].append(d["results"][0]))
        self.rejected(lambda d: d["results"][0].update(control="TC-99"))
        self.rejected(lambda d: d["results"][0].update(result="mostly"))
        self.rejected(lambda d: d["results"][0].update(evidence_end="2020-01-01"))
        self.rejected(lambda d: d["results"][0].update(also_covers=["pci"]))
        self.rejected(lambda d: d["results"][0].pop("scope"))
        self.rejected(lambda d: d["assessments"][0].update(id="other"))
        self.rejected(lambda d: d["assessments"][0].update(scope=[]))
        self.rejected(lambda d: d["assessments"].append(d["assessments"][0]))

    def test_unreadable_files(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "company.json"
            self.assertEqual(run_cli(path)[0], 2)
            for text in ("not json", "[]", "{}"):
                path.write_text(text)
                self.assertEqual(run_cli(path)[0], 2, text)


class PublishedFilesTest(unittest.TestCase):
    def test_reports_are_current(self):
        for name in ("as_found", "redesigned"):
            code, out, _ = run_cli(ROOT / "sample" / f"{name}.json")
            self.assertEqual(code, 1)
            self.assertEqual(out, (ROOT / "sample" / f"{name}.md").read_text(encoding="utf-8"), name)

    def test_case_study_numbers_come_from_the_tool(self):
        text = (ROOT / "CASE_STUDY.md").read_text(encoding="utf-8")
        for name in ("as_found", "redesigned"):
            data = json.loads((ROOT / "sample" / f"{name}.json").read_text())
            assessments, results = load_company(data, CONTROLS)
            self.assertIn("\n".join(summary(evaluate(CONTROLS, assessments, results), assessments)), text)


if __name__ == "__main__":
    unittest.main()
