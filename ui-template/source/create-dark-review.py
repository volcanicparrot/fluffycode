"""Arrange unmodified local browser exports into one mobile review image."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
REVIEW = ROOT / "review" / "dark"
sheet = Image.new("RGB", (1306, 1020), "#08070A")
draw = ImageDraw.Draw(sheet)
font = ROOT / "assets" / "dm-sans.ttf"
title = ImageFont.truetype(str(font), 27)
label = ImageFont.truetype(str(font), 14)
draw.text((32, 25), "FluffyCode / a rewarding learning loop", font=title, fill="#E5DEF8")
draw.text((32, 66), "Start with purpose · get feedback · unlock the next skill", font=label, fill="#A99DB9")
for index, (name, heading) in enumerate([
    ("mobile-learn.png", "Learn"),
    ("mobile-feedback.png", "Immediate feedback"),
    ("mobile-complete.png", "An earned next step"),
]):
    x = 32 + index * 426
    draw.text((x, 119), heading, font=label, fill="#BCA7D9")
    screen = Image.open(REVIEW / name).convert("RGB")
    sheet.paste(screen, (x, 153))
sheet.save(REVIEW / "mobile-flow.png")
