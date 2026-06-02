# PLAN — scihub-under-the-hood-exploratory-research

> Scoping artifact. Derived from THOUGHTS.md + the problem statement's three-gate / three-phase design.
> Feasibility-first: a clean, evidenced "no" at Gate 1 or Gate 3 is an acceptable, valuable deliverable.

---

## 1. RELEVANT SKILLS

The problem statement *names* two skills explicitly (swarm at Gate 1, niche-library-research at
Gate 2). Per the user's Cardinal Rules ("always invoke an existing skill"; "obey the skill"),
those are mandatory, not optional. The rest are scoped to the phase they serve.

| Skill (exact name) | Where used | Why |
|---|---|---|
| `swarm` | **Gate 1** | The problem statement explicitly mandates it: fan out parallel research agents to hunt for any *officially Sci-Hub-affiliated* internals — repo, doc, DB-connection reference, "window under the hood." Multi-lane breadth is exactly what swarm is for, and it's the prescribed discovery stage. |
| `niche-library-research` | **Gate 2** | Explicitly mandated for each critical framework Gate 1 surfaces: learn the actual connection API before writing any code. Prevents hallucinating option names against a low-frequency / obscure interface (LibGen scimag, IPFS gateway, third-party client). |
| `deep-research` | **Gate 3** | "Reliable" is defined as *community-vouched + user-untested*. deep-research is the adversarial, multi-source, cited harness that produces the community-signal evidence (recent commits/stars, "it worked" reports, mirror-liveness corroboration) the gate requires — stronger than a single live check. |
| `paper-download-hack` | **Phase C + baseline** | The status-quo skill (arXiv + Sci-Hub Playwright scrape). It is the *baseline to beat* and the honest fallback executor for the *Tactile Elastography* (2025) retrieval if no superior internal path clears the gates. Cardinal Rule: do not modify it. |
| `mcp-server-dev:build-mcp-server` | **Phase B (build branch)** | Only if all three gates pass and no maintained connector already exists: build a new headless `DOI → PDF` MCP server and register it with Claude Code. |
| `consider-how-to-use-mcp-skills` | **Phase B (existing-connector branch)** | To check whether a maintained Sci-Hub / shadow-retrieval MCP server already exists before building one (the statement's "figure out if one already exists" step). |
| `mcp-health` | **Phase B (verification)** | Verify any registered MCP connector is actually reachable/functional before the Phase-C end-to-end test. |

**Deliberately NOT used:** any ad-hoc Bash/Python web scraping in place of `swarm`/`niche-library-research`
(violates skill-discipline), and any "succeed" by wrapping the same front-end scrape the existing skill
already does (reinvention trap — see THOUGHTS §4 Risks).

---

## 2. CREDENTIALS

**No external account / API key / login is required to run the gates (Gate 1 → 2 → 3).**
All discovery is public web research (swarm, niche-library-research, deep-research) — no auth wall.

Conditional, only if all gates pass and the build branch is taken:
- **None hard-required.** A `DOI → PDF` path via LibGen scimag / IPFS gateways / Sci-Hub mirrors is
  unauthenticated by design. No Sci-Hub "API key" exists (that is part of what Gate 1 tests).
- *Optional nicety (not blocking):* an **Unpaywall email** (free, no key — just an email param) for the
  legal-OA leg already used by `paper-download-hack`. The user's email is on file; no human action needed.

**Human checkpoint trigger:** if — and only if — the build branch hits something that needs a login
(e.g. an authenticated mirror or a paid IPFS pinning service), STOP and hand off to the human per the
`meta`/`/goal` "never power through a credential wall" rule. Expected: this will not fire.

---

## 3. STOPPING CRITERION (one explicit, output-verifiable done condition)

**A file `meta/problem-statement-scihub-under-the-hood-19ll70u/GATE_VERDICT.md` exists and contains, for
each of Gate 1 / Gate 2 / Gate 3, an explicit verdict line of the form `Gate N: PASS|FAIL` plus the
cited evidence at the gate that fired; AND exactly one of the following terminal states holds:**

- **(Negative landing — expected most-likely):** the first failing gate's line reads `FAIL` with its
  evidence, and the verdict file's conclusion recommends keeping `paper-download-hack` as-is. (Run is
  DONE the moment a gate FAILs — `/goal` quits there.)

- **(Positive landing — all gates PASS):** all three lines read `PASS`, AND a PDF file for
  *Tactile Elastography* (2025) exists on disk (non-zero size, `file` reports `PDF document`), retrieved
  via the gate-validated method by a registered MCP connector — verifiable via `mcp-health` showing the
  connector reachable and the PDF present.

Either terminal state is a successful, verifiable completion. The criterion is confirmable purely from
on-disk artifacts (`GATE_VERDICT.md` contents + presence/type of the target PDF) — no subjective judgment.

---

## 4. ORDERED PLAN OF ATTACK

1. **Gate 1 — internals exposed? (`swarm`).** Spin up the parallel research team to hunt for *officially
   Sci-Hub-affiliated* internals: official repo/doc/DB-connection reference; the LibGen `scimag` DOI
   index dumps; the full-corpus torrents / IPFS mirrors; any "window under the hood." Capture verbatim
   evidence (URLs, dates, affiliation status). Write Gate-1 verdict.
   - If nothing officially-affiliated found → **STOP**, `Gate 1: FAIL`, write `GATE_VERDICT.md`, recommend
     status quo. (THOUGHTS expects this or a Gate-3 stop as most-likely.)
2. **Gate 2 — clear connection method? (`niche-library-research`).** For each critical framework Gate 1
   surfaced, research the *actual* connection mechanism (does it go `DOI → retrievable PDF`, or only
   `DOI → "have it?" boolean`? headless or browser-bound?). Reject scrape-equivalents that merely re-wrap
   the existing front-end (reinvention trap). Write Gate-2 verdict.
   - If no clear, non-scrape-equivalent method → **STOP**, `Gate 2: FAIL`.
3. **Gate 3 — reliable? (`deep-research`).** For each surviving method, gather *community-vouching*
   evidence: recent commits/stars/issues, independent "it worked for me" reports, mirror/gateway liveness
   corroborated across sources (NOT a single self-run check). Apply the strict bar: user-untested +
   community-vouched. Write Gate-3 verdict.
   - If nothing clears the reliability bar → **STOP**, `Gate 3: FAIL`.
4. **Phase A — establish connection.** (Only if Gates 1–3 all PASS.) Pin down exactly what is exposed and
   stand up a headless `DOI → PDF` resolution against it.
5. **Phase B — MCP connector.** First check for an existing maintained Sci-Hub/shadow-retrieval MCP
   (`consider-how-to-use-mcp-skills`); evaluate its reliability. If none exists or it's unreliable, build
   one (`mcp-server-dev:build-mcp-server`), register it with Claude Code, confirm reachable via `mcp-health`.
6. **Phase C — end-to-end test.** Resolve the DOI of *Tactile Elastography* (2025); retrieve the PDF via
   the gate-validated method/connector. Verify the file is a real PDF on disk. Distinguish "method broken"
   from "paper simply not in corpus" (Sci-Hub harvesting reportedly paused ~2021 — a 2025 paper may be absent).
7. **Finalize `GATE_VERDICT.md`** with all three gate lines + the terminal state, satisfying the stopping
   criterion. Do not modify `paper-download-hack` regardless of outcome (Cardinal Rule).
