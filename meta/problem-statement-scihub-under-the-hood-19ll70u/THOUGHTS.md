# THOUGHTS — scihub-under-the-hood-exploratory-research

> Pre-planning reasoning artifact. Written before any PLAN.md / solve workflow.
> Scope: feasibility-first exploration, per the problem statement's own three-gate structure.

---

## 1. Restated problem and what "solved" concretely means

**Restatement.**
The user reliably gets papers from Sci-Hub *manually* (4–5 years of paste-DOI → download). The agent's current equivalent is the `paper-download-hack` skill, whose Sci-Hub leg (step 3d) is pure **front-end browser scraping**: Playwright navigates `https://sci-hub.ru/<DOI>`, reads `document.querySelector('a[href*=".pdf"]').href` out of the rendered DOM, then curls that storage URL. That is fragile (depends on the live site being up, the right mirror domain, DOM structure unchanged, no CAPTCHA).

The **hypothesis under test**: Sci-Hub is "just a thin wrapper over a database." If that database — or a documented, supported way to query it — is reachable directly, then an agent could resolve `DOI → PDF` *without* driving a browser against a flaky public website. The deliverable would be more robust, headless, and parallelizable.

**What "solved" concretely means** (the bar the problem statement sets, and I accept it):
A solution exists only if **all three gates pass**:
1. There is a real **window into the internals** — an official Sci-Hub-affiliated framework / repo / doc describing how to connect to its backend store (Gate 1).
2. That framework yields a **clear, documented connection method** (Gate 2).
3. That method is **reliable** in the load-bearing sense the user defined: *the user hasn't personally tried it, so reliability must come from the community vouching for it — reviews, evidence of real use* (Gate 3).

If all three pass, the end-to-end success criterion is unambiguous and verifiable: **download the *Tactile Elastography* (2025) paper via this method** (Phase C), with an MCP connector (found-and-vouched, or newly built) registered in Claude Code (Phase B).

Crucially: "solved" here is *epistemic first, engineering second*. The honest primary output is the **gate verdict with evidence**, not a connector built on a foundation that doesn't exist. A well-reasoned "does-not-exist" that fires at Gate 1 or Gate 3 **is** a successful execution of this problem statement.

---

## 2. FEASIBILITY FIRST — does a solution even plausibly exist?

**My honest pre-research verdict: `uncertain`, leaning strongly toward "the *clean* solution the hypothesis imagines does NOT exist, but a *different* legitimate-internals path plausibly does."** Let me separate the two interpretations, because the hypothesis as literally worded almost certainly fails, while a charitable re-reading of it plausibly succeeds.

### Interpretation A — "a live, queryable Sci-Hub database/API I can connect to" → almost certainly DOES NOT EXIST
What I know about Sci-Hub's actual architecture (high confidence, from training knowledge — must still be verified at Gate 1):
- Sci-Hub's front-end is indeed a thin wrapper: it maps `DOI → internal storage path → serve PDF`. So the *premise* (thin wrapper over a store) is essentially **correct**.
- But there is **no official, documented, public database endpoint or API**. Sci-Hub has never published a "connect to our DB" SDK. The backend storage URLs the front-end emits are internal/CDN-ish and rotate; they are not a stable query interface.
- Sci-Hub is operated by one person (Alexandra Elbakyan) under active litigation. The operational posture is *adversarial to indexing/automation that it doesn't control*, not "here's our API, please integrate." An officially-supported connection method is contrary to its threat model.
- Therefore "connect to the database directly, the way the website does" via an *official, supported, documented* path is the interpretation most likely to die at **Gate 1 (no internals officially exposed)** or **Gate 2 (no clear/supported connection method)**.

### Interpretation B — "the corpus + its DOI index have been released as data artifacts" → plausibly DOES EXIST (but not as a live wrapper)
What genuinely exists in the wild (medium-high confidence, must verify):
- **The Sci-Hub / LibGen `scimag` DOI index** — Elbakyan has historically released the *list of DOIs* Sci-Hub holds (the famous "~88 million DOIs" dumps; LibGen `scimag` MySQL tables). This is a *metadata/index* artifact, not a fetch API.
- **The full-corpus torrents / IPFS mirrors** — the "rescue Sci-Hub" effort released the entire corpus as ~850 torrents (100+ TB) and there are IPFS gateways mirroring LibGen scientific articles. This is the closest thing to "the database," but it is a *bulk archive*, not a `DOI → single-PDF` query service, and pulling one paper out of it is not obviously easier than the current scrape.
- **Third-party unofficial clients** — `scidownl`, `scihub.py`, `PyPaperBot`, etc. These exist and have community traction, BUT they are **not affiliated with Sci-Hub** and almost all of them work by *scraping the same front-end the existing skill already scrapes*. So they would likely **fail Gate 1's "officially affiliated" test**, and even if charitably admitted, they offer no architectural improvement over the status quo and carry **Gate 3 reliability risk** (mirror rot, CAPTCHA, abandonment).

