# Beat 1 — The paywall ritual and the current tool

**Core idea:** Hitting a paywall is a universal researcher ritual. You paste the paper's
identifier into Sci-Hub and, most of the time, the PDF appears. For a human it's muscle
memory. For an AI agent it's a tiny adventure that ends with a browser quietly clicking
around a website.

**What the agent already has:** a tool called `paper-download-hack`. It works by driving a
real browser up to Sci-Hub's front door and asking nicely — exactly the way a person would.
(Story PDF, page 1.)

**The jargon to defuse:**
- "DOI" — the unique identifier you paste in. Paraphrase on first use as "a paper's unique
  fingerprint / barcode."
- "scraping" — having a robot quietly read the public webpage the way a person would.

**Grounding (GATE_VERDICT.md):** the third-party clients and the existing skill all reach
Sci-Hub by HTTP-fetching the public mirror front-end and parsing the rendered HTML/iframe
for the PDF link — "architecturally identical to the existing paper-download-hack Sci-Hub
leg." This is the baseline the whole investigation measures against.
