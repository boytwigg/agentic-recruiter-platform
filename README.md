<div align="center">

# Agentic Recruiting Platform

**One conversation that runs an executive search desk, built on Claude.**

Built for a boutique executive search firm. Used by recruiters, sourcers and search leads across every practice group.

**[See it in 60 seconds](#see-it-in-60-seconds)** · **[How it works](#how-it-works)** · **[Key decisions](#key-decisions)** · **[Results](#results)**

</div>

<p align="center"><img src="assets/cover.png" alt="Agentic Recruiting Platform: one conversation that runs an executive search desk" width="100%"></p>

> A portfolio overview of the architecture, the decisions behind it, and the value it creates. Production prompts, scoring heuristics, internal templates, the firm's identity and all client and candidate data are left out on purpose.

## See it in 60 seconds

| If you want to see... | Open |
|---|---|
| The nine calls that shaped the build, and their tradeoffs | [docs/decision-log.md](docs/decision-log.md) |
| Every workflow, its inputs and its outputs | [docs/skills-catalog.md](docs/skills-catalog.md) |
| What a skill file actually looks like | [skills/sample-tc-estimator/SKILL.md](skills/sample-tc-estimator/SKILL.md) |
| A morning pipeline brief, with fictional data | [examples/daily-brief.md](examples/daily-brief.md) |
| A candidate fraud screen, with fictional data | [examples/fraud-screen.md](examples/fraud-screen.md) |

## At a glance

| | |
|---|---|
| **Built for** | A boutique executive search firm |
| **What it does** | Routes plain-English requests to the right recruiting workflow and returns send-ready output |
| **Scope** | 12 workflows across the full search lifecycle, 4 connected systems |
| **Stack** | Claude with Skills, MCP connectors and artifacts. ATS, interview notes, calendar and team chat. Semantic web search, a research agent and B2B enrichment. |
| **My role** | Designed and built the platform, the workflow library and the integrations |

## The problem

Executive search runs on research and context switching. A recruiter's day bounces between the ATS, LinkedIn, interview notes, the calendar, Slack, comp sites and a dozen Google searches. Then they stitch it all into a client email or an internal update by hand.

The judgment is the valuable part. The stitching is where the hours go.

Quality also drifts. Two recruiters writing up the same candidate produce two formats and two levels of rigor.

## What I built

Twelve workflows map to the four phases of a search. Each is a Claude Skill that encodes how a strong senior associate does one job. Full detail is in the [skills catalog](docs/skills-catalog.md).

**Search kickoff and market mapping**
- **Job Calibration Research.** Turns an intake-call transcript into a leveled must-have profile, a target company map and a first shortlist.
- **Competitive Landscape.** Maps stage-matched, geo-matched competitors and exports a spreadsheet-ready table.
- **Client Meeting Prep.** Finds the next client meeting, identifies attendees and produces a short pre-call brief.

**Candidate evaluation**
- **Candidate Fraud Screen.** Checks profiles for fabrication and returns a risk rating with specific red flags.
- **TC Estimator.** Produces a low, mid and high comp estimate with confidence level and offer-strategy notes.
- **Structured Research Agent.** Runs schema-driven list building and enrichment for open-ended sourcing questions.

**Client-facing deliverables**
- **Candidate Write-Up.** Researches a candidate and their prior employers in parallel, then builds a branded client PDF.
- **Interview-to-Submittal.** Turns raw interview notes into a two-to-three paragraph client submittal.
- **Resume Reformatter.** Returns a polished, ATS-friendly PDF that keeps every fact intact.

**Pipeline visibility and closing**
- **Daily Candidate Brief.** Sorts the last 48 hours of ATS activity into *needs action*, *monitor* and *cleanup*.
- **Offer Committee Brief.** Converts at-offer call notes into a standard post built on the firm's offer-readiness framework.
- **Strategy Stress Test.** Pressure-tests a search plan by questioning each decision, one branch at a time.

## How it works

```mermaid
flowchart LR
    R[Recruiter request<br/>in plain English] --> H{Intent routing}
    H --> S1[Search kickoff<br/>& calibration]
    H --> S2[Candidate<br/>evaluation]
    H --> S3[Client-facing<br/>deliverables]
    H --> S4[Pipeline &<br/>closing]
    S1 & S2 & S3 & S4 --> D[(Data layer)]
    D --> ATS[ATS]
    D --> MV[Interview notes]
    D --> CAL[Calendar]
    D --> WEB[Web research<br/>& enrichment]
    S1 & S2 & S3 & S4 --> O[Send-ready output<br/>PDF · Slack · Sheets · brief]
```

A recruiter asks in plain English. The platform matches the request to the right skill, pulls from the right systems, and runs independent research in parallel. The last step formats the output for wherever it's going.

Full detail: [architecture](docs/architecture.md) and [design principles](docs/design-principles.md).

## Key decisions

**1. Build inside Claude, not a custom app.** A new workflow is a new playbook, not a new feature release. MCP reaches every system without bespoke integrations.

**2. A router plus a library, not one big prompt.** Narrow skills can be tested and improved one at a time. Adding the thirteenth doesn't touch the other twelve.

**3. Deterministic where possible, agentic where necessary.** Repeated lookups run as scripts. Open-ended discovery goes to a research agent.

**4. Search the firm's own database alongside the web.** A warm relationship beats a cold prospect. Calibration returns both in one shortlist.

**5. Fail loud, and draft instead of decide.** Missing data is flagged, never invented. Anything client-facing waits for recruiter approval.

All nine decisions, with the options I rejected, are in the [decision log](docs/decision-log.md).

## Results

| Task | Before | With the platform |
|---|---|---|
| Kick off a new search | Half a day of notes cleanup, market mapping and sourcing | Must-haves, target companies and a first shortlist from one transcript |
| Prep for a client call | 30 to 45 minutes of scattered research | "Prep me for my next meeting" |
| Write a client submittal | Re-reading notes and drafting from scratch | Paste notes, get three send-ready paragraphs |
| Vet a suspicious applicant | Gut feel, or an hour lost on a screen call | A structured red-flag report before anyone gets on a call |
| Morning pipeline review | Clicking through every open job | One prioritized list of who needs action today |
| Brief the offer committee | A free-form message that varies by recruiter | A standard post with gaps flagged |

The bigger win is consistency. Every submittal, brief and pipeline update has the same shape, no matter who runs the search.

## What it can and cannot do

**It can**
- Research candidates, companies and markets in parallel
- Draft client submittals, write-ups and committee briefs in the firm's format
- Surface people the firm already knows next to net-new prospects
- Estimate comp with a range, a confidence level and sources

**It cannot, by design**
- Send anything to a client or committee without a recruiter's approval
- Fill a gap with a guess. Missing data shows up as a visible blank.
- Make a hiring or placement decision. Recruiters own the relationships and the calls.

## Repository contents

```
Agentic-recruiter-platform/
├── README.md
├── assets/                 Cover image
├── docs/
│   ├── architecture.md        System design and data flow
│   ├── decision-log.md        The key calls, the options and the tradeoffs
│   ├── skills-catalog.md      Every workflow, its inputs and outputs
│   ├── design-principles.md   What makes it work day to day
│   └── use-cases.md           A day in the life
├── skills/                 One sample skill, written to show structure
└── examples/               Sample outputs (fictional data)
```

## What's not in this repo

- The firm's name, clients, candidates or any real search data
- Production skill text and prompts
- Scoring heuristics, keyword logic and ATS query configuration
- Branded templates and internal frameworks in full

---

<div align="center">

**Built by [Alex Malebranche](https://github.com/boytwigg) at [BoyTwigg AI](https://github.com/boytwigg/BoyTwigg-AI)**

Want something like this for your team? **[Book a call](https://boytwigg.youcanbook.me/)** · [me@boytwigg.ai](mailto:me@boytwigg.ai) · [boytwigg.ai](https://www.boytwigg.ai)

[![Docs check](https://github.com/boytwigg/Agentic-recruiter-platform/actions/workflows/docs-check.yml/badge.svg)](https://github.com/boytwigg/Agentic-recruiter-platform/actions/workflows/docs-check.yml)

<sub>© 2026 BoyTwigg AI LLC. Shared for portfolio purposes. Client-identifying information has been removed.</sub>

</div>
