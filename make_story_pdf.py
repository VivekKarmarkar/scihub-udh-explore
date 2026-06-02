#!/usr/bin/env python3
"""Render the Sci-Hub-under-the-hood findings as a fun, flowing 1-2 page story PDF."""

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable,
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

# --- palette (session color: blue) ---------------------------------------
INK      = HexColor("#1a2740")   # near-black navy for body
BLUE     = HexColor("#1f4e9b")   # deep blue for the title
ACCENT   = HexColor("#2d7dd2")   # brighter blue for section heads
GOLD      = HexColor("#b8860b")   # warm accent for the verdict box border
VERDICTBG = HexColor("#f3f7fd")   # very light blue panel
MUTED    = HexColor("#5a6679")   # muted gray for the footer

OUT = "scihub-under-the-hood-story.pdf"

styles = getSampleStyleSheet()

title = ParagraphStyle(
    "StoryTitle", parent=styles["Title"], fontName="Helvetica-Bold",
    fontSize=23, leading=27, textColor=BLUE, spaceAfter=2, alignment=TA_CENTER,
)
subtitle = ParagraphStyle(
    "StorySub", parent=styles["Normal"], fontName="Helvetica-Oblique",
    fontSize=11.5, leading=15, textColor=MUTED, alignment=TA_CENTER, spaceAfter=10,
)
head = ParagraphStyle(
    "Head", parent=styles["Heading2"], fontName="Helvetica-Bold",
    fontSize=12.5, leading=15, textColor=ACCENT, spaceBefore=11, spaceAfter=4,
)
body = ParagraphStyle(
    "Body", parent=styles["Normal"], fontName="Helvetica",
    fontSize=10.4, leading=15.2, textColor=INK, alignment=TA_JUSTIFY, spaceAfter=7,
)
verdict = ParagraphStyle(
    "Verdict", parent=body, fontSize=10.6, leading=15.6, spaceAfter=4,
)
footer = ParagraphStyle(
    "Footer", parent=styles["Normal"], fontName="Helvetica-Oblique",
    fontSize=8.6, leading=11.5, textColor=MUTED, alignment=TA_CENTER,
)

def P(txt, st=body):
    return Paragraph(txt, st)

story = []

story.append(P("Sci-Hub Under the Hood", title))
story.append(P("An AI agent goes hunting for a secret back door &mdash; and brings back an honest map instead", subtitle))
story.append(HRFlowable(width="100%", thickness=1.1, color=ACCENT, spaceAfter=10))

story.append(P(
    "Every researcher knows the ritual. You hit a paywall, you sigh, you paste the DOI into Sci-Hub, "
    "and &mdash; most of the time &mdash; the paper appears. For a human it&rsquo;s muscle memory. For an AI agent it&rsquo;s "
    "a small adventure that ends with a browser quietly clicking around a website. That is exactly how the "
    "agent&rsquo;s current tool, <b>paper-download-hack</b>, works today: it drives a real browser up to Sci-Hub&rsquo;s "
    "front door and asks nicely, just like a person would."
))
story.append(P(
    "But that raised a tantalizing question. Sci-Hub is really just a thin storefront bolted onto a giant "
    "vault of PDFs &mdash; it takes your DOI, looks it up, and hands back the file. So could an agent skip the "
    "storefront entirely and talk to the vault <i>directly</i>? No flaky browser, no fragile page-scraping &mdash; just "
    "a clean query and a download. That was the hypothesis. And to test it <i>honestly</i>, we built three locked "
    "gates. Fail any one, and the quest is over. No pretending, no consolation prizes."
))

story.append(P("Gate 1 &mdash; Is there even a window into the vault?", head))
story.append(P(
    "We sent out a swarm of research agents to comb the web. The clean dream &mdash; an official "
    "&ldquo;connect-to-our-database&rdquo; API &mdash; turned out to be a myth. Sci-Hub&rsquo;s founder, Alexandra Elbakyan, keeps "
    "the engine room bolted shut <i>on purpose</i>: the code is private, guarded against moles and saboteurs. No API, "
    "no SDK, no public endpoint. But the gate didn&rsquo;t slam shut, because Sci-Hub did leave two windows cracked "
    "open. In 2017 Elbakyan herself tweeted a file &mdash; a list of every DOI Sci-Hub held, 62 million of them, "
    "later swelling past 88 million. And the whole PDF hoard lives mirrored inside Library Genesis as a wall of "
    "torrents: 81 terabytes of papers, neatly filed by DOI. Real artifacts, officially blessed. Gate 1 creaks open."
))

