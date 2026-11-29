# Agentic Recruiter Platform

**An AI operating layer for executive search, built on Claude.**

This agentic recruiting platform gives a search firm one place to work. It connects the firm's ATS, interview notes, calendar, team chat and live web research into a single conversation. On top of that sits a library of recruiting workflows. A recruiter asks in plain English. The hub picks the right workflow, pulls from the right systems, and returns something ready to send.

I designed and built it for a boutique executive search firm. It is used by recruiters, sourcers and search leads across every practice group.

> This repo is a portfolio overview. It covers the architecture, the decisions behind it, and the value it creates. Production prompts, scoring heuristics, internal templates, the firm's identity and all client and candidate data are left out on purpose.

---

## At a glance

| | |
|---|---|
| **Platform** | Claude with Skills, MCP connectors and artifacts |
| **Workflows shipped** | 12, covering the full search lifecycle |
| **Systems connected** | ATS, interview-intelligence platform, calendar, team chat |
| **Research layer** | Semantic web search, a multi-step research agent, and B2B enrichment |
| **Outputs** | Client-ready PDFs, Slack briefs, spreadsheet exports, prioritized action lists |
| **Users** | Recruiters, sourcers and search leads |

---

## The problem

Executive search runs on research and context switching. A recruiter's day bounces between the ATS, LinkedIn, interview notes, the calendar, Slack, comp sites and a dozen Google searches. Then they stitch it all into a client email or an internal update by hand.

The judgment is the valuable part. The stitching is where the hours go.

Quality also drifts. Two recruiters writing up the same candidate produce two formats and two levels of rigor. The person on the receiving end has to adjust every time.

## The approach

I did not build one big chatbot prompt. The hub is a **router plus a library of narrow workflows**. Each workflow is a Claude Skill that encodes how a strong senior associate does one specific job:

- what inputs it needs
- which systems to query
- which research can run in parallel
- what "good" looks like
- the exact output shape the reader expects

Claude matches each request to the right skill on its own. Recruiters never memorize a command.

