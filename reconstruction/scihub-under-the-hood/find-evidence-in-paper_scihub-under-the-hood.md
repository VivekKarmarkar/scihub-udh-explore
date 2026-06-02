journal_metadata:
  paper: scihub-under-the-hood
  skill: find-evidence-in-paper
  created: '2026-06-02'
  format: YAML documents separated by --- markers. First doc = metadata, subsequent
    docs = indexed entries. Machine-friendly format consumed by Cat-2 highlighting
    skills.
---
index: 1
date: '2026-06-02'
status: matched
request: The agent's current tool drives a real browser to Sci-Hub's front door and
  asks nicely, like a person scraping the public page.
excerpt: 'That is exactly how the agent’s current tool, paper-download-hack, works
  today: it drives a real browser up to Sci-Hub’s front door and asks nicely, just
  like a person would.'
location:
  source: story PDF page 1
  section: Opening (the ritual)
  page_pdf: null
comments: 'SUPPORTS. Verbatim from the story PDF. The narrative''s ''walks up to the
  front door and asks nicely / reads the public page'' is a direct paraphrase. GATE_VERDICT.md
  reinforces: the clients and the skill reach Sci-Hub by ''HTTP-fetching the public
  Sci-Hub mirror front-end'' — ''architecturally identical to the existing paper-download-hack
  Sci-Hub leg.'''
---
index: 2
date: '2026-06-02'
status: matched
request: 'Sci-Hub is a thin storefront / thin shell bolted onto a giant vault of PDFs:
  it takes the identifier, looks it up, and hands back the file.'
excerpt: Sci-Hub is really just a thin storefront bolted onto a giant vault of PDFs
  — it takes your DOI, looks it up, and hands back the file.
location:
  source: story PDF page 1
  section: The hypothesis
  page_pdf: null
comments: SUPPORTS. Verbatim. The narrative's 'a counter and a vault / thin storefront
  over a giant vault' is the same image. The verdict on page 2 also says 'Sci-Hub
  is a thin shell over a vault.'
---
index: 3
date: '2026-06-02'
status: matched
request: The investigation built three locked gates; failing any one ends the quest,
  with no consolation prizes.
excerpt: to test it honestly, we built three locked gates. Fail any one, and the quest
  is over. No pretending, no consolation prizes.
location:
  source: story PDF page 1
  section: The hypothesis / test design
  page_pdf: null
comments: 'SUPPORTS. Verbatim. GATE_VERDICT.md header confirms the gate structure:
  ''Gate 1: PASS / Gate 2: FAIL / Gate 3: NOT REACHED.'''
---
index: 4
date: '2026-06-02'
status: matched
request: The clean dream — an official 'connect-to-our-database' doorway (API/SDK/endpoint)
  — does not exist; it is a myth.
excerpt: The clean dream — an official “connect-to-our-database” API — turned out
  to be a myth. … No API, no SDK, no public endpoint.
location:
  source: story PDF page 1
  section: Gate 1
  page_pdf: null
comments: 'SUPPORTS. Verbatim. GATE_VERDICT.md framework 1: ''No official Sci-Hub
  GitHub repo, public API, documented DB endpoint, or SDK exists.'' Narrative paraphrases
  ''API/SDK/endpoint'' as ''an official doorway for programs to plug into'' per the
  jargon brief.'
---
index: 5
date: '2026-06-02'
status: matched
request: Elbakyan keeps the engine room bolted shut on purpose — the code is private,
  guarded against moles, run by herself to avoid compromise.
excerpt: 'Alexandra Elbakyan, keeps the engine room bolted shut on purpose: the code
  is private, guarded against moles and saboteurs.'
location:
  source: story PDF page 1
  section: Gate 1
  page_pdf: null
comments: 'SUPPORTS. Verbatim story PDF. GATE_VERDICT.md framework 1 corroborates:
  ''Elbakyan stated that the PHP code, setup of the Linux web servers, and maintenance
  are all done by herself to avoid risk of moles or a broken team compromising the
  service.'' Narrative''s ''runs the code herself, guards it herself'' is grounded.'
---
index: 6
date: '2026-06-02'
status: matched
request: Sci-Hub does not make an article database publicly available.
excerpt: Sci-Hub does not make an article database publicly available.
location:
  source: GATE_VERDICT.md framework 1 / Gate-2 finding
  section: Gate 1 (no public DB)
  page_pdf: null
comments: SUPPORTS. Verbatim from GATE_VERDICT.md (greenelab manuscript quote). Grounds
  the narrative's 'simply does not hand out a public database.'
---
index: 7
date: '2026-06-02'
status: matched
request: In March 2017 Elbakyan/Sci-Hub tweeted a file listing every DOI it held —
  62,835,101 DOIs in alphabetical order — later growing past 88 million.
