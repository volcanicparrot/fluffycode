"""Render Nubi's own SVG artwork locally with Chrome and package a preview.

No downloads or external services. Run with the workspace-provided Python/Pillow.
The SVG is the editable source of truth; this script derives the icon from it.
"""
from pathlib import Path
from xml.etree import ElementTree as ET
import argparse
import subprocess
import tempfile
import json
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SVG_NS = "http://www.w3.org/2000/svg"
CHROME = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
COLORS = {
    "Lilac": "#C5A1F3",
    "Mint": "#8DDCBD",
    "Rose": "#F3A3BD",
    "Plum": "#49345D",
    "Milk": "#FFF9F1",
}


def svg_document(defs, title, description, content, size=1024, viewbox="0 0 512 512"):
    return (
        f'<svg xmlns="{SVG_NS}" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="{size}" height="{size}" viewBox="{viewbox}" '
        'role="img" aria-labelledby="title description">\n'
        f'<title id="title">{title}</title><desc id="description">{description}</desc>\n'
        f'{defs}\n{content}\n</svg>\n'
    )


def render_svg(source: Path, destination: Path, size: int):
    if not CHROME.is_file():
        raise RuntimeError(f"Verified local Chrome path is unavailable: {CHROME}")
    # Own and remove only this renderer's newly-created temporary directory.
    with tempfile.TemporaryDirectory(prefix="nubi-render-") as temporary:
        temporary = Path(temporary).resolve()
        html = temporary / "artwork.html"
        html.write_text(
            '<!doctype html><meta charset="utf-8"><style>'
            'html,body{margin:0;padding:0;background:transparent;overflow:hidden}'
            f'svg{{display:block;width:{size}px;height:{size}px}}'
            '</style>' + source.read_text(encoding="utf-8"),
            encoding="utf-8",
        )
        command = [
            str(CHROME), "--headless=new", "--disable-gpu",
            "--hide-scrollbars", "--force-device-scale-factor=1",
            "--default-background-color=00000000",
            "--disable-background-networking", "--disable-component-update",
            "--disable-extensions", "--disable-sync", "--no-first-run",
            "--no-default-browser-check", "--metrics-recording-only",
            f"--user-data-dir={temporary / 'profile'}",
            f"--window-size={size},{size}",
            f"--screenshot={destination}", html.as_uri(),
        ]
        with (temporary / "chrome.log").open("wb") as log:
            result = subprocess.run(command, stdout=log, stderr=log, timeout=75)
            if result.returncode != 0:
                raise RuntimeError(f"Chrome render failed ({result.returncode}): "
                                   + (temporary / "chrome.log").read_text(errors="replace"))
        with Image.open(destination) as image:
            if image.size != (size, size):
                raise RuntimeError(f"Unexpected render dimensions: {image.size}")
            image.load()
            image = image.convert("RGBA")
            if image.getchannel("A").getextrema() != (0, 255):
                raise RuntimeError("Export must retain fully transparent and opaque pixels")
            image.save(destination, dpi=(144, 144), optimize=True)


def font(size, bold=False):
    candidates = (
        ["C:/Windows/Fonts/72-Bold.ttf", "C:/Windows/Fonts/segoeuib.ttf"]
        if bold else ["C:/Windows/Fonts/72-Regular.ttf", "C:/Windows/Fonts/segoeui.ttf"]
    )
    for candidate in candidates:
        if Path(candidate).is_file():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default(size=size)


def sheet():
    # A presentation image, separate from the reusable transparent artwork.
    image = Image.new("RGB", (1800, 1280), "#F5F2FC")
    draw = ImageDraw.Draw(image)
    ink = COLORS["Plum"]
    muted = "#81738E"
    draw.text((92, 64), "A little friend from far away.", font=font(24), fill=muted)
    draw.text((88, 109), "Meet Nubi.", font=font(92, True), fill=ink)
    draw.text((94, 235), "Your curious little coding companion.", font=font(27), fill=ink)
    draw.text((1465, 82), "FluffyCode", font=font(25, True), fill=ink)

    # One gentle planetary circle frames the oversized silhouette.
    draw.ellipse((144, 353, 921, 1130), fill="#EAE1F8")
    draw.ellipse((347, 1122, 721, 1151), fill="#D8CCE8")
    with Image.open(ROOT / "nubi-mascot.png") as original:
        original = original.convert("RGBA").resize((980, 980), Image.Resampling.LANCZOS)
        image.paste(original, (43, 255), original)

    # Small hand-drawn sparkles only live in the poster, never on his head.
    def sparkle(x, y, r, color):
        draw.polygon([(x, y-r), (x+r*0.23, y-r*0.23), (x+r, y),
                      (x+r*0.23, y+r*0.23), (x, y+r),
                      (x-r*0.23, y+r*0.23), (x-r, y),
                      (x-r*0.23, y-r*0.23)], fill=color)
    sparkle(164, 554, 24, "#BDA3DD")
    sparkle(896, 787, 18, "#BDA3DD")
    draw.ellipse((876, 414, 889, 427), fill="#BDA3DD")
    draw.ellipse((213, 905, 224, 916), fill="#BDA3DD")

    # The avatar is presented as a usable app-sized cousin, not another pose.
    draw.rounded_rectangle((1105, 337, 1585, 817), radius=116, fill="#E8E1F2")
    with Image.open(ROOT / "nubi-avatar.png") as avatar:
        avatar = avatar.convert("RGBA").resize((450, 450), Image.Resampling.LANCZOS)
        image.paste(avatar, (1120, 346), avatar)
    draw.text((1120, 850), "Small icon. Big personality.", font=font(32, True), fill=ink)
    draw.text((1120, 902), "Two curly tentacles. One happy hello.", font=font(23), fill=muted)
    draw.text((1120, 936), "Soft shapes, rosy cheeks, and a mint hoodie.", font=font(23), fill=muted)

    swatch_x = 1120
    for index, (name, color) in enumerate(COLORS.items()):
        x = swatch_x + index * 108
        draw.rounded_rectangle((x, 1022, x+76, 1082), radius=19, fill=color)
        draw.text((x, 1097), name, font=font(18, True), fill=ink)
        draw.text((x, 1128), color, font=font(15), fill=muted)
    draw.line((92, 1200, 1708, 1200), fill="#DED4EC", width=2)
    draw.text((92, 1222), "Original character artwork / Transparent SVG + PNG / App avatar included",
              font=font(18), fill=muted)
    image.save(ROOT / "nubi-character-sheet.png", dpi=(144, 144), optimize=True)


