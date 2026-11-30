# Sample skill

The platform runs on twelve Claude Skills. Each one is a folder with a `SKILL.md` file and, where needed, supporting references.

This folder holds **one sample**, written for this repo to show how a skill is structured. It is not the production skill. The production versions, and their scoring logic and sources, stay with the firm.

```
sample-tc-estimator/
├── SKILL.md                    The skill itself: trigger description, inputs, steps, rules
├── references/
│   └── output-format.md        The exact output contract the skill must follow
└── evals/                      Automatic checks that outputs follow the contract
```

## How to read a skill

- **The `description` field is the router.** Claude reads it to decide when the skill applies. It's written in the words recruiters actually use, so nobody has to name a skill to trigger it.
- **Each step explains why.** When the model understands the intent behind a step, it handles unusual inputs better. See decision 3 in the [decision log](../docs/decision-log.md).
- **The output contract lives in its own file.** That keeps the format strict and easy to change without touching the logic.
- **The rules come last and stay short.** Never invent a number, always show a range, always cite sources, draft instead of decide.

## How it's tested

The [evals](sample-tc-estimator/evals/) grade any output against the skill's rules and run on every change. Their first run caught a real gap: the published sample output had no Sources line.

See every workflow in the [skills catalog](../docs/skills-catalog.md).
