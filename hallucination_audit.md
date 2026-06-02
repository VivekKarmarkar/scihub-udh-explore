# Hallucination Audit — Sci-Hub Under the Hood Podcast (podcastify-plus)

## Summary

18 substantive claims in `narrative_refined.md` were checked against TWO grounding corpora:

1. The story PDF (`scihub-under-the-hood-story.pdf`), extracted per-page to
   `raw_pages/page_1_raw.txt` and `raw_pages/page_2_raw.txt` via
   `~/.claude/skills/reproduce-page-basic/helpers/extract_pdf_text.py`.
2. The full cited-evidence file
   `meta/problem-statement-scihub-under-the-hood-19ll70u/GATE_VERDICT.md` (grepped directly).

Verbatim journal entries with excerpts and source labels are at:

`reconstruction/scihub-under-the-hood/find-evidence-in-paper_scihub-under-the-hood.md`

**Result: 18 of 18 substantive claims SUPPORTS. 1 correction applied (an ungroundable
specific dropped). Zero claims shipped that contradict or are unsupported by the two sources.**

This was a dual-corpus check per the orchestrator's brief: the story PDF supplies voice/arc/tone,
and GATE_VERDICT.md supplies the groundable factual detail. Every specific number, name, and
quoted phrase in the narrative was traced verbatim to at least one of the two sources.

## Corrections applied

### Correction 1 — Invented paywall price dropped

| Field | Value |
|---|---|
| Location | Opening paragraph |
| Original claim in `narrative_refined.md` (first draft) | "Thirty-nine dollars to read one article you'll skim for four minutes." |
| Sources say | `grep` for `39`, `thirty-nine`, and `$` across both `raw_pages/page_*_raw.txt` and `GATE_VERDICT.md` returned NO price figure. Only the word "paywall" (story PDF page 1) is grounded. |
| Issue | A specific dollar amount that appears in NEITHER source — a fabricated concrete detail, exactly the kind of ungroundable specific the brief forbids. |
| Correction | Replaced with "Some eye-watering fee to read one article you'll skim for four minutes." — keeps the grounded paywall framing, drops the invented number. Applied to `narrative_final.md`. |

## All claims verified (clean list)

Each row corresponds to a journal entry in the reconstruction journal. "Source" is the
corpus the verbatim excerpt was found in (PDF page = story PDF; GV = GATE_VERDICT.md).

| # | Claim | Source | Status |
|---|---|---|---|
| 1 | Current tool drives a real browser to Sci-Hub's front door and asks nicely (front-end scrape) | PDF p1 + GV | supports |
| 2 | Sci-Hub is a thin storefront/shell over a giant vault; takes DOI, looks it up, hands back file | PDF p1, p2 | supports |
| 3 | Three locked gates; fail any one and the quest ends; no consolation prizes | PDF p1 + GV | supports |
| 4 | No official API/SDK/public endpoint — the clean "connect to our DB" doorway is a myth | PDF p1 + GV | supports |
| 5 | Elbakyan keeps the engine room shut on purpose; code private, anti-mole, run by herself | PDF p1 + GV | supports |
| 6 | Sci-Hub does not make an article database publicly available | GV | supports |
| 7 | March 2017 tweet: 62,835,101 DOIs alphabetical; later grew past 88M (88,343,822 by 2022) | GV + PDF p1 | supports |
| 8 | LibGen torrents: 81.5 TiB across 876 torrents; files in directories by DOI prefix | GV + PDF p1 | supports |
| 9 | DOI list is a boolean checklist — tells you whether, never gives the file; no PDFs inside | PDF p1 + GV | supports |
| 10 | SQL dump is pure metadata — card-catalog with no books; "does not contain the articles themselves" | PDF p1 + GV | supports |
| 11 | Torrent hoard has no search desk; one paper means hauling the whole ~95 GiB torrent; frozen since late 2021 | PDF p1 + GV | supports |
| 12 | SciDownl, scihub.py, PyPaperBot all just scrape Sci-Hub's front door under the hood | PDF p1 + GV | supports |
| 13 | Mechanisms: SciDownl SQLite mirror crawl; PyPaperBot `--scihub-mirror`; scihub.py fetch+iframe parse | GV | supports |
| 14 | `clear_connection_method_exists: false` — no clean headless DOI→PDF path that isn't a front-end scrape | GV | supports |
| 15 | Half-right hypothesis: thin shell over a vault, pieces leaked, but the vault has no doorknob | PDF p2 | supports |
| 16 | Keep paper-download-hack as-is; only door that opens; rebuilding = cardinal sin of touching what works | PDF p2 + GV | supports |
| 17 | Closing wink: 2025 target paper isn't in the vault; Dec-2020 upload pause, 2021 suspension; room sealed | PDF p2 + GV | supports |
| 18 | A swarm of research agents combed the web for Gate 1 evidence | PDF p1 | supports |

## Claims NOT subject to formal verification (framing / analogy, not factual claims)

Per the delight brief, the narrative uses pedagogical scaffolding that is not a claim about the
sources and was therefore not journaled as evidence:

- **Jargon paraphrases** — "DOI = a paper's fingerprint/barcode", "scraping = a robot quietly
  reads the public webpage", "torrent = a giant shared download split across many people's
  computers", "API/SDK/endpoint = an official doorway for programs to plug into". These are the
  brief's mandated analogies, not factual assertions.
- **Sensory imagery** — "a counter and a vault", "a shipping container to get one book", "a
  guest list, not the party", "the agent's own reflection wearing a costume" (the costume image
  is actually grounded — story PDF page 1 uses "our own reflection wearing a costume"), "the
  lights off and the doors welded shut". Scene-setting, not claims.
- **Second-person framing** — "you skim for four minutes", "everyone who's ever done research
  knows the ritual". Conversational address, not measurable claims.
- **Narrator reflection in the close** — "something rarer, and honestly a lot more useful … the
  quiet confidence of knowing the simple tool was the right tool all along." Framed as the
  narrator's takeaway, supported in spirit by the story PDF's verdict and GATE_VERDICT.md's
  recommendation.

## Pipeline

1. Extracted per-page raw text of the story PDF via `extract_pdf_text.py` → `raw_pages/`.
2. Treated `GATE_VERDICT.md` as the second grounding corpus (plain markdown, grepped directly).
3. For each substantive claim, located the verbatim supporting excerpt via `grep` across BOTH
   corpora (commands logged in the run; every claim returned at least one verbatim hit).
4. Appended each as an indexed journal entry via
   `~/.claude/skills/find-evidence-in-paper/helpers/append_journal_entry.py` (18 entries),
   each recording the verbatim excerpt, the source label, the section, and AI commentary on the
   evidential relationship.
5. The one claim that returned NO grounding hit (the "$39" paywall price) was corrected in
   `narrative_final.md` and logged above.

## Verdict

`narrative_final.md` is grounded in the story PDF and GATE_VERDICT.md. Zero outright
hallucinations shipped. One fabricated specific (a dollar price) was caught and dropped. Safe
to ship to TTS.
