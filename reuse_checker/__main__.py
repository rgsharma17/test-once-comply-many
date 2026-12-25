"""Check where control test results can be reused across frameworks."""
import argparse
import json
import sys
from pathlib import Path

from .evaluate import NO_LINK, REUSE, evaluate, load_company
from .report import render

CONTROLS = Path(__file__).resolve().parent.parent / "controls.json"


def main(argv=None):
    parser = argparse.ArgumentParser(prog="reuse_checker", description=__doc__)
    parser.add_argument("company", help="JSON file with assessments and test results")
    parser.add_argument("--output", help="write the report here instead of the screen")
    args = parser.parse_args(argv)
    try:
        controls = json.loads(CONTROLS.read_text(encoding="utf-8"))
        data = json.loads(Path(args.company).read_text(encoding="utf-8"))
        assessments, results = load_company(data, controls)
        rows = evaluate(controls, assessments, results)
        report = render(data["company"], controls, assessments, rows)
        if args.output:
            Path(args.output).write_text(report, encoding="utf-8")
        else:
            print(report, end="")
    except KeyError as error:
        print(f"error: missing field {error}", file=sys.stderr)
        return 2
    except (OSError, ValueError, TypeError, AttributeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    return 0 if {r["status"] for r in rows} <= {REUSE, NO_LINK} else 1


if __name__ == "__main__":
    sys.exit(main())