excerpt: 'On March 19, 2017, Sci-Hub tweeted: ‘If you like the list of all DOI collected
  on Sci-Hub, here it is: … 62,835,101 DOI in alphabetical order’. … the collection
  grew to ‘88,343,822 files’ as reported by Sci-Hub on 15 July 2022.'
location:
  source: GATE_VERDICT.md framework 2
  section: 'Gate 1 (window 1: the DOI list)'
  page_pdf: null
comments: 'SUPPORTS. Verbatim from GATE_VERDICT.md (released via @ringo_ring / Sci-Hub
  Twitter, 2017-03-19). Story PDF page 1 independently states: ''In 2017 Elbakyan
  herself tweeted a file — a list of every DOI Sci-Hub held, 62 million of them, later
  swelling past 88 million.'' Narrative''s exact figure 62,835,101 and ''past eighty-eight
  million by 2022'' are both grounded.'
---
index: 8
date: '2026-06-02'
status: matched
request: The whole PDF hoard lives mirrored inside Library Genesis as torrents — about
  81.5 TiB across 876 torrent files — organized so files sit in directories by their
  DOI prefix.
excerpt: 'Size: 81.5 TiB in 876 torrent files … Each torrent contains 100 ZIP files,
  each with 1000 PDFs distributed in directories by their DOI prefix.'
location:
  source: GATE_VERDICT.md framework 4 (ArchiveTeam)
  section: 'Gate 1 (window 2: torrents)'
  page_pdf: null
comments: 'SUPPORTS. Verbatim from GATE_VERDICT.md. Story PDF page 1: ''the whole
  PDF hoard lives mirrored inside Library Genesis as a wall of torrents: 81 terabytes
  of papers, neatly filed by DOI.'' Narrative''s ''eighty-one and a half terabytes
  … filed by fingerprint'' is grounded. ''Torrent'' is paraphrased per the jargon
  brief as ''a giant shared download split across many people''s computers.'''
---
index: 9
date: '2026-06-02'
status: matched
request: The DOI list is just a checklist — a boolean we-have-it membership index
  — it tells you whether Sci-Hub has a paper but never gives you the file; it contains
  no PDFs.
excerpt: The famous DOI list? Just a checklist — it tells you whether Sci-Hub has
  a paper, never gives it to you.
location:
  source: story PDF page 1
  section: Gate 2 (the checklist)
  page_pdf: null
comments: 'SUPPORTS. Verbatim story PDF. GATE_VERDICT.md framework 2 Gate-2 finding:
  ''BOOLEAN MEMBERSHIP INDEX ONLY — DOI → we have it, NOT DOI → PDF … it contains
  NO PDFs.'' Narrative''s ''guest list, not the party'' maps to this.'
---
index: 10
date: '2026-06-02'
status: matched
request: The database dump is pure metadata — card-catalog entries with no books attached
  — it does not contain the articles themselves.
excerpt: The database dump? Pure metadata — card-catalog entries with no books attached;
  it literally “does not contain the articles themselves.”
location:
  source: story PDF page 1
  section: Gate 2 (metadata only)
  page_pdf: null
comments: 'SUPPORTS. Verbatim story PDF, which itself quotes the source phrase. GATE_VERDICT.md
  framework 3: ''The database consists only of DOI and article metadata and does not
  contain the articles themselves.'' Narrative''s ''card-catalog cards … not a single
  book attached … does not contain the articles themselves'' is grounded.'
---
index: 11
date: '2026-06-02'
status: matched
request: The torrent hoard has the papers filed by DOI but no search desk — to pull
  one paper you must haul down the entire ~95 GiB torrent it sits in, and the collection
  has been frozen since late 2021.
excerpt: there is no search desk. To pull one paper you’d have to haul down the entire
  95-gigabyte chest it happens to sit in, and the whole collection has been frozen
  since late 2021.
location:
  source: story PDF page 1
  section: Gate 2 (no search desk)
  page_pdf: null
comments: 'SUPPORTS. Verbatim story PDF. GATE_VERDICT.md framework 4: ''Average torrent
  size: 95 GiB … to deterministically retrieve one paper you must identify and download
  the whole containing torrent … Since November 2021 Library Genesis Classic does
  not update its Sci-Hub repository.'' Narrative''s ''ninety-five gigabytes … frozen
  since late 2021'' is grounded.'
---
index: 12
date: '2026-06-02'
status: matched
request: Three third-party tools — SciDownl, scihub.py, PyPaperBot — each promise
  a tidy download command but under the hood all just open Sci-Hub's front door and
  scrape the page, the same thing the agent does.
excerpt: 'the tempting third-party tools — SciDownl, scihub.py, PyPaperBot — each
  promising a tidy download(doi). … Every single one does the exact same thing under
  the hood: it quietly opens Sci-Hub’s front door and scrapes the page — the very
  thing our agent already does.'
location:
  source: story PDF page 1
  section: Gate 2 (the tools)
  page_pdf: null
comments: 'SUPPORTS. Verbatim story PDF. GATE_VERDICT.md frameworks 6/7/8 all marked
  rejected_as_scrape_equivalent: true. Narrative''s ''reflection wearing a costume''
  matches the PDF''s ''our own reflection wearing a costume.'''
