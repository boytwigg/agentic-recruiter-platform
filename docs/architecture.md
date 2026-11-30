# Architecture

[← Back to overview](../README.md)

## Layers

The Agentic Recruiting Platform is organized in four layers. Each layer has one job, which keeps workflows small and makes it easy to add new ones without touching the rest.

```mermaid
flowchart TB
    subgraph L1[1 · Interface]
        UI[Claude chat · natural language]
    end
    subgraph L2[2 · Routing]
        RT[Skill matching on intent<br/>trigger descriptions]
    end
    subgraph L3[3 · Workflows]
        direction LR
        K[Kickoff &<br/>market mapping]
        E[Candidate<br/>evaluation]
        C[Client<br/>deliverables]
        P[Pipeline &<br/>closing]
    end
    subgraph L4[4 · Data & tools via MCP]
        direction LR
        A[ATS]
        N[Interview notes]
        G[Calendar]
        X[Web research<br/>semantic search · research agent]
        B[B2B enrichment]
        SL[Slack]
        F[File generation<br/>PDF · TSV]
    end
    L1 --> L2 --> L3 --> L4
```

**1. Interface.** Recruiters work in a single Claude conversation. There are no commands to memorize and no forms to fill in.

**2. Routing.** Each skill ships with a trigger description written the way recruiters actually talk ("what's this person making", "something feels off about this candidate", "prep me for my next call"). Claude matches the request to the right workflow, including when the recruiter never names it.

**3. Workflows.** Each skill is a self-contained playbook: required inputs, the research plan, quality rules, and an output contract. Skills build on each other; calibration reuses competitive-landscape logic, for example.

**4. Data and tools.** Connectors expose the firm's systems of record and external research through the Model Context Protocol (MCP). Workflows call tools; they never hard-code data.

## Data flow: a calibration run

```mermaid
sequenceDiagram
    participant R as Recruiter
    participant H as Hub
    participant W as Web research
    participant A as ATS
    R->>H: Pastes intake-call transcript
    par Extract criteria
        H->>H: Leveled must-haves + client priorities
    and Map the market
        H->>W: Competitors + talent-peer companies
    end
    par Source from the web
        H->>W: Matching people at target companies
    and Source from the firm's database
        H->>A: Same criteria against the ATS
    end
    H->>R: Must-haves, company map, combined shortlist
```

## Key design decisions

The summary is below. For the options I weighed and the tradeoffs behind each call, see the [decision log](decision-log.md).

**Router plus library, not a mega-prompt.** One giant prompt degrades as it grows and is hard to debug. Narrow skills are independently testable and independently improvable.

**Deterministic where possible, agentic where necessary.** When the inputs are known and the work is repetitive (enrich these 200 rows), the system writes a script with bounded concurrency, retries and checkpoints. When the question is open-ended (find every growth-stage fintech CFO who has led an IPO process), it uses a multi-step research agent with a declared output schema.

**Schema-first research.** Agentic runs start by stating the objective, the universe of qualifying entities, coverage targets, required evidence fields and exclusions. Structured output makes results comparable across runs and easy to drop into a spreadsheet.

**Channel-native output.** The final step of every workflow is formatting for where the output is going: Slack formatting for the offer committee, tab-separated exports for Google Sheets, PDF for clients, plain prose for an email.

**Fail loud on missing data.** Workflows flag gaps explicitly rather than filling them. In recruiting, a confidently wrong comp number or start date costs more than a visible blank.

## What is intentionally not in this repo

The firm's identity, production skill text, keyword and scoring heuristics, branded templates, ATS query configuration, and any client or candidate data.
