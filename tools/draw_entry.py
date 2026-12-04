#!/usr/bin/env python3
"""Draw the news-image-20261204 front page (1024x1024).

Layout: newspaper front page. Masthead with the date, a 2x2 grid of
editorial photo panels, each with a kicker, a headline and a one-deck
summary, plus a bottom strip of short briefs. All text is rendered here
with PIL (never baked into the AI panels), and every text block is
measured with real font metrics and asserted to fit before saving.

Output is JPEG bytes written to entry.png (the kit allows a JPEG whose
name stays entry.png), kept under the 1 MiB cap.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
PANELS = os.path.join(REPO, "panels")

W, H = 1024, 1024
BG = (246, 241, 231)          # newsprint off-white
INK = (17, 17, 17)            # near-black
RED = (163, 22, 33)           # masthead / kicker red
GREY = (90, 86, 78)           # deck grey

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines, each fitting max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_block(draw, x, y, max_w, lines, fnt, fill, leading):
    """Draw lines top-left anchored; return the y just below the block."""
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def fit_panel(path, tw, th):
    """Centre-crop a source panel to the target box, exactly tw x th."""
    img = Image.open(path).convert("RGB")
    return ImageOps.fit(img, (tw, th), Image.LANCZOS)


def main():
    page = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(page)

    # ---- masthead ---------------------------------------------------
    title_f = font(SERIF_B, 62)
    date_f = font(SANS_B, 25)
    tag_f = font(SANS, 15)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=title_f)
    d.text(((W - tw) / 2, 14), title, font=title_f, fill=INK)
    date = "FRIDAY, 4 DECEMBER 2026"
    dw = d.textlength(date, font=date_f)
    d.text(((W - dw) / 2, 86), date, font=date_f, fill=RED)
    tag = "THE DAY'S WORLD NEWS  —  IN ONE PAGE"
    gw = d.textlength(tag, font=tag_f)
    d.text(((W - gw) / 2, 118), tag, font=tag_f, fill=GREY)
    d.rectangle([28, 140, W - 28, 143], fill=RED)

    # ---- story grid -------------------------------------------------
    stories = [
        {
            "panel": "panel-duterte.jpg",
            "kicker": "MANILA  •  IMPEACHMENT TRIAL",
            "headline": "DUTERTE TAKES THE STAND",
            "deck": ("Philippine VP Sara Duterte testifies under oath in her "
                     "Senate trial over P817m in unexplained wealth."),
        },
        {
            "panel": "panel-huang.jpg",
            "kicker": "WASHINGTON  •  AI CHIPS",
            "headline": "HUANG GRILLED IN SENATE",
            "deck": ("Jensen Huang faces senators over China chip claims and "
                     "admits AI chips were smuggled to China."),
        },
        {
            "panel": "panel-elnino.jpg",
            "kicker": "GENEVA  •  CLIMATE",
            "headline": "STRONGEST EL NIÑO EVER",
            "deck": ("UN: Pacific seas 3.7°C above normal; November was the "
                     "first month past 2°C of warming."),
        },
        {
            "panel": "panel-kyiv.jpg",
            "kicker": "KYIV  •  WAR",
            "headline": "KYIV MALL HIT, 4 KILLED",
            "deck": ("The German embassy is damaged as Russian strikes on "
                     "the capital continue."),
        },
    ]

    margin, gutter = 28, 20
    cell_w = (W - 2 * margin - gutter) // 2          # 474
    panel_h = 268
    kicker_f = font(SANS_B, 15)
    head_f = font(SANS_B, 30)
    deck_f = font(SANS, 18)
    head_lead, deck_lead = 34, 22
    origins = [(margin, 156), (margin + cell_w + gutter, 156),
               (margin, 572), (margin + cell_w + gutter, 572)]

    for story, (cx, cy) in zip(stories, origins):
        img = fit_panel(os.path.join(PANELS, story["panel"]), cell_w, panel_h)
        page.paste(img, (cx, cy))
        d.rectangle([cx, cy + panel_h - 3, cx + cell_w, cy + panel_h], fill=RED)

        ty = cy + panel_h + 8
        d.text((cx, ty), story["kicker"], font=kicker_f, fill=RED)
        ty += 22
        head_lines = wrap(d, story["headline"], head_f, cell_w)
        assert len(head_lines) <= 2, f"headline overflows: {story['headline']!r}"
        for line in head_lines:
            assert d.textlength(line, font=head_f) <= cell_w
        ty = draw_block(d, cx, ty, cell_w, head_lines, head_f, INK, head_lead)
        deck_lines = wrap(d, story["deck"], deck_f, cell_w)
        assert len(deck_lines) <= 2, f"deck overflows: {story['deck']!r}"
        for line in deck_lines:
            assert d.textlength(line, font=deck_f) <= cell_w
        ty = draw_block(d, cx, ty + 2, cell_w, deck_lines, deck_f, GREY, deck_lead)
        assert ty <= cy + 402, f"cell overflows: {story['headline']!r} ends y={ty}"

    # ---- bottom briefs strip ---------------------------------------
    by = 982
    d.rectangle([28, by - 8, W - 28, by - 5], fill=INK)
    brief_f = font(SANS, 16)
    brief_b = font(SANS_B, 16)
    briefs = ("ALSO TODAY:  INDIA PASSES WOMEN'S RESERVATION BILLS, 177–65  •  "
              "NORWAY OUSTS NOBEL PEACE PRIZE CHAIR  •  US JOBS REPORT DUE  •  "
              "TRUMP AT TSMC GROUNDBREAKING  •  GAZA FLOODS DISPLACE THOUSANDS")
    brief_lines = wrap(d, briefs, brief_f, W - 2 * margin)
    assert len(brief_lines) <= 2, f"briefs overflow: {brief_lines}"
    for line in brief_lines:
        assert d.textlength(line, font=brief_f) <= W - 2 * margin
    draw_block(d, margin, by, W - 2 * margin, brief_lines, brief_f, INK, 20)

    # ---- save: JPEG bytes under the 1 MiB cap, named entry.png -----
    out = os.path.join(REPO, "entry.png")
    for quality in (92, 88, 84, 80, 76):
        page.save(out, "JPEG", quality=quality, optimize=True)
        size = os.path.getsize(out)
        if size <= 1048576:
            print(f"saved {out} quality={quality} size={size} bytes")
            break
    else:
        raise SystemExit(f"entry.png still over 1 MiB at quality 76: {size}")

    with Image.open(out) as check:
        assert check.size == (1024, 1024), check.size
        check.verify()
    print("entry.png verified: 1024x1024, valid JPEG, under 1 MiB")


if __name__ == "__main__":
    main()
