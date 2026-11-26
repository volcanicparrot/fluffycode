"""Arrange the original Figma PNG exports without changing screen content."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
REVIEW = ROOT / "review"
FONT = Path("C:/Windows/Fonts/segoeui.ttf")
BOLD = Path("C:/Windows/Fonts/segoeuib.ttf")


def main():
    sheet = Image.new("RGB", (1322, 1036), "#F7F7F7")
    draw = ImageDraw.Draw(sheet)
    title = ImageFont.truetype(str(BOLD), 29)
    label = ImageFont.truetype(str(FONT), 15)
    draw.text((40, 25), "FluffyCode / learning UI", font=title, fill="#4B4B4B")
    draw.text(
        (40, 72),
        "Revision 2  ·  Learning path, Python lesson, and completion",
        font=label,
        fill="#777777",
    )
    for index, (filename, heading) in enumerate(
        [
            ("mobile-learn.png", "Learn"),
            ("mobile-lesson.png", "Python lesson"),
            ("mobile-complete.png", "Lesson complete"),
        ]
    ):
        x = 40 + index * 426
        draw.text((x, 121), heading, font=label, fill="#777777")
        screen = Image.open(REVIEW / filename).convert("RGBA")
        sheet.paste(screen, (x, 155), screen)
    sheet.save(REVIEW / "mobile-flow.png")


if __name__ == "__main__":
    main()
