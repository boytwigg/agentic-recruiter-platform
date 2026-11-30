---
name: sample-tc-estimator
description: >-
  Estimates a candidate's total compensation (base, bonus, equity) as a low,
  mid and high range, with a confidence level, sources and a note on what it
  would take to move them. Use when a recruiter pastes a profile or LinkedIn
  URL and asks about comp, asks "what's this person making?", "what would it
  take to move them?", "is our range competitive?", or is preparing an offer
  strategy for a specific candidate.
metadata:
  author: "Alex Malebranche, BoyTwigg AI"
  version: "1.0.0-sample"
  status: "Portfolio sample. Written for this repo to show structure. Not the production skill."
---

# TC Estimator (sample)

Estimate what a candidate likely earns today, and what a competitive offer
would need to look like. The reader is a recruiter about to talk money with a
candidate or a client. They need a defensible range, not a single number.

## Inputs

- **Required:** a candidate profile. A LinkedIn URL, a pasted profile or a resume.
- **Helpful:** the role's budget, the client's location policy, and anything
  the candidate has already said about comp.

If the profile is missing a current title or employer, stop and ask. A comp
estimate without those two facts is a guess, and a guess here can sink an offer.

## Steps

### 1. Infer the level, not just the title

Titles don't travel. A "VP" at a 20-person seed startup is often scoped like a
director at a 2,000-person company. Use title, tenure, team size, company stage
and scope of ownership together. State the inferred level and the reason.

### 2. Research in parallel

These lookups don't depend on each other, so run them at the same time:

- Public compensation databases for the inferred level and function
- Job postings with published pay ranges at comparable companies
- The current employer's stage, last funding round and public or private status

Running them together is what keeps this a two-minute task.

### 3. Adjust for location

Apply a location adjustment based on where the candidate lives and the role's
location policy. If the role is remote and the policy is unknown, show both the
local and national figures and say which one you used.

### 4. Reason about equity separately

Public company equity (RSUs) has a market value. Private company equity
(usually options) does not, so treat any annual value as highly uncertain and
say so. Never fold uncertain equity into a confident total without flagging it.

### 5. Set a confidence level

- **High:** strong data for this level, function, stage and location
- **Medium:** good data for comparable companies, thin data for this one
- **Low:** sparse data, unusual role, or a key input was missing

### 6. Write the recruiter note

One or two sentences on what it would take to move this person. Cover the
likely TC lift needed and anything beyond cash that will matter, such as
equity liquidity, title or scope.

## Output

Follow [references/output-format.md](references/output-format.md) exactly.

## Rules

- **Never invent a number.** If a component can't be estimated, show it as a
  visible gap with the reason.
- **Always show a range.** A single figure implies precision the data doesn't have.
- **Always name sources.** The recruiter may need to defend the range to a client.
- **Draft, don't decide.** This informs an offer strategy. The recruiter owns it.
