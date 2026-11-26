"""Assemble deterministic browser samples into 60 FPS APNG review clips."""
from pathlib import Path
import math
import hashlib
import json
import sys
from PIL import Image, ImageDraw
from lighting import font

ROOT = Path(__file__).resolve().parent.parent


def main():
    source = Path(sys.argv[1]).resolve()
    clips = json.loads((source / 'clips.json').read_text(encoding='utf-8'))
    sheet = Image.new('RGB', (1500, 150+math.ceil(len(clips)/3)*540), '#F6F5F0')
    draw = ImageDraw.Draw(sheet)
    draw.text((50, 28), 'A little creature. A lot of feelings.', font=font(39, True), fill='#263F37')
    draw.text((52, 83), 'Fluffy in six acts, with three friends. Actual browser poses, sampled at 60 FPS.', font=font(22), fill='#57675F')
    for index, clip in enumerate(clips):
        frames = []
        for frame in range(clip['frames']):
            with Image.open(source / f'{clip["name"]}-{frame:03d}.png') as image:
                frames.append(image.convert('RGBA'))
        durations = [round((i + 1) * 1000 / 60) - round(i * 1000 / 60) for i in range(len(frames))]
        output = ROOT / 'review' / (clip['name'] + '-60fps.png')
        frames[0].save(output, save_all=True, append_images=frames[1:], duration=durations, loop=0, disposal=0, blend=0, optimize=False)
        with Image.open(output) as animation:
            clip['encoded_frames'] = animation.n_frames
            clip['encoded_duration_ms'] = sum(animation.seek(i) or animation.info['duration'] for i in range(animation.n_frames))
            assert abs(clip['encoded_duration_ms'] - clip['duration_ms']) < 1
        clip['sha256'] = hashlib.sha256(output.read_bytes()).hexdigest()
        poster = frames[len(frames) // 3].convert('RGB')
        x=10+(index%3)*495;y=125+(index//3)*540
        sheet.paste(poster, (x, y))
        name, action = clip['name'].split('-')
        draw.text((x+60, y+470), name.capitalize() + ' / ' + action.capitalize(), font=font(25, True), fill='#263F37')
    sheet.save(ROOT / 'review' / 'action-poses.png', optimize=True)
    receipt = {
        'sample_rate_fps': 60,
        'source_sha256': hashlib.sha256((ROOT / 'customizer.html').read_bytes()).hexdigest(),
        'motion_css_sha256': hashlib.sha256((ROOT / 'source' / 'motion.css').read_bytes()).hexdigest(),
        'note': 'Deterministic animation samples; live browser FPS depends on hardware and display. APNG combines identical held frames without losing sampled motion.',
        'clips': clips
    }
    (ROOT / 'review' / 'motion-validation.json').write_text(json.dumps(receipt, indent=2) + '\n', encoding='utf-8')
    print(f'Saved {len(clips)} looping APNG clips and action-poses.png.')


if __name__ == '__main__':
    main()
