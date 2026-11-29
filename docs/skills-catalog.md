# Skills Catalog

[← Back to overview](../README.md)

Twelve workflows, grouped by phase of the search lifecycle. Each entry lists what goes in, what the workflow does, and what comes out.

---

## Phase 1 · Search kickoff and market mapping

### Job Calibration Research
**In:** Intake-call transcript, client notes or a job brief.
**Does:** Extracts a short list of leveled must-haves, including the criteria the client actually screens on, notes what the client over-indexes on, maps both direct competitors and "talent-peer" companies at a similar stage, then sources sample candidates from the open web and the firm's ATS in parallel.
**Out:** Must-haves, sourcing-target company list, and a proof-of-concept shortlist the recruiter can react to with the client.
**Why it matters:** Calibration is where searches go wrong. Getting the level and company profile right on day one saves weeks.

### Competitive Landscape
**In:** A company name, optionally a URL.
**Does:** Profiles the target (product, customer, stage, geography, size), runs many search angles at once (direct, category, alternatives, funding-stage, vertical, market maps), then filters aggressively for stage, segment and geography and enriches each survivor.
**Out:** An 8-15 company table in chat plus a TSV for Google Sheets.

### Client Meeting Prep
**In:** Nothing beyond "prep me for my next meeting."
**Does:** Scans the calendar two weeks out, classifies events as client, candidate, internal or personal using attendee domains and title signals, picks the next client meeting, identifies the external attendee, and researches the person, the company, open roles and competitors.
**Out:** A brief that's detailed enough to be useful and short enough to read ten minutes before the call.

---

## Phase 2 · Candidate evaluation

### Candidate Fraud Screen
**In:** A resume, LinkedIn export, GitHub link, portfolio or application.
**Does:** Pattern-matches against fabrication signals across identity and presence, resume integrity, evidence of real shipped work, timeline consistency, company and title verification, and professional network.
**Out:** A fraud-risk rating and a specific list of red flags. Nothing else.
**Why it matters:** AI-generated applications and fabricated profiles have become a real cost. Screening before the first call protects the team's time and the client's trust.

### TC Estimator
**In:** A LinkedIn URL or pasted profile.
**Does:** Infers level from title and tenure, pulls compensation data from multiple public sources in parallel, applies location adjustments, and reasons about equity type (public RSUs versus private options).
**Out:** A low / mid / high table for base, bonus, equity and total, with confidence level, sources, and a recruiter-oriented note on what it would take to move the candidate.

### Structured Research Agent
**In:** An open-ended sourcing or market question.
**Does:** Defines objective, universe, segments, coverage target and output schema before running a multi-step research agent; uses exclusion lists to avoid repeats; continues long runs.
**Out:** Structured, evidence-backed lists ready for a spreadsheet.

---

## Phase 3 · Client-facing deliverables

### Candidate Write-Up
**In:** Candidate (name or LinkedIn), role, client company.
**Does:** Researches the candidate and each significant prior employer (funding, scale, outcome) in parallel, adds role-specific platform research (for example GitHub for engineering leaders, Behance or Dribbble for design leaders), and benchmarks market comp for the role.
**Out:** A branded, client-ready PDF that makes the case for the candidate while giving the client honest context.

### Interview-to-Submittal
**In:** Interview notes, as a PDF export or pasted transcript.
**Does:** Writes a two-to-three paragraph pitch: who they are and why they're compelling, then motivations, location, comp, work authorization and search status.
**Out:** Copy-paste-ready prose with no meta-commentary, written to be client-agnostic so it can be reused.

### Resume Reformatter
**In:** A resume as text, PDF or Word file (including scans, via OCR).
**Does:** Edits for clarity and consistency without changing a single fact, then applies one of several rotating layouts suited to the candidate's industry and seniority.
**Out:** An ATS-friendly PDF and a short changelog.

---

## Phase 4 · Pipeline visibility and closing

### Daily Candidate Brief
**In:** "What do I need to follow up on?"
**Does:** Queries the ATS for candidates in active jobs with substantive activity in the last 48 hours, ignores bare stage changes, reads the notes, and classifies each candidate.
**Out:** Three buckets: needs action, monitor, and cleanup (where the note and the pipeline stage disagree). Each candidate comes with a one-line next action and a one-line recruiter take.

### Offer Committee Brief
**In:** Notes from a candidate-at-offer call, in any format.
**Does:** Maps the notes to the firm's offer-readiness framework: decision timing, candidate interest, notice period, competing offers and comp, and logistics.
**Out:** A Slack-formatted post for the offer committee, with missing sections flagged and a review reminder before posting.

### Strategy Stress Test
**In:** A plan, search strategy or design.
**Does:** Asks pointed questions one decision branch at a time, offering a recommended answer for each.
**Out:** A stress-tested plan and shared understanding.