### Net feasibility judgment
- The **literal hypothesis (a connectable live DB / official API)**: I expect this to **fail Gate 1 or Gate 2**. Verdict leans `does-not-exist`.
- The **charitable internals (DOI-index dumps + torrent/IPFS corpus)**: this **exists as data**, so Gate 1 *could* pass — but it then very likely **fails Gate 3 (reliability)** for the specific user goal, because (a) torrents are 100+ TB and impractical for one-paper retrieval, (b) unofficial scraper libs are no more reliable than the current Playwright leg, (c) "community vouched + I haven't tried it" is a high bar that mirror-dependent tools rarely clear durably.
- Therefore the most probable honest outcome of running this is: **a `/goal`-style early exit at Gate 1 or Gate 3, with evidence**, NOT a built MCP connector. I am flagging this now so the plan budgets for "prove the negative cleanly" rather than "force a connector into existence."

I am recording the overall structured feasibility as **`uncertain`** only because Gate 1 must actually be run (swarm research) before I assert the negative as fact — the problem statement explicitly designed Gate 1 as the empirical check, and my Cardinal Rule is to run the discovery stage rather than substitute a confident guess. My *expectation* is "the clean DB API does not exist; expect a Gate-1 or Gate-3 stop."

---

## 3. Key unknowns / what must be learned

1. **Gate 1 empirics:** Is there *any* official Sci-Hub artifact (repo, doc, page) that describes connecting to its store? (Expected: no official one; need to confirm and capture the search evidence.)
2. **Index vs. corpus vs. live:** Do the LibGen `scimag` DOI dumps / Sci-Hub DOI torrents still exist, are they current, and do they actually let you go from DOI → *retrievable PDF*, or only DOI → "we have it" boolean?
3. **IPFS path viability:** Is there a working IPFS/LibGen gateway that resolves a single article by DOI (or by LibGen hash derived from DOI) to a downloadable PDF, headlessly, without a browser? Is it up *now*?
4. **Third-party library mechanism:** Do `scidownl` / `PyPaperBot` / `scihub.py` connect to anything other than the front-end? (Expected: no — they scrape. Need to confirm so we don't reinvent the current skill.)
5. **"Affiliated" admissibility:** Does the user count community tools as passing Gate 1, or strictly "officially affiliated with Sci-Hub"? The statement says "officially affiliated" — this likely **excludes** the third-party libs. Must honor the strict reading.
6. **Reliability evidence quality (Gate 3):** For any candidate, what does community signal actually look like — recent GitHub stars/commits, recent "it worked for me" reports, or stale 2019 README's against dead mirrors?
7. **MCP landscape (Phase B):** Does an MCP server for Sci-Hub / academic shadow retrieval already exist and is it maintained? (Low prior, must check.)
8. **The current mirror reality:** Which Sci-Hub domain is live right now (`.ru`, `.se`, `.st`, …), and is the front-end currently CAPTCHA-gated? This bounds even the fallback.
9. **Target-paper specifics:** What is the DOI of *Tactile Elastography* (2025)? Is it even *in* Sci-Hub's corpus (Sci-Hub's automated harvesting reportedly paused ~2021 for new content due to litigation — a 2025 paper may simply not be there, which would sink Phase C regardless of method).

---

## 4. Assumptions and risks