def validate():
    tree = ET.parse(ROOT / "nubi-mascot.svg")
    ids = {item.attrib["id"] for item in tree.iter() if "id" in item.attrib}
    tentacles = sorted(item for item in ids if item.startswith("tentacle-"))
    if tentacles != ["tentacle-left", "tentacle-right"]:
        raise RuntimeError(f"Expected exactly two tentacle groups, found: {tentacles}")
    output = {"tentacle_groups": tentacles, "files": {}}
    for name in ("nubi-mascot.svg", "nubi-avatar.svg", "nubi-head.svg"):
        root = ET.parse(ROOT / name).getroot()
        local_ids = {item.attrib["id"] for item in root.iter() if "id" in item.attrib}
        for item in root.iter():
            if item.tag.rsplit("}", 1)[-1] in ("script", "image", "foreignObject"):
                raise RuntimeError(f"Unexpected embedded/external content in {name}")
            for key, value in item.attrib.items():
                if key.rsplit("}", 1)[-1] == "href" and (not value.startswith("#") or value[1:] not in local_ids):
                    raise RuntimeError(f"Broken or external reference in {name}: {value}")
        output["files"][name] = {"xml": "valid", "references": "local and resolved"}
    for name in ("nubi-mascot.png", "nubi-avatar.png", "nubi-head.png", "nubi-character-sheet.png"):
        with Image.open(ROOT / name) as image:
            image.load()
            facts = {"size": list(image.size), "mode": image.mode}
            if "A" in image.getbands():
                alpha = image.getchannel("A")
                bounds = alpha.getbbox()
                facts["artwork_bounds"] = list(bounds)
                facts["alpha_range"] = list(alpha.getextrema())
                if not (0 < bounds[0] < bounds[2] < image.width and 0 < bounds[1] < bounds[3] < image.height):
                    # The squircle intentionally reaches the edge in its center.
                    if name != "nubi-avatar.png":
                        raise RuntimeError(f"Artwork lacks a safe transparent border: {name}")
            output["files"][name] = facts
    (ROOT / "export-validation.json").write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(output, indent=2))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sheet-only", action="store_true")
    args = parser.parse_args()
    if not args.sheet_only:
        ET.register_namespace("", SVG_NS)
        ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")
        tree = ET.parse(ROOT / "nubi-mascot.svg")
        defs = ET.tostring(tree.getroot().find(f"{{{SVG_NS}}}defs"), encoding="unicode")
        avatar = svg_document(
            defs, "Nubi app avatar", "Nubi's smiling alien head with two curled tentacles on a mint rounded square.",
            '<rect width="512" height="512" rx="114" fill="#DAF3E8"/>\n'
            '<use xlink:href="#nubi-face" transform="translate(-118 -20) scale(1.17)"/>',
        )
        (ROOT / "nubi-avatar.svg").write_text(avatar, encoding="utf-8")
        head = svg_document(
            defs, "Nubi transparent head", "The original Nubi alien head, with exactly two tentacles and no background.",
            '<use xlink:href="#nubi-face" transform="translate(-118 -20) scale(1.17)"/>',
        )
        (ROOT / "nubi-head.svg").write_text(head, encoding="utf-8")
        for name, size in (("mascot", 2048), ("avatar", 1024), ("head", 1024)):
            print(f"Rendering {name}: {size} x {size}", flush=True)
            render_svg(ROOT / f"nubi-{name}.svg", ROOT / f"nubi-{name}.png", size)
    sheet()
    validate()


if __name__ == "__main__":
    main()
