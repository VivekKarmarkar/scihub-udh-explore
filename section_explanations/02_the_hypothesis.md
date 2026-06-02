# Beat 2 — The tantalizing hypothesis

**Core idea:** Sci-Hub is really just a thin storefront bolted onto a giant vault of PDFs.
It takes your DOI, looks it up, hands back the file. So the tantalizing question: could an
agent skip the storefront entirely and talk to the vault directly? No flaky browser, no
fragile page-scraping — just a clean query and a clean download. (Story PDF, page 1.)

**The honest test design:** three locked gates. Fail any one and the quest is over. No
pretending, no consolation prizes.
- Gate 1 — is there even a window into the vault? (Does an officially-affiliated artifact
  that exposes the backend store exist at all?)
- Gate 2 — is there a door you can actually walk through? (Can any artifact take a DOI and
  hand back a PDF, cleanly, headlessly, without driving a browser?)
- Gate 3 — reliability. (Never reached.)

**Grounding (GATE_VERDICT.md):** "Gate 1: PASS / Gate 2: FAIL / Gate 3: NOT REACHED." The
clean dream is called "Interpretation A: a connectable live Sci-Hub database or official
'connect to our DB' API/SDK" — and it is FALSE.

**Jargon to defuse:** "API/SDK/endpoint" — introduce plainly as "an official doorway for
programs to plug into."
