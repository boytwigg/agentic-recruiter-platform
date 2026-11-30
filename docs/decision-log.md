# Decision Log

[← Back to overview](../README.md)

The architecture docs show what the system is. This page shows why. Each entry covers the problem, the options on the table, the call I made, and what it cost.

---

## 1. Build inside Claude instead of a custom app

**The problem.** Recruiters needed help across a dozen tools. The obvious move was a custom web app with buttons for each task.

**Options considered.**
- A custom web app with a form per workflow
- A Slack bot
- A Claude workspace with Skills and MCP connectors

**The call.** Claude, with Skills for the workflows and MCP for the systems.

**Why.** A custom app means a UI to design, host and maintain, and a new place recruiters have to go. Every new workflow would mean new screens. With Skills, a new workflow is a new playbook, not a new feature release. MCP gave me a standard way to reach the ATS, calendar, notes and research tools without writing a bespoke integration for each one.

**Tradeoff.** Less control over the interface. Recruiters work in a chat window, not a polished dashboard. For this team that was the right trade. They wanted answers, not another app.

---

## 2. A router plus a library, not one big prompt

**The problem.** The first instinct with any AI assistant is one long system prompt that tries to cover everything.

**Options considered.**
- One mega-prompt covering every task
- A small number of broad assistants (sourcing, client work, pipeline)
- Many narrow skills with automatic routing

**The call.** Twelve narrow skills, each with a trigger description written the way recruiters actually talk.

**Why.** Mega-prompts degrade as they grow. A change for one task quietly breaks another, and you can't tell which part failed. Narrow skills can be tested, debugged and improved one at a time. Adding the thirteenth workflow doesn't touch the other twelve.

**Tradeoff.** Routing becomes a real design problem. If trigger descriptions overlap, the wrong skill fires. I spent real time writing descriptions in recruiter language ("comp?", "something feels off about this one", "prep me for my next call") so matching works without anyone naming a skill.

---

## 3. Encode the senior associate, not the steps

**The problem.** Step-by-step instructions work until the input is unusual. Then the model follows the steps off a cliff.

**The call.** Each skill explains *why* each step matters and what a strong associate would check, skip or flag.

**Why.** When the model understands the intent, it makes good calls on edge cases. A step that says "check prior employers" gets followed. A step that says "check prior employers, because a VP title at a 20-person startup means something different from one at a 2,000-person company" gets applied with judgment.

**Tradeoff.** Longer skill files and more upfront work with the people who do the job well. That interview time is the actual product.

---

## 4. Deterministic where possible, agentic where necessary

**The problem.** Some research is open-ended. Some is the same lookup run 200 times. Treating them the same wastes money or breaks reliability.

**The call.** Two lanes.
- **Same-shape, repeated work** (enrich these 200 rows) goes to scripts with bounded concurrency, retries and checkpoints.
- **Open-ended discovery** (find every growth-stage fintech CFO who has led an IPO process) goes to a multi-step research agent.

**Why.** This is the same split I use across my consulting work: deterministic systems for plumbing, adaptive intelligence for judgment. Scripts are cheap, fast and repeatable. Agents are flexible but costly and less predictable. Matching the tool to the shape of the work keeps both cost and failure rate down.

**Tradeoff.** Two code paths to maintain, and someone has to decide which lane a new task belongs in.

---

## 5. Schema-first research

**The problem.** Agentic research tends to return a different shape every run. That makes results hard to compare and hard to drop into a spreadsheet.

**The call.** Every research run declares its objective, the universe of qualifying entities, coverage targets, required evidence fields and exclusions before it starts.

**Why.** Structured output turns research into data. Exclusion lists stop repeat results across runs. Required evidence fields force the agent to show its work, which makes results easier to trust.

**Tradeoff.** More setup per run. For quick, one-off questions this is overkill, so the lighter search tools still exist for those.

---

## 6. Search the firm's own database alongside the web

**The problem.** Most AI sourcing tools only search the open web. The firm already knows thousands of people, and that knowledge was sitting unused in the ATS.

**The call.** Calibration runs the same criteria against the web and the ATS in parallel and returns one combined shortlist.

**Why.** A warm relationship beats a cold prospect. Surfacing people the firm already knows, next to net-new names, is one of the most valuable things the hub does. It also keeps recruiters from re-sourcing people the firm talked to last year.

**Tradeoff.** ATS data quality varies. Old records and inconsistent titles mean the internal half of the shortlist needs a recruiter's eye.

---

## 7. Fail loud on missing data

**The problem.** Language models fill gaps. In recruiting, a confident wrong number is worse than no number. A made-up comp figure or notice period can sink an offer.

**The call.** Every workflow surfaces missing information as a visible gap. Estimates carry ranges, confidence levels and sources. The offer brief leaves a placeholder rather than guessing.

**Why.** The firm's business runs on trust with clients and candidates. One fabricated detail in a client submittal costs more than every hour the hub saves that week.

**Tradeoff.** Outputs sometimes look less finished. That is the point. A visible blank gets filled. A hidden guess gets sent.

---

## 8. Format for the destination

**The problem.** If a recruiter has to reformat output before using it, the hub saved them half the work and created new work.

**The call.** The last step of every workflow formats for where the output is going. Slack formatting for committee posts. Tab-separated exports for Sheets. PDFs for clients. Plain prose for emails.

**Why.** "Done" means pasteable. Adoption depends on the last mile, not the research.

**Tradeoff.** Each workflow carries its own output contract, which adds to the skill file. It pays for itself in adoption.

---

## 9. Drafts, not decisions

**The problem.** The faster the hub gets, the more tempting it is to let it send things directly.

**The call.** Anything going to a client or a committee comes with a review prompt. The hub drafts. The recruiter approves and sends.

**Why.** Recruiters own the relationships, and they should own what goes out under their name. Keeping a person in the loop also catches the rare case where the notes were wrong, not the model.

**Tradeoff.** A few extra seconds per deliverable. Nobody has asked to remove it.

---

## What I'd do next

- **Measure it.** Track time-to-first-shortlist and submittals per recruiter per week, so the value story moves from anecdote to numbers.
- **Close the loop with the ATS.** Let approved outputs write back to candidate records, with the same review step.
- **Share what works.** Turn the best-performing skills into a starter kit other search teams could adapt.

---

*Part of [Agentic Recruiting Platform](../README.md), designed and built by [BoyTwigg AI](https://github.com/boytwigg/BoyTwigg-AI).*
