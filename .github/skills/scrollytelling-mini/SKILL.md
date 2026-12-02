---
name: scrollytelling-mini
description: Workshop edition - turns one raw idea (1-2 sentences, told by the user in this conversation) into a 7-beat customer story and builds both a PowerPoint deck (.pptx) and a single-file HTML page from it. Use for workshop, training, exercise, "I have an idea for a pitch", quick pitch, short customer presentation, deck from an idea, PPT plus live page. For a full scroll-driven story site, use the scrollytelling skill instead. Never reuse a theme, story, or beats from other skills or earlier sessions - the only valid story input is the user's own idea.
---

# Scrollytelling Mini (Workshop Edition)

From **one idea** to a customer presentation in three steps. Same core as the
full scrollytelling skill - client is the hero, "Why change?" comes before
"Why us?", a gate sits between the acts, Act II mirrors Act I - but everything
that takes workshop time (research protocol, claims register, publishing) is cut.

## Start protocol (hard rule for the first reply)

The **first** thing you ever output in this skill is the design setup batch
(Step 1) plus the request for the idea - four short questions, nothing else.
No story text, no beats, no example story, no theme of your own invention
before the user answers. Do not import a story or theme from the full
scrollytelling skill, from earlier sessions, or from any example you remember:
the story is invented **after** Step 1 + Step 2, from the user's idea only.
If the user already supplied the idea or design answers in their first message,
ask only what is still missing - but never skip the design questions silently.

**Language defaults to English unless asked otherwise. Never show JSON or code
to the user; speak in story terms. The user runs no commands - you do.**

## Step 1 - Design setup (always first, 3 questions)

Ask before anything else, in one short batch with defaults:

1. **Brand name for the header/title slide.** Default: `allwaysbeginner`.
2. **Corporate colours.** Offer 3 presets or let the user paste 3 hex values:
   - *Sachlich*: background `#FFFFFF`, text `#161616`, accent `#1D4ED8`
   - *Nuechtern-exekutiv*: background `#F6F6F6`, text `#161616`, accent `#0F6B5C`
   - *Dramaturgisch*: background `#131313` (Act I dark), text `#F4F4F4`, accent `#D97706`
3. **Fonts.** Two fonts only, PPT-safe (must exist in PowerPoint): headings + body.
   Default: Calibri Light / Calibri. Offer: Georgia/Calibri, Arial/Arial,
   Trebuchet/Trebuchet. (For the HTML page you may substitute the closest free
   Google font, e.g. Plex or Source Sans - the PPT stays on system fonts.)

Record the setup as `tokens.json` in the story folder (schema below). It is
binding for both outputs; never mix colours or fonts later.

## Step 2 - Story (7 beats, one screen, quick approval)

Take the user's idea (if not given: ask "What is the idea, in 1-2 sentences?").
Ask at most 3 follow-ups: who is the audience, what is the biggest obstacle,
what should the reader do afterwards.

Propose the 7 beats in chat, <= 45 words each, format `# - Beat - text -
transformation`:

| # | Beat | Purpose |
|---|------|---------|
| 1 | ordinary-world | the audience's reality today |
| 2 | trigger | what forces a look up |
| 3-4 | symptom A, symptom B | two concrete pains in their words |
| 5 | **GATE** | the question the audience must answer "yes" - one word: "So?" / "And now?" |
| 6 | solution | answers symptom A and B explicitly (mirror rule) |
| 7 | next-step | one small concrete ask (meeting, test, workshop) |

Hard rules: nothing vendor-branded before the gate (brand header is the only
exception); every Act-I symptom is answered in beat 6; one idea per beat.
**Build nothing before the user says yes.**

## Step 3 - Build (after approval, both outputs)

Create a folder named as the story slug. Write two files:

`story.json` - 7 steps using the same schema as the full skill:
`{"title": "...", "claims": [], "steps": [{"act": 1, "kind": "...", "text": "...",
"transformation": "...", "meaning": "...", "gate": false, "claims": [], "mirrors": [], "alt": "..."}]}`
(act 1 for beats 1-4, the gate step marks `gate: true`, beats 6-7 are act 2,
beat 6 lists `mirrors: ["symptom A", "symptom B"]`.)

`tokens.json`:
`{"brand": "allwaysbeginner", "title": "<story title>", "font_head": "Calibri Light",
"font_body": "Calibri", "colors": {"bg": "FFFFFF", "text": "161616", "accent": "1D4ED8"}}`

Then produce:

1. **`deck.pptx`** - run `python3 <skill-dir>/scripts/build-deck.py <folder>/story.json <folder>/tokens.json <folder>/deck.pptx`.
   If python-pptx is missing, install it first (`pip install python-pptx` - free);
   you run this, never the user. Opens in any PowerPoint, 16:9, one beat per
   slide, the gate slide in accent colour, speaker notes carry the transformation.
2. **`<slug>.html`** - write it yourself: one self-contained file (inline CSS/JS,
   no libraries), one section per beat, native scroll with IntersectionObserver
   fades, tokens as CSS variables, fixed header `brand - title`, the gate section
   flips the page theme (dark <-> light) using the accent.

Then check silently (fix yourself, never show raw output): no beat over 45
words, gate exists, beat 6 mirrors both symptoms, no brand/product name before
the gate. If the full scrollytelling skill is installed in the same
skills folder, its validator works too (if it is absent, run the same
checks directly on the text):
`python3 ../scrollytelling/scripts/validate-story.py <folder>/story.json`.

Deliver: open `deck.pptx` and the HTML file for the user (double-click works for
both). Report in one line: "Deck und Seite sind fertig: 7 Schritte, Gate sitzt,
beide Probleme aus Akt I sind in Schritt 6 gespiegelt." Iterate if feedback
comes; after every change, re-check.

## Workshop notes

- Target: participants reach both files in ~45 minutes (setup 5 min, story
  15 min, build 10 min, polish 15 min).
- The teaching point is the gate and the mirror - if time runs short, ship PPT
  only; the HTML is the "live bonus", never the other way round.
- Design tokens are locked after Step 1: late colour or font wishes are
  allowed, but then regenerate - never hand-edit single slides.