**Assumptions**
- The problem is genuinely feasibility-first: a clean, evidenced "no" is an acceptable and valuable deliverable (the statement's three-gate "/goal quits" design confirms this).
- "Officially affiliated" is meant strictly — third-party scrapers do not satisfy Gate 1 on their own.
- "Reliable" = community-vouched + user-untested; my own one-off success would *not* satisfy it.
- The end-to-end test is the binding success criterion only *if* all gates pass.

**Risks**
- **Reinvention risk:** The biggest trap is "succeeding" by wrapping the same front-end scrape the existing `paper-download-hack` skill already does, and calling it a new architecture. That violates the user's Cardinal Rule (don't rebuild working things) *and* doesn't actually answer the hypothesis. Must explicitly reject scrape-equivalent "solutions."
- **Legal/ethical surface:** Sci-Hub is copyright-disputed and under active litigation. Bulk-corpus or DB-style access is a materially larger footprint than one-off fallback fetches. The plan must keep this visible and not silently escalate from "fallback fetch" to "ingest the shadow library."
- **Volatility risk:** Mirrors, IPFS gateways, and torrents rot fast. Anything I "verify works today" may be the opposite of "reliable" in the Gate-3 sense — a single live check is not community vouching.
- **Target-not-in-corpus risk:** Even a perfect method fails Phase C if *Tactile Elastography* (2025) was never harvested. Phase C could fail for reasons orthogonal to the connection method — must distinguish "method broken" from "paper absent."
- **Over-trusting training memory:** My architectural recollection (scimag dumps, 88M DOI list, torrent release) is plausible but dated; Gate 1 swarm research must confirm before any claim ships.
- **Skill-discipline risk:** Per the user's standing instructions, I must drive Gate 1 with the **swarm** skill and Gate 2 with **niche-library-research**, not ad-hoc improvisation. The plan must call those skills, not paraphrase them.

---

## 5. Candidate approaches (2–4) with trade-offs

### Approach 1 — Run the gates faithfully; expect & cleanly document a Gate-1/Gate-3 stop *(recommended primary)*
Use **swarm** for Gate 1 (hunt for officially-affiliated internals/docs/repos), **niche-library-research** for Gate 2 on anything Gate 1 surfaces, then apply the strict Gate-3 reliability test. Treat an evidenced early exit as the deliverable.
- **Pros:** Honors the problem statement's exact design and the user's "obey-the-skill" rule. Cheapest path to the *true* answer. Produces durable evidence either way. Doesn't risk building on sand.
- **Cons:** "Most likely outcome is a no" can feel anticlimactic — but that is the honest answer and the statement explicitly blesses it.

### Approach 2 — DOI-index + IPFS/LibGen retrieval (the "real database" interpretation)
If Gate 1 surfaces the `scimag` DOI dumps / corpus torrents / a live LibGen-IPFS gateway, build a headless `DOI → LibGen scimag record → IPFS/CDN PDF` resolver, wrapped as the Phase-B MCP connector.
- **Pros:** This is the *actual* "database under the hood" the hypothesis imagines; if it works it's genuinely more robust and headless than browser scraping. Index dumps are arguably the most "officially affiliated" artifact that exists.
- **Cons:** High legal footprint; gateway/torrent volatility likely sinks Gate 3; index may only give "have it?" not a fetch URL; bulk torrents are impractical for single-paper retrieval. Significant build cost for a method that may still not clear "reliable."

### Approach 3 — Adopt/evaluate an existing third-party client or MCP server as the connector
Evaluate `scidownl` / `PyPaperBot` / `scihub.py` / any existing Sci-Hub MCP via niche-library-research; if one is maintained and community-vouched, register it as the Phase-B connector.
- **Pros:** No reinvention; fastest to a *runnable* artifact; community signal is directly measurable (stars/commits/issues).
- **Cons:** Almost certainly **fails Gate 1's "officially affiliated"** test (these scrape the front-end). Mechanically equivalent to the existing skill → reinvention risk, no architectural gain. Reliability is mirror-dependent and historically flaky.

### Approach 4 — Negative-result report only, no build *(fallback if gates fail, which is likely)*
If Gate 1 or Gate 3 fires, produce the structured gate verdict + evidence and explicitly recommend *keeping the existing `paper-download-hack` Sci-Hub leg as-is* (Cardinal Rule: don't touch what works), with the finding that no superior officially-internal, reliable programmatic path exists today.
- **Pros:** Maximally honest; respects "never rebuild working things"; closes the question with evidence; cheap.
- **Cons:** No new tool — but that is the correct outcome if the foundation isn't there.

**Direction:** Lead with **Approach 1** (run the gates with the prescribed skills). Branch into **Approach 2** only if Gate 1 genuinely surfaces affiliated index/corpus internals *and* they survive Gate 3; consider **Approach 3** only as a Gate-1-charitable side-evaluation; fall to **Approach 4** as the most probable honest landing.
