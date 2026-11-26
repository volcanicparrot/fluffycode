"""Generate portable animated SVGs and the before/after design review."""
from pathlib import Path
from io import BytesIO
import argparse
import json
import re
import subprocess
from PIL import Image, ImageDraw
from lighting import font

ROOT = Path(__file__).resolve().parent.parent
ACTIONS = {'idle': 4200, 'wave': 3200, 'point': 3600, 'cheer': 2800, 'think': 4200, 'oops': 3400}


def animated_vector(source, css, action):
    colours = dict(re.findall(r'--([a-z-]+):([^;"]+)', source.split('><title', 1)[0]))
    baked = re.sub(r'var\(--([a-z-]+)\)', lambda match: colours[match[1]], source)
    return baked.replace('data-motion="still"', f'data-motion="{action}"').replace('</svg>', '<style>' + css + '</style></svg>')


def build(compare=False):
    characters = json.loads((ROOT / 'characters.json').read_text(encoding='utf-8'))
    css = (ROOT / 'source' / 'motion.css').read_text(encoding='utf-8')
    output = ROOT / 'animations'
    output.mkdir(exist_ok=True)
    for item in characters:
        source = (ROOT / 'svg' / (item['id'] + '.svg')).read_text(encoding='utf-8')
        for action in ACTIONS:
            vector = animated_vector(source, css, action)
            (output / f'{item["id"]}-{action}.svg').write_text(vector, encoding='utf-8')
    (output / 'actions.json').write_text(json.dumps({
        'format': 'Self-contained SVG with CSS transform and opacity animation',
        'frame_rate': 'Display refresh rate; 60 FPS review renders supplied separately',
        'reduced_motion': 'Respects prefers-reduced-motion',
        'actions': [{'id': action, 'duration_ms': duration, 'loop': True} for action, duration in ACTIONS.items()],
        'characters': [item['id'] for item in characters]
    }, indent=2) + '\n', encoding='utf-8')
    print(f'Generated {len(characters)*len(ACTIONS)} self-contained animated SVGs.')
    if not compare:
        return
    comparison = Image.new('RGB', (1800, 920), '#F6F5F0')
    draw = ImageDraw.Draw(comparison)
    draw.text((65, 35), 'A softer, simpler Fluffy family', font=font(42, True), fill='#263F37')
    draw.text((68, 100), 'Original on the left. Refined artwork on the right.', font=font(23), fill='#57675F')
    for index, name in enumerate(('nubi', 'pip', 'dot')):
        x = 50 + index * 585
        draw.text((x + 15, 175), name.capitalize(), font=font(32, True), fill='#263F37')
        for position in range(2):
            previous = subprocess.check_output(['git', 'show', f'HEAD:mascot-species/png/{name}.png'], cwd=ROOT.parent) if position == 0 else None
            source = BytesIO(previous) if previous is not None else ROOT / 'png' / f'{name}.png'
            with Image.open(source) as original:
                art = original.convert('RGBA')
                bbox = art.getchannel('A').point(lambda a: 255 if a > 230 else 0).getbbox()
                art = art.crop(bbox)
                art.thumbnail((263, 540), Image.Resampling.LANCZOS)
                comparison.paste(art, (x + position * 280 + (263 - art.width) // 2, 260 + (540 - art.height) // 2), art)
            draw.text((x + position * 280 + 80, 820), 'Before' if position == 0 else 'After', font=font(22, True), fill='#57675F')
    (ROOT / 'review').mkdir(exist_ok=True)
    comparison.save(ROOT / 'review' / 'style-comparison.png', optimize=True)
    print('Generated style-comparison.png against the current Git HEAD artwork.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--comparison', action='store_true')
    build(parser.parse_args().comparison)