```mermaid
flowchart LR
    R[Recruiter request<br/>in plain English] --> H{Recruiters Hub<br/>intent routing}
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

---

## What's been built

Twelve workflows map to the four phases of a search. Full detail is in [docs/skills-catalog.md](docs/skills-catalog.md).

**Search kickoff and market mapping**
- **Job Calibration Research.** Turns an intake-call transcript into a leveled must-have profile, a target company map, and a first shortlist from both the open web and the firm's own ATS.
- **Competitive Landscape.** Maps stage-matched, geo-matched competitors for any company and exports a spreadsheet-ready table.
- **Client Meeting Prep.** Finds the next client meeting on the calendar, identifies who's attending, and produces a short pre-call brief.

**Candidate evaluation**
- **Candidate Fraud Screen.** Checks profiles for fabrication across identity, timeline, work evidence and network signals. Returns a risk rating with specific red flags.
- **TC Estimator.** Produces a low, mid and high comp estimate with location adjustment, confidence level and offer-strategy notes.
- **Structured Research Agent.** Runs schema-driven list building and enrichment for open-ended sourcing questions.

**Client-facing deliverables**
- **Candidate Write-Up.** Researches a candidate and their prior employers in parallel, then builds a branded client PDF.
- **Interview-to-Submittal.** Turns raw interview notes into a two-to-three paragraph client submittal.
- **Resume Reformatter.** Returns a polished, ATS-friendly PDF that keeps every fact intact.

**Pipeline visibility and closing**
- **Daily Candidate Brief.** Reads the last 48 hours of ATS activity and sorts candidates into *needs action*, *monitor* and *cleanup*.
- **Offer Committee Brief.** Converts at-offer call notes into a standard Slack post built on the firm's offer-readiness framework.
- **Strategy Stress Test.** Pressure-tests a search plan by questioning each decision, one branch at a time.

---

## Why I built it this way

The short version is below. The full reasoning, including what I considered and rejected, is in [docs/decision-log.md](docs/decision-log.md).

**1. Workflows, not prompts.** Each skill encodes a professional standard: inputs, research plan, quality bar and output contract. That is why two recruiters get the same rigor and format.

**2. Inside and outside data in one pass.** Calibration searches the open web and the firm's ATS in the same run. Recruiters see new prospects next to people the firm already knows.

**3. Parallel research by default.** Independent lookups run together. The person, each prior employer, comp benchmarks and role-specific platforms all run at once. That is what turns a 45-minute task into a few minutes.

**4. Opinionated about what recruiters care about.** A VP search returns VPs, not SVPs. A Series B company's landscape is not full of Fortune 500s. A VP at a 20-person seed startup reads differently from one at a 2,000-person Series D.

**5. Honest by default.** Missing information is flagged, never invented. Comp estimates carry a confidence level and sources. The offer brief will not make up a number the notes didn't contain.

**6. Output shaped for where it's going.** Slack posts use Slack formatting. Landscapes export for Sheets. Write-ups ship as PDFs.

**7. Drafts, not decisions.** Anything headed to a client or a committee comes with a review step. The hub drafts. The recruiter approves.

More in [docs/design-principles.md](docs/design-principles.md).

---

## The value

| Task | Before | With the hub |
|---|---|---|
| Kick off a new search after an intake call | Half a day of notes cleanup, market mapping and first sourcing | Must-haves, target companies and a first shortlist from one transcript paste |
| Prep for a client call | 30 to 45 minutes of scattered research | "Prep me for my next meeting" |
| Write a client submittal | Re-reading notes and drafting from scratch | Paste notes, get three send-ready paragraphs |
| Vet a suspicious applicant | Gut feel, or a screen call that wastes an hour | A structured red-flag report before anyone gets on a call |
| Morning pipeline review | Clicking through every open job in the ATS | One prioritized list of who needs action today |
| Brief the offer committee | A free-form message that varies by recruiter | A standard post with gaps flagged |

The bigger win is consistency. Every submittal, brief and pipeline update now has the same shape. Search leads can compare work across the firm. Clients get the same quality no matter who runs their search.

Walkthroughs are in [docs/use-cases.md](docs/use-cases.md). Sample outputs with fictional people and companies are in [examples/](examples/).

---

## Technical highlights

- **Skill architecture.** Twelve modular Claude Skills with plain-language trigger descriptions, so routing works without menus or slash commands.
- **MCP integration.** Tool calls into the ATS, calendar, interview-notes platform, team chat and research APIs through the Model Context Protocol.
- **Structured agentic research.** Schema-first research runs with a declared universe, coverage targets, evidence fields and exclusion lists, plus continuation for long jobs.
- **Deterministic vs. agentic split.** Repeated, same-shape enrichment goes to scripts with bounded concurrency and checkpoints. Open-ended discovery goes to an agent.
- **Document generation.** HTML-to-PDF pipelines for branded write-ups and resumes, with ATS-safe layout rules.
- **Output contracts.** Every workflow defines its exact output format, down to channel-specific formatting.

See [docs/architecture.md](docs/architecture.md).

---

## Repository contents

```
Agentic-recruiter-platform/
├── README.md                  ← you are here
├── docs/
│   ├── architecture.md        ← system design and data flow
│   ├── decision-log.md        ← the key calls, the options and the tradeoffs
│   ├── skills-catalog.md      ← every workflow, its inputs and outputs
│   ├── design-principles.md   ← what makes it work day to day
│   └── use-cases.md           ← a day in the life
└── examples/                  ← sample outputs (fictional data)
```

## What's not in this repo

- The firm's name, clients, candidates or any real search data
- Production skill text and prompts
- Scoring heuristics, keyword logic and ATS query configuration
- Branded templates and internal frameworks in full

---

*Designed and built by [Alex Malebranche](https://github.com/boytwigg) at [BoyTwigg AI](https://github.com/boytwigg/BoyTwigg-AI). Want something like this for your team? [me@boytwigg.ai](mailto:me@boytwigg.ai)*
