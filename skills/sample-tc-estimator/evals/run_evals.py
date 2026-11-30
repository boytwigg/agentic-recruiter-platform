#!/usr/bin/env python3
"""Run the TC estimator evals.

Every file in cases/ is named for the result it should get:
  pass-*.md  must pass the output contract
  fail-*.md  must fail it (proves the grader catches that mistake)
The published sample in examples/tc-estimate.md must also pass.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from check_output import check  # noqa: E402

HERE = pathlib.Path(__file__).parent
targets = sorted((HERE / "cases").glob("*.md"))
sample = HERE.parents[2] / "examples" / "tc-estimate.md"

failures = 0
for path in targets + [sample]:
    expect_pass = path == sample or path.name.startswith("pass-")
    problems = check(path.read_text(encoding="utf-8"))
    ok = (not problems) == expect_pass
    label = "ok  " if ok else "FAIL"
    detail = "passes" if not problems else f"fails: {problems[0]}"
    print(f"{label} {path.name:<34} expected {'pass' if expect_pass else 'fail'}, {detail}")
    failures += 0 if ok else 1

print(f"\n{len(targets) + 1 - failures}/{len(targets) + 1} evals behaved as expected.")
sys.exit(1 if failures else 0)
