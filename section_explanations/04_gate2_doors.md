# Beat 4 — Gate 2: Is there a door you can actually walk through?

**The real test.** A window you can peer through is not the same as a door you can walk
through. Could any of these artifacts take a DOI and hand back a PDF — cleanly, headlessly,
without driving a browser? One by one, they let the agent down.

1. **The DOI list is just a checklist.** It's a boolean "we-have-it" membership index —
   DOI → yes/no. It tells you WHETHER Sci-Hub has a paper; it never gives you the paper.
   It contains no PDFs, no URLs, no file mapping. (GATE_VERDICT.md, framework 2 Gate-2
   finding: `resolves_doi_to_pdf: false`.)

2. **The database dump is pure metadata.** The LibGen scimag SQL dump
   (scimag_2020-05-30.sql.gz, ~10.35 GB, indexing ~82.5M articles) is card-catalog entries
   with no books attached. Verbatim: it "does not contain the articles themselves." A row
   per article keyed by DOI — never a PDF. (GATE_VERDICT.md, framework 3.)

3. **The torrent hoard has the books but no search desk.** The PDFs really are in there,
   filed by DOI prefix — so DOI → PDF is structurally possible and is NOT a front-end
   scrape. BUT there is no per-DOI query endpoint. To pull one paper you'd have to identify
   and haul down the entire ~95 GiB torrent it happens to sit in (avg torrent size 95 GiB;
   81.5 TiB total). And the corpus is frozen: "Since November 2021 Library Genesis Classic
   does not update its Sci-Hub repository." A mountain too big to carry, for one paper.
   (GATE_VERDICT.md, framework 4.)

4. **The third-party tools are the front door in disguise.** SciDownl, scihub.py,
   PyPaperBot — each promises a tidy `download(doi)`. Reading their source code: every
   single one HTTP-fetches the public Sci-Hub mirror front-end and parses the rendered
   HTML/iframe for the PDF link. Confirmed at source level for scihub.py:
   `self.base_url + identifier` → BeautifulSoup → `iframe src`. SciDownl keeps a local
   SQLite list of mirror domains and crawls them. PyPaperBot uses a user-supplied
   `--scihub-mirror`. All three are headless and DO land a real PDF — but by scraping the
   exact front door the agent already uses. "Architecturally identical to the existing
   paper-download-hack Sci-Hub leg." (GATE_VERDICT.md, frameworks 6, 7, 8.)

**Verdict:** Gate 2 swings shut. Every real door is the front door in disguise; every true
vault is a mountain too big to carry. `clear_connection_method_exists: false`.
