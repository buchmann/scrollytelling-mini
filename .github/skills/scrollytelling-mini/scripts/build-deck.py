#!/usr/bin/env python3
"""build-deck.py - story.json + tokens.json -> deck.pptx (16:9, one beat per slide).

Usage: python3 build-deck.py <story.json> <tokens.json> <out.pptx>
Requires: python-pptx (pip install python-pptx, free).
Gate slides render in accent colour; speaker notes carry transformation+meaning.
"""
import json
import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


def rgb(hexstr, default="161616"):
    h = (hexstr or default).lstrip("#")
    return RGBColor.from_string(h if len(h) == 6 else default)


def label_for(step, idx):
    kind = step.get("kind", f"step {idx}")
    return kind.replace("-", " ").strip().upper()


def bg(slide, color):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = color


def box(slide, l, t, w, h, text, size, color, font, bold=False, align=PP_ALIGN.LEFT):
    tb = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    f = run.font
    f.size = Pt(size)
    f.bold = bold
    f.name = font
    f.color.rgb = color
    return tb


def main():
    if len(sys.argv) != 4:
        print("FAIL usage: build-deck.py <story.json> <tokens.json> <out.pptx>")
        return 1
    story = json.load(open(sys.argv[1], encoding="utf-8"))
    tok = json.load(open(sys.argv[2], encoding="utf-8"))

    brand = tok.get("brand", "allwaysbeginner")
    title = tok.get("title") or story.get("title", "Eine Geschichte")
    fh = tok.get("font_head", "Calibri Light")
    fb = tok.get("font_body", "Calibri")
    c = tok.get("colors", {})
    C_BG, C_TX, C_AC = rgb(c.get("bg", "FFFFFF")), rgb(c.get("text", "161616")), rgb(c.get("accent", "1D4ED8"))
    C_DIM = rgb(c.get("dim", "6F6F6F"))

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # cover
    s = prs.slides.add_slide(blank)
    bg(s, C_BG)
    box(s, 0.9, 0.7, 11.5, 0.5, brand.upper(), 16, C_AC, fb, bold=True)
    box(s, 0.9, 2.6, 11.5, 2.2, title, 44, C_TX, fh, bold=True)
    box(s, 0.9, 6.7, 11.5, 0.4, "", 12, C_DIM, fb)

    steps = story.get("steps", [])
    for i, st in enumerate(steps, 1):
        gate = bool(st.get("gate"))
        s = prs.slides.add_slide(blank)
        bg(s, C_AC if gate else C_BG)
        txt_color = C_BG if gate else C_TX
        lbl_color = C_BG if gate else C_DIM
        box(s, 0.9, 0.55, 11.5, 0.4,
            f"{i}  -  {label_for(st, i)}" + ("  -  TOR" if gate else ""),
            13, lbl_color, fb)
        words = len((st.get("text") or "").split())
        size = 32 if words <= 25 else (28 if words <= 45 else 24)
        box(s, 0.9, 2.2, 11.5, 3.2, st.get("text", ""), size, txt_color,
            fh if gate else fb, bold=gate)
        notes = st.get("alt", "")
        extra = " | ".join(x for x in (st.get("transformation"), st.get("meaning")) if x)
        s.notes_slide.notes_text_frame.text = (notes + (" - " if notes and extra else "") + extra) or "-"

    prs.save(sys.argv[3])
    print(f"OK {len(steps)} beats + cover -> {sys.argv[3]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