story.append(P("Gate 2 &mdash; Is there a door you can actually walk through?", head))
story.append(P(
    "Now the real test. A window you can peer through is not the same as a door you can walk through. Could any "
    "of these artifacts take a DOI and hand back a <i>PDF</i> &mdash; cleanly, headlessly, without driving a browser?"
))
story.append(P(
    "One by one, they let us down. The famous DOI list? Just a checklist &mdash; it tells you <i>whether</i> Sci-Hub has a "
    "paper, never gives it to you. The database dump? Pure metadata &mdash; card-catalog entries with no books attached; "
    "it literally &ldquo;does not contain the articles themselves.&rdquo; The 81-terabyte torrent hoard? The papers really "
    "<i>are</i> in there, filed by DOI &mdash; but there is no search desk. To pull one paper you&rsquo;d have to haul down the "
    "entire 95-gigabyte chest it happens to sit in, and the whole collection has been frozen since late 2021."
))
story.append(P(
    "That left the tempting third-party tools &mdash; SciDownl, scihub.py, PyPaperBot &mdash; each promising a tidy "
    "<b>download(doi)</b>. So we read their source code. Every single one does the exact same thing under the hood: "
    "it quietly opens Sci-Hub&rsquo;s <i>front</i> door and scrapes the page &mdash; the very thing our agent already does. "
    "Dressing one of them up as a shiny &ldquo;database connector&rdquo; would just be our own reflection wearing a costume. "
    "And so Gate 2 swings shut. Every real door is the front door in disguise; every true vault is a mountain too "
    "big to carry."
))

# --- verdict panel --------------------------------------------------------
verdict_flow = [
    Paragraph("The Verdict", ParagraphStyle(
        "VerdictHead", parent=head, textColor=GOLD, spaceBefore=0, spaceAfter=5)),
    Paragraph(
        "The hunt ends not with treasure, but with an honest map. The hypothesis was <i>half</i> right: yes, Sci-Hub "
        "is a thin shell over a vault, and yes, pieces of that vault have leaked into daylight &mdash; but the vault was "
        "never given a doorknob. So the recommendation writes itself: <b>keep paper-download-hack exactly as it is.</b> "
        "It already uses the only door that opens. Rebuilding that same door and calling it &ldquo;new&rdquo; would be the "
        "cardinal sin of touching what already works.", verdict),
    Paragraph(
        "A closing wink: even if a magic back door <i>did</i> exist, our target paper &mdash; <i>Tactile Elastography</i> (2025) "
        "&mdash; almost certainly isn&rsquo;t in the vault anyway. Sci-Hub stopped accepting new arrivals back in 2020. The "
        "treasure room is sealed, and the newest treasures never made it inside.", verdict),
]
panel = Table([[verdict_flow]], colWidths=[6.3 * inch])
panel.setStyle(TableStyle([
    ("BACKGROUND",    (0, 0), (-1, -1), VERDICTBG),
    ("BOX",           (0, 0), (-1, -1), 1.2, GOLD),
    ("LEFTPADDING",   (0, 0), (-1, -1), 14),
    ("RIGHTPADDING",  (0, 0), (-1, -1), 14),
    ("TOPPADDING",    (0, 0), (-1, -1), 11),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 11),
]))
story.append(Spacer(1, 4))
story.append(panel)

story.append(Spacer(1, 12))
story.append(HRFlowable(width="100%", thickness=0.6, color=MUTED, spaceAfter=6))
story.append(P(
    "Investigated autonomously by a meta-generated, three-gate research workflow &mdash; "
    "Gate&nbsp;1 PASS &middot; Gate&nbsp;2 FAIL &middot; Gate&nbsp;3 not reached. "
    "Full cited evidence (8 candidate frameworks, source URLs) lives in GATE_VERDICT.md.", footer))

doc = SimpleDocTemplate(
    OUT, pagesize=letter,
    leftMargin=0.85 * inch, rightMargin=0.85 * inch,
    topMargin=0.8 * inch, bottomMargin=0.7 * inch,
    title="Sci-Hub Under the Hood", author="Claude Code",
)
doc.build(story)
print("WROTE", OUT)