---
index: 13
date: '2026-06-02'
status: matched
request: 'Concretely: one tool keeps a local SQLite list of Sci-Hub mirror domains
  and crawls them; one takes a user-supplied --scihub-mirror; and scihub.py fetches
  the page and parses the iframe pointing at the PDF.'
excerpt: 'SciDownl uses SQLite as the local database to store all updated SciHub domains
  locally … --scihub-mirror: Mirror for downloading papers from sci-hub … res = self.sess.get(self.base_url
  + identifier, verify=False); s = self._get_soup(res.content); iframe = s.find(''iframe'').'
location:
  source: GATE_VERDICT.md frameworks 6, 8, 7
  section: Gate 2 (source-code reveal)
  page_pdf: null
comments: 'SUPPORTS. Verbatim from GATE_VERDICT.md per-framework findings. Grounds
  the narrative''s three concrete mechanisms: SciDownl''s SQLite mirror list + crawl,
  PyPaperBot''s --scihub-mirror, and scihub.py''s fetch-page-then-parse-iframe. Paraphrased
  to non-technical ''embedded frame that points at the PDF.'''
---
index: 14
date: '2026-06-02'
status: matched
request: No clear, headless, DOI-to-PDF connection method exists that is not a scrape-equivalent
  of the public front-end — Gate 2 fails.
excerpt: 'clear_connection_method_exists: false … No Gate-1 framework provides a CLEAR,
  HEADLESS, DOI→retrievable-PDF connection method that is NOT a scrape-equivalent
  of the public Sci-Hub front-end.'
location:
  source: GATE_VERDICT.md Gate 2 verdict
  section: Gate 2 (verdict)
  page_pdf: null
comments: SUPPORTS. Verbatim from GATE_VERDICT.md. Grounds the narrative's 'every
  real door turned out to be the front door in disguise; every true vault turned out
  to be a mountain too big to carry' — which is also the story PDF's closing line
  of the Gate 2 section.
---
index: 15
date: '2026-06-02'
status: matched
request: 'The hypothesis was half right: Sci-Hub is a thin shell over a vault and
  pieces have leaked into daylight, but the vault was never given a doorknob.'
excerpt: 'The hypothesis was half right: yes, Sci-Hub is a thin shell over a vault,
  and yes, pieces of that vault have leaked into daylight — but the vault was never
  given a doorknob.'
location:
  source: story PDF page 2
  section: The verdict
  page_pdf: null
comments: SUPPORTS. Verbatim story PDF. This is the load-bearing message of the narrative,
  reproduced faithfully.
---
index: 16
date: '2026-06-02'
status: matched
request: The recommendation is to keep paper-download-hack exactly as it is; it already
  uses the only door that opens, and rebuilding it would be the cardinal sin of touching
  what already works.
excerpt: keep paper-download-hack exactly as it is. It already uses the only door
  that opens. Rebuilding that same door and calling it “new” would be the cardinal
  sin of touching what already works.
location:
  source: story PDF page 2
  section: The verdict (recommendation)
  page_pdf: null
comments: 'SUPPORTS. Verbatim story PDF. GATE_VERDICT.md conclusion: ''KEEP the paper-download-hack
  skill AS-IS. Do not write connector code.'' Narrative paraphrases faithfully.'
---
index: 17
date: '2026-06-02'
status: matched
request: 'Closing wink: even with a magic back door, the 2025 target paper isn''t
  in the vault, because Sci-Hub paused uploads in December 2020 and suspended new
  publications in 2021 — the treasure room is sealed.'
excerpt: even if a magic back door did exist, our target paper — Tactile Elastography
  (2025) — almost certainly isn’t in the vault anyway. Sci-Hub stopped accepting new
  arrivals back in 2020. The treasure room is sealed, and the newest treasures never
  made it inside.
location:
  source: story PDF page 2
  section: Closing wink
  page_pdf: null
comments: 'SUPPORTS. Verbatim story PDF (2025 target paper; stopped 2020; treasure
  room sealed). GATE_VERDICT.md adds the precise mechanism: ''In December 2020, the
  site paused uploads due to legal troubles'' and ''suspended in 2021 upload of new
  publications.'' Narrative''s ''December of 2020, tangled up in legal trouble, paused
  taking in new uploads … the following year it stopped accepting new publications''
  is grounded.'
---
index: 18
date: '2026-06-02'
status: matched
request: The investigation sent a swarm of research agents to comb the web for Gate
  1 evidence.
excerpt: We sent out a swarm of research agents to comb the web.
location:
  source: story PDF page 1
  section: Gate 1 (method)
  page_pdf: null
comments: SUPPORTS. Verbatim story PDF. Grounds the narrative's 'a swarm of research
  agents fanned out across the web to look.'
