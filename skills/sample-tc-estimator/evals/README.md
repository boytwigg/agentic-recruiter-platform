# Evals

These evals check that a comp estimate follows the skill's output contract. They run automatically on every change to this repo.

## What gets checked

| Rule | Why it matters |
|---|---|
| Every section is present, in order | Recruiters scan these fast. A missing section gets missed. |
| Base, bonus, equity and total each have low, mid and high | The skill promises a range for every component |
| No blank cells | A blank looks like an oversight. "Not enough data" says it was checked. |
| The total is a real range | A single number implies precision the data doesn't have |
| Confidence is High, Medium or Low | The recruiter needs to know how hard to lean on the numbers |
| Sources are listed | The recruiter may have to defend the range to a client |
| Any gap is explained | Never fill a gap with a guess, and never leave it unexplained |

## The cases

Each file in [cases/](cases/) is named for the result it should get. `pass-` files must pass. `fail-` files must fail, which proves the grader actually catches that mistake.

The published [sample output](../../../examples/tc-estimate.md) is graded too. On the first run it failed for a missing Sources line, which is now fixed.

## Run them

```bash
python3 skills/sample-tc-estimator/evals/run_evals.py
```

Grade any output, including one from a live model run:

```bash
python3 skills/sample-tc-estimator/evals/check_output.py my-output.md
```

These check structure and honesty rules, not whether the dollar figures are right. Judging the numbers takes a recruiter.
